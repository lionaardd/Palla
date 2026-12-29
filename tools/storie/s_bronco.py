# BRONCO — «Bronco contro la Gru». Promo di TV locale anni '80 su VHS.
from build import *
def fx_tape(d, g=1.0):
    n = int(d*SR); x = onepole_hp(noise(n), 2000)*0.15; t = np.arange(n)/SR
    x += np.sin(2*np.pi*60*t)*0.05; return st2(x*g)
def fx_applause(d, g=1.0):
    n = int(d*SR); y = np.zeros(n)
    for k in range(int(d*90)):
        i = R.integers(0, n-800); y[i:i+600] += onepole_hp(noise(600), 1200)*np.exp(-np.arange(600)/90)*R.uniform(0.2, 1)
    t = np.arange(n)/SR; f = np.minimum(1, np.minimum(t/0.4, (d-t)/1.2)); return st2(y*f*0.35*g, 0.01)
def fx_crack(g=1.0):
    n = int(1.4*SR); t = np.arange(n)/SR; y = noise(n)*np.exp(-t*9)*0.9 + np.sin(2*np.pi*70*t)*np.exp(-t*4)*0.7
    for k in range(10):
        i = R.integers(0, n//2); y[i:i+300] += noise(300)*np.exp(-np.arange(300)/50)
    return st2(y*0.6*g, 0.01)
def fx_coo(g=1.0):
    n = int(0.6*SR); t = np.arange(n)/SR; f = 420+60*np.sin(2*np.pi*9*t)
    y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-((t-0.25)/0.15)**2); return st2(y*0.3*g)
def fx_flap(g=1.0):
    n = int(0.8*SR); y = np.zeros(n)
    for k in range(8): i = int(k*0.09*SR); y[i:i+1500] += onepole_lp(noise(1500), 900)*np.exp(-np.arange(1500)/300)
    return st2(y*0.5*g)
def fx_stop(g=1.0):
    n = int(0.7*SR); t = np.arange(n)/SR; f = 300*np.exp(-t*5)+40
    y = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-t*3)*0.3; return st2(y*g)
