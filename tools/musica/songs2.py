from songs import *

def tri_hats(): pass

# =================================================================
# MOLO AL TRAMONTO — la minore dorico, 116 bpm, funk da picchiaduro
# =================================================================
def s_molo():
    T = Track(116, 32, swing=0.1); K = kit(0)
    A = [('A', 'm7'), ('D', '7'), ('A', 'm7'), ('D', '7'), ('A', 'm7'), ('D', '7'), ('F', 'M7'), ('E', '7')]
    B = [('F', 'M7'), ('E', 'm7'), ('D', 'm7'), ('E', '7'), ('F', 'M7'), ('G', 'M'), ('A', 'm7'), ('E', '7')]
    slap = lambda m, d: v_fm_bass(m, d, idx0=5.0, dec=0.07)
    rA = ['x..o..x.5.x.o.7.', 'x..o..x.x.5.o..x']
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): bass(T, 'bass', b0, pr, rA, slap, octv=1, gain=0.75)
    ep = lambda m, d: v_epiano(m, d)
    # accordi a colpetti in levare
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)):
        for b, (rt, kd) in enumerate(pr):
            ns = chord_notes(pc(rt) + 60, kd)
            seq = [(st, 2, n, 1.0) for st in (2, 6, 11, 14) for n in ns]
            T.notes('keys', seq, ep, bar0=b0 + b, gain=0.32)
    dr = {'k': ['x.....x...x.....', 'x.....x...x..x..'], 'c': '....x.......x...', 'h': 'x.xox.xox.xox.xo', 'oh': '..............x.'}
    T.drums(0, 8, {'k': 'x.....x...x.....', 'h': 'x.xox.xox.xox.xo', 'r': '....x.......x...'}, K, gains={'h': 0.5, 'r': 0.6})
    T.drums(8, 24, dr, K, gains={'h': 0.5, 'oh': 0.4, 'c': 0.75})
    T.drums(8, 24, {'s': '....x.......x...'}, K, gains={'s': 0.45})
    for b in (8, 16, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.6})
    T.drums(15, 1, {'t1': '........x.x.....', 't2': '..........x.x...', 't3': '............x.xx'}, K, gains={'t1': 0.7, 't2': 0.7, 't3': 0.7})
    T.drums(31, 1, {'s': '........ooxx.xxx'}, K, gains={'s': 0.6})
    br = lambda m, d: v_brass(m, d, cut=1200, env=3200)
    stab = parse('-:6 A4+C5+E5:2 -:6 A4+C5+E5:1 A4+D5+F#5:1 -:16 -:6 A4+C5+E5:2 -:4 G4+B4+D5:2 A4+C5+E5:2 -:16')
    T.notes('brass', stab, br, bar0=8, gain=0.3); T.notes('brass', stab, br, bar0=24, gain=0.3)
    lead = lambda m, d: v_supersaw(m, d, voices=5, det=0.1, a=0.01, d=0.25, s=0.7, r=0.25, cut=2400, cutenv=3000, edec=0.12, vib=0.15, seed=6)
    mel = parse('E5:2 G5:2 A5:3 G5:1 A5:2 C6:2 B5:2 A5:2 | G5:2 A5:2 F#5:4 D5:4 -:4 | E5:2 G5:2 A5:3 C6:1 D6:2 C6:2 A5:4 | G5:2 E5:2 F#5:2 G5:2 A5:8 |'
                ' C6:4 B5:2 A5:2 G5:4 E5:4 | F#5:2 G5:2 A5:4 B5:4 G#5:4 | A5:3 B5:1 C6:2 E6:2 D6:4 C6:2 B5:2 | A5:8 G#5:4 B5:4'.replace('|', ''))
    T.notes('lead', mel, lead, bar0=8, gain=0.42)
    mel2 = parse('A5:4 G5:2 F5:2 E5:4 C5:4 | B4:2 C5:2 D5:2 E5:2 G5:4 E5:4 | F5:4 E5:2 D5:2 C5:4 A4:4 | B4:4 G#4:4 B4:4 E5:4 |'
                 ' A5:4 G5:2 F5:2 E5:4 C5:4 | D5:2 E5:2 G5:4 B5:8 | C6:3 B5:1 A5:2 G5:2 E5:4 C5:4 | B4:4 E5:4 G#5:8'.replace('|', ''))
    T.notes('lead', mel2, lambda m, d: v_square(m, d, pw=0.35, vib=0.12, cut=3500), bar0=16, gain=0.32)
    T.notes('lead', mel, lead, bar0=24, gain=0.45)
    mix = mixdown(T, {'drums': 0.85, 'bass': 0.7, 'keys': 0.85, 'brass': 0.8, 'lead': 1.0},
                  sc_buses=('keys',), sc=0.25,
                  rev={'size': 0.95, 'damp': 0.4, 'wet': 0.7}, rev_buses={'keys': 0.3, 'lead': 0.3, 'brass': 0.25, 'drums': 0.07},
                  dly={'t': T.spb * 0.5, 'fb': 0.3, 'mix': 0.3}, dly_buses={'lead': 0.3, 'keys': 0.15})
    return T, master(T, mix)

