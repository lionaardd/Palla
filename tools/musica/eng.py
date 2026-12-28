# Motore di sintesi e mixaggio offline per la musica di HUSS.
# Tutto generato da zero: oscillatori, filtri, batteria, riverbero, compressione.
import numpy as np, numba as nb, math, re
SR = 44100

# ---------------- oscillatori e filtri (numba) ----------------
@nb.njit(cache=True)
def _blep(t, dt):
    if t < dt:
        t /= dt; return t + t - t * t - 1.0
    elif t > 1.0 - dt:
        t = (t - 1.0) / dt; return t * t + t + t + 1.0
    return 0.0

@nb.njit(cache=True)
def saw(freq, n, phase0=0.0):
    out = np.empty(n); ph = phase0
    for i in range(n):
        dt = freq[i] / SR
        out[i] = 2.0 * ph - 1.0 - _blep(ph, dt)
        ph += dt
        if ph >= 1.0: ph -= 1.0
    return out

@nb.njit(cache=True)
def square(freq, n, pw=0.5, phase0=0.0):
    out = np.empty(n); ph = phase0
    for i in range(n):
        dt = freq[i] / SR
        v = 1.0 if ph < pw else -1.0
        v += _blep(ph, dt)
        p2 = ph - pw
        if p2 < 0: p2 += 1.0
        v -= _blep(p2, dt)
        out[i] = v
        ph += dt
        if ph >= 1.0: ph -= 1.0
    return out

@nb.njit(cache=True)
def sine(freq, n, phase0=0.0):
    out = np.empty(n); ph = phase0
    for i in range(n):
        out[i] = math.sin(2 * math.pi * ph)
        ph += freq[i] / SR
        if ph >= 1.0: ph -= 1.0
    return out

@nb.njit(cache=True)
def fm(freq, n, ratio, index):  # index: array (envelope)
    out = np.empty(n); pc = 0.0; pm = 0.0
    for i in range(n):
        m = math.sin(2 * math.pi * pm) * index[i]
        out[i] = math.sin(2 * math.pi * pc + m)
        pc += freq[i] / SR; pm += freq[i] * ratio / SR
        if pc >= 1.0: pc -= 1.0
        if pm >= 1.0: pm -= 1.0
    return out

@nb.njit(cache=True)
def svf(x, cut, res, mode):  # mode 0 lp, 1 bp, 2 hp ; cut array (Hz)
    n = x.shape[0]; out = np.empty(n); lp = 0.0; bp = 0.0
    q = 1.0 / max(0.5, res)
    for i in range(n):
        c = cut[i]
        if c > SR * 0.45: c = SR * 0.45
        if c < 10.0: c = 10.0
        f = 2.0 * math.sin(math.pi * c / (SR * 2.0))  # 2x oversampled feel
        for _ in range(2):
            hp = x[i] - lp - q * bp
            bp += f * hp
            lp += f * bp
        if mode == 0: out[i] = lp
        elif mode == 1: out[i] = bp
        else: out[i] = hp
    return out

@nb.njit(cache=True)
def ks(freq, n, damp, bright, seed):  # Karplus-Strong
    np.random.seed(seed)
    L = int(SR / freq); buf = np.random.uniform(-1, 1, L)
    # schiarisci/scurisci l'eccitazione
    for k in range(3):
        for i in range(1, L): buf[i] = bright * buf[i] + (1 - bright) * buf[i - 1]
    out = np.empty(n); idx = 0
    for i in range(n):
        v = buf[idx]; nx = buf[(idx + 1) % L]
        buf[idx] = damp * 0.5 * (v + nx)
        out[i] = v; idx = (idx + 1) % L
    return out

@nb.njit(cache=True)
def comb_allpass_reverb(x, size, damp, wet):
    combs = np.array([1116, 1188, 1277, 1356, 1422, 1491, 1557, 1617])
    aps = np.array([556, 441, 341, 225])
    n = x.shape[0]; out = np.zeros(n)
    for c in range(8):
        L = int(combs[c] * size); buf = np.zeros(L); idx = 0; fs = 0.0
        fb = 0.84
        for i in range(n):
            y = buf[idx]
            fs = y * (1 - damp) + fs * damp
            buf[idx] = x[i] + fs * fb
            out[i] += y
            idx += 1
            if idx >= L: idx = 0
    for a in range(4):
        L = int(aps[a] * size); buf = np.zeros(L); idx = 0
        for i in range(n):
            b = buf[idx]; y = -out[i] + b
            buf[idx] = out[i] + b * 0.5
            out[i] = y
            idx += 1
            if idx >= L: idx = 0
    return out * wet * 0.12

