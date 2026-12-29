# Costruisce l'audio di una storia: voci + effetti + musica per scena, mix, mp3 e tempi per il gioco.
import sys, os, json, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'musica'))
import voci
from songs import *          # motore musicale (eng.py): strumenti, Track, reverb...
OUT = '/home/claude/storie/out'
R = np.random.default_rng(7)

# ---------------- effetti sonori ----------------
def st2(x, w=0.0):
    return np.stack([x, x]) if w == 0 else np.stack([x, np.roll(x, int(w*SR))])
def noise(n): return R.standard_normal(n)
def fx_wind(d, g=1.0):
    n = int(d*SR); x = noise(n); t = np.arange(n)/SR
    cut = 500 + 400*np.sin(t*0.7) + 250*np.sin(t*1.9+1)
    y = svf(x, cut, 3.0, 1) * (0.5+0.5*np.sin(t*0.4+2)**2)
    f = np.minimum(1, np.minimum(t/1.5, (d-t)/1.5)); return st2(y*f*0.12*g, 0.013)
def fx_rain(d, g=1.0):
    n = int(d*SR); x = noise(n)*0.5; y = onepole_hp(x, 1500)
    for k in range(int(d*60)):
        i = R.integers(0, n-300); y[i:i+200] += noise(200)*np.exp(-np.arange(200)/40)*R.uniform(0.3, 1)
    t = np.arange(n)/SR; f = np.minimum(1, np.minimum(t/1.5, (d-t)/1.5)); return st2(y*f*0.08*g, 0.007)
def fx_clash(g=1.0):
    n = int(0.9*SR); t = np.arange(n)/SR
    y = sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f, k in ((1850, 5), (2730, 7), (4120, 9), (5340, 12), (930, 6)))
    y = y*0.25 + noise(n)*np.exp(-t*60)*0.6
    return st2(y*0.5*g, 0.004)
def fx_whoosh(g=1.0, d=0.5):
    n = int(d*SR); t = np.linspace(0, 1, n); x = noise(n)
    y = svf(x, 300+5000*np.sin(np.pi*t)**2, 2.0, 1) * np.sin(np.pi*t)**2; return st2(y*0.35*g, 0.01)
def fx_thud(g=1.0):
    n = int(0.6*SR); t = np.arange(n)/SR; y = np.sin(2*np.pi*(55+60*np.exp(-t*20))*t)*np.exp(-t*7) + noise(n)*np.exp(-t*40)*0.3
    return st2(y*0.7*g)
def fx_boom(g=1.0):
    n = int(2.5*SR); t = np.arange(n)/SR; y = np.sin(2*np.pi*(40+50*np.exp(-t*6))*t)*np.exp(-t*2.2) + onepole_lp(noise(n), 600)*np.exp(-t*1.8)*0.8
    return st2(y*0.6*g, 0.02)
def fx_drop(g=1.0):  # goccia d'inchiostro
    n = int(0.5*SR); t = np.arange(n)/SR; f = 900*np.exp(-t*9)+500
    y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*14); return st2(y*0.35*g, 0.02)
def fx_bell(g=1.0, f0=110):  # la Campana di Ferro
    n = int(7*SR); t = np.arange(n)/SR
    y = sum(a*np.sin(2*np.pi*f0*r*t)*np.exp(-t*k) for r, a, k in ((0.5, 0.5, 0.35), (1, 1, 0.45), (1.19, 0.6, 0.6), (1.5, 0.4, 0.8), (2.0, 0.5, 0.9), (2.74, 0.3, 1.3), (3.76, 0.2, 1.8)))
    y += noise(n)*np.exp(-t*30)*0.3; y = y/np.max(np.abs(y))
    s = np.stack([y, np.roll(y, 300)]); s = s + reverb(s, size=1.4, damp=0.3, wet=0.6); return s*0.5*g
def fx_heart(g=1.0):
    n = int(0.9*SR); t = np.arange(n)/SR
    one = lambda t0: np.where(t > t0, np.sin(2*np.pi*48*(t-t0))*np.exp(-(t-t0)*14), 0)
    return st2((one(0)+0.7*one(0.22))*0.7*g)
def fx_crowd(d, g=1.0):
    n = int(d*SR); t = np.arange(n)/SR; x = noise(n)
    y = svf(x, 700+300*np.sin(t*3), 1.5, 1) * (0.6+0.4*np.abs(np.sin(t*1.3)))
    f = np.minimum(1, np.minimum(t/1.0, (d-t)/1.0)); return st2(y*f*0.12*g, 0.02)
def fx_laugh(who, txt='Ha... ha ha.', g=1.0):
    return st2(voci.say(who, txt)*0.8*g)
def fx_tick(g=1.0):
    n = int(0.05*SR); return st2(noise(n)*np.exp(-np.arange(n)/200)*0.3*g)
def fx_riser(d=2.0, g=1.0):
    n = int(d*SR); t = np.linspace(0, 1, n); y = svf(noise(n), 300+8000*t**2, 2.0, 1)*t**2; return st2(y*0.3*g, 0.01)
def fx_hit(g=1.0):
    n = int(0.4*SR); t = np.arange(n)/SR; y = noise(n)*np.exp(-t*30) + np.sin(2*np.pi*90*t)*np.exp(-t*15); return st2(y*0.5*g)
