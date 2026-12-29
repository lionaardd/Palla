# VESPRO — «La strega che forgiò la Campana». Libro pop-up gotico.
from build import *
def fx_fire(d, g=1.0):
    n = int(d*SR); y = onepole_lp(noise(n), 900)*0.4
    for k in range(int(d*25)): i = R.integers(0, n-400); y[i:i+300] += noise(300)*np.exp(-np.arange(300)/40)*R.uniform(0.2, 1)
    t = np.arange(n)/SR; f = np.minimum(1, np.minimum(t/1.0, (d-t)/1.0)); return st2(y*f*0.35*g, 0.01)
def fx_crowdm(d, g=1.0): return fx_crowd(d, g*1.3)
def fx_pop(g=1.0):
    n = int(0.35*SR); y = onepole_hp(noise(n), 1500)*np.exp(-np.arange(n)/(0.04*SR)); return st2(y*0.35*g, 0.01)
SFX.update({'fire': fx_fire, 'crowdm': fx_crowdm, 'pop': fx_pop})
hpsi = lambda m, d: v_pluck(m, d, damp=0.993, bright=0.95, seed=2)
choir = lambda m, d: v_choir(m, d, a=0.8, r=1.2)
def music(mood, dur, k):
    if mood in ('tale', 'healer'):
        def f(T, b):
            prog = [('D', 'm'), ('A', 'm'), ('Bb', 'M'), ('A', 'M')][b % 4]; ns = chord_notes(pc(prog[0])+50, prog[1])
            T.notes('hp', [(s, 2, ns[(s//2) % 3]+(12 if (s//6) % 2 else 0), 0.7) for s in range(0, 16, 2)], hpsi, bar0=b, gain=0.28)
            T.notes('ch', [(0, 16, n+12, 0.5) for n in ns], choir, bar0=b, gain=0.12 if mood == 'healer' else 0.2)
        return render_track(loop_track(76, dur, f), {'hp': 0.8, 'ch': 0.8}, rev={'size': 1.5, 'damp': 0.3, 'wet': 0.7}, dur=dur)
    if mood in ('doom', 'pyre'):
        def f(T, b):
            T.notes('org', [(0, 16, nm(n), 0.7) for n in (['D2', 'A2', 'D3', 'F3'] if b % 2 == 0 else ['C#2', 'A2', 'E3', 'G3'])], lambda m, d: v_strings(m, d, a=0.6, r=1.0, cut=1300), bar0=b, gain=0.35)
            T.notes('ch', [(0, 16, nm(n), 0.6) for n in (['D4', 'F4', 'A4'] if b % 2 == 0 else ['C#4', 'E4', 'A4'])], choir, bar0=b, gain=0.25)
            T.drums(b, 1, {'tk': 'x...............' if mood == 'doom' else 'x.....x.x.......'}, kit(0), gains={'tk': 0.8})
        return render_track(loop_track(60, dur, f), {'org': 0.9, 'ch': 0.8, 'drums': 0.8}, rev={'size': 1.6, 'damp': 0.3, 'wet': 0.7}, dur=dur)
    if mood == 'reveal':
        def f(T, b):
            T.notes('ch', [(0, 16, nm(n), 0.6) for n in ['D4', 'A4', 'E5']], choir, bar0=b, gain=0.3)
            T.notes('hp', [(s, 4, nm(['A5', 'F5', 'E5', 'D5'][s//4]), 0.5) for s in (0, 4, 8, 12)], lambda m, d: v_bell(m, d), bar0=b, gain=0.12)
        return render_track(loop_track(54, dur, f), {'ch': 0.9, 'hp': 0.7}, rev={'size': 1.8, 'damp': 0.3, 'wet': 0.8}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='city', min=13, mood='tale', lead=3.0, sfx=[(0.4, 'pop'), (1.0, 'pop'), (1.6, 'pop')],
      lines=[('vespro', 'They said I had the evil eye. I never did. Until they gave me one.', 'Dicevano che avevo il malocchio. Non l\'ho mai avuto. Finché non me ne hanno dato uno.')]),
 dict(id='healer', min=18, mood='healer',
      lines=[('vespro', 'Turin, sixteen thirty. The year of the plague. I healed with herbs and runes, and I saved more people than the doctors.', 'Torino, milleseicentotrenta. L\'anno della peste. Curavo con erbe e rune, e salvavo più gente dei medici.'),
             ('vespro', 'My apprentice, Matteo, carried the jars. He was twelve.', 'Il mio apprendista, Matteo, portava i barattoli. Aveva dodici anni.', {'gap': 1.0})]),
 dict(id='inq', min=14, mood='doom', sfx=[(0.5, 'pop', 1.4), (1, 'crowdm', 8)],
      lines=[('bastiano', 'Witch! She heals the sick to steal their souls!', 'Strega! Guarisce i malati per rubargli l\'anima!', {'at': 1.2}),
             ('vespro', 'Saving people is a crime, when it embarrasses the right men.', 'Salvare la gente è un crimine, quando mette in imbarazzo gli uomini giusti.', {'gap': 1.0})]),
 dict(id='pyre', min=16, mood='pyre', sfx=[(3.5, 'fire', 12.5, 1.2)],
      lines=[('bastiano', 'Light it, boy.', 'Accendi, ragazzo.', {'at': 1.0}),
             ('vespro', 'Matteo cried. I smiled at him. It was not his fault.', 'Matteo piangeva. Io gli sorrisi. Non era colpa sua.', {'gap': 2.4})]),
 dict(id='rune', min=15, mood='pyre', sfx=[(0, 'fire', 15, 0.9), (10.5, 'bell', 0.8)],
      lines=[('vespro', 'On the chains, I drew one last rune. The iron melted, and became a bell.', 'Sulle catene tracciai un\'ultima runa. Il ferro si fuse, e diventò una campana.'),
             ('vespro', 'I rang it with my last breath. Give me back my life.', 'La suonai con l\'ultimo respiro. Ridammi la mia vita.', {'gap': 0.8})]),
 dict(id='cent', min=19, mood='tale', sfx=[(3, 'bell', 0.3), (8, 'bell', 0.3), (13, 'bell', 0.3)],
      lines=[('vespro', 'It did. Changed. I cannot die. And every time someone rings the bell, I forget something.', 'Me la ridiede. Cambiata. Non posso morire. E ogni volta che qualcuno suona la Campana, io dimentico qualcosa.'),
             ('vespro', 'First the faces. Then the streets. Then my own name.', 'Prima i volti. Poi le strade. Poi il mio nome.', {'gap': 1.0})]),
 dict(id='today', min=13, mood='doom', sfx=[(2, 'hit'), (4, 'hit'), (6, 'boom', 0.5)],
      lines=[('vespro', 'Four hundred years later, someone is still ringing it. So I came to break it.', 'Quattrocento anni dopo, qualcuno la suona ancora. Così sono venuta a romperla.', {'at': 1.0})]),
 dict(id='rev1', min=14, mood='reveal',
      lines=[('banditore', 'Every wish I grant, I keep a small piece of it. That is why I never grow old.', 'Di ogni desiderio che esaudisco, tengo un piccolo pezzo. Per questo non invecchio mai.', {'at': 2.0})]),
 dict(id='rev2', min=18, mood='reveal',
      lines=[('matteo', 'Four hundred years of wishes. Enough to give you back every memory you lost.', 'Quattrocento anni di desideri. Abbastanza per ridarti ogni ricordo che hai perso.', {'at': 2.5}),
             ('matteo', 'It is me. Matteo.', 'Sono io. Matteo.', {'gap': 1.8})]),
 dict(id='end', min=13, mood='reveal', sfx=[(9.5, 'pop', 1.5)],
      lines=[('vespro', 'I am sorry. I do not remember you.', 'Mi dispiace. Non mi ricordo di te.', {'at': 3.0})]),
]
if __name__ == '__main__':
    build('vespro', SC, music)
