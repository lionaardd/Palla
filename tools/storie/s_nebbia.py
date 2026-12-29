# NEBBIA — «Lettere a una figlia di fumo». Teatro delle ombre.
from build import *
def fx_paper(g=1.0):
    n = int(0.5*SR); y = onepole_hp(noise(n), 2500)*np.exp(-np.arange(n)/(0.12*SR)); return st2(y*0.15*g, 0.01)
SFX.update({'paper': fx_paper})
koto = lambda m, d: v_pluck(m, d, damp=0.997, bright=0.6, seed=5)
flute = lambda m, d: v_square(m, d, pw=0.5, vib=0.22, a=0.12, r=0.4, cut=1600)
pad = lambda m, d: v_strings(m, d, a=1.5, r=2.0, cut=1500)
def music(mood, dur, k):
    rr = np.random.default_rng(30+k)
    if mood in ('lantern', 'flute', 'rain'):
        bpm = 60
        mel = ['E5:6 D5:2 B4:8', 'A4:4 B4:4 D5:8', 'E5:4 G5:4 E5:4 D5:4', 'B4:12 -:4']
        def f(T, b):
            ch = [['E2', 'B2', 'G3'], ['C2', 'G2', 'E3'], ['A1', 'E2', 'C3'], ['B1', 'F#2', 'D3']][b % 4]
            T.notes('pad', [(0, 16, nm(n), 0.5) for n in ch], pad, bar0=b, gain=0.35 if mood != 'rain' else 0.45)
            for s in (0, 6, 11):
                T.notes('koto', [(s, 4, nm(['E4', 'G4', 'A4', 'B4', 'D5', 'E5'][rr.integers(0, 6)]), 0.7)], koto, bar0=b, gain=0.35)
            if mood in ('flute', 'rain') and b >= 1: T.notes('fl', parse(mel[b % 4]), flute, bar0=b, gain=0.3)
            if mood == 'rain': T.notes('pno', [(0, 8, nm(ch[2])+12, 0.6), (8, 8, nm(ch[1])+24, 0.5)], lambda m, d: v_epiano(m, d), bar0=b, gain=0.25)
        return render_track(loop_track(bpm, dur, f), {'pad': 0.8, 'koto': 0.8, 'fl': 0.9, 'pno': 0.8}, rev={'size': 1.4, 'damp': 0.3, 'wet': 0.7}, dur=dur)
    if mood == 'fight':
        def f(T, b):
            T.drums(b, 1, {'tk': 'x...x.x...x.x...'}, kit(0), gains={'tk': 0.7})
            T.notes('pad', [(0, 16, nm(n), 0.5) for n in ['E2', 'B2']], pad, bar0=b, gain=0.4)
            T.notes('koto', [(s, 1, nm(['E3', 'G3', 'B3', 'E4'][s % 4]), 0.6) for s in range(0, 16, 2)], koto, bar0=b, gain=0.3)
        return render_track(loop_track(90, dur, f), {'drums': 0.8, 'pad': 0.8, 'koto': 0.8}, dur=dur)
    return np.zeros((2, int(dur*SR)))
SC = [
 dict(id='lantern', min=12, mood='lantern', lead=3.2, sfx=[(0.6, 'paper'), (1.5, 'paper')],
      lines=[('haruka', 'My little cloud. If you are reading this, I did not make it to spring.', 'Mia piccola nuvola. Se stai leggendo, non sono arrivata alla primavera.')]),
 dict(id='mountain', min=18, mood='flute', sfx=[(0, 'wind', 18, 0.7)],
      lines=[('haruka', 'You were nine. You had a straw hat that was too big, and you never waited for me on the path.', 'Avevi nove anni. Avevi un cappello di paglia troppo grande, e sul sentiero non mi aspettavi mai.'),
             ('haruka', 'The fog came down in a minute. Your hat came back on its own.', 'La nebbia scese in un minuto. Il tuo cappello tornò da solo.', {'gap': 1.4})]),
 dict(id='huss', min=15, mood='fight', sfx=[(9.5, 'bell', 0.6)],
      lines=[('haruka', 'So I fought. I won. I rang the bell, and I asked for my daughter.', 'Così ho combattuto. Ho vinto. Ho suonato la Campana, e ho chiesto mia figlia.', {'at': 1.5})]),
 dict(id='ret', min=18, mood='lantern',
      lines=[('haruka', 'The bell gave you back. Changed. No face. No voice. Cold as morning.', 'La Campana ti ridiede. Cambiata. Niente viso. Niente voce. Fredda come il mattino.', {'at': 2.0}),
             ('haruka', 'I held you every night. You just never felt it.', 'Ti ho abbracciata ogni notte. Solo che tu non lo sentivi.', {'gap': 1.6})]),
 dict(id='years', min=18, mood='flute', sfx=[(3, 'whoosh'), (6, 'whoosh'), (9, 'whoosh')],
      lines=[('haruka', 'So I taught you the only thing you were born perfect for. To disappear. To come back where no one is looking.', 'Così ti ho insegnato l\'unica cosa per cui eri nata perfetta. Sparire. Tornare dove nessuno guarda.'),
             ('haruka', 'You laughed like paper in the wind.', 'Ridevi come carta al vento.', {'gap': 1.2})]),
 dict(id='old', min=16, mood='lantern', sfx=[(0.5, 'paper')],
      lines=[('haruka', 'Do not ring the bell for me, little cloud. Ring it for you.', 'Non suonare la Campana per me, piccola nuvola. Suonala per te.', {'at': 4.0})]),
 dict(id='win', min=12, mood='fight', sfx=[(8.0, 'bell', 0.7)]),
 dict(id='solid', min=15, mood='rain', sfx=[(0, 'rain', 15, 1.0)]),
 dict(id='grave', min=15, mood='rain', sfx=[(0, 'rain', 15, 0.8)],
      lines=[('nebbia', 'Mamma.', 'Mamma.', {'at': 8.0})]),
 dict(id='fade', min=14, mood='lantern', sfx=[(0, 'wind', 14, 0.5), (8, 'paper')]),
]
if __name__ == '__main__':
    build('nebbia', SC, music)
