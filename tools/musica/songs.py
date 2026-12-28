from eng import *
import sys, time

def pc(rt):
    if not isinstance(rt, str): return rt
    return NOTE[rt[0]] + (1 if '#' in rt else -1 if 'b' in rt[1:] else 0)

def kit(var=0):
    return {
        'k': i_kick(drive=1.8 if var == 0 else 2.6, f0=150 if var == 0 else 175, dec=0.34 if var == 0 else 0.26, click=0.5 if var == 0 else 0.9),
        's': i_snare(tone=185 if var == 0 else 210, ndec=0.2, nmix=0.72),
        'c': i_clap(),
        'h': (i_hat(), 0.25), 'oh': (i_hat(True), 0.25), 'x': i_crash(), 'sh': (i_shaker(), -0.3),
        'r': (i_rim(), -0.2), 't1': (i_tom(170, 95), 0.3), 't2': (i_tom(130, 75), 0.0), 't3': (i_tom(100, 58), -0.3),
        'tk': i_taiko(), 'm': (i_metal(), 0.2),
    }

def chords_at(T, bus, bar0, prog, voice, octv=4, beats=4, gain=1.0, inv=True, **kw):
    # prog: lista (nota, tipo) per battuta
    prev = None
    for b, (rt, kd) in enumerate(prog):
        r = pc(rt)
        ns = chord_notes(r % 12 + 12 * (octv + 1), kd)
        if inv and prev:  # avvicina le voci all'accordo precedente
            ns = [n - 12 if n - np.mean(prev) > 6 else n for n in ns]
            ns = [n + 12 if np.mean(prev) - n > 7 else n for n in ns]
        prev = ns
        T.notes(bus, [(0, beats * 4, n, 1.0) for n in ns], voice, bar0=bar0 + b * beats / 4, gain=gain / len(ns) ** 0.5, **kw)

def arp(T, bus, bar0, prog, voice, pat='0123', rate=2, octv=4, oct_span=2, gain=1.0, steps_per_bar=16, **kw):
    for b, (rt, kd) in enumerate(prog):
        r = pc(rt)
        ns = chord_notes(r % 12 + 12 * (octv + 1), kd)
        pool = ns + [n + 12 for n in ns]
        seq = []
        for k, st in enumerate(range(0, steps_per_bar, rate)):
            c = pat[k % len(pat)]
            if c == '.': continue
            seq.append((st, rate, pool[int(c) % len(pool)], 1.0 if st % 4 == 0 else 0.78))
        T.notes(bus, seq, voice, bar0=bar0 + b, gain=gain, **kw)

def bass(T, bus, bar0, prog, rhythm, voice, octv=2, gain=1.0, **kw):
    # rhythm: stringa di 16: 'x' fondamentale, 'o' ottava sopra, '5' quinta, '7' settima, '.' pausa, '-' lega
    for b, (rt, kd) in enumerate(prog):
        r = pc(rt)
        root = r % 12 + 12 * (octv + 1)
        rh = rhythm[b % len(rhythm)] if isinstance(rhythm, list) else rhythm
        seq = []; k = 0
        while k < 16:
            c = rh[k]
            if c in '.-': k += 1; continue
            d = 1
            while k + d < 16 and rh[k + d] == '-': d += 1
            m = root + {'x': 0, 'o': 12, '5': 7, '7': 10 if 'm' in kd or kd == '7' else 11, '3': 3 if 'm' in kd else 4, 'b': -2, 'l': -5}[c]
            seq.append((k, d, m, 1.0 if k % 4 == 0 else 0.85))
            k += d
        T.notes(bus, seq, voice, bar0=bar0 + b, gain=gain, **kw)

def mixdown(T, buses, sc_buses=(), sc=0.55, rev=None, rev_buses=(), dly=None, dly_buses=()):
    n = T.bus('drums').shape[1]
    g = sidechain(T, sc) if T.kicks else np.ones(n)
    mix = np.zeros((2, n)); send_r = np.zeros((2, n)); send_d = np.zeros((2, n))
    for name, vol in buses.items():
        if name not in T.buses: continue
        x = T.buses[name] * vol
        if name in sc_buses: x = x * g
        mix += x
        if name in rev_buses: send_r += x * rev_buses[name]
        if name in dly_buses: send_d += x * dly_buses[name]
    if rev: mix += reverb(send_r, **rev)
    if dly: mix += delay(send_d, **dly)
    return mix