SFX = {'laugh': fx_laugh, 'wind': fx_wind, 'rain': fx_rain, 'clash': fx_clash, 'whoosh': fx_whoosh, 'thud': fx_thud, 'boom': fx_boom,
       'drop': fx_drop, 'bell': fx_bell, 'heart': fx_heart, 'crowd': fx_crowd, 'tick': fx_tick, 'riser': fx_riser, 'hit': fx_hit}

# ---------------- costruzione ----------------
def build(sid, scenes, music, lead=0.9, gap=0.55, tail=1.4, xf=1.6, voice_gain=1.0):
    """scenes: lista di dict {id, lines:[(chi,en,it,{at,gap})], min, mood, sfx:[(t,nome,args...)]}"""
    t = 0.0; S = []; LN = []; SUB = []; parts = []
    for sc in scenes:
        t0 = t; cur = t0 + sc.get('lead', lead); last = t0
        for ln in sc.get('lines', []):
            who, en, it = ln[:3]; opt = ln[3] if len(ln) > 3 else {}
            if 'at' in opt: cur = t0 + opt['at']
            elif 'gap' in opt: cur = last + opt['gap']
            x = voci.say(who, en, opt.get('ph', False))
            d = len(x)/SR
            LN.append([round(cur, 3), round(cur+d, 3), who]); parts.append(('v', cur, x, opt.get('g', 1.0)))
            if it: SUB.append([round(cur, 3), round(cur+d+0.35, 3), it])
            last = cur + d; cur = last + gap
        t1 = max(t0 + sc.get('min', 4), last + sc.get('tail', tail))
        for e in sc.get('sfx', []):
            parts.append(('s', t0+e[0], e[1], e[2:]))
        S.append([sc['id'], round(t0, 3), round(t1, 3), sc.get('mood', '')])
        t = t1
    T = t; n = int((T+3)*SR)
    voice = np.zeros(n); fx = np.zeros((2, n)); mus = np.zeros((2, n))
    for p in parts:
        i = int(p[1]*SR)
        if p[0] == 'v':
            x = p[2]*p[3]; voice[i:i+len(x)] += x[:n-i]
        else:
            name, args = p[2], p[3]
            y = SFX[name](*args) if not callable(name) else name(*args)
            L = min(y.shape[1], n-i); fx[:, i:i+L] += y[:, :L]
    # musica: segmenti di scene con lo stesso umore
    segs = []
    for sid_, a, b, m in S:
        if segs and segs[-1][2] == m: segs[-1][1] = b
        else: segs.append([a, b, m])
    for k, (a, b, m) in enumerate(segs):
        if not m or m == 'none': continue
        a0 = max(0, a - (xf/2 if k else 0)); b0 = min(T+2, b + xf/2 + (2 if k == len(segs)-1 else 0))
        y = music(m, b0-a0, k)
        L = min(y.shape[1], n-int(a0*SR))
        y = y[:, :L].copy(); fl = int(xf*SR)
        if k: y[:, :fl] *= np.linspace(0, 1, fl)[None, :min(fl, L)] if L >= fl else 1
        y[:, -fl:] *= np.linspace(1, 0, fl)[None, :]
        mus[:, int(a0*SR):int(a0*SR)+L] += y
    # la musica si abbassa quando parla qualcuno
    env = np.convolve(np.abs(voice), np.ones(2205)/2205, 'same'); env = env/(env.max()+1e-9)
    env = np.convolve(np.minimum(1, env*4), np.ones(8820)/8820, 'same'); duck = 1 - 0.5*np.minimum(1, env)
    vs = np.stack([voice, voice]); vs = vs + reverb(vs, size=0.5, damp=0.5, wet=0.12)
    mixx = vs*0.85*voice_gain + fx*0.9 + mus*duck[None, :]*0.55
    mixx = mixx / max(1e-9, np.percentile(np.abs(mixx), 99.95)) * 0.9
    mixx = np.tanh(mixx*1.1)/np.tanh(1.1)*0.95
    end = int((T+0.5)*SR); mixx = mixx[:, :end]; mixx[:, -int(0.5*SR):] *= np.linspace(1, 0, int(0.5*SR))[None, :]
    wav = f'{OUT}/{sid}.wav'; sf.write(wav, mixx.T.astype(np.float32), SR)
    mp3 = f'{OUT}/{sid}.mp3'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-c:a', 'libmp3lame', '-b:a', '96k', mp3], check=True)
    meta = {'d': round(T, 3), 'sc': S, 'sub': SUB, 'ln': LN}
    json.dump(meta, open(f'{OUT}/{sid}.json', 'w'), ensure_ascii=False, separators=(',', ':'))
    print(sid, 'durata', round(T, 1), 's', 'scene', len(S), 'battute', len(LN))
    return meta

# ---------------- mattoni musicali per gli umori ----------------
def loop_track(bpm, dur, fill):
    """crea una Track lunga abbastanza e la riempie battuta per battuta con fill(T, bar)"""
    bar = 4*60/bpm; bars = int(np.ceil(dur/bar))+1
    T = Track(bpm, bars)
    for b in range(bars): fill(T, b)
    return T
def render_track(T, buses, rev=None, rev_buses=None, dur=None, gain=1.0):
    m = mixdown(T, buses, rev=rev or {'size': 1.0, 'damp': 0.4, 'wet': 0.6}, rev_buses=rev_buses or {k: 0.3 for k in buses})
    m = m/(np.max(np.abs(m))+1e-9)*0.8*gain
    if dur: m = m[:, :int(dur*SR)]
    return m