# =================================================================
# FONDERIA — fa minore, 128 bpm, techno industriale
# =================================================================
def s_fonderia():
    T = Track(128, 32); K = kit(1)
    K['m2'] = (i_metal(130, 0.4), -0.4); K['m3'] = (i_metal(260, 0.25), 0.5)
    R = [('F', '5'), ('F', '5'), ('Ab', '5'), ('Bb', '5'), ('F', '5'), ('F', '5'), ('Db', '5'), ('C', '5')]
    rb = lambda m, d: v_reese(m, d, cut=700, drive=2.6)
    bass(T, 'bass', 0, R, 'x.xx.x.xx.x.x.xx', rb, octv=1, gain=0.6)
    bass(T, 'bass', 8, R, 'x.xx.x.xx.x.x.xx', rb, octv=1, gain=0.65)
    bass(T, 'bass', 16, R, ['x-------x-------'], lambda m, d: v_reese(m, d, cut=420, drive=2), octv=1, gain=0.7)
    bass(T, 'bass', 24, R, 'x.xx.x.xx.x.x.xx', rb, octv=1, gain=0.65)
    dr = {'k': 'x...x...x...x...', 'h': '..x...x...x...x.', 'c': '....x.......x...', 'm2': '......x.......x.', 'm3': ['...x............', '.......x....x...']}
    T.drums(0, 4, {'k': 'x...x...x...x...', 'm2': '......x.......x.'}, K, gains={'k': 0.9, 'm2': 0.5})
    T.drums(4, 12, dr, K, gains={'k': 0.9, 'h': 0.6, 'c': 0.5, 'm2': 0.45, 'm3': 0.35})
    T.drums(16, 4, {'tk': 'x.......x.....x.', 'm2': '....x.......x...'}, K, gains={'tk': 0.6, 'm2': 0.4})
    T.drums(20, 4, {'k': ['x...x...x...x...', 'x...x...x...x...', 'x.x.x.x.x.x.x.x.', 'xxxxxxxxxxxxxxxx'], 's': ['................', '....x.......x...', 'x...x...x...x...', 'x.x.x.xxxxxxxxxx'], 'tk': 'x.......x.......'}, K, gains={'k': 0.8, 's': 0.6, 'tk': 0.5})
    T.drums(24, 8, dict(dr, oh='..x...x...x...x.', sh='xxxxxxxxxxxxxxxx'), K, gains={'k': 0.9, 'h': 0.6, 'oh': 0.4, 'sh': 0.3, 'c': 0.55, 'm2': 0.45, 'm3': 0.4})
    for b in (4, 16, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.7})
    pw = lambda m, d: v_powerchord(m, d, drive=5, cut=2600)
    riff = [(0, 3, 'F2'), (3, 3, 'F2'), (6, 2, 'Ab2'), (8, 3, 'F2'), (11, 3, 'C3'), (14, 2, 'B2')]
    for b0 in (8, 10, 12, 14, 24, 26, 28, 30):
        T.notes('gtr', [(s, d, nm(n), 1.0) for s, d, n in riff], pw, bar0=b0, gain=0.5)
        T.notes('gtr', [(s, d, nm(n) + (3 if n == 'F2' else 0), 1.0) for s, d, n in riff], pw, bar0=b0 + 1, gain=0.5)
    br = lambda m, d: v_brass(m, d, cut=600, env=2200, a=0.06)
    mot = parse('F4:8 Ab4:4 G4:4 F4:6 Eb4:2 C4:8 | Db4:8 C4:4 Bb3:4 C4:16'.replace('|', ''))
    T.notes('brass', mot, br, bar0=16, gain=0.5); T.notes('brass', [(s, d, m + 12, v) for s, d, m, v in mot], br, bar0=24, gain=0.35)
    chords_at(T, 'pad', 16, [('F', 'm'), ('F', 'm'), ('Db', 'M'), ('C', 'M')] * 2, lambda m, d: v_choir(m, d, vowel='o'), octv=3, gain=0.45)
    riser(T, 'fx', 22, 2, 0.35); riser(T, 'fx', 2, 2, 0.25)
    mix = mixdown(T, {'drums': 0.95, 'bass': 0.55, 'gtr': 0.7, 'brass': 0.8, 'pad': 0.8, 'fx': 0.8},
                  sc_buses=('bass', 'gtr', 'pad'), sc=0.5,
                  rev={'size': 1.3, 'damp': 0.5, 'wet': 0.7}, rev_buses={'drums': 0.12, 'brass': 0.4, 'pad': 0.5},
                  dly={'t': T.spb * 0.75, 'fb': 0.35, 'mix': 0.25}, dly_buses={'drums': 0.05})
    return T, master(T, mix, sat=1.3)