def riser(T, bus, bar0, bars=2, gain=0.4):
    n = int(bars * 4 * T.spb * SR); t = np.linspace(0, 1, n)
    x = rng.uniform(-1, 1, n)
    x = svf(x, 400 + 9000 * t ** 2, 2.0, 1) * t ** 2
    T.put(bus, np.stack([x, np.roll(x, 300)]), T.t16(bar0 * 16), gain)

# =================================================================
# TEMA DEL MENU — re minore, 96 bpm, noir e un po' eroico
# =================================================================
def s_menu():
    T = Track(96, 32); K = kit(0)
    A = [('D', 'm9'), ('D', 'm9'), ('Bb', 'M7'), ('Bb', 'M7'), ('F', 'add9'), ('F', 'add9'), ('C', 'sus'), ('C', 'M')]
    C = [('G', 'm7'), ('G', 'm7'), ('Bb', 'M7'), ('Bb', 'M7'), ('D', 'm'), ('D', 'm'), ('A', '7'), ('A', '7')]
    pad = lambda m, d: v_supersaw(m, d, voices=6, det=0.14, a=0.6, d=0.4, s=0.85, r=1.2, cut=1800, res=0.8, seed=2)
    # sezioni: 0 intro, 8 tema, 16 ponte, 24 tema pieno
    for b0, pr in ((0, A), (8, A), (16, C), (24, A)):
        chords_at(T, 'pad', b0, pr, pad, octv=3, gain=0.5)
    # arpeggio pizzicato con eco
    pl = lambda m, d: v_pluck_synth(m, d, cut=500, env=3800, edec=0.12)
    for b0, pr in ((0, A), (8, A), (16, C), (24, A)):
        arp(T, 'arp', b0, pr, pl, pat='02132413', rate=2, octv=4, gain=0.42)
    # basso
    bs = lambda m, d: v_saw_bass(m, d, cut=260, env=900, edec=0.18, drive=1.4, sub=0.8)
    rhA = 'x--.....x-.x....'
    for b0, pr in ((8, A), (16, C), (24, A)):
        bass(T, 'bass', b0, pr, rhA, bs, octv=1, gain=0.8)
    for b in range(4, 8): bass(T, 'bass', b, [A[b]], 'x-------........', v_sub, octv=1, gain=0.7)
    # batteria: entra a metà intro, piena dal tema
    hh = 'o.x.o.x.o.x.o.xo'
    T.drums(4, 4, {'k': 'x.........x.....', 'h': hh, 'r': '....x.......x...'}, K, gains={'h': 0.5, 'r': 0.6})
    T.drums(8, 8, {'k': ['x.........x.....', 'x.........x..x..'], 's': '....x.......x...', 'h': hh, 'sh': '..x...x...x...x.'}, K, gains={'h': 0.55, 's': 0.85, 'sh': 0.6})
    T.drums(16, 8, {'k': 'x.......x.......', 's': '....x.......x...', 'oh': '..x...x...x...x.', 't3': ['................'] * 7 + ['........xox.x.xx']}, K, gains={'oh': 0.4, 's': 0.9, 't3': 0.6})
    T.drums(24, 8, {'k': ['x.........x.....', 'x.........x..x..'], 's': '....x.......x...', 'h': 'xoxoxoxoxoxoxoxo', 'c': '....x.......x...'}, K, gains={'h': 0.45, 'c': 0.35})
    T.drums(16, 1, {'x': 'x...............'}, K, gains={'x': 0.7}); T.drums(24, 1, {'x': 'x...............'}, K, gains={'x': 0.8})
    T.drums(31, 1, {'t1': '........x.x.....', 't2': '............x.x.', 's': '..........ooxxxx'}, K, gains={'s': 0.7})
    # melodia: il motivo di HUSS
    lead = lambda m, d: v_supersaw(m, d, voices=5, det=0.09, a=0.02, d=0.3, s=0.75, r=0.35, cut=3400, vib=0.12, seed=9)
    mA = parse('D5:4 F5:2 A5:6 G5:2 F5:2 | E5:3 F5:1 E5:2 D5:2 C5:4 A4:4 | Bb4:4 D5:2 F5:6 E5:2 D5:2 | C5:4 D5:2 E5:2 F5:4 E5:4 |'
               ' F5:4 A5:2 C6:6 Bb5:2 A5:2 | G5:3 A5:1 G5:2 F5:2 E5:4 C5:4 | D5:6 E5:2 F5:4 G5:4 | A5:12 -:4'.replace('|', ''))
    T.notes('lead', mA, lead, bar0=8, gain=0.5)
    T.notes('lead', mA, lead, bar0=24, gain=0.55)
    T.notes('lead2', [(s, d, m - 12, v) for s, d, m, v in mA], lambda m, d: v_square(m, d, pw=0.3, vib=0.1), bar0=24, gain=0.18)
    # ponte: archi e campane
    st = parse('G4:8 A4:8 Bb4:8 C5:8 D5:8 F5:8 E5:8 C#5:8')
    T.notes('str', st, lambda m, d: v_strings(m, d, a=0.3, r=0.8), bar0=16, gain=0.45)
    bl = parse('D6:2 -:6 A5:2 -:6 F6:2 -:6 D6:2 -:6 A5:2 -:6 F5:2 -:6 E6:2 -:6 C#6:2 -:6')
    T.notes('bell', bl, v_bell, bar0=16, gain=0.3)
    riser(T, 'fx', 22, 2, 0.25); riser(T, 'fx', 6, 2, 0.18)
    mix = mixdown(T, {'drums': 0.85, 'bass': 0.6, 'pad': 0.75, 'arp': 0.7, 'lead': 0.8, 'lead2': 0.8, 'str': 0.7, 'bell': 0.8, 'fx': 0.8},
                  sc_buses=('pad', 'arp', 'str'), sc=0.35,
                  rev={'size': 1.25, 'damp': 0.35, 'wet': 0.9, 'pre': 0.02}, rev_buses={'pad': 0.5, 'lead': 0.35, 'str': 0.5, 'bell': 0.6, 'arp': 0.25, 'drums': 0.08},
                  dly={'t': T.spb * 0.75, 'fb': 0.4, 'mix': 0.35}, dly_buses={'arp': 0.6, 'lead': 0.35, 'bell': 0.4})
    return T, master(T, mix)

