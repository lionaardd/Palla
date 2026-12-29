# RUGGINE — «Le schede di Lia». Film muto.
from build import *
def fx_proj(d, g=1.0):
    n = int(d*SR); y = onepole_hp(noise(n), 1500)*0.03
    for k in range(int(d*18)): i = int(k/18*SR); y[i:i+250] += noise(250)*np.exp(-np.arange(250)/35)*0.25
    return st2(y*g)
def fx_gears(g=1.0, d=1.2):
    n = int(d*SR); y = np.zeros(n)
    for k in range(int(d*14)): i = int(k/14*SR); y[i:i+500] += sum(np.sin(2*np.pi*f*np.arange(500)/SR) for f in (1700, 2600))*np.exp(-np.arange(500)/70)*0.2
    return st2(y*g, 0.004)
def fx_crumble(g=1.0):
    n = int(1.5*SR); y = np.zeros(n)
    for k in range(40): i = R.integers(0, n-300); y[i:i+300] += onepole_hp(noise(300), 2500)*np.exp(-np.arange(300)/50)*R.uniform(0.2, 0.8)
    return st2(y*0.4*g, 0.01)
SFX.update({'proj': fx_proj, 'gears': fx_gears, 'crumble': fx_crumble})
piano = lambda m, d: v_epiano(m, d, bright=1.2)
def music(mood, dur, k):
    if mood in ('rag', 'waltz', 'sad', 'comic'):
        bpm = {'rag': 100, 'waltz': 88, 'sad': 62, 'comic': 140}[mood]
        def f(T, b):
            if mood in ('rag', 'comic'):
                prog = [('C', 'M'), ('A', '7'), ('D', 'm'), ('G', '7')][b % 4]; r0 = pc(prog[0])+36
                T.notes('lh', [(0, 2, r0, 0.8), (4, 2, r0+7, 0.7), (8, 2, r0, 0.8), (12, 2, r0+7, 0.7)] + [(s, 2, n, 0.5) for s in (2, 6, 10, 14) for n in chord_notes(r0+12, prog[1])], piano, bar0=b, gain=0.3)
                mel = ['E5:2 G5:2 C6:3 B5:1 A5:2 G5:2 E5:4', 'C#6:2 A5:2 G5:3 E5:1 G5:4 A5:4', 'F5:2 A5:2 D6:3 C6:1 A5:2 F5:2 D5:4', 'B4:2 D5:2 G5:4 F5:4 D5:4']
                T.notes('rh', parse(mel[b % 4]), piano, bar0=b, gain=0.3)
            else:
                prog = [('A', 'm'), ('D', 'm'), ('E', '7'), ('A', 'm')][b % 4] if mood == 'sad' else [('F', 'M'), ('C', 'M'), ('D', 'm'), ('C', 'M')][b % 4]
                r0 = pc(prog[0])+36; ns = chord_notes(r0+12, prog[1])
                T.notes('lh', [(0, 5, r0, 0.7)] + [(s, 4, n, 0.45) for s in (5, 10) for n in ns], piano, bar0=b, gain=0.32)
                mel = ['E5:10 D5:6', 'F5:10 E5:6', 'D5:5 C5:5 B4:6', 'A4:16'] if mood == 'sad' else ['A5:5 G5:5 F5:6', 'E5:5 F5:5 G5:6', 'F5:5 E5:5 D5:6', 'C5:16']
                T.notes('rh', parse(mel[b % 4]), piano, bar0=b, gain=0.28)
        return render_track(loop_track(bpm, dur, f), {'lh': 0.8, 'rh': 0.9}, rev={'size': 0.6, 'damp': 0.5, 'wet': 0.25}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='title', min=10, mood='waltz', lead=2.6, sfx=[(0, 'proj', 10)],
      lines=[('ruggine', 'I was made to carry one girl. I am still carrying her.', 'Sono stato costruito per portare in braccio una bambina. La sto ancora portando.')]),
 dict(id='foundry', min=17, mood='rag', sfx=[(0, 'proj', 17), (2, 'clash', 0.3), (4, 'clash', 0.3), (12, 'gears')],
      lines=[('ruggine', 'Augusto Ferraris worked at the foundry, and fixed clocks on Sundays. His daughter Lia could not walk.', 'Augusto Ferraris lavorava in fonderia, e la domenica aggiustava orologi. Sua figlia Lia non poteva camminare.'),
             ('ruggine', 'So he built her a friend with legs.', 'Così le costruì un amico con le gambe.', {'gap': 1.0})]),
 dict(id='cards', min=20, mood='rag', sfx=[(0, 'proj', 20), (12.5, 'gears', 0.8, 1.6)],
      lines=[('ruggine', 'My memories are punched cards. One for every day.', 'I miei ricordi sono schede forate. Una per ogni giorno.'),
             ('ruggine', 'The market, on my shoulders. The dance. I waited outside, with her coat.', 'Il mercato, sulle mie spalle. Il ballo. Io aspettavo fuori, col suo cappotto.', {'gap': 0.8}),
             ('lia', 'Laugh, Ruggine! Like this!', 'Ridi, Ruggine! Così!', {'gap': 0.8})]),
 dict(id='portraits', min=15, mood='waltz', sfx=[(0, 'proj', 15)],
      lines=[('ruggine', 'Everyone in the photographs grew older. I did not.', 'Tutti nelle fotografie invecchiavano. Io no.', {'at': 3.0})]),
 dict(id='dont', min=14, mood='sad', sfx=[(0, 'proj', 14)],
      lines=[('liav', 'Don\'t wait for me, my friend.', 'Non aspettarmi, amico mio.', {'at': 2.0}),
             ('ruggine', 'I did not understand the instruction.', 'Non ho capito l\'istruzione.', {'gap': 2.4})]),
 dict(id='rain', min=17, mood='sad', sfx=[(0, 'rain', 17, 0.8), (0, 'proj', 17)],
      lines=[('ruggine', 'The rain made me rust. The children started calling me Ruggine. I liked it. It was a name.', 'La pioggia mi fece arrugginire. I bambini cominciarono a chiamarmi Ruggine. Mi piaceva. Era un nome.'),
             ('pietro', 'I brought you oil, Ruggine.', 'Ti ho portato l\'olio, Ruggine.', {'gap': 1.0})]),
 dict(id='crumble', min=15, mood='sad', sfx=[(0, 'proj', 15), (9.0, 'crumble')],
      lines=[('ruggine', 'But rust eats cards too. Every winter, a few days with Lia turn to dust.', 'Ma la ruggine si mangia anche le schede. Ogni inverno qualche giorno con Lia diventa polvere.'),
             ('ruggine', 'The day she taught me to laugh. Gone.', 'Il giorno in cui mi insegnò a ridere. Sparito.', {'at': 10.0})]),
 dict(id='fight', min=13, mood='comic', sfx=[(0, 'proj', 13), (2, 'hit'), (4, 'hit'), (6, 'hit'), (10.5, 'bell', 0.6)],
      lines=[('ruggine', 'So I fought. Nobody laughed.', 'Così ho combattuto. Nessuno ha riso.', {'at': 4.0})]),
 dict(id='back', min=17, mood='waltz', sfx=[(0, 'proj', 17)],
      lines=[('ruggine', 'The cards came back. All of them. Changed. Now I do not read them. I feel them.', 'Le schede tornarono. Tutte. Cambiate. Adesso non le leggo. Le sento.', {'at': 2.0})]),
 dict(id='end', min=15, mood='sad', sfx=[(0, 'proj', 15), (9.0, 'gears', 0.9, 1.4)],
      lines=[('ruggine', 'I remember everything now. It hurts. Thank you, Lia.', 'Adesso ricordo tutto. Fa male. Grazie, Lia.', {'at': 2.0})]),
]
if __name__ == '__main__':
    build('ruggine', SC, music)