# =================================================================
# VETTA INNEVATA — si minore, 150 bpm, epica con archi e taiko
# =================================================================
def s_vetta():
    T = Track(150, 32); K = kit(0)
    A = [('B', 'm'), ('G', 'M'), ('D', 'M'), ('A', 'M'), ('B', 'm'), ('G', 'M'), ('E', 'm'), ('F#', 'M')]
    B = [('E', 'm'), ('G', 'M'), ('A', 'M'), ('F#', 'M'), ('E', 'm'), ('G', 'M'), ('A', 'M'), ('F#', '7')]
    ost = lambda m, d: v_supersaw(m, d, voices=4, det=0.08, a=0.004, d=0.12, s=0.5, r=0.08, cut=2600, cutenv=1500, edec=0.08, seed=5)
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)):
        arp(T, 'ost', b0, pr, ost, pat='0102010201020102', rate=1, octv=3, gain=0.3)
    sb = lambda m, d: v_saw_bass(m, d, cut=200, env=600, edec=0.2, drive=1.3, sub=0.9)
    for b0, pr in ((8, A), (16, B), (24, A)): bass(T, 'bass', b0, pr, 'x-----x-x-----x-', sb, octv=1, gain=0.65)
    T.drums(0, 8, {'tk': ['x.......x.......', 'x.......x...x.x.']}, K, gains={'tk': 0.7})
    T.drums(8, 24, {'tk': ['x.....x...x.....', 'x.....x...x..x.x'], 'k': 'x.......x.......', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.'}, K, gains={'tk': 0.6, 'k': 0.7, 's': 0.75, 'h': 0.35})
    T.drums(16, 8, {'t1': ['................', '................', '................', '............xxxx'] * 2}, K, gains={'t1': 0.6})
    for b in (8, 16, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.75})
    T.drums(31, 1, {'tk': 'x.x.x.x.xxxxxxxx'}, K, gains={'tk': 0.5})
    st = lambda m, d: v_strings(m, d, a=0.15, r=0.6, cut=3600)
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): chords_at(T, 'str', b0, pr, st, octv=3, gain=0.45)
    chords_at(T, 'pad', 16, B, lambda m, d: v_choir(m, d, a=0.3), octv=4, gain=0.45)
    br = lambda m, d: v_brass(m, d, cut=1000, env=3000, a=0.04)
    mel = parse('F#5:6 E5:2 D5:4 B4:4 | D5:6 E5:2 F#5:8 | A5:6 G5:2 F#5:4 E5:4 | E5:12 C#5:4 | F#5:6 E5:2 D5:4 B4:4 | D5:4 E5:4 G5:8 | F#5:6 E5:2 D5:4 E5:4 | F#5:16'.replace('|', ''))
    T.notes('lead', mel, br, bar0=8, gain=0.4)
    T.notes('lead', [(s, d, m - 12, v) for s, d, m, v in mel], br, bar0=8, gain=0.25)
    mel2 = parse('B5:4 A5:4 G5:4 E5:4 | D5:8 G5:8 | A5:4 B5:4 C#6:4 E6:4 | C#6:16 | B5:4 A5:4 G5:4 E5:4 | D5:8 G5:8 | A5:4 G5:4 F#5:4 E5:4 | F#5:8 A#5:8'.replace('|', ''))
    T.notes('lead', mel2, lambda m, d: v_supersaw(m, d, voices=7, det=0.14, a=0.02, s=0.85, r=0.4, cut=4200, vib=0.1, seed=8), bar0=16, gain=0.42)
    T.notes('lead', mel, br, bar0=24, gain=0.45); T.notes('lead', [(s, d, m + 12, v) for s, d, m, v in mel], lambda m, d: v_bell(m, d), bar0=24, gain=0.22)
    riser(T, 'fx', 6, 2, 0.25)
    mix = mixdown(T, {'drums': 0.85, 'bass': 0.6, 'ost': 0.8, 'str': 0.8, 'pad': 0.75, 'lead': 1.0, 'fx': 0.8},
                  sc_buses=('ost',), sc=0.2,
                  rev={'size': 1.4, 'damp': 0.3, 'wet': 0.9, 'pre': 0.02}, rev_buses={'drums': 0.15, 'str': 0.5, 'pad': 0.6, 'lead': 0.45, 'ost': 0.2})
    return T, master(T, mix)

# =================================================================
# GRUGLIASCO / STRADA DEL MOLINO — la minore/do maggiore, 122 bpm, italo-disco
# =================================================================
def s_italo():
    T = Track(122, 32); K = kit(0)
    A = [('A', 'm'), ('F', 'M'), ('C', 'M'), ('G', 'M'), ('A', 'm'), ('F', 'M'), ('C', 'M'), ('E', 'M')]
    B = [('F', 'M'), ('G', 'M'), ('E', 'm'), ('A', 'm'), ('D', 'm'), ('G', 'M'), ('C', 'M'), ('E', 'M')]
    ob = lambda m, d: v_saw_bass(m, d, cut=500, env=2000, edec=0.06, res=1.1, drive=1.5, sub=0.5)
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): bass(T, 'bass', b0, pr, 'xoxoxoxoxoxoxoxo', ob, octv=1, gain=0.5)
    T.drums(0, 32, {'k': 'x...x...x...x...', 'oh': '..x...x...x...x.'}, K, gains={'k': 0.8, 'oh': 0.45})
    T.drums(8, 24, {'c': '....x.......x...', 'sh': 'xxxxxxxxxxxxxxxx'}, K, gains={'c': 0.6, 'sh': 0.3})
    T.drums(16, 8, {'t1': ['................'] * 3 + ['........x.x.xxxx']}, K, gains={'t1': 0.5})
    for b in (8, 16, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.6})
    pad = lambda m, d: v_supersaw(m, d, voices=6, det=0.16, a=0.01, d=0.25, s=0.55, r=0.2, cut=3800, seed=4)
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)):
        for b, (rt, kd) in enumerate(pr):
            ns = chord_notes(pc(rt) + 60, kd); ns = [n - 12 if n > 70 else n for n in ns]
            T.notes('chords', [(st, 3, n, 1.0) for st in (0, 6, 12) for n in ns], pad, bar0=b0 + b, gain=0.3)
    pl = lambda m, d: v_pluck_synth(m, d, cut=900, env=5000, edec=0.05, wave='sq')
    for b0, pr in ((8, A), (24, A)): arp(T, 'arp', b0, pr, pl, pat='0120', rate=1, octv=5, gain=0.18)
    lead = lambda m, d: v_supersaw(m, d, voices=5, det=0.1, a=0.005, d=0.2, s=0.8, r=0.2, cut=4500, vib=0.12, seed=12)
    mel = parse('E5:2 A5:2 C6:2 B5:2 A5:4 E5:4 | F5:2 A5:2 C6:2 B5:2 A5:4 F5:4 | G5:2 C6:2 E6:2 D6:2 C6:4 G5:4 | B5:4 A5:2 G5:2 B5:8 |'
                ' E5:2 A5:2 C6:2 B5:2 A5:4 E5:4 | F5:2 A5:2 C6:2 D6:2 E6:4 C6:4 | G5:2 E6:2 D6:2 C6:2 B5:4 G5:4 | G#5:8 B5:8'.replace('|', ''))
    T.notes('lead', mel, lead, bar0=8, gain=0.4)
    T.notes('lead', [(s, d, m - 12, v) for s, d, m, v in mel], lambda m, d: v_square(m, d, pw=0.25, vib=0.08), bar0=24, gain=0.2)
    T.notes('lead', mel, lead, bar0=24, gain=0.42)
    arp(T, 'bell', 16, B, lambda m, d: v_bell(m, d, ratio=2.0, dec=0.8), pat='0121', rate=2, octv=5, gain=0.12)
    mel3 = parse('C6:4 B5:2 A5:2 G5:4 E5:4 | D5:2 E5:2 G5:4 B5:8 | B5:4 A5:2 G5:2 E5:4 C5:4 | E5:4 A5:4 C6:8 | A5:4 G5:2 F5:2 E5:4 D5:4 | B4:2 D5:2 G5:4 B5:8 | C6:4 B5:2 A5:2 G5:4 E5:4 | G#5:8 B5:8'.replace('|', ''))
    T.notes('lead', mel3, lambda m, d: v_square(m, d, pw=0.4, vib=0.12, cut=4000), bar0=16, gain=0.3)
    mix = mixdown(T, {'drums': 0.85, 'bass': 0.6, 'chords': 0.8, 'arp': 0.8, 'lead': 1.0, 'bell': 0.8},
                  sc_buses=('chords', 'bass', 'arp'), sc=0.4,
                  rev={'size': 1.05, 'damp': 0.35, 'wet': 0.7}, rev_buses={'chords': 0.3, 'lead': 0.35, 'bell': 0.4, 'drums': 0.05},
                  dly={'t': T.spb * 0.75, 'fb': 0.35, 'mix': 0.3}, dly_buses={'lead': 0.3, 'arp': 0.4})
    return T, master(T, mix)