SFX.update({'tape': fx_tape, 'applause': fx_applause, 'crack': fx_crack, 'coo': fx_coo, 'flap': fx_flap, 'stop': fx_stop})
# ---------- musica: synth anni '80, fanfara del palio, rock da wrestling ----------
def music(mood, dur, k):
    if mood == 'tv':
        def f(T, b):
            prog = [('C', 'M'), ('A', 'm'), ('F', 'M'), ('G', 'M')][b % 4]
            T.drums(b, 1, {'k': 'x...x...x...x...', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.'}, kit(0), gains={'h': 0.3, 's': 0.8})
            T.notes('bass', [(s, 2, pc(prog[0])+36, 0.9) for s in range(0, 16, 2)], lambda m, d: v_saw_bass(m, d, cut=700), bar0=b, gain=0.4)
            T.notes('pad', [(0, 16, n, 0.6) for n in chord_notes(pc(prog[0])+60, prog[1])], lambda m, d: v_supersaw(m, d, voices=5, det=0.12, a=0.02, r=0.2, cut=3000), bar0=b, gain=0.18)
            if b % 2 == 1: T.notes('brass', [(12, 2, n, 0.8) for n in chord_notes(pc(prog[0])+60, prog[1])], lambda m, d: v_brass(m, d), bar0=b, gain=0.3)
        return render_track(loop_track(118, dur, f), {'drums': 0.9, 'bass': 0.8, 'pad': 0.7, 'brass': 0.8}, dur=dur)
    if mood == 'palio':
        def f(T, b):
            T.drums(b, 1, {'tk': 'x..x..x.x.x.x...', 't1': '....x.......x.x.'}, kit(0), gains={'tk': 0.7, 't1': 0.5})
            fan = ['C5:2 E5:2 G5:4 E5:2 G5:2 C6:4', 'B5:2 G5:2 E5:4 D5:4 G4:4'][b % 2]
            T.notes('br', parse(fan), lambda m, d: v_brass(m, d, cut=1600, env=3000), bar0=b, gain=0.35)
            T.notes('pad', [(0, 16, n, 0.6) for n in (chord_notes(60, 'M') if b % 2 == 0 else chord_notes(67, 'M'))], lambda m, d: v_strings(m, d), bar0=b, gain=0.2)
        return render_track(loop_track(108, dur, f), {'drums': 0.9, 'br': 0.9, 'pad': 0.6}, dur=dur)
    if mood == 'fight':
        def f(T, b):
            rt = ['E', 'E', 'G', 'A'][b % 4]
            T.drums(b, 1, {'k': 'x.x...x.x.x...x.', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.', 'x': 'x...............' if b % 4 == 0 else '................'}, kit(1), gains={'h': 0.35})
            T.notes('gtr', [(s, 2, pc(rt)+40, 0.9) for s in (0, 2, 3, 6, 8, 10, 11, 14)], lambda m, d: v_powerchord(m, d), bar0=b, gain=0.32)
        return render_track(loop_track(140, dur, f), {'drums': 1.0, 'gtr': 0.9}, rev_buses={'gtr': 0.15, 'drums': 0.08}, dur=dur)
    if mood == 'jingle':
        def f(T, b):
            T.drums(b, 1, {'k': 'x.......x.......', 'c': '....x.......x...', 'h': '..x...x...x...x.'}, kit(0), gains={'h': 0.3})
            T.notes('lead', parse(['C5:2 E5:2 G5:2 C6:4 A5:2 G5:4', 'F5:2 A5:2 G5:2 E5:2 C5:8'][b % 2]), lambda m, d: v_square(m, d, pw=0.3), bar0=b, gain=0.3)
            T.notes('bass', [(s, 2, (36 if b % 2 == 0 else 41), 0.9) for s in (0, 4, 8, 12)], lambda m, d: v_fm_bass(m, d), bar0=b, gain=0.4)
        return render_track(loop_track(126, dur, f), {'drums': 0.8, 'lead': 0.9, 'bass': 0.8}, dur=dur)
    if mood == 'drama':
        def f(T, b):
            T.notes('str', [(0, 16, nm(n), 0.7) for n in (['A3', 'C4', 'E4'] if b % 2 == 0 else ['F3', 'A3', 'D4'])], lambda m, d: v_strings(m, d, a=0.8), bar0=b, gain=0.4)
            T.drums(b, 1, {'tk': 'x...............'}, kit(0), gains={'tk': 0.8})
        return render_track(loop_track(70, dur, f), {'str': 0.9, 'drums': 0.7}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='logo', min=7, mood='none', lead=2.6, sfx=[(0, 'tape', 7), (0.3, 'riser', 2.0)],
      lines=[('pina', 'Ladies and gentlemen... live from TeleGru...', 'Signore e signori... in diretta da TeleGru...')]),
 dict(id='studio', min=13, mood='tv', sfx=[(0.2, 'applause', 4), (0, 'tape', 13, 0.5)],
      lines=[('pina', 'My grandson! Bronco! Bertolotti!', 'Mio nipote! Bronco! Bertolotti!', {'at': 0.4}),
             ('bronco', 'Three-time champion of the Bassa Collegno. Undefeated.', 'Tre volte campione della Bassa Collegno. Imbattuto.', {'gap': 1.6}),
             ('bronco', 'Except by stairs.', 'Tranne dalle scale.', {'gap': 0.8})]),
 dict(id='palio', min=14, mood='palio', sfx=[(0, 'crowd', 14, 0.7)],
      lines=[('pina', 'It was the day of the Palio della Gru, in Grugliasco. The carts, the flags, the people.', 'Era il giorno del Palio della Gru, a Grugliasco. I carri, le bandiere, la gente.'),
             ('bronco', 'I had a sandwich. A good sandwich. Salami.', 'Avevo un panino. Un buon panino. Al salame.', {'gap': 0.8})]),
 dict(id='pigeon', min=12, mood='drama', sfx=[(1.0, 'coo'), (2.6, 'flap'), (3.0, 'whoosh')],
      lines=[('bronco', 'Then I saw him. Huge. With a beak. Looking at my sandwich.', 'Poi l\'ho visto. Enorme. Col becco. Che guardava il mio panino.', {'at': 4.0})]),
 dict(id='fight', min=22, mood='fight', sfx=[(0.5, 'hit'), (1.6, 'thud'), (3.2, 'hit'), (5.0, 'hit'), (6.0, 'crowd', 10, 1.2), (7.5, 'thud'), (10.0, 'hit'), (12.5, 'boom', 0.5), (15, 'hit'), (17, 'thud')],
      lines=[('pina', 'Hit the neck, Bronco! The NECK!', 'Il collo, Bronco! Il COLLO!', {'at': 3.5}),
             ('pina', 'Three hours. Live. Nobody changed the channel.', 'Tre ore. In diretta. Nessuno ha cambiato canale.', {'at': 13.0})]),
 dict(id='crack', min=12, mood='none', lead=3.2, sfx=[(0.3, 'crack'), (1.2, 'thud')],
      lines=[('priore', 'Bertolotti! You are banned from Grugliasco! For life!', 'Bertolotti! Sei bandito da Grugliasco! A vita!'),
             ('bronco', 'Worth it.', 'Ne valeva la pena.', {'gap': 1.0})]),
 dict(id='ad', min=12, mood='jingle',
      lines=[('pina', 'Salame Bertolotti! The salami of champions!', 'Salame Bertolotti! Il salame dei campioni!', {'at': 0.8}),
             ('bronco', 'Now with... less pig?', 'Ora con... meno maiale?', {'gap': 1.2})]),
 dict(id='flyer', min=14, mood='tv', sfx=[(0, 'tape', 14, 0.4)],
      lines=[('bronco', 'Then I found this. HUSS. Win the... belt.', 'Poi ho trovato questo. HUSS. Vinci la... cintura.'),
             ('pina', 'It says bell, Bronco. Bell.', 'C\'è scritto campana, Bronco. Campana.', {'gap': 0.7}),
             ('bronco', 'A championship belt. Finally. A real one.', 'Una cintura da campione. Finalmente. Una vera.', {'gap': 0.7})]),
 dict(id='bell', min=14, mood='drama', sfx=[(0.4, 'bell', 0.5), (9.5, 'applause', 3)],
      lines=[('banditore', 'Congratulations, champion. What would you like back?', 'Congratulazioni, campione. Cosa vorresti indietro?', {'at': 1.6}),
             ('bronco', 'My sandwich.', 'Il mio panino.', {'gap': 1.4})]),
 dict(id='gennaro', min=10, mood='none', sfx=[(1.0, 'coo'), (6.5, 'stop'), (0, 'tape', 10, 0.6)]),
]
if __name__ == '__main__':
    build('bronco', SC, music)
