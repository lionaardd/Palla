# DALIA — «Sei nomi». Western all'italiana in seppia.
from build import *
def fx_shot(g=1.0):
    n = int(2.0*SR); t = np.arange(n)/SR; y = noise(n)*np.exp(-t*25) + np.sin(2*np.pi*70*t)*np.exp(-t*8)*0.8
    s = st2(y*0.8*g, 0.01); return s + reverb(s, size=1.6, damp=0.2, wet=0.5)
def fx_spur(g=1.0):
    n = int(0.4*SR); t = np.arange(n)/SR; y = sum(np.sin(2*np.pi*f*t)*np.exp(-t*14) for f in (3200, 4400, 5100))*0.2 + noise(n)*np.exp(-t*60)*0.2; return st2(y*g)
def fx_click(g=1.0):
    n = int(0.12*SR); t = np.arange(n)/SR; y = noise(n)*np.exp(-t*90) + np.sin(2*np.pi*1500*t)*np.exp(-t*60)*0.5; return st2(y*0.5*g)
def fx_steps(d, g=1.0):
    n = int(d*SR); y = np.zeros(n)
    for k in range(int(d*1.6)): i = int(k/1.6*SR); y[i:i+3000] += onepole_lp(noise(3000), 500)*np.exp(-np.arange(3000)/500)
    return st2(y*0.5*g)