# =================================================================
# GIOIELLERIA — mi minore, 112 bpm swing, colpo grosso alla spia
# =================================================================
def s_gioielleria():
    T = Track(112, 32, swing=0.16); K = kit(0)
    A = [('E', 'm9'), ('E', 'm9'), ('C', 'M7'), ('B', '7'), ('E', 'm9'), ('E', 'm9'), ('A', 'm7'), ('B', '7')]
    B = [('A', 'm7'), ('D', '7'), ('G', 'M7'), ('C', 'M7'), ('F#', 'm7'), ('B', '7'), ('E', 'm9'), ('B', '7')]
    pb = lambda m, d: v_pluck(m, d, damp=0.994, bright=0.35, seed=2)
    walk = ['x...o...5...7...', 'x...5...o...3...']
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): bass(T, 'bass', b0, pr, walk, pb, octv=1, gain=1.0)
    T.drums(0, 32, {'h': 'x..x..x..x..x..x', 'r': ['....x.......x...', '....x.....x.x...']}, K, gains={'h': 0.35, 'r': 0.5})
    T.drums(8, 24, {'k': ['x.........x.....', 'x......x..x.....'], 's': '....o.......o...', 'oh': '..............x.'}, K, gains={'k': 0.7, 's': 0.4, 'oh': 0.3})
    T.drums(16, 8, {'sh': '.x.x.x.x.x.x.x.x'}, K, gains={'sh': 0.35})
    ep = lambda m, d: v_epiano(m, d, bright=0.8)
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)):
        for b, (rt, kd) in enumerate(pr):
            ns = chord_notes(pc(rt) + 52, kd); ns = [n + 12 if n < 52 else n for n in ns]
            T.notes('keys', [(st, d, n, 1.0) for st, d in ((0, 3), (7, 5)) for n in ns], ep, bar0=b0 + b, gain=0.26)
    gt = lambda m, d: v_pluck(m, d, damp=0.998, bright=0.8, seed=5)
    surf = parse('E4:2 G4:2 B4:2 Bb4:2 A4:4 G4:2 E4:2 | -:16 | E4:2 G4:2 B4:2 D5:2 C5:4 B4:2 A4:2 | B4:8 F#4:4 D#4:4 |'
                 ' E4:2 G4:2 B4:2 Bb4:2 A4:4 G4:2 E4:2 | -:8 E5:2 D5:2 B4:4 | C5:2 B4:2 A4:2 G4:2 F#4:4 A4:4 | B4:16'.replace('|', ''))
    T.notes('gtr', surf, gt, bar0=8, gain=0.7); T.notes('gtr', surf, gt, bar0=24, gain=0.7)
    vib = lambda m, d: v_bell(m, d, ratio=4.0, dec=0.9)
    vm = parse('A5:4 C6:2 E6:2 G6:4 F#6:4 | F#6:6 E6:2 D6:4 C6:4 | B5:4 D6:2 F#6:2 A6:4 G6:4 | E6:12 -:4 | A5:4 C6:2 E6:2 A6:4 G6:4 | F#6:4 E6:2 D#6:2 F#6:8 | G6:4 F#6:2 E6:2 B5:4 G5:4 | F#5:8 D#6:8'.replace('|', ''))
    T.notes('vib', vm, vib, bar0=16, gain=0.35)
    br = lambda m, d: v_brass(m, d, cut=700, env=2200)
    T.notes('brass', parse('-:12 E4+G4+B4:1 -:1 E4+G4+B4:2 | -:16 | -:12 E4+G4+B4:1 -:1 C4+E4+G4:2 | -:4 B3+D#4+A4:4 -:8'.replace('|', '')), br, bar0=8, gain=0.25)
    T.notes('brass', parse('-:12 E4+G4+B4:1 -:1 E4+G4+B4:2 | -:16 | -:12 E4+G4+B4:1 -:1 C4+E4+G4:2 | -:4 B3+D#4+A4:4 -:8'.replace('|', '')), br, bar0=24, gain=0.25)
    mix = mixdown(T, {'drums': 0.8, 'bass': 0.9, 'keys': 0.85, 'gtr': 0.8, 'vib': 0.9, 'brass': 0.8},
                  rev={'size': 1.0, 'damp': 0.45, 'wet': 0.8, 'pre': 0.015}, rev_buses={'keys': 0.3, 'gtr': 0.45, 'vib': 0.4, 'brass': 0.3, 'drums': 0.1},
                  dly={'t': T.spb * 0.75, 'fb': 0.45, 'mix': 0.35, 'pingpong': True}, dly_buses={'gtr': 0.5, 'vib': 0.25})
    return T, master(T, mix, target_rms=-14)

