# HUSS — l'universo. Clip introduttiva di 5 minuti, presentata dal Banditore.
from build import *
import importlib
MODS = {k: importlib.import_module('s_'+k).music for k in ['sera', 'bronco', 'elio', 'zara', 'nebbia', 'dalia', 'rocca', 'ancora', 'vespro', 'ruggine']}
choir = lambda m, d: v_choir(m, d, a=0.8, r=1.2)
def music(mood, dur, k):
    if ':' in mood:
        a, b = mood.split(':'); return MODS[a](b, dur, k)
    if mood == 'void':
        def f(T, b):
            T.notes('pad', [(0, 16, nm(n), 0.6) for n in ['D1', 'A1', 'D2']], lambda m, d: v_strings(m, d, a=3, r=3, cut=500), bar0=b, gain=0.5)
        return render_track(loop_track(50, dur, f), {'pad': 1.0}, rev={'size': 1.8, 'damp': 0.3, 'wet': 0.8}, dur=dur)
    if mood == 'seams':
        def f(T, b):
            T.drums(b, 1, {'tk': 'x.....x...x.....', 'k': 'x.......x.......', 'm': '....x.......x..x'}, kit(0), gains={'tk': 0.8, 'k': 0.6, 'm': 0.25})
            T.notes('arp', [(s, 1, nm(['D3', 'A3', 'F4', 'A3'][s % 4]) + (0 if b % 4 < 2 else -2), 0.6) for s in range(16)], lambda m, d: v_pluck_synth(m, d, cut=600, env=2500), bar0=b, gain=0.25)
            T.notes('pad', [(0, 16, nm(n) + (0 if b % 4 < 2 else -2), 0.6) for n in ['D2', 'A2', 'F3']], lambda m, d: v_strings(m, d, a=1.0, cut=1400), bar0=b, gain=0.3)
        return render_track(loop_track(96, dur, f), {'drums': 0.9, 'arp': 0.8, 'pad': 0.8}, dur=dur)
    if mood in ('bell', 'ombra'):
        def f(T, b):
            T.notes('ch', [(0, 16, nm(n), 0.6) for n in (['D3', 'A3', 'F4'] if b % 2 == 0 else ['C3', 'G3', 'E4'])], choir, bar0=b, gain=0.35)
            T.notes('pad', [(0, 16, nm('D1'), 0.6)], lambda m, d: v_strings(m, d, a=2, r=2, cut=500), bar0=b, gain=0.5)
            T.drums(b, 1, {'tk': 'x...............' if mood == 'bell' else 'x.....x.........'}, kit(0), gains={'tk': 0.9})
        return render_track(loop_track(60, dur, f), {'ch': 0.9, 'pad': 0.9, 'drums': 0.8}, rev={'size': 1.7, 'damp': 0.3, 'wet': 0.8}, dur=dur)
    if mood == 'host':  # tango del Banditore
        def f(T, b):
            prog = [('D', 'm'), ('A', '7'), ('D', 'm'), ('A', '7')][b % 4]; r0 = pc(prog[0]) + 38
            T.notes('bs', [(0, 3, r0, 0.9), (3, 3, r0, 0.7), (6, 2, r0 + 7, 0.8), (8, 2, r0, 0.9), (12, 2, r0 + 7, 0.7)], lambda m, d: v_pluck(m, d, damp=0.99, bright=0.5, seed=7), bar0=b, gain=0.5)
            T.notes('ch', [(s, 1, n, 0.7) for s in (0, 3, 6, 8, 12) for n in chord_notes(r0 + 24, prog[1])], lambda m, d: v_strings(m, d, a=0.01, r=0.08, cut=3000), bar0=b, gain=0.12)
            T.notes('acc', parse(['A5:3 G5:1 F5:2 E5:2 D5:8', 'C#5:3 D5:1 E5:2 G5:2 A5:8'][b % 2]), lambda m, d: v_square(m, d, pw=0.3, vib=0.2, a=0.02, cut=2400), bar0=b, gain=0.18)
        return render_track(loop_track(116, dur, f), {'bs': 0.9, 'ch': 0.8, 'acc': 0.8}, dur=dur)
    if mood == 'finale':
        def f(T, b):
            prog = [('D', 'm'), ('Bb', 'M'), ('F', 'M'), ('C', 'M')][b % 4]
            T.drums(b, 1, {'tk': 'x..x..x.x..x..x.', 'k': 'x.......x.......', 's': '....x.......x...', 'x': 'x...............' if b % 4 == 0 else '................'}, kit(1), gains={'tk': 0.8})
            T.notes('br', [(0, 12, n, 0.8) for n in chord_notes(pc(prog[0]) + 60, prog[1])] + [(12, 4, n, 0.8) for n in chord_notes(pc(prog[0]) + 60, prog[1])], lambda m, d: v_brass(m, d, cut=1500, env=2600), bar0=b, gain=0.25)
            T.notes('ch', [(0, 16, n, 0.6) for n in chord_notes(pc(prog[0]) + 48, prog[1])], choir, bar0=b, gain=0.28)
            T.notes('bass', [(s, 2, pc(prog[0]) + 36, 0.9) for s in range(0, 16, 2)], lambda m, d: v_saw_bass(m, d), bar0=b, gain=0.35)
        return render_track(loop_track(100, dur, f), {'drums': 1.0, 'br': 0.9, 'ch': 0.8, 'bass': 0.8}, rev={'size': 1.4, 'damp': 0.4, 'wet': 0.5}, dur=dur)
    return np.zeros((2, int(dur*SR)))
