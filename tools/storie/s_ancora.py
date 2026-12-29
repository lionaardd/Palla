# ANCORA — «Il pescatore e il mare». Acquerello blu.
from build import *
def fx_waves(d, g=1.0):
    n = int(d*SR); t = np.arange(n)/SR; y = onepole_lp(noise(n), 700)*(0.5+0.5*np.sin(t*0.9)**2) + onepole_hp(noise(n), 3000)*0.1*(0.5+0.5*np.sin(t*0.9+1)**2)
    f = np.minimum(1, np.minimum(t/1.5, (d-t)/1.5)); return st2(y*f*0.35*g, 0.02)
def fx_chain(g=1.0, d=2.5):
    n = int(d*SR); y = np.zeros(n)
    for k in range(int(d*9)): i = int(k/9*SR + R.uniform(0, 0.03)*SR); y[i:i+1200] += sum(np.sin(2*np.pi*f*np.arange(1200)/SR) for f in (2100, 3300))*np.exp(-np.arange(1200)/150)*0.2
    return st2(y*g, 0.005)
def fx_gull(g=1.0):
    n = int(0.7*SR); t = np.arange(n)/SR; f = 1800-900*t/0.7; y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/0.7)*0.15; return st2(y*g)
def fx_splash(g=1.0):
    n = int(1.2*SR); t = np.arange(n)/SR; y = onepole_lp(noise(n), 2500)*np.exp(-t*4)*0.8; return st2(y*g, 0.01)
def fx_page(g=1.0):
    n = int(0.6*SR); y = onepole_hp(noise(n), 3000)*np.sin(np.pi*np.arange(n)/n)*0.2; return st2(y*g, 0.01)