# =================================================================
# VICOLO DI TOKYO — re bemolle, 108 bpm, city pop notturno
# =================================================================
def s_tokyo():
    T = Track(108, 32); K = kit(0)
    K['sg'] = i_snare(tone=200, ndec=0.12, nmix=0.8, bright=4200)
    A = [('Db', 'M7'), ('C', '7'), ('F', 'm7'), ('F', 'm7'), ('Bb', 'm7'), ('Eb', '7'), ('Ab', 'M7'), ('C', '7')]
    B = [('Gb', 'M7'), ('F', 'm7'), ('Eb', 'm7'), ('Ab', '7'), ('Db', 'M7'), ('Bb', 'm7'), ('Eb', 'm7'), ('C', '7')]
    slap = lambda m, d: v_fm_bass(m, d, idx0=3.5, dec=0.06)
    rh = ['x..x..x.o.x..5..', 'x..x..o.x...o.x.']
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): bass(T, 'bass', b0, pr, rh, slap, octv=1, gain=0.7)
    ep = lambda m, d: v_epiano(m, d, bright=1.1)
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): chords_at(T, 'keys', b0, pr, ep, octv=4, gain=0.55, beats=4)
    for b0, pr in ((8, A), (24, A)):
        for b, (rt, kd) in enumerate(pr):
            ns = chord_notes(pc(rt) + 60, kd)
            T.notes('keys', [(st, 1, n, 0.8) for st in (6, 10, 14) for n in ns], ep, bar0=b0 + b, gain=0.18)
    T.drums(0, 32, {'k': ['x......x..x.....', 'x......x..x..x..'], 'h': 'x.x.x.x.x.x.x.x.', 'sg': '....x.......x...'}, K, gains={'k': 0.75, 'h': 0.4, 'sg': 0.85})
    T.drums(8, 24, {'sh': '..x...x...x...x.', 'oh': ['................', '..............x.']}, K, gains={'sh': 0.4, 'oh': 0.35})
    for b in (8, 16, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.55})
    T.drums(15, 1, {'t1': '........x.x.....', 't2': '..........x.x...', 't3': '............xx.x'}, K, gains={'t1': 0.6, 't2': 0.6, 't3': 0.6})
    bell = lambda m, d: v_bell(m, d, ratio=3.0, dec=1.0)
    hook = parse('F5:2 Ab5:2 C6:3 Bb5:1 Ab5:2 F5:2 Eb5:4 | E5:2 G5:2 Bb5:4 C6:8 | Ab5:2 G5:2 F5:4 C5:4 Eb5:4 | F5:12 -:4 |'
                 ' Db6:2 C6:2 Bb5:3 Ab5:1 F5:4 Ab5:4 | G5:2 Ab5:2 Bb5:4 Eb6:8 | C6:3 Db6:1 C6:2 Ab5:2 Eb5:4 F5:4 | G5:8 E5:8'.replace('|', ''))
    T.notes('lead', hook, lambda m, d: v_square(m, d, pw=0.45, vib=0.18, a=0.02, cut=3000), bar0=8, gain=0.4)
    T.notes('bell', [(s, d, m + 12, v) for s, d, m, v in hook], bell, bar0=8, gain=0.16)
    sax = lambda m, d: v_brass(m, d, cut=1400, env=2400, a=0.04)
    T.notes('lead', parse('Db5:4 F5:4 Ab5:6 Gb5:2 | F5:4 Eb5:4 C5:8 | Bb4:4 Db5:4 Gb5:6 F5:2 | Eb5:16 | F5:4 Ab5:4 Db6:6 C6:2 | Bb5:4 Ab5:4 F5:8 | Gb5:4 F5:2 Eb5:2 Db5:4 Bb4:4 | C5:8 E5:8'.replace('|', '')), sax, bar0=16, gain=0.45)
    T.notes('lead', hook, lambda m, d: v_supersaw(m, d, voices=5, det=0.08, a=0.02, s=0.8, r=0.3, cut=3600, vib=0.15, seed=14), bar0=24, gain=0.4)
    mix = mixdown(T, {'drums': 0.85, 'bass': 0.7, 'keys': 0.85, 'lead': 1.0, 'bell': 0.8},
                  sc_buses=('keys',), sc=0.15,
                  rev={'size': 1.2, 'damp': 0.3, 'wet': 0.9, 'pre': 0.02}, rev_buses={'drums': 0.2, 'keys': 0.35, 'lead': 0.4, 'bell': 0.5},
                  dly={'t': T.spb * 0.75, 'fb': 0.35, 'mix': 0.3}, dly_buses={'lead': 0.3, 'bell': 0.4})
    return T, master(T, mix)