B = 'banditore'
def intro(ch, mood, bl, it_b, fl, it_f, extra=None):
    d = dict(id='f_'+ch, min=3, tail=1.0, mood=mood, lead=0.7, sfx=[e for e in (extra or []) if e[0] < 3 and e[1] != 'wind'],
             lines=[(B, bl, it_b), (ch, fl, it_f, {'gap': 0.5})])
    return d
SC = [
 dict(id='void', min=14, mood='void', lead=4.0, sfx=[(0.5, 'bell', 0.7), (0, 'wind', 14, 0.6)],
      lines=[(B, 'Every city has seams. Places where something broke, and was never fixed properly.', 'Ogni città ha delle cuciture. Posti dove qualcosa si è rotto, e non è mai stato aggiustato davvero.')]),
 dict(id='seams', min=22, mood='seams', sfx=[(3, 'boom', 0.5), (8, 'boom', 0.5), (13, 'boom', 0.5), (17.5, 'crack' if False else 'hit'), (18.2, 'boom', 0.9)],
      lines=[(B, 'A rooftop in Turin. A pier at sunset. A foundry that never cooled down.', 'Un tetto di Torino. Un molo al tramonto. Una fonderia che non si è mai raffreddata.'),
             (B, 'Stitch them together, and you get an arena.', 'Cucili insieme, e ottieni un\'arena.', {'gap': 0.8}),
             (B, 'Break a wall, and you are somewhere else.', 'Sfonda un muro, e sei da un\'altra parte.', {'gap': 0.8})]),
 dict(id='bell', min=20, mood='bell', sfx=[(1.5, 'bell', 0.9)],
      lines=[(B, 'And at the center of it all... the Iron Bell.', 'E al centro di tutto... la Campana di Ferro.', {'at': 3.5}),
             (B, 'Win, and you ring it. Ring it, and it gives back one thing you have lost.', 'Vinci, e la suoni. Suonala, e ti ridà una cosa che hai perso.', {'gap': 1.0}),
             (B, 'Only one.', 'Una sola.', {'gap': 0.8})]),
 dict(id='rule', min=14, mood='void', sfx=[(0.3, 'heart'), (1.4, 'heart')],
      lines=[(B, 'There is a rule, of course. There is always a rule.', 'C\'è una regola, ovviamente. C\'è sempre una regola.', {'at': 1.5}),
             ('vespro', 'What comes back... comes back changed.', 'Quello che torna... torna cambiato.', {'gap': 1.4})]),
 dict(id='host', min=17, mood='host',
      lines=[(B, 'Me? I am only the host. I hold the megaphone, I keep the list. You may call me the Auctioneer.', 'Io? Sono solo il presentatore. Reggo il megafono, tengo la lista. Potete chiamarmi il Banditore.'),
             (B, 'And tonight, I have ten names on my list.', 'E stasera ho dieci nomi sulla mia lista.', {'gap': 1.0})]),
 intro('sera', 'sera:duel', 'The swordswoman who hits like the wind. She is looking for the end of a sentence.', 'La spadaccina che colpisce come il vento. Cerca la fine di una frase.', 'Ten years. I can wait one more round.', 'Dieci anni. Posso aspettare un altro round.', [(0.4, 'clash'), (8, 'clash', 0.7)]),
 intro('bronco', 'bronco:tv', 'Three-time champion of the Bassa Collegno. Banned from Grugliasco. For life.', 'Tre volte campione della Bassa Collegno. Bandito da Grugliasco. A vita.', 'Where is the belt?', 'Dov\'è la cintura?', [(0, 'applause', 3)]),
 intro('elio', 'elio:ride', 'Struck by lightning on Corso Francia. Faster than light. Rated one star.', 'Colpito da un fulmine in corso Francia. Più veloce della luce. Una stella.', 'Thirty-seven seconds. Let it go.', 'Trentasette secondi. Lasciamo perdere.', [(0.3, 'zap')]),
 intro('zara', 'zara:anthem', 'She sold one fight. Now she wants all the others.', 'Ha venduto un incontro. Ora vuole tutti gli altri.', 'No bell. Just the fight.', 'Niente campana. Solo l\'incontro.', [(0.3, 'hit'), (0.8, 'hit')]),
 intro('nebbia', 'nebbia:flute', 'She never speaks. You will never see her coming.', 'Non parla mai. Non la vedrai mai arrivare.', 'Here.', 'Qui.', [(0.3, 'whoosh')]),
 intro('dalia', 'dalia:theme', 'Six bullets. Six names. She has one left.', 'Sei proiettili. Sei nomi. Gliene resta uno.', 'Make it count.', 'Che sia quello giusto.', [(0.3, 'bell', 0.25, 220)]),
 intro('rocca', 'rocca:comic', 'A knight who cannot take off his armour. Do not ask. He will tell you anyway.', 'Un cavaliere che non riesce a togliersi l\'armatura. Non chiedete. Ve lo racconterà comunque.', 'Seven years. Eleven thousand breadsticks.', 'Sette anni. Undicimila grissini.', [(0.3, 'clash', 0.5)]),
 intro('ancora', 'ancora:sad', 'A fisherman who stopped fishing. Every night, he still casts.', 'Un pescatore che ha smesso di pescare. Ogni notte lancia ancora.', 'The sea owes me one.', 'Il mare me ne deve uno.', [(0, 'wind', 19, 0.4)]),
 intro('vespro', 'vespro:doom', 'A witch older than the tournament itself. Every year, she remembers a little less.', 'Una strega più vecchia del torneo stesso. Ogni anno ricorda un po\' meno.', 'I remember enough to break it.', 'Ricordo abbastanza per romperla.', [(0.3, 'boom', 0.4)]),
 intro('ruggine', 'ruggine:waltz', 'An automaton built to carry one girl. He is still carrying her.', 'Un automa costruito per portare in braccio una bambina. La sta ancora portando.', 'I do not get tired. I get rusty.', 'Non mi stanco. Arrugginisco.', [(0.3, 'hit', 0.5)]),
 dict(id='ombra', min=20, mood='ombra', sfx=[(0.5, 'heart'), (1.6, 'heart'), (2.7, 'heart'), (9.5, 'laugh', 'ombra', 'Ha. Ha ha ha.')],
      lines=[(B, 'And waiting at the top of the ladder... the last one who rang the bell.', 'E ad aspettare in cima alla Scalata... l\'ultimo che ha suonato la Campana.', {'at': 3.5}),
             (B, 'He never left.', 'Non se n\'è mai andato.', {'at': 13.0})]),
 dict(id='finale', min=30, mood='finale', sfx=[(0.3, 'riser', 3), (14, 'bell', 1.0), (22, 'boom', 0.8)],
      lines=[(B, 'Ten fighters. One bell. One thing back.', 'Dieci lottatori. Una campana. Una cosa indietro.', {'at': 3.0}),
             (B, 'Climb, and find out what you are willing to lose to get it.', 'Sali la Scalata, e scopri cosa sei disposto a perdere per riaverla.', {'gap': 1.0}),
             (B, 'wˈɛlkəm tə ðə tˈʊɹnəmənt... ˈasss.', 'Benvenuti in HUSS.', {'at': 19.5, 'ph': True})]),
]
if __name__ == '__main__':
    build('huss', SC, music)