SFX.update({'waves': fx_waves, 'chain': fx_chain, 'gull': fx_gull, 'splash': fx_splash, 'page': fx_page})
pno = lambda m, d: v_epiano(m, d, bright=0.6)
def music(mood, dur, k):
    if mood in ('book', 'sad', 'end'):
        def f(T, b):
            prog = [('C', 'M'), ('A', 'm'), ('F', 'M'), ('G', 'M')][b % 4] if mood == 'book' else [('A', 'm'), ('F', 'M'), ('C', 'M'), ('E', 'm')][b % 4]
            ns = chord_notes(pc(prog[0])+57, prog[1])
            T.notes('p', [(s, 3, ns[[0, 1, 2, 1][s//4]]+(12 if s == 8 else 0), 0.6) for s in (0, 4, 8, 12)], pno, bar0=b, gain=0.4)
            T.notes('str', [(0, 16, n-12, 0.5) for n in ns], lambda m, d: v_strings(m, d, a=1.2, r=1.5, cut=1600), bar0=b, gain=0.18 if mood == 'book' else 0.28)
            if mood == 'book' and b % 2: T.notes('cel', [(12, 4, ns[2]+24, 0.5)], lambda m, d: v_bell(m, d), bar0=b, gain=0.12)
        return render_track(loop_track(72 if mood == 'book' else 60, dur, f), {'p': 0.9, 'str': 0.8, 'cel': 0.6}, rev={'size': 1.3, 'damp': 0.4, 'wet': 0.6}, dur=dur)
    if mood == 'storm':
        def f(T, b):
            T.notes('str', [(s, 1, nm(n), 0.6) for s in range(16) for n in (['A2', 'E3'] if b % 2 == 0 else ['F2', 'C3'])], lambda m, d: v_strings(m, d, a=0.01, r=0.05, cut=1400), bar0=b, gain=0.12)
            T.drums(b, 1, {'tk': 'x.......x..x....'}, kit(0), gains={'tk': 0.9})
        return render_track(loop_track(80, dur, f), {'str': 0.9, 'drums': 0.9}, dur=dur)
    if mood == 'fight':
        def f(T, b):
            T.drums(b, 1, {'k': 'x.....x.x.......', 's': '....x.......x...', 'tk': 'x.......x.......'}, kit(0), gains={'tk': 0.6})
            T.notes('str', [(0, 16, nm(n), 0.6) for n in ['A2', 'E3', 'C4']], lambda m, d: v_strings(m, d, a=0.3, cut=2000), bar0=b, gain=0.3)
        return render_track(loop_track(96, dur, f), {'drums': 0.9, 'str': 0.8}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='book', min=12, mood='book', lead=2.6, sfx=[(0.5, 'page')],
      lines=[('ancora', 'Once upon a time there was a fisherman who loved the sea. And a boy who loved the fisherman.', 'C\'era una volta un pescatore che amava il mare. E un bambino che amava il pescatore.')]),
 dict(id='boat', min=17, mood='book', sfx=[(0, 'waves', 17, 0.6), (3, 'gull'), (9, 'gull', 0.7)],
      lines=[('ancora', 'The boat was called Santa Lucia. The boy\'s name was Marco.', 'La barca si chiamava Santa Lucia. Il bambino si chiamava Marco.'),
             ('ancora', 'He laughed at the front of the boat, in his yellow raincoat. And the seagulls laughed with him.', 'Rideva a prua, col suo impermeabile giallo. E i gabbiani ridevano con lui.', {'gap': 0.9})]),
 dict(id='storm', min=18, mood='storm', sfx=[(0, 'rain', 18, 1.2), (0, 'waves', 18, 1.4), (6, 'boom', 0.6), (9.5, 'chain'), (13, 'crack' if False else 'thud'), (13.5, 'splash')],
      lines=[('ancora', 'One autumn night, the sea changed its mind.', 'Una notte d\'autunno, il mare cambiò idea.'),
             ('ancora', 'I tied myself to the anchor chain to hold her still. The chain held. The boat did not.', 'Mi legai alla catena dell\'ancora per tenerla ferma. La catena resse. La barca no.', {'gap': 2.0})]),
 dict(id='beach', min=14, mood='sad', sfx=[(0, 'waves', 14, 0.4), (10, 'page')],
      lines=[('ancora', 'I woke up on the beach, still tied to the anchor. Alone.', 'Mi svegliai sulla spiaggia, ancora legato all\'ancora. Da solo.', {'at': 2.0})]),
 dict(id='nights', min=19, mood='sad', sfx=[(0, 'waves', 19, 0.5), (2.5, 'splash', 0.6), (3.5, 'chain', 0.6, 2.5), (8.5, 'splash', 0.5), (9.5, 'chain', 0.5, 2.5)],
      lines=[('ancora', 'Every night I go to the end of the pier. I cast the anchor. I pull it back. Slowly. Like fishing.', 'Ogni notte vado in fondo al molo. Lancio l\'ancora. La ritiro su. Piano. Come se pescassi.'),
             ('ancora', 'Every night, the sea says no.', 'Ogni notte il mare dice di no.', {'gap': 1.4})]),
 dict(id='fight', min=13, mood='fight', sfx=[(2, 'hit'), (3.5, 'chain', 0.6, 1.0), (5, 'hit'), (7, 'thud'), (9, 'hit')],
      lines=[('ancora', 'Then I heard about a bell. And I stopped fishing.', 'Poi ho sentito parlare di una campana. E ho smesso di pescare.', {'at': 1.0})]),
 dict(id='haruka', min=17, mood='sad', sfx=[(13.5, 'bell', 0.7)],
      lines=[('haruka', 'What comes back, comes back changed.', 'Quello che torna, torna cambiato.', {'at': 2.5}),
             ('ancora', 'Then let him come back changed.', 'Allora che torni cambiato.', {'gap': 1.6})]),
 dict(id='wave', min=19, mood='end', sfx=[(0, 'waves', 19, 0.8), (13.6, 'splash', 0.8)],
      lines=[('marco', 'Papa.', 'Papà.', {'at': 14.2, 'g': 0.8})]),
 dict(id='last', min=16, mood='end', sfx=[(0, 'waves', 16, 0.5), (13.5, 'page')],
      lines=[('ancora', 'And every night, the sea comes back. Just for a moment.', 'E ogni notte il mare torna. Solo per un momento.', {'at': 3.0})]),
]
if __name__ == '__main__':
    build('ancora', SC, music)