# =================================================================
# METROPOLITANA — sol minore, 172 bpm, drum and bass
# =================================================================
def s_metro():
    T = Track(172, 40); K = kit(1)
    K['s2'] = i_snare(tone=230, ndec=0.13, nmix=0.65, bright=6000)
    A = [('G', 'm'), ('G', 'm'), ('Eb', 'M'), ('Eb', 'M'), ('C', 'm'), ('C', 'm'), ('D', 'M'), ('D', 'M')]
    rb = lambda m, d: v_reese(m, d, cut=800, drive=2.4)
    for b0 in (8, 16, 32): bass(T, 'bass', b0, A, ['x-------x--x-o--', 'x--------x-x-x--'], rb, octv=1, gain=0.6)
    bass(T, 'bass', 24, A, 'x---------------', v_sub, octv=1, gain=0.7)
    brk = {'k': ['x.........x.....', 'x.........x..x..', 'x.x.......x.....', 'x.........x....x'],
           's2': ['....x.......x...', '....x..o....x...', '....x.......x..o', '.o..x.......x...'],
           'h': 'x.x.x.x.x.x.xoxo'}
    T.drums(0, 8, {'h': 'x.x.x.x.x.x.x.x.', 'r': ['....x.......x...']}, K, gains={'h': 0.35, 'r': 0.4})
    T.drums(8, 16, brk, K, gains={'k': 0.8, 's2': 0.8, 'h': 0.4})
    T.drums(24, 8, {'h': 'x...x...x...x...', 'r': '....x.......x...'}, K, gains={'h': 0.3, 'r': 0.35})
    T.drums(32, 8, dict(brk, oh='..x...x...x...x.'), K, gains={'k': 0.8, 's2': 0.85, 'h': 0.45, 'oh': 0.3})
    T.drums(31, 1, {'s2': 'x.x.x.x.xxxxxxxx'}, K, gains={'s2': 0.6})
    for b in (8, 32): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.7})
    pad = lambda m, d: v_supersaw(m, d, voices=6, det=0.15, a=0.4, d=0.3, s=0.85, r=0.8, cut=2000, seed=3)
    for b0 in (0, 8, 16, 24, 32): chords_at(T, 'pad', b0, A, pad, octv=3, gain=0.42)
    stab = lambda m, d: v_pluck_synth(m, d, cut=600, env=3600, edec=0.1)
    for b0 in (16, 32):
        for b, (rt, kd) in enumerate(A):
            ns = chord_notes(pc(rt) + 60, kd)
            T.notes('stab', [(st, 2, n, 1.0) for st in (0, 3, 10) for n in ns], stab, bar0=b0 + b, gain=0.22)
    lead = lambda m, d: v_supersaw(m, d, voices=5, det=0.1, a=0.02, s=0.8, r=0.4, cut=3800, vib=0.12, seed=21)
    mel = parse('D5:8 Bb4:4 G4:4 | A4:4 Bb4:4 D5:8 | Eb5:8 D5:4 Bb4:4 | G4:16 | C5:8 D5:4 Eb5:4 | G5:8 F5:4 Eb5:4 | D5:8 F#5:8 | A5:16'.replace('|', ''))
    T.notes('lead', mel, lead, bar0=16, gain=0.4); T.notes('lead', mel, lead, bar0=32, gain=0.42)
    T.notes('bell', parse('G5:2 -:6 D6:2 -:6 Bb5:2 -:6 G5:2 -:6 Eb6:2 -:6 D6:2 -:6 C6:2 -:6 F#5:2 -:6'), v_bell, bar0=24, gain=0.3)
    riser(T, 'fx', 6, 2, 0.3); riser(T, 'fx', 30, 2, 0.35)
    mix = mixdown(T, {'drums': 0.9, 'bass': 0.55, 'pad': 0.75, 'stab': 0.8, 'lead': 0.95, 'bell': 0.8, 'fx': 0.8},
                  sc_buses=('pad', 'bass', 'stab'), sc=0.4,
                  rev={'size': 1.2, 'damp': 0.4, 'wet': 0.8}, rev_buses={'drums': 0.07, 'pad': 0.4, 'lead': 0.35, 'bell': 0.6, 'stab': 0.2},
                  dly={'t': T.spb * 0.75, 'fb': 0.4, 'mix': 0.3}, dly_buses={'lead': 0.3, 'bell': 0.4, 'stab': 0.2})
    return T, master(T, mix)

