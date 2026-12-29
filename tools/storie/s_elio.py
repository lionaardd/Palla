# ELIO — «Una stella». Videogioco a 8 bit, verde da Game Boy.
from build import *
def fx_blip(g=1.0, f0=880, f1=1320, d=0.12):
    n = int(d*SR); t = np.arange(n)/SR; f = np.where(t < d/2, f0, f1); y = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.25*np.exp(-t*8); return st2(y*g)
def fx_zap(g=1.0):
    n = int(0.5*SR); t = np.arange(n)/SR; f = 1800*np.exp(-t*6)+200; y = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.25*np.exp(-t*5)+noise(n)*0.1*np.exp(-t*12); return st2(y*g)
def fx_over(g=1.0):
    y = np.concatenate([fx_blip(1, f, f, 0.18)[0] for f in (523, 494, 466, 440, 330)]); return st2(y*g)
def fx_coin(g=1.0): return fx_blip(g, 988, 1319, 0.2)
def fx_thunder(g=1.0):
    n = int(3*SR); t = np.arange(n)/SR; y = onepole_lp(noise(n), 900)*np.exp(-t*1.2)*(1+np.sin(t*30)*0.3) + noise(n)*np.exp(-t*25); return st2(crush(y*0.6, 5)*g, 0.01)
