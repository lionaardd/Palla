# ROCCA — «La cronaca del cavaliere incastrato». Arazzo medievale.
from build import *
def fx_clang(g=1.0):
    n = int(1.2*SR); t = np.arange(n)/SR; y = sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f, k in ((520, 4), (1310, 6), (2210, 8), (3400, 11)))*0.25 + noise(n)*np.exp(-t*50)*0.4; return st2(y*0.6*g, 0.004)
def fx_crunch(g=1.0):
    n = int(0.3*SR); y = np.zeros(n)
    for k in range(6): i = R.integers(0, n-800); y[i:i+800] += onepole_hp(noise(800), 2000)*np.exp(-np.arange(800)/120)
    return st2(y*0.5*g)
def fx_meow(g=1.0):
    n = int(0.6*SR); t = np.arange(n)/SR; f = 700+300*np.sin(np.pi*t/0.6); y = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.1*np.sin(np.pi*t/0.6); return st2(onepole_lp(y, 2500)*g)
SFX.update({'clang': fx_clang, 'crunch': fx_crunch, 'meow': fx_meow})
rec = lambda m, d: v_square(m, d, pw=0.5, vib=0.12, a=0.04, r=0.1, cut=2200)
lute = lambda m, d: v_pluck(m, d, damp=0.994, bright=0.7, seed=4)
def music(mood, dur, k):
    if mood in ('chron', 'comic', 'tender'):
        bpm = {'chron': 84, 'comic': 120, 'tender': 70}[mood]
        mel = {'chron': ['D5:4 E5:2 F5:2 G5:4 F5:2 E5:2', 'D5:4 C5:4 D5:8', 'F5:4 G5:2 A5:2 G5:4 F5:4', 'E5:4 D5:4 C#5:4 D5:4'],
               'comic': ['D5:2 -:2 D5:1 E5:1 F5:2 E5:2 D5:2 A4:4', 'G4:2 A4:2 B4:2 C#5:2 D5:4 -:4'],
               'tender': ['F5:6 E5:2 D5:8', 'C5:6 D5:2 A4:8', 'Bb4:4 C5:4 D5:4 F5:4', 'E5:12 -:4']}[mood]
        def f(T, b):
            T.notes('lute', [(s, 2, nm(['D3', 'A3', 'D4', 'F4', 'A3', 'D4', 'F4', 'A4'][s//2]), 0.7) for s in range(0, 16, 2)], lute, bar0=b, gain=0.32)
            if b >= 1: T.notes('rec', parse(mel[b % len(mel)]), rec, bar0=b, gain=0.24 if mood != 'comic' else 0.2)
            if mood == 'comic': T.drums(b, 1, {'t2': 'x.....x.x.......', 'r': '....x.......x...'}, kit(0), gains={'t2': 0.5, 'r': 0.3})
            T.notes('dr', [(0, 16, nm('D2'), 0.5), (0, 16, nm('A2'), 0.4)], lambda m, d: v_strings(m, d, a=1.0, cut=900), bar0=b, gain=0.2)
        return render_track(loop_track(bpm, dur, f), {'lute': 0.8, 'rec': 0.9, 'drums': 0.7, 'dr': 0.6}, rev={'size': 1.2, 'damp': 0.5, 'wet': 0.5}, dur=dur)
    if mood == 'tourney':
        def f(T, b):
            T.drums(b, 1, {'tk': 'x.xx..x.x.xx..x.', 't1': '....x.......x...'}, kit(0), gains={'tk': 0.7, 't1': 0.5})
            T.notes('br', parse(['D5:2 D5:2 A5:4 F5:2 A5:2 D6:4', 'C6:2 A5:2 F5:4 E5:4 A4:4'][b % 2]), lambda m, d: v_brass(m, d, cut=1600, env=2800), bar0=b, gain=0.3)
        return render_track(loop_track(112, dur, f), {'drums': 0.9, 'br': 0.9}, dur=dur)
    if mood == 'waltz':
        def f(T, b):
            prog = [('F', 'M'), ('C', 'M'), ('D', 'm'), ('Bb', 'M')][b % 4]; r0 = pc(prog[0])+48
            T.notes('bs', [(0, 5, r0-12, 0.9)], lambda m, d: v_strings(m, d, a=0.05, r=0.3, cut=1200), bar0=b, gain=0.35)
            T.notes('ch', [(s, 4, n, 0.6) for s in (5, 10) for n in chord_notes(r0+12, prog[1])], lambda m, d: v_strings(m, d, a=0.05, r=0.3, cut=2400), bar0=b, gain=0.18)
            T.notes('mel', parse(['A5:5 G5:5 F5:6', 'E5:5 F5:5 G5:6', 'F5:5 E5:5 D5:6', 'D5:10 C5:6'][b % 4]), lambda m, d: v_strings(m, d, a=0.2, r=0.6, cut=3400), bar0=b, gain=0.3)
        return render_track(loop_track(96, dur, f), {'bs': 0.8, 'ch': 0.8, 'mel': 0.9}, rev={'size': 1.4, 'damp': 0.4, 'wet': 0.6}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='scroll', min=10, mood='chron', lead=2.4,
      lines=[('rocca', 'In the year of our Lord two thousand and nineteen... the lights went out.', 'Nell\'anno del Signore duemiladiciannove... andò via la luce.')]),
 dict(id='armor', min=14, mood='chron', sfx=[(11.5, 'clang')],
      lines=[('rocca', 'I was the night guard of the Royal Armoury of Turin. Gino Rocca. Thirty-one years of service. Zero incidents.', 'Ero il custode notturno dell\'Armeria Reale di Torino. Gino Rocca. Trentun anni di servizio. Zero incidenti.'),
             ('rocca', 'Then I tried on the armour of Sir Ugolino the Uncatchable. Just to see.', 'Poi mi sono provato l\'armatura di Sir Ugolino l\'Imprendibile. Così, per vedere.', {'gap': 0.8})]),
 dict(id='stuck', min=9, mood='none', sfx=[(0.5, 'clang', 0.6), (2.5, 'clang', 0.5)],
      lines=[('rocca', 'The lights came back. The armour did not come off.', 'La luce tornò. L\'armatura no.', {'at': 3.5})]),
 dict(id='tries', min=16, mood='comic', sfx=[(2, 'clang'), (4.5, 'clang', 0.7), (7, 'drop'), (11.5, 'meow')],
      lines=[('rocca', 'The blacksmith tried. The firemen tried. A wizard from Porta Palazzo tried.', 'Ci ha provato il fabbro. Ci hanno provato i pompieri. Ci ha provato un mago di Porta Palazzo.', {'at': 1.0}),
             ('rocca', 'The cat came closest.', 'Il gatto ci è andato più vicino.', {'gap': 1.6})]),
 dict(id='life', min=17, mood='comic',
      lines=[('rocca', 'So I live as a knight. I take the tram with a halberd. I pay my bills in full plate.', 'Così vivo da cavaliere. Prendo il tram con l\'alabarda. Pago le bollette in armatura completa.'),
             ('rocca', 'People think I am art.', 'La gente pensa che io sia arte.', {'gap': 0.9})]),
 dict(id='marisa', min=17, mood='tender', sfx=[(7.5, 'crunch'), (9.0, 'crunch'), (10.5, 'crunch')],
      lines=[('rocca', 'Every evening, my wife Marisa brings me dinner. Through the visor. One breadstick at a time.', 'Ogni sera mia moglie Marisa mi porta la cena. Dalla fessura dell\'elmo. Un grissino alla volta.'),
             ('marisa', 'Open wide, my knight.', 'Apri bene, cavaliere mio.', {'gap': 0.8}),
             ('rocca', 'Seven years. Eleven thousand breadsticks.', 'Sette anni. Undicimila grissini.', {'gap': 2.4})]),
 dict(id='tourney', min=16, mood='tourney', sfx=[(3, 'clang'), (5, 'hit'), (7, 'clang'), (9, 'hit'), (10, 'crowd', 4)],
      lines=[('rocca', 'Then came HUSS. A bell that gives back one thing you lost. I knew exactly what I wanted.', 'Poi arrivò HUSS. Una campana che ti ridà una cosa che hai perso. Sapevo esattamente cosa volevo.'),
             ('rocca', 'To scratch my own nose.', 'Grattarmi il naso da solo.', {'gap': 1.0})]),
 dict(id='choice', min=17, mood='tender', sfx=[(0.3, 'bell', 0.5)],
      lines=[('banditore', 'Sir knight. What would you like back?', 'Messer cavaliere. Cosa vorresti indietro?', {'at': 2.0}),
             ('rocca', 'Hmm. Not for me. For her. Our wedding night. I was on shift.', 'Mmh. Non per me. Per lei. La nostra notte di nozze. Ero di turno.', {'gap': 2.0})]),
 dict(id='dance', min=17, mood='waltz', sfx=[(0.2, 'bell', 0.4), (3, 'clang', 0.3), (6, 'clang', 0.3), (9, 'clang', 0.3)],
      lines=[('marisa', 'Gino... you remembered.', 'Gino... te ne sei ricordato.', {'at': 4.0}),
             ('rocca', 'Thirty-seven years late. Like the bus.', 'Con trentasette anni di ritardo. Come il pullman.', {'gap': 1.2})]),
 dict(id='end', min=13, mood='tender', sfx=[(6.5, 'crunch')],
      lines=[('rocca', 'My nose still itches.', 'Il naso mi prude ancora.', {'at': 1.5}),
             ('marisa', 'I know, love. I know.', 'Lo so, amore. Lo so.', {'gap': 1.0})]),
]
if __name__ == '__main__':
    build('rocca', SC, music)