# =================================================================
# TETTI DI NOTTE — mi minore, 140 bpm, darksynth tirato
# =================================================================
def s_tetti():
    T = Track(140, 32); K = kit(1)
    P = [('E', 'm'), ('E', 'm'), ('C', 'M'), ('C', 'M'), ('A', 'm'), ('A', 'm'), ('B', 'M'), ('B', '7')]
    Q = [('C', 'M'), ('D', 'M'), ('E', 'm'), ('E', 'm'), ('C', 'M'), ('D', 'M'), ('B', 'M'), ('B', 'M')]
    bs = lambda m, d: v_saw_bass(m, d, cut=320, env=2600, edec=0.07, res=1.5, drive=2.4, sub=0.5)
    rh = 'xoxoxoxoxoxoxoxo'
    # intro 0-3: basso filtrato e charleston; A 4-11; B (gancio) 12-19; C rottura 20-27; D 28-31
    bass(T, 'bass', 0, P[:4], 'x.x.x.x.x.x.x.x.', lambda m, d: v_saw_bass(m, d, cut=180, env=700, edec=0.06, drive=1.6, sub=0.6), octv=1, gain=0.8)
    for b0, pr in ((4, P), (12, Q)): bass(T, 'bass', b0, pr, rh, bs, octv=1, gain=0.75)
    bass(T, 'bass', 20, P, ['x-------x-------', 'x-------x---x-x-'], lambda m, d: v_reese(m, d, cut=600), octv=1, gain=0.8)
    bass(T, 'bass', 28, Q[:4], rh, bs, octv=1, gain=0.78)
    T.drums(0, 4, {'h': '..x...x...x...x.', 'k': ['................', '................', 'x.......x.......', 'x...x...x...xxxx']}, K, gains={'h': 0.5})
    dA = {'k': 'x...x...x...x...', 's': '....x.......x...', 'h': '..x...x...x...x.', 'sh': 'xxxxxxxxxxxxxxxx'}
    T.drums(4, 8, dA, K, gains={'k': 0.85, 'h': 0.7, 'sh': 0.35})
    T.drums(12, 8, dict(dA, oh='..x...x...x...x.', c='....x.......x...'), K, gains={'k': 0.85, 'oh': 0.45, 'sh': 0.35, 'c': 0.35})
    T.drums(20, 4, {'k': 'x.........x.....', 's': '........x.......', 'h': 'x.x.x.x.x.x.x.x.'}, K, gains={'h': 0.35})
    T.drums(24, 4, {'k': ['x...x...x...x...', 'x...x...x...x...', 'x.x.x.x.x.x.x.x.', 'xxxxxxxxxxxxxxxx'], 's': ['....x.......x...', '....x.......x...', 'x...x...x...x...', 'x.x.x.x.xxxxxxxx']}, K, gains={'s': 0.8})
    T.drums(28, 4, dict(dA, oh='..x...x...x...x.'), K, gains={'oh': 0.35, 'sh': 0.25})
    for b in (4, 12, 20, 28): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.8})
    T.drums(11, 1, {'t1': '........xx......', 't2': '..........xx....', 't3': '............xxxx'}, K)
    T.drums(31, 1, {'s': '........xoxoxxxx', 't3': '............x.x.'}, K, gains={'s': 0.8})
    # arpeggio veloce
    pl = lambda m, d: v_pluck_synth(m, d, cut=700, env=5200, edec=0.06, wave='sq')
    for b0, pr in ((4, P), (12, Q), (28, Q[:4])): arp(T, 'arp', b0, pr, pl, pat='0124210201242102', rate=1, octv=4, gain=0.3)
    # gancio con la supersega
    lead = lambda m, d: v_supersaw(m, d, voices=7, det=0.2, a=0.005, d=0.2, s=0.8, r=0.2, cut=5200, cutenv=2000, edec=0.15, vib=0.1, seed=4)
    hook = parse('E5:2 E5:2 G5:2 E5:2 B5:4 A5:2 G5:2 F#5:3 G5:1 F#5:2 E5:2 D5:4 B4:4 '
                 'E5:2 E5:2 G5:2 E5:2 B5:4 D6:2 C6:2 B5:6 A5:2 G5:4 F#5:4 '
                 'G5:2 G5:2 A5:2 G5:2 E6:4 D6:2 B5:2 C6:3 D6:1 C6:2 B5:2 A5:4 G5:4 '
                 'F#5:4 G5:2 A5:2 B5:8 D#5:4 F#5:4 B5:8')
    T.notes('lead', hook, lead, bar0=12, gain=0.45)
    T.notes('lead', hook[:len(hook) // 2], lead, bar0=28, gain=0.45)
    # rottura: coro e pad
    ch = lambda m, d: v_choir(m, d, a=0.4, r=0.7)
    chords_at(T, 'pad', 20, P, ch, octv=4, gain=0.6)
    pad = lambda m, d: v_supersaw(m, d, voices=6, det=0.16, a=0.2, d=0.3, s=0.8, r=0.5, cut=2200, seed=1)
    chords_at(T, 'pad', 4, P, pad, octv=3, gain=0.35); chords_at(T, 'pad', 12, Q, pad, octv=3, gain=0.4)
    riser(T, 'fx', 2, 2, 0.3); riser(T, 'fx', 26, 2, 0.35); riser(T, 'fx', 10, 2, 0.22)
    mix = mixdown(T, {'drums': 0.85, 'bass': 0.45, 'pad': 0.8, 'arp': 0.9, 'lead': 1.15, 'fx': 0.8},
                  sc_buses=('pad', 'arp', 'bass'), sc=0.45,
                  rev={'size': 1.1, 'damp': 0.4, 'wet': 0.8, 'pre': 0.01}, rev_buses={'pad': 0.45, 'lead': 0.3, 'arp': 0.2, 'drums': 0.06},
                  dly={'t': T.spb * 0.75, 'fb': 0.35, 'mix': 0.3}, dly_buses={'lead': 0.3, 'arp': 0.3})
    return T, master(T, mix, sat=1.2)

SONGS = {'fiMenu': s_menu, 'fiF1': s_tetti}
if __name__ == '__main__':
    for k in sys.argv[1:]:
        t0 = time.time(); T, out = SONGS[k](); write(out, f'/home/claude/mus/out/{k}.wav')
        print(k, f'{T.len:.1f}s', f'render {time.time() - t0:.1f}s', 'peak', float(np.max(np.abs(out))))
