# ZARA — «L'incontro venduto». Falso documentario sportivo su pellicola.
from build import *
def fx_train(d, g=1.0):
    n = int(d*SR); t = np.arange(n)/SR; env = np.sin(np.pi*np.clip(t/d, 0, 1))**1.5
    y = onepole_lp(noise(n), 300)*1.2 + onepole_hp(noise(n), 3000)*0.15
    for k in range(int(d*3)):
        i = int(k/3*SR); y[i:i+2000] += np.sin(2*np.pi*60*np.arange(2000)/SR)*np.exp(-np.arange(2000)/400)*0.8
    return st2(y*env*0.5*g, 0.02)
def fx_ding(g=1.0):
    n = int(2.5*SR); t = np.arange(n)/SR; y = sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f, a, k in ((1250, 1, 1.5), (2810, 0.5, 2.5), (3900, 0.3, 3.5))); return st2(y*0.35*g)
def fx_bag(g=1.0):
    n = int(0.25*SR); t = np.arange(n)/SR; y = onepole_lp(noise(n), 700)*np.exp(-t*30) + np.sin(2*np.pi*80*t)*np.exp(-t*25)*0.6; return st2(y*0.6*g)
def fx_count(who='arbitro'):
    return st2(voci.say('arbitro', 'Eight... nine... ten!')*0.9)
def fx_proj(d, g=1.0):
    n = int(d*SR); y = np.zeros(n)
    for k in range(int(d*24)): i = int(k/24*SR); y[i:i+200] += noise(200)*np.exp(-np.arange(200)/30)*0.2
    return st2(y*g)