# =================================================================
# SALA GIOCHI — do maggiore, 150 bpm, chiptune con batteria vera
# =================================================================
def s_sala():
    T = Track(150, 32); K = kit(0)
    A = [('C', 'M'), ('G', 'M'), ('A', 'm'), ('F', 'M'), ('C', 'M'), ('G', 'M'), ('F', 'M'), ('G', 'M')]
    B = [('F', 'M'), ('G', 'M'), ('E', 'm'), ('A', 'm'), ('D', 'm'), ('G', 'M'), ('E', 'M'), ('E', '7')]
    pb = lambda m, d: v_square(m, d, pw=0.5, vib=0, cut=2000) * 1.2
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): bass(T, 'bass', b0, pr, 'x.o.x.o.x.o.x.5.', pb, octv=2, gain=0.6)
    ch = lambda m, d: v_square(m, d, pw=0.25, vib=0, cut=5000)
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): arp(T, 'arp', b0, pr, ch, pat='012', rate=1, octv=5, gain=0.14)
    T.drums(0, 32, {'k': ['x.....x.x.......', 'x.....x.x...x...'], 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.'}, K, gains={'k': 0.75, 's': 0.75, 'h': 0.35})
    T.drums(8, 24, {'oh': '..............x.', 'c': '............x...'}, K, gains={'oh': 0.3, 'c': 0.3})
    T.drums(7, 1, {'s': '........xxxxxxxx'}, K, gains={'s': 0.5}); T.drums(23, 1, {'t1': '........x.x.x.x.', 't3': '.........x.x.x.x'}, K)
    for b in (8, 16, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.55})
    lead = lambda m, d: v_square(m, d, pw=0.5, vib=0.15, cut=6000)
    mel = parse('E5:2 G5:2 C6:4 B5:2 G5:2 D5:4 | C5:2 E5:2 A5:4 G5:2 F5:2 E5:4 | E5:2 G5:2 C6:4 D6:2 E6:2 G6:4 | F6:2 E6:2 D6:2 C6:2 D6:8 |'
                ' E6:2 D6:2 C6:4 B5:2 G5:2 D6:4 | C6:2 B5:2 A5:4 G5:2 F5:2 A5:4 | G5:2 A5:2 C6:4 D6:2 C6:2 A5:4 | B5:8 D6:8'.replace('|', ''))
    T.notes('lead', mel, lead, bar0=8, gain=0.38)
    T.notes('lead2', [(s + 0.0, d, m - 12, v) for s, d, m, v in mel], lambda m, d: v_square(m, d, pw=0.125, vib=0.1, cut=4000), bar0=24, gain=0.18)
    T.notes('lead', mel, lead, bar0=24, gain=0.4)
    mel2 = parse('A5:4 C6:4 F6:4 E6:4 | D6:4 B5:4 G5:8 | G5:4 B5:4 E6:4 D6:4 | C6:4 A5:4 E5:8 | F5:4 A5:4 D6:4 C6:4 | B5:4 G5:4 D6:8 | G#5:4 B5:4 E6:4 D6:4 | B5:8 G#5:8'.replace('|', ''))
    T.notes('lead', mel2, lambda m, d: v_supersaw(m, d, voices=4, det=0.06, a=0.01, s=0.8, r=0.2, cut=4000, vib=0.1, seed=31), bar0=16, gain=0.38)
    mix = mixdown(T, {'drums': 0.85, 'bass': 0.75, 'arp': 0.8, 'lead': 0.95, 'lead2': 0.9},
                  sc_buses=('arp',), sc=0.2,
                  rev={'size': 0.8, 'damp': 0.4, 'wet': 0.6}, rev_buses={'lead': 0.25, 'arp': 0.2, 'drums': 0.05},
                  dly={'t': T.spb * 0.75, 'fb': 0.3, 'mix': 0.3}, dly_buses={'lead': 0.35})
    return T, master(T, mix)

# =================================================================
# CIMITERO NELLA NEBBIA — re frigio, 140 bpm a metà tempo, cupo
# =================================================================
def s_cimitero():
    T = Track(140, 32); K = kit(0)
    K['k8'] = i_kick(n_len=0.9, f0=120, f1=42, dec=0.6, click=0.3, drive=1.4, sub=0.5)
    A = [('D', 'm'), ('D', 'm'), ('Eb', 'M'), ('Eb', 'M'), ('D', 'm'), ('D', 'm'), ('C', 'm'), ('Bb', 'M')]
    B = [('G', 'm'), ('G', 'm'), ('Eb', 'M'), ('Eb', 'M'), ('Bb', 'M'), ('A', 'M'), ('D', 'm'), ('D', 'm')]
    ch = lambda m, d: v_choir(m, d, a=0.6, r=1.0, vowel='o')
    for b0, pr in ((0, A), (8, A), (16, B), (24, A)): chords_at(T, 'pad', b0, pr, ch, octv=3, gain=0.6)
    box = lambda m, d: v_bell(m, d, ratio=5.0, dec=1.2)
    mb = parse('D6:2 F6:2 A6:2 Eb6:2 D6:4 -:4 | C6:2 D6:2 Eb6:2 G6:2 F6:4 -:4 | D6:2 F6:2 A6:2 Bb6:2 A6:4 G6:2 F6:2 | Eb6:4 D6:4 C6:4 A5:4'.replace('|', ''))
    for b0 in (0, 8, 24): T.notes('bell', mb, box, bar0=b0, gain=0.22); T.notes('bell', mb, box, bar0=b0 + 4, gain=0.22)
    sub = lambda m, d: v_saw_bass(m, d, cut=150, env=300, edec=0.3, drive=2.0, sub=1.0)
    rh = ['x-------......x-', 'x-----x-----....']
    for b0, pr in ((8, A), (16, B), (24, A)): bass(T, 'bass', b0, pr, rh, sub, octv=1, gain=0.6)
    trap = {'k8': ['x.........x.....', 'x......x..x.....'], 'c': '........x.......', 'h': ['x.x.x.x.x.x.x.x.', 'x.x.x.x.xxxxx.x.', 'x.x.x.x.x.x.xxxx', 'x.x.xxx.x.x.x.x.']}
    T.drums(8, 24, trap, K, gains={'k8': 0.85, 'c': 0.8, 'h': 0.35})
    T.drums(8, 24, {'s': '........x.......'}, K, gains={'s': 0.45})
    T.drums(0, 8, {'r': ['........x.......'], 'h': '....x.......x...'}, K, gains={'r': 0.4, 'h': 0.2})
    for b in (8, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.5})
    st = lambda m, d: v_strings(m, d, a=0.4, r=0.9, cut=2400)
    mel = parse('A4:8 Bb4:4 A4:4 | G4:8 F4:8 | A4:8 C5:4 Bb4:4 | A4:16 | D5:8 Eb5:4 D5:4 | C5:8 Bb4:8 | A4:6 Bb4:2 C5:4 Eb5:4 | D5:16'.replace('|', ''))
    T.notes('lead', mel, st, bar0=16, gain=0.5); T.notes('lead', mel, st, bar0=24, gain=0.4, transpose=12)
    riser(T, 'fx', 6, 2, 0.2)
    mix = mixdown(T, {'drums': 0.9, 'bass': 0.85, 'pad': 0.7, 'bell': 0.85, 'lead': 0.9, 'fx': 0.8},
                  sc_buses=('pad',), sc=0.2,
                  rev={'size': 1.4, 'damp': 0.3, 'wet': 0.65, 'pre': 0.03}, rev_buses={'pad': 0.45, 'bell': 0.5, 'lead': 0.4, 'drums': 0.08},
                  dly={'t': T.spb * 0.75, 'fb': 0.45, 'mix': 0.35}, dly_buses={'bell': 0.5})
    return T, master(T, mix, target_rms=-14)