crush = lambda x, b: np.round(x*2**(b-1))/2**(b-1)
SFX.update({'blip': fx_blip, 'zap': fx_zap, 'over': fx_over, 'coin': fx_coin, 'thunder': fx_thunder})
sq = lambda pw: (lambda m, d: v_square(m, d, pw=pw, vib=0.0, a=0.002, r=0.03, cut=9000))
tri = lambda m, d: v_square(m, d, pw=0.5, vib=0.0, a=0.002, r=0.02, cut=700)
def music(mood, dur, k):
    if mood in ('title', 'ride', 'win'):
        bpm = {'title': 132, 'ride': 150, 'win': 120}[mood]
        mel = {'title': ['E5:2 G5:2 C6:2 G5:2 E5:2 G5:2 C6:4', 'D5:2 F5:2 B5:2 F5:2 D5:2 G5:2 B5:4', 'C5:2 E5:2 A5:2 E5:2 C5:2 E5:2 A5:4', 'D5:2 G5:2 B5:4 G5:2 F5:2 D5:4'],
               'ride': ['C5:1 E5:1 G5:1 C6:1 G5:1 E5:1 C5:2 D5:1 F5:1 A5:1 D6:1 A5:1 F5:1 D5:2', 'E5:2 E5:1 G5:1 E5:2 C5:2 D5:4 G4:4', 'C5:1 E5:1 G5:1 C6:1 G5:1 E5:1 C5:2 A4:1 C5:1 E5:1 A5:1 E5:1 C5:1 A4:2', 'B4:2 D5:2 G5:4 F5:2 D5:2 B4:4'],
               'win': ['C5:2 E5:2 G5:2 C6:6 G5:4', 'A5:2 F5:2 A5:2 C6:6 -:4']}[mood]
        bass = [36, 43, 45, 43]
        def f(T, b):
            T.notes('lead', parse(mel[b % len(mel)]), sq(0.25), bar0=b, gain=0.22)
            T.notes('bass', [(s, 2, bass[b % 4], 0.9) for s in range(0, 16, 2)], tri, bar0=b, gain=0.32)
            T.drums(b, 1, {'h': 'x.x.x.x.x.x.x.x.', 's': '....x.......x...', 'k': 'x.......x.......'}, {'h': i_hat(bright=6000), 's': i_snare(ndec=0.08, nmix=0.95), 'k': i_kick(dec=0.15)}, gains={'h': 0.15, 's': 0.4, 'k': 0.5})
        return render_track(loop_track(bpm, dur, f), {'lead': 0.9, 'bass': 0.9, 'drums': 0.7}, rev={'size': 0.3, 'damp': 0.6, 'wet': 0.2}, dur=dur)
    if mood in ('sad8', 'boss'):
        bpm = 80 if mood == 'sad8' else 160
        mel = ['A4:4 C5:4 E5:4 D5:4', 'C5:4 B4:4 A4:8', 'F4:4 A4:4 C5:4 B4:4', 'A4:8 G#4:8'] if mood == 'sad8' else ['A4:1 A4:1 C5:1 A4:1 D5:1 A4:1 E5:1 D5:1 A4:1 A4:1 C5:1 A4:1 G5:1 F5:1 E5:1 D5:1']
        def f(T, b):
            T.notes('lead', parse(mel[b % len(mel)]), sq(0.5 if mood == 'sad8' else 0.125), bar0=b, gain=0.2)
            T.notes('bass', [(s, 4 if mood == 'sad8' else 1, [33, 29, 31, 28][b % 4], 0.9) for s in (range(0, 16, 4) if mood == 'sad8' else range(16))], tri, bar0=b, gain=0.3)
            if mood == 'boss': T.drums(b, 1, {'k': 'x.x.x.x.x.x.x.x.', 's': '....x.......x...'}, {'s': i_snare(ndec=0.08, nmix=0.95), 'k': i_kick(dec=0.12)}, gains={'s': 0.4, 'k': 0.5})
        return render_track(loop_track(bpm, dur, f), {'lead': 0.9, 'bass': 0.9, 'drums': 0.7}, rev={'size': 0.4, 'damp': 0.6, 'wet': 0.3}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='title', min=9, mood='title', lead=2.2, sfx=[(0.3, 'blip'), (6.5, 'coin')],
      lines=[('elio', 'This is the story of how I became a god. And still lost my job.', 'Questa è la storia di come sono diventato un dio. E ho perso lo stesso il lavoro.')]),
 dict(id='ride', min=15, mood='ride', sfx=[(0, 'rain', 15, 0.6)],
      lines=[('elio', 'Corso Francia, nine fourteen p.m. One margherita, four minutes left. Battery at two percent.', 'Corso Francia, ore 21:14. Una margherita, mancano quattro minuti. Batteria al due per cento.'),
             ('mamma', 'You are doing great, sweetie! Hurry up.', 'Stai andando benissimo, tesoro! Sbrigati.', {'gap': 0.8})]),
 dict(id='bolt', min=10, mood='none', lead=3.0, sfx=[(0.6, 'thunder'), (0.6, 'zap'), (2.0, 'coin')],
      lines=[('elio', 'Then the sky picked me.', 'Poi il cielo ha scelto me.')]),
 dict(id='powers', min=18, mood='ride', sfx=[(1, 'zap'), (3.5, 'zap'), (6, 'zap'), (8.5, 'zap'), (11, 'blip'), (13, 'zap')],
      lines=[('elio', 'I could jump into a socket and come out of a toaster across town.', 'Potevo entrare in una presa e uscire da un tostapane dall\'altra parte della città.'),
             ('elio', 'Faster than light. Light got lost in Via Garibaldi.', 'Più veloce della luce. La luce si era persa in via Garibaldi.', {'gap': 0.8}),
             ('mamma', 'Delivery late by thirty-seven seconds.', 'Consegna in ritardo di trentasette secondi.', {'gap': 0.8})]),
 dict(id='door', min=13, mood='none', sfx=[(0.5, 'blip', 1.0, 660, 660), (8.6, 'over')],
      lines=[('gianfranco', 'Thirty-seven seconds late. And it is cold.', 'Trentasette secondi di ritardo. Ed è fredda.', {'at': 2.4}),
             ('elio', 'One star.', 'Una stella.', {'at': 10.6})]),
 dict(id='bosses', min=18, mood='sad8', sfx=[(1.5, 'blip'), (5.5, 'blip'), (9.5, 'blip')],
      lines=[('elio', 'I stopped the blackout in San Salvario. I saved an elevator full of people. I got a grandma\'s cat down from a roof.', 'Ho fermato il blackout di San Salvario. Ho salvato un ascensore pieno di gente. Ho tirato giù dal tetto il gatto di una nonna.'),
             ('mamma', 'Your rating has dropped, sweetie.', 'La tua valutazione è scesa, tesoro.', {'gap': 0.7}),
             ('elio', 'One star. Every time.', 'Una stella. Ogni volta.', {'gap': 0.6})]),
 dict(id='huss', min=15, mood='boss', sfx=[(2, 'hit'), (4, 'zap'), (6, 'hit'), (8, 'zap'), (10, 'hit')],
      lines=[('elio', 'So I entered HUSS. If the bell gives back one thing you lost, I want that star back.', 'Così sono entrato in HUSS. Se la Campana ti ridà una cosa che hai perso, io rivoglio quella stella.', {'at': 2.0})]),
 dict(id='reveal', min=15, mood='sad8', sfx=[(0.4, 'bell', 0.5)],
      lines=[('banditore', 'I rate everyone, Elio. That is how I find the ones worth recruiting.', 'Io do un voto a tutti, Elio. È così che trovo quelli che vale la pena reclutare.', {'at': 2.5}),
             ('elio', 'Gianfranco?!', 'Gianfranco?!', {'gap': 0.8})]),
 dict(id='review', min=11, mood='win', sfx=[(0.5, 'coin'), (2.5, 'coin'), (3.0, 'coin'), (3.5, 'coin'), (4.0, 'coin')],
      lines=[('mamma', 'New review!', 'Nuova recensione!', {'at': 0.6}),
             ('elio', 'Four stars. Fast. Bit electric.', 'Quattro stelle. «Veloce. Un po\' elettrico.»', {'at': 5.0})]),
 dict(id='cont', min=9, mood='none', sfx=[(0.3, 'over'), (3.0, 'blip'), (4.0, 'blip'), (5.0, 'blip'), (6.0, 'blip')],
      lines=[('elio', 'I will take it.', 'Me la prendo.', {'at': 1.4})]),
]
if __name__ == '__main__':
    build('elio', SC, music)
