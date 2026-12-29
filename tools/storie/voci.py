# Voci delle storie: Kokoro TTS offline + catena per personaggio. Le battute sono in cache su disco.
import os, hashlib, numpy as np, soundfile as sf
from scipy.signal import resample_poly, butter, sosfilt, lfilter
from kokoro_onnx import Kokoro
SR = 44100
VOX = '/home/claude/vox'
CACHE = '/home/claude/storie/cache'
_k = None
def K():
    global _k
    if _k is None: _k = Kokoro(f'{VOX}/kokoro-v1.0.int8.onnx', f'{VOX}/voices-v1.0.bin')
    return _k
def st(n): return K().get_voice_style(n)
def mix(*a):
    v = 0
    for n, w in a: v = v + st(n) * w
    return v / sum(w for _, w in a)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'hp', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'lp', fs=SR, output='sos'), x)
def comp(x, th=0.25, p=0.5):
    env = np.sqrt(np.convolve(x**2, np.ones(441)/441, 'same')) + 1e-6; return x * np.minimum(1, (th/env)**p)
def sat(x, d): return np.tanh(x*d) / np.tanh(d)
def comb(x, ms, fb): d = int(SR*ms/1000); return lfilter([1], np.r_[1, np.zeros(d-1), -fb], x)
def ring(x, f, m): t = np.arange(len(x))/SR; return x*(1-m+m*np.sin(2*np.pi*f*t))
def crush(x, bits): q = 2**(bits-1); return np.round(x*q)/q
def whisper(x): return hp(x, 200) + 0.2*hp(np.random.default_rng(1).standard_normal(len(x))*np.convolve(np.abs(x), np.ones(400)/400, 'same'), 2500)
def megaphone(x): return sat(bp(x, 420, 3400, 3)*2.2, 2.2) * 0.8
def radio(x): return sat(bp(x, 300, 3000, 2)*1.6, 1.5)
def old(x): return bp(x, 180, 4200)  # registrazione vecchia
I = lambda x: x
# chi: (voce, lingua, semitoni, velocità, effetto)
CAST = {
 # i lottatori (stesse voci del gioco)
 'sera':    (lambda: mix(('af_heart',0.7),('bf_emma',0.3)), 'en-us', 0, 0.95, I),
 'bronco':  (lambda: mix(('am_onyx',0.6),('am_fenrir',0.4)), 'en-us', -3, 0.95, lambda x: sat(x, 1.8)),
 'elio':    (lambda: st('am_puck'), 'en-us', 1, 1.05, lambda x: 0.85*x+0.15*crush(ring(x,1400,1.0),6)),
 'zara':    (lambda: mix(('af_bella',0.75),('af_nova',0.25)), 'en-us', 1, 1.02, lambda x: sat(comp(x,0.2,0.6),1.4)),
 'nebbia':  (lambda: st('af_nicole'), 'en-us', -1, 0.9, whisper),
 'dalia':   (lambda: mix(('af_sarah',0.6),('af_kore',0.4)), 'en-us', -1.5, 0.9, lambda x: sat(x, 1.2)),
 'rocca':   (lambda: st('bm_george'), 'en-gb', -3, 0.88, lambda x: 0.6*x+0.25*comb(x,2.2,0.55)+0.15*comb(x,3.7,0.5)),
 'ancora':  (lambda: mix(('bm_lewis',0.5),('am_fenrir',0.5)), 'en-gb', -2, 0.9, lambda x: sat(x, 1.5)),
 'vespro':  (lambda: mix(('bf_isabella',0.6),('af_aoede',0.4)), 'en-gb', 1.5, 0.88, I),
 'ruggine': (lambda: st('am_echo'), 'en-us', -1, 0.92, lambda x: crush(0.6*ring(x,55,0.85)+0.4*comb(x,4.5,0.6),7)),
 # personaggi delle storie
 'banditore': (lambda: mix(('bm_fable',0.6),('bm_daniel',0.4)), 'en-gb', -1.5, 0.9, megaphone),
 'ilario':    (lambda: mix(('bm_daniel',0.6),('am_eric',0.4)), 'en-gb', -1, 0.92, I),
 'ilario_w':  (lambda: mix(('bm_daniel',0.6),('am_eric',0.4)), 'en-gb', -1, 0.82, lambda x: lp(x, 3500)),
 'pina':      (lambda: mix(('af_jessica',0.55),('bf_alice',0.45)), 'en-gb', -2.5, 0.93, lambda x: sat(bp(x,250,4200)*1.4,1.6)),
 'priore':    (lambda: mix(('bm_lewis',0.6),('am_adam',0.4)), 'en-gb', -1, 1.0, lambda x: sat(x,1.6)),
 'mamma':     (lambda: st('af_sky'), 'en-us', 2, 1.0, lambda x: 0.7*x+0.3*crush(x,5)),
 'gianfranco':(lambda: mix(('am_eric',0.6),('am_adam',0.4)), 'en-us', -1.5, 0.92, I),
 'tonino':    (lambda: mix(('am_santa',0.6),('am_fenrir',0.4)), 'en-us', -1, 0.9, lambda x: sat(x,1.3)),
 'valeria':   (lambda: mix(('af_river',0.6),('bf_lily',0.4)), 'en-us', -0.5, 0.95, I),
 'samir':     (lambda: st('am_liam'), 'en-us', 5, 1.08, I),
 'arbitro':   (lambda: st('am_adam'), 'en-us', 0, 1.0, lambda x: sat(bp(x,300,3500)*1.5,1.4)),
 'haruka':    (lambda: mix(('bf_alice',0.5),('af_kore',0.5)), 'en-gb', -1, 0.86, I),
 'ezra':      (lambda: mix(('am_onyx',0.7),('bm_george',0.3)), 'en-us', -2, 0.86, I),
 'amos':      (lambda: mix(('am_santa',0.7),('bm_lewis',0.3)), 'en-us', -2, 0.86, lambda x: sat(x,1.3)),
 'becchino':  (lambda: st('am_liam'), 'en-us', 4, 1.0, I),
 'marisa':    (lambda: mix(('af_sarah',0.5),('bf_alice',0.5)), 'en-gb', -1.5, 0.95, I),
 'marco':     (lambda: st('am_liam'), 'en-us', 1, 0.8, lambda x: whisper(x)*0.8),
 'bastiano':  (lambda: mix(('bm_lewis',0.7),('am_onyx',0.3)), 'en-gb', -2, 0.9, lambda x: sat(x,1.3)),
 'matteo':    (lambda: mix(('bm_fable',0.6),('bm_daniel',0.4)), 'en-gb', -1.5, 0.86, I),
 'lia':       (lambda: st('af_sky'), 'en-us', 3, 1.0, I),
 'liav':      (lambda: mix(('bf_alice',0.6),('af_sarah',0.4)), 'en-gb', -2.5, 0.8, lambda x: lp(x,4000)),
 'pietro':    (lambda: st('am_liam'), 'en-us', 4.5, 1.0, I),
 'ombra':     (lambda: mix(('bm_daniel',0.6),('am_eric',0.4)), 'en-gb', -6, 0.85, lambda x: 0.6*x+0.4*comb(x,7,0.5)),
}
def say(who, text, ph=False):
    voice, lang, semi, speed, fx = CAST[who]
    key = hashlib.md5(f'{who}|{text}|{ph}|v3'.encode()).hexdigest()
    path = f'{CACHE}/{key}.wav'
    if os.path.exists(path):
        x, _ = sf.read(path); return x
    r = 2**(semi/12)
    a, sr = K().create(text, voice=voice(), speed=speed/r, lang=lang, is_phonemes=ph)
    x = np.asarray(a, dtype=np.float64)
    x = resample_poly(x, int(round(SR/r)), sr)
    x = x / (np.max(np.abs(x)) + 1e-9)
    x = fx(x)
    x = hp(x + bp(x, 150, 450)*0.3 + bp(x, 2200, 5000)*0.35, 80)
    x = comp(x, 0.25, 0.45); x = x/np.max(np.abs(x))*0.9
    # taglia silenzi a inizio/fine
    e = np.abs(x) > 0.01; idx = np.where(e)[0]
    if len(idx): x = x[max(0, idx[0]-400): idx[-1]+2000]
    sf.write(path, x, SR)
    return x