def reverb(st, size=1.0, damp=0.4, wet=0.3, pre=0.0):
    L = st[0]; R = st[1]
    if pre > 0:
        d = int(pre * SR); L = np.concatenate([np.zeros(d), L])[:len(L)]; R = np.concatenate([np.zeros(d), R])[:len(R)]
    m = (L + R) * 0.5
    wl = comb_allpass_reverb(m, size, damp, wet)
    wr = comb_allpass_reverb(m, size * 1.023, damp, wet)
    return np.stack([wl, wr])

def delay(st, t, fb=0.35, mix=0.3, pingpong=True, lp=4000):
    n = st.shape[1]; d = int(t * SR); out = np.zeros_like(st)
    src = st.copy()
    # filtra le ripetizioni
    for k in range(1, 7):
        g = mix * fb ** (k - 1)
        if g < 0.01: break
        sh = d * k
        if sh >= n: break
        ch = (k % 2) if pingpong else None
        seg = src[:, :n - sh]
        if pingpong:
            out[ch, sh:] += seg.mean(0) * g
        else:
            out[:, sh:] += seg * g
    out[0] = onepole_lp(out[0], lp); out[1] = onepole_lp(out[1], lp)
    return out

@nb.njit(cache=True)
def onepole_lp(x, cut):
    a = math.exp(-2 * math.pi * cut / SR); y = 0.0; out = np.empty(x.shape[0])
    for i in range(x.shape[0]):
        y = (1 - a) * x[i] + a * y; out[i] = y
    return out

@nb.njit(cache=True)
def onepole_hp(x, cut):
    a = math.exp(-2 * math.pi * cut / SR); y = 0.0; out = np.empty(x.shape[0])
    for i in range(x.shape[0]):
        y = (1 - a) * x[i] + a * y; out[i] = x[i] - y
    return out

def chorus(st, depth=0.004, rate=0.6, mix=0.5):
    n = st.shape[1]; t = np.arange(n) / SR; out = st.copy()
    for c, ph in ((0, 0.0), (1, math.pi / 2)):
        dl = (0.012 + depth * (1 + np.sin(2 * np.pi * rate * t + ph)) / 2) * SR
        idx = np.arange(n) - dl
        idx = np.clip(idx, 0, n - 1)
        i0 = idx.astype(np.int64); fr = idx - i0
        i1 = np.minimum(i0 + 1, n - 1)
        src = st[c]
        out[c] = src * (1 - mix * 0.5) + (src[i0] * (1 - fr) + src[i1] * fr) * mix
    return out

# ---------------- utilità ----------------
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
NOTE = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def nm(s):  # "C#4" -> midi
    m = re.match(r'([A-G])([#b]?)(-?\d)', s)
    v = NOTE[m.group(1)] + (1 if m.group(2) == '#' else -1 if m.group(2) == 'b' else 0)
    return v + 12 * (int(m.group(3)) + 1)

def env_adsr(n, a, d, s, r_len, rel_start=None):
    a = max(1, int(a * SR)); d = max(1, int(d * SR)); rl = max(1, int(r_len * SR))
    if rel_start is None: rel_start = n - rl
    e = np.ones(n) * s
    k = min(a, n); e[:k] = np.linspace(0, 1, a)[:k]
    if a < n:
        k2 = min(a + d, n); e[a:k2] = np.linspace(1, s, d)[:k2 - a]
    rs = max(0, min(rel_start, n))
    if rs < n:
        lvl = e[rs]
        e[rs:] = lvl * np.linspace(1, 0, n - rs) ** 2
    return e

def expdec(n, t): return np.exp(-np.arange(n) / (t * SR))

def pan2(x, p):  # p -1..1
    a = (p + 1) * math.pi / 4
    return np.stack([x * math.cos(a), x * math.sin(a)])

def softclip(x, drive=1.0):
    return np.tanh(x * drive) / math.tanh(drive) if drive > 0 else x

# ---------------- strumenti ----------------
rng = np.random.default_rng(7)

def i_kick(n_len=0.45, f0=160, f1=46, pd=0.045, dec=0.32, click=0.6, drive=1.6, sub=0.0):
    n = int(n_len * SR); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / pd)
    body = sine(f, n) * expdec(n, dec)
    if sub: body += sine(np.full(n, f1), n) * expdec(n, dec * 1.6) * sub
    cl = rng.uniform(-1, 1, n) * expdec(n, 0.004) * click
    cl = onepole_hp(cl, 2500)
    return softclip(body + cl, drive) * 0.95