SFX.update({'train': fx_train, 'ding': fx_ding, 'bag': fx_bag, 'count': fx_count, 'proj': fx_proj})
ep = lambda m, d: v_epiano(m, d)
def music(mood, dur, k):
    if mood == 'doc':
        def f(T, b):
            prog = [('D', 'm7'), ('G', '7'), ('C', 'M7'), ('A', 'm7')][b % 4]
            T.drums(b, 1, {'k': 'x.....x...x.....', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.'}, kit(0), gains={'h': 0.25, 's': 0.7}, hum=0.008)
            T.notes('keys', [(0, 6, n, 0.7) for n in chord_notes(pc(prog[0])+60, prog[1])] + [(8, 6, n, 0.5) for n in chord_notes(pc(prog[0])+60, prog[1])], ep, bar0=b, gain=0.25)
            T.notes('bass', [(0, 4, pc(prog[0])+36, 0.9), (10, 4, pc(prog[0])+36, 0.7)], lambda m, d: v_sub(m, d), bar0=b, gain=0.5)
        return render_track(loop_track(84, dur, f), {'drums': 0.8, 'keys': 0.8, 'bass': 0.8}, dur=dur)
    if mood == 'piano':
        def f(T, b):
            prog = [('A', 'm'), ('F', 'M'), ('C', 'M'), ('G', 'M')][b % 4]
            ns = chord_notes(pc(prog[0])+57, prog[1])
            T.notes('keys', [(s, 4, ns[(s//4) % 3]+(12 if s == 12 else 0), 0.6) for s in (0, 4, 8, 12)], ep, bar0=b, gain=0.4)
            T.notes('pad', [(0, 16, n, 0.4) for n in ns], lambda m, d: v_strings(m, d, a=1.0), bar0=b, gain=0.15)
        return render_track(loop_track(66, dur, f), {'keys': 0.9, 'pad': 0.7}, dur=dur)
    if mood == 'anthem':
        def f(T, b):
            prog = [('D', 'M'), ('G', 'M'), ('A', 'M'), ('D', 'M')][b % 4] if b % 8 < 4 else [('B', 'm'), ('G', 'M'), ('E', 'm'), ('A', 'M')][b % 4]
            T.drums(b, 1, {'k': 'x.......x.x.....', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.', 'x': 'x...............' if b % 4 == 0 else '................'}, kit(1), gains={'h': 0.3})
            T.notes('br', [(0, 6, n, 0.9) for n in chord_notes(pc(prog[0])+60, prog[1])] + [(8, 2, n, 0.8) for n in chord_notes(pc(prog[0])+60, prog[1])] + [(12, 4, n, 0.8) for n in chord_notes(pc(prog[0])+60, prog[1])], lambda m, d: v_brass(m, d, cut=1600, env=3000), bar0=b, gain=0.28)
            T.notes('str', [(s, 2, pc(prog[0])+48+[0, 7, 12, 7][s//4 % 4], 0.7) for s in range(0, 16, 2)], lambda m, d: v_strings(m, d, a=0.05, r=0.2, cut=3000), bar0=b, gain=0.25)
            T.notes('bass', [(s, 2, pc(prog[0])+36, 0.9) for s in range(0, 16, 2)], lambda m, d: v_saw_bass(m, d), bar0=b, gain=0.35)
        return render_track(loop_track(104, dur, f), {'drums': 1.0, 'br': 0.9, 'str': 0.8, 'bass': 0.8}, dur=dur)
    if mood == 'tense':
        def f(T, b):
            T.notes('pad', [(0, 16, nm(n), 0.6) for n in ['D2', 'A2', 'F3']], lambda m, d: v_strings(m, d, a=1.5, r=1.5, cut=900), bar0=b, gain=0.4)
            T.notes('keys', [(s, 2, nm('A4'), 0.5) for s in (0, 8)], ep, bar0=b, gain=0.2)
        return render_track(loop_track(60, dur, f), {'pad': 0.9, 'keys': 0.8}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='gym', min=12, mood='doc', lead=3.0, sfx=[(0, 'train', 6), (6.5, 'bag'), (7.2, 'bag'), (7.6, 'bag'), (8.5, 'bag')],
      lines=[('zara', 'Everyone knows I sold that fight. Nobody knows why.', 'Tutti sanno che ho venduto quell\'incontro. Nessuno sa perché.')]),
 dict(id='tonino', min=14, mood='doc',
      lines=[('tonino', 'She hits like a debt collector. Always on time. Never polite.', 'Picchia come un esattore. Sempre puntuale. Mai gentile.', {'at': 1.0}),
             ('samir', 'Zara forever!', 'Zara per sempre!', {'gap': 1.2})]),
 dict(id='archive', min=17, mood='tense', sfx=[(0, 'proj', 17), (6.0, 'hit', 0.5), (7.0, 'thud'), (9.0, 'count')],
      lines=[('zara', 'Regional final. Third round. Valeria Conti, the Lioness.', 'Finale regionale. Terzo round. Valeria Conti, la Leonessa.'),
             ('zara', 'I never even felt that punch.', 'Quel pugno non l\'ho nemmeno sentito.', {'at': 12.5})]),
 dict(id='money', min=16, mood='piano', sfx=[(0, 'train', 5, 0.5)],
      lines=[('zara', 'The gym was closing. Tonino\'s whole life. Someone offered money if I went down. So I went down.', 'La palestra stava chiudendo. Tutta la vita di Tonino. Qualcuno mi offrì dei soldi se andavo giù. E io andai giù.'),
             ('zara', 'Every glove in here. Every rope. That fight paid for them.', 'Ogni guantone qui dentro. Ogni corda. Li ha pagati quell\'incontro.', {'gap': 1.0})]),
 dict(id='twist', min=16, mood='tense',
      lines=[('tonino', 'I took the money first. I told them she would go down.', 'I soldi li ho presi prima io. Gli ho detto che sarebbe andata giù.', {'at': 1.5}),
             ('tonino', 'I just never told her I had already said yes.', 'Solo che a lei non ho mai detto che avevo già detto sì.', {'gap': 1.0}),
             ('tonino', 'They would have stopped her another way. A worse way.', 'L\'avrebbero fermata in un altro modo. Un modo peggiore.', {'gap': 1.2})]),
 dict(id='climb', min=20, mood='anthem', sfx=[(3, 'bag'), (3.4, 'bag'), (6, 'train', 4, 0.6), (11, 'hit'), (12.5, 'hit'), (14, 'crowd', 5, 1.2)],
      lines=[('zara', 'HUSS doesn\'t ask for your license. Just your hands.', 'HUSS non ti chiede il cartellino. Solo le mani.', {'at': 1.0})]),
 dict(id='bell', min=12, mood='tense', sfx=[(0.3, 'bell', 0.5)],
      lines=[('banditore', 'The bell is yours. What do you want back?', 'La Campana è tua. Cosa vuoi indietro?', {'at': 2.0}),
             ('zara', 'Nothing. I want the fight.', 'Niente. Voglio l\'incontro.', {'gap': 1.0})]),
 dict(id='val', min=15, mood='piano',
      lines=[('valeria', 'I made this film to find out why you went down.', 'Ho fatto questo film per capire perché sei andata giù.', {'at': 3.0}),
             ('valeria', 'Now I know. Gloves on, Benali.', 'Ora lo so. Metti i guantoni, Benali.', {'gap': 1.2})]),
 dict(id='ring', min=14, mood='anthem', sfx=[(1, 'train', 8, 0.9), (10.2, 'ding')],
      lines=[('tonino', 'Clean fight. Last round.', 'Incontro pulito. Ultimo round.', {'at': 6.0})]),
 dict(id='end', min=6, mood='none'),
]
if __name__ == '__main__':
    build('zara', SC, music)
