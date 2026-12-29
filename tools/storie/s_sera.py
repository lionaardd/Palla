# SERA — «Il colpo che non dai». Anime a inchiostro.
from build import *
# ---------- musica: la minore pentatonica, koto, flauto, taiko ----------
PENT = ['A3', 'C4', 'D4', 'E4', 'G4', 'A4', 'C5', 'D5', 'E5', 'G5', 'A5']
koto = lambda m, d: v_pluck(m, d, damp=0.9965, bright=0.75, seed=3)
flute = lambda m, d: v_square(m, d, pw=0.5, vib=0.18, a=0.06, r=0.25, cut=2200)
pad = lambda m, d: v_strings(m, d, a=1.2, r=1.5, cut=1800)
def music(mood, dur, k):
    rr = np.random.default_rng(10+k)
    if mood == 'snow':
        def f(T, b):
            T.notes('pad', [(0, 16, nm(n), 0.5) for n in (['A2', 'E3', 'C4'] if b % 2 == 0 else ['F2', 'C3', 'A3'])], pad, bar0=b, gain=0.35)
            for s in (0, 6, 10) if b % 2 == 0 else (4, 12):
                T.notes('koto', [(s, 4, nm(PENT[rr.integers(4, 10)]), 0.8)], koto, bar0=b, gain=0.5)
        return render_track(loop_track(66, dur, f), {'pad': 0.7, 'koto': 0.8}, dur=dur)
    if mood == 'dojo':
        mel = ['A4:4 C5:2 D5:2 E5:6 D5:2', 'C5:4 A4:4 G4:8', 'A4:2 C5:2 D5:4 E5:2 G5:2 E5:4', 'D5:4 C5:2 A4:2 A4:8']
        def f(T, b):
            ch = [['A2', 'E3'], ['F2', 'C3'], ['C3', 'G3'], ['G2', 'D3']][b % 4]
            T.notes('pad', [(0, 16, nm(n), 0.5) for n in ch], pad, bar0=b, gain=0.3)
            T.notes('koto', [(s, 2, nm(PENT[(b*3+s//2) % 7+2]), 0.7) for s in range(0, 16, 2)], koto, bar0=b, gain=0.32)
            if b >= 2: T.notes('flute', parse(mel[b % 4]), flute, bar0=b, gain=0.35)
            T.drums(b, 1, {'sh': '..x...x...x...x.'}, kit(0), gains={'sh': 0.25})
        return render_track(loop_track(84, dur, f), {'pad': 0.7, 'koto': 0.8, 'flute': 0.9, 'drums': 0.5}, dur=dur)
    if mood in ('tense', 'reveal'):
        def f(T, b):
            T.notes('pad', [(0, 16, nm(n), 0.6) for n in ['A1', 'A2', 'Bb2' if mood == 'reveal' else 'E3']], lambda m, d: v_strings(m, d, a=2.0, r=2.0, cut=900), bar0=b, gain=0.45)
            T.drums(b, 1, {'tk': 'x.........x.....' if b % 2 else 'x...............'}, kit(0), gains={'tk': 0.8})
            if mood == 'reveal': T.notes('ch', [(0, 16, nm(n), 0.5) for n in ['A3', 'E4']], lambda m, d: v_choir(m, d, a=1.5, r=1.5), bar0=b, gain=0.25)
            else: T.notes('koto', [(s, 1, nm('A2' if s % 4 else 'E3'), 0.6) for s in range(0, 16)], koto, bar0=b, gain=0.18)
        return render_track(loop_track(72, dur, f), {'pad': 0.8, 'drums': 0.9, 'ch': 0.7, 'koto': 0.6}, dur=dur)
    if mood in ('duel', 'climb'):
        bpm = 118 if mood == 'duel' else 108
        def f(T, b):
            prog = [('A', 'm'), ('F', 'M'), ('G', 'M'), ('E', 'm')][b % 4]
            T.drums(b, 1, {'tk': 'x..x..x.x..x.x..', 'k': 'x.......x.......', 'm': '....x.......x...'}, kit(0), gains={'tk': 0.8, 'k': 0.6, 'm': 0.3})
            root = pc(prog[0])+45
            T.notes('bass', [(s, 2, root, 0.8) for s in (0, 3, 6, 8, 11, 14)], lambda m, d: v_fm_bass(m, d, idx0=2.5), bar0=b, gain=0.4)
            T.notes('koto', [(s, 1, nm(PENT[(s*5+b) % 8+2]), 0.7) for s in range(16)], koto, bar0=b, gain=0.28)
            T.notes('str', [(0, 16, n, 0.6) for n in chord_notes(pc(prog[0])+57, prog[1])], lambda m, d: v_strings(m, d, a=0.4, r=0.8, cut=2600), bar0=b, gain=0.3)
        return render_track(loop_track(bpm, dur, f), {'drums': 1.0, 'bass': 0.8, 'koto': 0.8, 'str': 0.8}, rev_buses={'koto': 0.25, 'str': 0.35, 'drums': 0.1}, dur=dur)
    if mood == 'grief':
        def f(T, b):
            T.notes('pad', [(0, 16, nm(n), 0.5) for n in (['A2', 'E3', 'C4'] if b % 2 == 0 else ['D3', 'A3', 'F4'])], pad, bar0=b, gain=0.4)
            T.notes('koto', [(0, 8, nm(['E5', 'D5', 'C5', 'A4'][b % 4]), 0.7)], koto, bar0=b, gain=0.4)
        return render_track(loop_track(58, dur, f), {'pad': 0.8, 'koto': 0.8}, dur=dur)
    return np.zeros((2, int(dur*SR)))

SC = [
 dict(id='drop', min=9, mood='snow', lead=3.2, sfx=[(0.6, 'drop'), (1.0, 'wind', 9)],
      lines=[('sera', 'Every night, I hear half a sentence.', 'Ogni notte sento mezza frase.')]),
 dict(id='dojo', min=20, mood='dojo',
      lines=[('sera', 'Master Ilario found me on a rooftop when I was six. He gave me a wooden sword, too big for my hands.', 'Il maestro Ilario mi trovò su un tetto, a sei anni. Mi diede una spada di legno troppo grande per le mie mani.'),
             ('ilario', 'Again! You hit like the wind, Sera. But the wind never finishes anything.', 'Ancora! Colpisci come il vento, Sera. Ma il vento non finisce mai niente.', {'gap': 0.9}),
             ('sera', 'He laughed every time. Right before he parried.', 'Rideva ogni volta. Un attimo prima di parare.', {'gap': 0.9})],
      sfx=[(9.5, 'clash', 0.6), (15.0, 'clash', 0.5)]),
 dict(id='train', min=14, mood='dojo',
      lines=[('sera', 'Strike from afar. Close with the counter.', 'Colpisci da lontano. Chiudi col contrattacco.'),
             ('sera', 'I learned the first one perfectly.', 'La prima l\'ho imparata alla perfezione.', {'gap': 0.8}),
             ('sera', 'The second one... never.', 'La seconda... mai.', {'gap': 1.0})],
      sfx=[(1.5, 'whoosh'), (3.0, 'whoosh'), (5.0, 'clash', 0.5), (8.0, 'whoosh')]),
 dict(id='night', min=18, mood='tense', sfx=[(0, 'wind', 20, 1.4), (9.5, 'clash'), (10.6, 'clash', 0.8), (11.3, 'whoosh'), (12.4, 'clash', 1.1), (14.0, 'clash', 0.7)],
      lines=[('sera', 'Then came the night of the snow. A masked man was waiting for him on the roofs.', 'Poi arrivò la notte della neve. Un uomo mascherato lo aspettava sui tetti.'),
             ('sera', 'I was late.', 'Arrivai tardi.', {'at': 15.0})]),
 dict(id='fall', min=14, mood='grief', sfx=[(0.2, 'thud'), (0, 'wind', 14, 0.8), (8.0, 'drop')],
      lines=[('ilario_w', 'Sera... the best strike... is the one that...', 'Sera... il colpo migliore... è quello che...', {'at': 2.0}),
             ('sera', 'Then, nothing. They never found him.', 'Poi niente. Non l\'hanno mai trovato.', {'gap': 2.4})]),
 dict(id='climb', min=17, mood='climb', sfx=[(0.5, 'whoosh'), (3, 'hit'), (5.5, 'hit'), (8, 'clash'), (10.5, 'hit'), (13, 'crowd', 4)],
      lines=[('sera', 'Ten years. Ten years of climbing, of winning, of listening to the wind.', 'Dieci anni. Dieci anni di Scalate, di vittorie, di vento.'),
             ('sera', 'HUSS gives back one thing you lost. I only want the end of a sentence.', 'HUSS ti ridà una cosa che hai perso. Io voglio solo la fine di una frase.', {'gap': 0.9})]),
 dict(id='bandit', min=16, mood='reveal', sfx=[(0.3, 'bell', 0.6)],
      lines=[('banditore', 'Your master fought me on that roof. He wanted to join. He was very good.', 'Il tuo maestro mi ha affrontato su quel tetto. Voleva entrare. Era molto bravo.', {'at': 3.0}),
             ('sera', 'You...', 'Tu...', {'gap': 0.8}),
             ('banditore', 'Before you swing that, you will want to meet our champion.', 'Prima di colpire, vorrai conoscere il nostro campione.', {'gap': 0.7})]),
 dict(id='ombra', min=13, mood='reveal', sfx=[(0.5, 'heart'), (1.6, 'heart'), (2.7, 'heart'), (4.0, 'laugh', 'ombra', 'Ha. Ha ha ha.')],
      lines=[('sera', 'He laughed. Right before he parried.', 'Rise. Un attimo prima di parare.', {'at': 6.3}),
             ('sera', 'Master?', 'Maestro?', {'gap': 1.0})]),
 dict(id='duel', min=18, mood='duel', sfx=[(1.0, 'clash'), (2.2, 'clash', 0.8), (3.0, 'whoosh'), (4.1, 'clash', 1.1), (5.6, 'clash'), (6.3, 'clash', 0.7), (7.8, 'hit'), (9.2, 'clash', 1.2), (10.4, 'whoosh'), (11.1, 'clash'), (12.6, 'clash', 1.2), (14.5, 'riser', 3.0)],
      lines=[('sera', 'He rang the bell ten years ago. And the bell gave him back... this.', 'Ha suonato la Campana dieci anni fa. E la Campana gli ha ridato... questo.', {'at': 5.0})]),
 dict(id='black', min=9, mood='none', lead=2.5, sfx=[(0.2, 'boom', 0.8)],
      lines=[('ilario', '...is the one you don\'t throw.', '...è quello che non dai.')]),
 dict(id='end', min=11, mood='grief', sfx=[(0, 'wind', 11, 0.8), (4.5, 'drop', 1.2)]),
]
if __name__ == '__main__':
    build('sera', SC, music)