def i_snare(n_len=0.35, tone=190, tdec=0.09, ndec=0.16, nmix=0.75, bright=5200):
    n = int(n_len * SR); t = np.arange(n) / SR
    f = tone * (1 + 0.6 * np.exp(-t / 0.01))
    b = (sine(f, n) + 0.5 * sine(f * 1.6, n)) * expdec(n, tdec)
    no = rng.uniform(-1, 1, n)
    no = svf(no, np.full(n, bright), 0.8, 1) * 1.4 + onepole_hp(no, 4000) * 0.5
    return softclip(b * (1 - nmix) + no * expdec(n, ndec) * nmix, 1.3) * 0.85

def i_clap(n_len=0.4, dec=0.18):
    n = int(n_len * SR); no = rng.uniform(-1, 1, n); e = np.zeros(n)
    for k, off in enumerate((0, 0.011, 0.022, 0.031)):
        o = int(off * SR); m = n - o
        e[o:] += (expdec(m, 0.006) if k < 3 else expdec(m, dec)) * (0.9 if k < 3 else 1)
    x = svf(no * e, np.full(n, 1300), 1.4, 1) * 2.2
    return softclip(x, 1.2) * 0.8

def i_hat(open_=False, dec=None, bright=8200):
    n_len = 0.5 if open_ else 0.12; n = int(n_len * SR)
    fr = [205.3, 304.4, 369.6, 522.7, 540.0, 800.0]
    x = np.zeros(n)
    for f in fr: x += square(np.full(n, f * 1.7), n)
    x = x / 6 + rng.uniform(-1, 1, n) * 0.6
    x = svf(x, np.full(n, bright), 1.0, 2)
    return x * expdec(n, dec or (0.22 if open_ else 0.035)) * 0.5

def i_crash(n_len=2.0, dec=0.7):
    n = int(n_len * SR); x = rng.uniform(-1, 1, n)
    fr = [340, 571, 812, 1103, 1435]
    for f in fr: x += square(np.full(n, f * 2.1), n) * 0.25
    x = svf(x, np.full(n, 6000), 0.7, 2)
    return x * expdec(n, dec) * 0.32

def i_tom(f0=150, f1=80, dec=0.25, noise=0.2):
    n = int(0.6 * SR); t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.05)
    x = sine(f, n) * expdec(n, dec) + svf(rng.uniform(-1, 1, n), np.full(n, 900), 1, 1) * expdec(n, 0.04) * noise
    return softclip(x, 1.4) * 0.9

def i_taiko():
    n = int(1.1 * SR); t = np.arange(n) / SR
    f = 55 + 70 * np.exp(-t / 0.06)
    x = sine(f, n) * expdec(n, 0.42) + svf(rng.uniform(-1, 1, n), np.full(n, 400), 1, 1) * expdec(n, 0.08) * 0.6
    x += onepole_hp(rng.uniform(-1, 1, n), 2000) * expdec(n, 0.006) * 0.5
    return softclip(x, 1.8)

def i_shaker():
    n = int(0.12 * SR); x = onepole_hp(rng.uniform(-1, 1, n), 6000)
    e = np.minimum(1, np.arange(n) / (0.015 * SR)) * expdec(n, 0.03)
    return x * e * 0.35

def i_metal(f=180, dec=0.5):
    n = int(1.2 * SR); idx = 6 * expdec(n, 0.25)
    x = fm(np.full(n, f), n, 2.76, idx) * expdec(n, dec)
    x += fm(np.full(n, f * 1.51), n, 3.17, idx * 0.7) * expdec(n, dec * 0.6) * 0.6
    return x * 0.5

def i_rim():
    n = int(0.08 * SR); x = sine(np.full(n, 1700), n) * expdec(n, 0.012) + onepole_hp(rng.uniform(-1, 1, n), 3000) * expdec(n, 0.006)
    return x * 0.6

# voci intonate: restituiscono mono
def v_saw_bass(m, dur, cut=600, env=2200, edec=0.12, res=1.2, drive=1.8, sub=0.6, glide_from=None):
    n = int((dur + 0.08) * SR); f0 = mtof(m)
    f = np.full(n, f0)
    if glide_from is not None:
        g = int(0.04 * SR); f[:g] = np.linspace(mtof(glide_from), f0, g)
    x = saw(f, n) * 0.7 + square(f * 0.5, n, 0.5) * 0.25
    c = cut + env * expdec(n, edec)
    y = svf(x, c, res, 0) + sine(f * 0.5 if f0 > 80 else f, n) * sub
    return softclip(y * env_adsr(n, 0.003, 0.1, 0.85, 0.05, int(dur * SR)), drive)