SFX.update({'shot': fx_shot, 'spur': fx_spur, 'click': fx_click, 'steps': fx_steps})
whistle = lambda m, d: v_square(m, d, pw=0.5, vib=0.3, a=0.05, r=0.15, cut=1400)
gtr = lambda m, d: v_pluck(m, d, damp=0.995, bright=0.9, seed=8)
harm = lambda m, d: v_square(m, d, pw=0.15, vib=0.25, a=0.03, r=0.1, cut=2600)
def music(mood, dur, k):
    if mood in ('theme', 'ride'):
        mel = ['A4:2 D5:2 A4:2 D5:2 A4:8', 'F4:4 G4:4 D4:8', 'A4:2 D5:2 A4:2 D5:2 A4:4 C5:4', 'G4:4 F4:4 E4:4 D4:4']
        def f(T, b):
            T.notes('gtr', [(s, 2, nm(['D3', 'A3', 'D4', 'F4'][s//4 % 4]), 0.8) for s in range(0, 16, 2)], gtr, bar0=b, gain=0.35)
            if b % 8 >= 1: T.notes('wh', parse(mel[b % 4]), whistle, bar0=b, gain=0.28)
            if mood == 'ride': T.drums(b, 1, {'tk': 'x..x..x.x..x..x.', 'm': '....x.......x...'}, kit(0), gains={'tk': 0.5, 'm': 0.3})
            if b % 4 == 3: T.notes('ch', [(0, 16, nm(n), 0.5) for n in ['D4', 'A4']], lambda m, d: v_choir(m, d), bar0=b, gain=0.2)
        return render_track(loop_track(96, dur, f), {'gtr': 0.8, 'wh': 0.9, 'drums': 0.7, 'ch': 0.7}, rev={'size': 1.6, 'damp': 0.3, 'wet': 0.7}, dur=dur)
    if mood == 'harm':
        def f(T, b):
            T.notes('h', parse(['D5:6 C5:2 A4:8', 'G4:4 A4:4 F4:8'][b % 2]), harm, bar0=b, gain=0.22)
            T.notes('gtr', [(0, 8, nm('D3'), 0.6), (8, 8, nm('A2'), 0.5)], gtr, bar0=b, gain=0.3)
        return render_track(loop_track(70, dur, f), {'h': 0.9, 'gtr': 0.8}, rev={'size': 1.2, 'damp': 0.4, 'wet': 0.5}, dur=dur)
    if mood in ('tense', 'duel'):
        def f(T, b):
            T.notes('pad', [(0, 16, nm(n), 0.6) for n in ['D2', 'A2']], lambda m, d: v_strings(m, d, a=1.5, r=1.5, cut=800), bar0=b, gain=0.4)
            T.drums(b, 1, {'r': 'x...x...x...x...'}, kit(0), gains={'r': 0.35})
            if mood == 'duel':
                T.notes('tr', parse(['A4:8 D5:4 C#5:4', 'D5:12 -:4'][b % 2]), lambda m, d: v_brass(m, d, cut=1800, env=2000, a=0.05), bar0=b, gain=0.3)
                T.notes('ch', [(0, 16, nm(n), 0.6) for n in ['D4', 'F4', 'A4']], lambda m, d: v_choir(m, d), bar0=b, gain=0.25)
        return render_track(loop_track(64, dur, f), {'pad': 0.8, 'drums': 0.7, 'tr': 0.9, 'ch': 0.8}, rev={'size': 1.6, 'damp': 0.3, 'wet': 0.7}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='noon', min=12, mood='theme', lead=3.0, sfx=[(0, 'wind', 12, 0.8), (1.0, 'bell', 0.25, 220)],
      lines=[('dalia', 'Six bullets. Six names. My uncle carved them for me.', 'Sei proiettili. Sei nomi. Me li ha incisi mio zio.')]),
 dict(id='cyl', min=18, mood='theme', sfx=[(1.0, 'click'), (3.0, 'click'), (5.0, 'click'), (7.0, 'click'), (9.0, 'click'), (9.6, 'shot', 0.5), (11.0, 'click')],
      lines=[('dalia', 'Fifteen years ago, the Rosales farm burned. Somebody pulled a little girl out of the fire. I don\'t remember who.', 'Quindici anni fa la fattoria dei Rosales bruciò. Qualcuno tirò fuori dal fuoco una bambina. Non ricordo chi.'),
             ('dalia', 'Five names down. One left. Corvo.', 'Cinque nomi cancellati. Ne resta uno. Corvo.', {'gap': 1.0})]),
 dict(id='town', min=15, mood='harm', sfx=[(0, 'wind', 15, 0.6), (0.5, 'steps', 6)],
      lines=[('becchino', 'Five foot six. I will start on the box, ma\'am.', 'Un metro e settanta. Comincio a preparare la cassa, signora.', {'at': 4.0})]),
 dict(id='porch', min=14, mood='harm',
      lines=[('dalia', 'Are you Corvo?', 'Sei tu Corvo?', {'at': 2.5}),
             ('amos', 'No, kid. I am the one who pulled you out of the fire.', 'No, ragazzina. Sono quello che ti ha tirata fuori dal fuoco.', {'gap': 1.4})]),
 dict(id='truth', min=18, mood='tense',
      lines=[('amos', 'That gang never burned anything. They saw who did. A man who wanted the Rosales land.', 'Quella banda non ha mai bruciato niente. Hanno visto chi è stato. Un uomo che voleva la terra dei Rosales.'),
             ('amos', 'Five witnesses. And you found every one of them.', 'Cinque testimoni. E tu li hai trovati tutti.', {'gap': 1.2})]),
 dict(id='ezra', min=13, mood='tense', sfx=[(0.3, 'spur'), (1.1, 'spur'), (1.9, 'spur'), (2.7, 'spur')],
      lines=[('ezra', 'You did good, Dalia. Five witnesses. One left.', 'Hai fatto un buon lavoro, Dalia. Cinque testimoni. Ne resta uno.', {'at': 3.6})]),
 dict(id='crow', min=12, mood='tense',
      lines=[('dalia', 'The sixth name was never wrong.', 'Il sesto nome non era sbagliato.', {'at': 3.5}),
             ('dalia', 'It was yours.', 'Era il tuo.', {'gap': 1.0})]),
 dict(id='duel', min=16, mood='duel', sfx=[(0, 'wind', 16, 0.9), (2, 'bell', 0.3, 220), (5, 'bell', 0.3, 220), (8, 'bell', 0.3, 220), (12.0, 'shot', 1.3)]),
 dict(id='five', min=14, mood='harm',
      lines=[('dalia', 'The bell gives back one thing. I owe five.', 'La Campana ridà una cosa sola. Io ne devo cinque.', {'at': 3.0})]),
 dict(id='ride', min=12, mood='ride', sfx=[(0, 'wind', 12, 0.5)]),
]
if __name__ == '__main__':
    build('dalia', SC, music)