# =================================================================
# L'OMBRA (boss) — re minore, 160 bpm, il tema di HUSS rovesciato
# =================================================================
def s_boss():
    T = Track(160, 32); K = kit(1)
    A = [('D', 'm'), ('D', 'm'), ('Bb', 'M'), ('Bb', 'M'), ('G', 'm'), ('G', 'm'), ('A', 'M'), ('A', '7')]
    rb = lambda m, d: v_reese(m, d, cut=900, drive=3.0)
    for b0 in (0, 8, 16, 24): bass(T, 'bass', b0, A, 'x.xxx.xxx.xxx.xx' if b0 else 'x-------x-------', rb, octv=1, gain=0.55)
    pw = lambda m, d: v_powerchord(m, d, drive=6, cut=2800)
    for b0 in (8, 24):
        for b, (rt, kd) in enumerate(A):
            r = pc(rt) + 36
            T.notes('gtr', [(s, d, r, 1.0) for s, d in ((0, 2), (3, 2), (6, 2), (8, 1), (10, 2), (13, 3))], pw, bar0=b0 + b, gain=0.45)
    dr = {'k': 'x.x.x.x.x.x.x.x.', 's': '....x.......x...', 'h': 'x.x.x.x.x.x.x.x.', 'c': '....x.......x...'}
    T.drums(0, 8, {'tk': 'x.......x.......', 'k': ['x...............', 'x.......x.......']}, K, gains={'tk': 0.7})
    T.drums(8, 8, dr, K, gains={'k': 0.75, 's': 0.85, 'h': 0.4, 'c': 0.4})
    T.drums(16, 8, {'tk': 'x.....x...x.....', 'k': 'x.......x.......', 's': '........x.......'}, K, gains={'tk': 0.6, 's': 0.8})
    T.drums(24, 8, dict(dr, oh='..x...x...x...x.'), K, gains={'k': 0.75, 's': 0.9, 'h': 0.4, 'oh': 0.35, 'c': 0.45})
    for b in (8, 16, 24): T.drums(b, 1, {'x': 'x...............'}, K, gains={'x': 0.8})
    T.drums(23, 1, {'s': 'x.x.x.x.xxxxxxxx', 't1': '........x.x.x.x.'}, K, gains={'s': 0.7})
    chords_at(T, 'pad', 0, A, lambda m, d: v_choir(m, d, a=0.3, vowel='a'), octv=3, gain=0.6)
    chords_at(T, 'pad', 16, A, lambda m, d: v_choir(m, d, a=0.3, vowel='o'), octv=3, gain=0.65)
    # il motivo del menu, al contrario e in minore stretto
    mA = parse('A5:4 F5:2 D5:6 E5:2 F5:2 | E5:3 D5:1 C#5:2 D5:2 A4:8 | Bb4:4 D5:2 F5:6 E5:2 D5:2 | C#5:4 E5:4 A5:8 |'
               ' A5:4 Bb5:2 A5:6 G5:2 F5:2 | G5:3 F5:1 E5:2 D5:2 Bb4:8 | A4:4 C#5:4 E5:4 G5:4 | A5:16'.replace('|', ''))
    lead = lambda m, d: v_supersaw(m, d, voices=7, det=0.22, a=0.005, d=0.2, s=0.85, r=0.25, cut=5000, cutenv=2500, edec=0.12, vib=0.1, seed=40)
    T.notes('lead', mA, lead, bar0=8, gain=0.42); T.notes('lead', mA, lead, bar0=24, gain=0.45)
    T.notes('lead', [(s, d, m - 12, v) for s, d, m, v in mA], lambda m, d: v_brass(m, d, cut=900, env=2600), bar0=16, gain=0.4)
    riser(T, 'fx', 6, 2, 0.35); riser(T, 'fx', 22, 2, 0.35)
    mix = mixdown(T, {'drums': 0.9, 'bass': 0.5, 'gtr': 0.7, 'pad': 0.75, 'lead': 1.0, 'fx': 0.8},
                  sc_buses=('bass', 'gtr', 'pad'), sc=0.45,
                  rev={'size': 1.3, 'damp': 0.4, 'wet': 0.8}, rev_buses={'drums': 0.08, 'pad': 0.5, 'lead': 0.3},
                  dly={'t': T.spb * 0.75, 'fb': 0.3, 'mix': 0.25}, dly_buses={'lead': 0.25})
    return T, master(T, mix, sat=1.3)

SONGS.update({'fiF2': s_molo, 'fiF3': s_fonderia, 'fiF4': s_vetta, 'fiF5': s_italo, 'fiF6': s_gioielleria, 'fiF7': s_tokyo,
              'fiF8': s_metro, 'fiF9': s_sala, 'fiF10': s_cimitero, 'fiBoss': s_boss})
if __name__ == '__main__':
    for k in sys.argv[1:]:
        t0 = time.time(); T, out = SONGS[k](); write(out, f'/home/claude/mus/out/{k}.wav')
        print(k, f'{T.len:.1f}s', f'render {time.time() - t0:.1f}s', 'peak', round(float(np.max(np.abs(out))), 3), 'rms', round(20 * np.log10(np.sqrt(np.mean(out ** 2))), 1))