def v_reese(m, dur, cut=900, drive=2.2):
    n = int((dur + 0.1) * SR); f0 = mtof(m); t = np.arange(n) / SR
    a = saw(np.full(n, f0 * 2 ** (0.12 / 12)), n); b = saw(np.full(n, f0 * 2 ** (-0.12 / 12)), n, 0.37)
    c = cut * (1 + 0.5 * np.sin(2 * np.pi * 0.7 * t))
    y = svf(a + b, c, 1.4, 0) * 0.6 + sine(np.full(n, f0 * 0.5), n) * 0.7
    return softclip(y * env_adsr(n, 0.01, 0.1, 0.9, 0.08, int(dur * SR)), drive)

def v_fm_bass(m, dur, idx0=4.0, dec=0.15, ratio=1.0):
    n = int((dur + 0.06) * SR); f0 = mtof(m)
    idx = 0.5 + idx0 * expdec(n, dec)
    y = fm(np.full(n, f0), n, ratio, idx) + sine(np.full(n, f0), n) * 0.4
    return softclip(y * env_adsr(n, 0.002, 0.2, 0.7, 0.04, int(dur * SR)), 1.3)

def v_sub(m, dur):
    n = int((dur + 0.05) * SR)
    return sine(np.full(n, mtof(m)), n) * env_adsr(n, 0.005, 0.1, 0.9, 0.04, int(dur * SR))

def v_supersaw(m, dur, voices=7, det=0.18, a=0.01, d=0.3, s=0.7, r=0.25, cut=5000, cutenv=0, edec=0.3, res=0.9, vib=0.0, seed=0):
    n = int((dur + r) * SR); f0 = mtof(m); t = np.arange(n) / SR
    L = np.zeros(n); R = np.zeros(n); rs = np.random.default_rng(seed + m)
    v = 1.0 + vib * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.4)
    for k in range(voices):
        off = (k - (voices - 1) / 2) / ((voices - 1) / 2 or 1) * det
        x = saw(f0 * 2 ** (off / 12) * v, n, rs.random())
        if k % 2: L += x
        else: R += x
    c = cut + cutenv * expdec(n, edec)
    e = env_adsr(n, a, d, s, r, int(dur * SR))
    L = svf(L, c, res, 0) * e / voices * 1.6; R = svf(R, c, res, 0) * e / voices * 1.6
    return np.stack([L, R])

def v_square(m, dur, pw=0.5, vib=0.12, a=0.005, r=0.08, cut=6000):
    n = int((dur + r) * SR); t = np.arange(n) / SR
    f = mtof(m) * (1 + vib / 12 * np.log(2) * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, np.maximum(0, t - 0.12) / 0.2))
    x = square(f, n, pw)
    x = svf(x, np.full(n, cut), 0.8, 0)
    return x * env_adsr(n, a, 0.1, 0.8, r, int(dur * SR)) * 0.6

def v_epiano(m, dur, bright=1.0):
    n = int((dur + 0.6) * SR); f0 = mtof(m)
    idx = bright * (0.6 + 2.2 * expdec(n, 0.25)) * (1.2 - min(0.7, (m - 48) / 60))
    y = fm(np.full(n, f0), n, 1.0, idx) * expdec(n, 1.4)
    y += fm(np.full(n, f0), n, 14.0, 1.2 * expdec(n, 0.03)) * expdec(n, 0.12) * 0.25
    return y * env_adsr(n, 0.002, 0.3, 0.9, 0.35, int(dur * SR)) * 0.55

def v_bell(m, dur, ratio=3.5, dec=1.6):
    n = int((dur + dec) * SR); f0 = mtof(m)
    y = fm(np.full(n, f0), n, ratio, 3.0 * expdec(n, dec * 0.4)) * expdec(n, dec)
    y += sine(np.full(n, f0 * 2), n) * expdec(n, dec * 0.5) * 0.2
    return y * 0.45

def v_pluck(m, dur, damp=0.996, bright=0.7, seed=1):
    n = int((dur + 0.4) * SR)
    y = ks(mtof(m), n, damp, bright, seed + m)
    return y * env_adsr(n, 0.001, 0.1, 1.0, 0.25, int(dur * SR)) * 0.9

def v_strings(m, dur, a=0.25, r=0.5, cut=3200):
    return v_supersaw(m, dur, voices=5, det=0.12, a=a, d=0.2, s=0.9, r=r, cut=cut, vib=0.08, seed=3)

def v_choir(m, dur, a=0.35, r=0.6, vowel='a'):
    n = int((dur + r) * SR); f0 = mtof(m); t = np.arange(n) / SR
    x = saw(f0 * (1 + 0.004 * np.sin(2 * np.pi * 4.6 * t)), n) + saw(np.full(n, f0 * 1.003), n, 0.5)
    F = {'a': (800, 1150, 2900), 'o': (450, 800, 2830), 'u': (325, 700, 2530)}[vowel]
    y = sum(svf(x, np.full(n, f), 6.0, 1) * g for f, g in zip(F, (1.0, 0.6, 0.25)))
    return y * env_adsr(n, a, 0.2, 0.9, r, int(dur * SR)) * 0.5

def v_brass(m, dur, cut=900, env=2600, a=0.03):
    n = int((dur + 0.12) * SR); f0 = mtof(m)
    x = saw(np.full(n, f0), n) + saw(np.full(n, f0 * 1.004), n, 0.3)
    c = cut + env * (1 - expdec(n, 0.05)) * expdec(n, 0.4)
    y = svf(x, c, 1.1, 0)
    return softclip(y * env_adsr(n, a, 0.15, 0.75, 0.1, int(dur * SR)), 1.4) * 0.5

def v_pluck_synth(m, dur, cut=400, env=4000, edec=0.09, wave='saw'):
    n = int((dur + 0.15) * SR); f0 = mtof(m)
    x = saw(np.full(n, f0), n) if wave == 'saw' else square(np.full(n, f0), n, 0.3)
    y = svf(x, cut + env * expdec(n, edec), 1.3, 0)
    return y * env_adsr(n, 0.001, 0.2, 0.4, 0.1, int(dur * SR)) * 0.6

def v_powerchord(m, dur, drive=4.0, cut=2400):
    n = int((dur + 0.1) * SR)
    x = sum(saw(np.full(n, mtof(m + k) * (1 + d)), n, ph) for k, d, ph in ((0, 0, 0), (7, 0.002, 0.3), (12, -0.002, 0.6), (0, 0.004, 0.9)))
    y = softclip(x * 0.6, drive)
    y = svf(y, np.full(n, cut), 0.9, 0)
    return y * env_adsr(n, 0.004, 0.2, 0.85, 0.06, int(dur * SR)) * 0.4

# ---------------- sequenza ----------------
class Track:
    def __init__(self, bpm, bars, swing=0.0):
        self.bpm = bpm; self.bars = bars; self.swing = swing
        self.spb = 60.0 / bpm  # secondi per beat
        self.len = bars * 4 * self.spb
        self.n = int(self.len * SR)
        self.buses = {}
        self.kicks = []
    def t16(self, step):  # posizione in secondi di un sedicesimo, con swing
        b = step // 2; off = step % 2
        return (b * 2 + off * (1 + self.swing)) * self.spb / 4
    def bus(self, name):
        if name not in self.buses: self.buses[name] = np.zeros((2, self.n + int(4 * SR)))
        return self.buses[name]
    def put(self, bus, x, t, gain=1.0, pan=0.0):
        B = self.bus(bus); i = int(t * SR)
        if x.ndim == 1: x = pan2(x, pan)
        x = x * gain
        L = x.shape[1]
        # avvolge in coda per il loop
        end = i + L
        if end <= B.shape[1]:
            B[:, i:end] += x
        else:
            k = B.shape[1] - i; B[:, i:] += x[:, :k]
    def drums(self, bar0, bars, pats, kit, bus='drums', gains=None, hum=0.0, vel=None):
        # pats: dict nome -> stringa di 16 caratteri per battuta ('x' forte, 'o' medio, '.' pausa), oppure lista per battuta
        for b in range(bars):
            for name, p in pats.items():
                pp = p[b % len(p)] if isinstance(p, list) else p
                steps = len(pp); per = 16 / steps
                for k, ch in enumerate(pp):
                    if ch in '.-': continue
                    v = 1.0 if ch == 'x' else 0.6 if ch == 'o' else 0.35
                    st = (bar0 + b) * 16 + k * per
                    t = self.t16(int(st)) + (st - int(st)) * self.spb / 4 + rng.normal(0, hum)
                    g = (gains or {}).get(name, 1.0) * v
                    smp = kit[name]
                    pan = smp[1] if isinstance(smp, tuple) else 0.0
                    s = smp[0] if isinstance(smp, tuple) else smp
                    self.put(bus, s, max(0, t), g, pan)
                    if name == 'k': self.kicks.append(t)
    def notes(self, bus, seq, voice, bar0=0, gain=1.0, pan=0.0, transpose=0, **kw):
        # seq: lista di (step16_dall_inizio_della_sezione, durata_in_16esimi, midi, vel)
        for st, du, m, v in seq:
            if m is None: continue
            t = self.t16(int(bar0 * 16 + st)); dur = du * self.spb / 4
            x = voice(m + transpose, dur, **kw)
            self.put(bus, x, t, gain * v, pan)

def parse(mel, octave_default=4):
    # "C5:4 D5:2 -:2 E5:4" -> [(step,dur,midi,vel)]
    out = []; st = 0
    for tok in mel.split():
        if ':' in tok: n, d = tok.split(':'); d = float(d)
        else: n, d = tok, 1
        v = 1.0
        if n.endswith('!'): n = n[:-1]; v = 1.15
        if n.endswith('?'): n = n[:-1]; v = 0.6
        if n not in ('-', '.'):
            if '+' in n:
                for nn in n.split('+'): out.append((st, d, nm(nn), v))
            else: out.append((st, d, nm(n), v))
        st += d
    return out

def chord_notes(root, kind):
    iv = {'m': [0, 3, 7], 'M': [0, 4, 7], 'm7': [0, 3, 7, 10], 'M7': [0, 4, 7, 11], '7': [0, 4, 7, 10], 'sus': [0, 5, 7], 'm9': [0, 3, 7, 10, 14], 'add9': [0, 4, 7, 14], '5': [0, 7, 12], 'dim': [0, 3, 6], 'mM7': [0, 3, 7, 11]}[kind]
    return [root + i for i in iv]

def sidechain(T, depth=0.6, rel=0.18):
    n = T.bus('drums').shape[1]; g = np.ones(n); t = np.arange(n) / SR
    for k in T.kicks:
        i = int(k * SR); L = int(rel * 4 * SR)
        seg = 1 - depth * np.exp(-np.arange(L) / (rel * SR))
        e = min(n, i + L)
        g[i:e] = np.minimum(g[i:e], seg[:e - i])
    return g

def eq_lowcut(st, f): return np.stack([onepole_hp(onepole_hp(st[0], f), f), onepole_hp(onepole_hp(st[1], f), f)])
def eq_highcut(st, f): return np.stack([onepole_lp(onepole_lp(st[0], f), f), onepole_lp(onepole_lp(st[1], f), f)])

def master(T, mix, target_rms=-13.0, sat=1.1, ceil=0.92, air=0.6):
    # avvolge la coda sull'inizio: il brano si ripete senza stacco
    n = T.n; out = mix[:, :n].copy(); tail = mix[:, n:]
    k = min(n, tail.shape[1]); out[:, :k] += tail[:, :k]
    out = eq_lowcut(out, 30)
    hi = np.stack([onepole_hp(onepole_hp(out[0], 5500), 5500), onepole_hp(onepole_hp(out[1], 5500), 5500)]); out = out + hi * air
    # volume medio uguale per tutti i brani, poi limitatore sui picchi
    r = np.sqrt(np.mean(out ** 2)); out *= 10 ** (target_rms / 20) / max(r, 1e-9)
    out = softclip(out / ceil, sat) * ceil
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    pk = np.max(np.abs(out), axis=0); win = int(0.005 * SR)
    env = maximum_filter1d(pk, size=win * 4 + 1)
    gain = np.minimum(1.0, ceil / np.maximum(env, 1e-6))
    gain = uniform_filter1d(gain, size=win * 2)
    out = out * gain
    p = np.max(np.abs(out))
    if p > 0.97: out *= 0.97 / p
    return out

def write(out, path, extra=1.15):
    # file = brano + un pezzo ripetuto, così il loop nel gioco non ha buchi anche con il ritardo del codificatore
    import soundfile as sf
    n = out.shape[1]; k = int(n * (extra - 1))
    full = np.concatenate([out, out[:, :k]], axis=1)
    sf.write(path, full.T.astype(np.float32), SR, subtype='FLOAT')
