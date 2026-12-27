# La boîte de nuit des jnouns. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
# python3 musique.py sons.wav bus.npy sortie.wav   (sons.wav, bus.npy : sorties de son.py)
# Il faut : fluidsynth + fluid-soundfont-gm (FluidR3, licence MIT), pip install mido
from montage import vers as VERS, FIN
import sys, json, subprocess, tempfile, wave, numpy as np, mido
R = 44100; SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; rng = np.random.default_rng(4)
INS = dict(bois=(115, 72), vibra=(11, 56), harpe=(46, 50), cuatro=(24, 80), piano=(0, 60), koto=(107, 40), shami=(106, 88), flute=(77, 64), trem=(44, 50), cordes=(48, 76), celli=(42, 40), pizz=(45, 80), choeur=(52, 64), cor=(60, 50), cuivre=(61, 74), gtrG=(30, 14), gtrD=(30, 114), lead=(29, 64), basse=(34, 64), hit=(55, 64), taiko=(116, 64), rhodes=(4, 58), sub=(38, 64), zorna=(111, 70), saw=(81, 64), stab=(62, 50), clav=(7, 82), qanun=(15, 52))   # programme, panoramique
G = dict(bois=.8, vibra=.95, harpe=1., cuatro=1.05, piano=1.05, koto=1., shami=1.05, flute=1., trem=.8, cordes=.8, celli=1., pizz=.9, choeur=.75, cor=.9, cuivre=.95, gtrG=.62, gtrD=.62, lead=.72, basse=.95, hit=.75, taiko=1.1, rhodes=.9, sub=.8, zorna=.8, qanun=1.1, saw=.62, stab=.75, clav=.9, bat=1.0, orch=.9)
E = {k: [] for k in [*INS, 'bat', 'orch']}
vers = lambda a: VERS(a + DEC); BRUT = 0; DEC = 0.
def N(i, at, d, notes, v=90):
    if not BRUT: d = min(max(d, vers(at + d) - vers(at)), d * 1.8); at = vers(at)
    for m in (notes if hasattr(notes, '__iter__') else [notes]): E[i].append((max(0, at + (0 if d < .03 else rng.uniform(-.004, .004))), d, int(m), int(np.clip(v + rng.integers(-5, 6), 1, 127))))
def B(at, notes, v=100, k='bat'): N(k, at, .12, notes, v)
KICK, SN, HH, HO, CR, RI, T1, T2, T3, RIM = 36, 38, 42, 46, 49, 51, 48, 45, 41, 37
BB, C_, AM, DM = (46, 53, 58, 62), (48, 55, 60, 64), (45, 52, 57, 60), (50, 57, 62, 65)      # la « royal road » : Si♭, Do, La m, Ré m
MEL = [(0, 69), (.75, 67), (1.5, 65), (2, 67), (2.75, 69), (3.5, 72), (4, 74), (5, 72), (5.5, 69), (6.5, 67), (7, 65), (8, 64), (8.75, 65), (9.5, 67), (10, 69), (11, 72), (12, 69), (13, 65), (13.5, 64), (14, 62)]
def pose_(a, b, bt, v=1., mel=1):
    acc = [((46, 50), (57, 62, 65), 34), ((48, 52), (55, 62, 64), 36), ((45, 52), (55, 60, 64), 33), ((50, 53), (57, 60, 65), 38)]; k = 0
    while a + k * bt < b - .05:
        x = a + k * bt; q = k % 4; bas, ac, su = acc[k // 4 % 4]
        if q in (0, 2): B(x, KICK, 104 * v)
        if q == 2: B(x + bt * .75, KICK, 78 * v)
        if q in (1, 3): B(x, (SN, 39), 88 * v)
        for h in (0, .56): B(x + h * bt, HH, (62 if h == 0 else 44) * v)
        if q in (0, 1, 3): [N('cuatro', x + bt * h, .12, m2, 58 * v) for h, m2 in ((.5, ac[0]), (.66, ac[1]), (.83, ac[2]))]
        if q == 0: N('rhodes', x, bt * 3.6, ac, 74 * v); N('basse', x, bt * 1.4, su, 100 * v)
        if q == 2: N('basse', x + bt * .56, bt * .5, su + 12, 84 * v); N('basse', x + bt, bt * .8, su + 7, 90 * v)
        k += 1
    if mel:
        for q, m in MEL:
            if a + q * bt < b - .1: N('cuatro', a + q * bt, bt * .9, m, 100 * v)
# le club : électro-disco à 118, mode hijaz (ré mi♭ fa# sol la si♭ do) ; tout tombe sur la grille des dalles lumineuses
bt = 60 / 118
gr = lambda x: int(np.ceil(x / bt - 1e-6))
RIFF = [(0, 74), (.75, 74), (1.5, 78), (2, 75), (2.75, 74), (3.5, 70), (4, 69), (4.75, 70), (5.5, 74), (6, 75), (6.75, 78), (7.5, 79), (8, 81), (8.75, 81), (9.5, 82), (10, 81), (10.75, 79), (11.5, 78), (12, 75), (12.75, 78), (13.5, 75), (14, 74), (15, 69), (15.5, 73)]
BASSE = (26, 27, 31, 26)      # une par mesure de 4 temps
def club(a, b, v=1., lead=(('saw', 1.),), stab=1, perc=1, z=0):
    for k in range(gr(a), gr(b)):
        x = k * bt; q = k % 16; f = BASSE[q // 4]; ac = ((50, 57, 62, 66), (51, 58, 63, 67), (50, 55, 58, 62), (49, 57, 61, 64))[q // 4]
        if perc:
            B(x, KICK, 118 * v); B(x + bt / 2, HO, 70 * v); B(x + bt / 4, HH, 46 * v); B(x + bt * .75, HH, 52 * v)
            if k % 2: B(x, (39, SN), 96 * v)
            if q == 15: [B(x + bt * h, T2, 84 * v) for h in (.5, .75)]
        for h, o in ((0, 0), (.5, 12), (.75, 12)): N('basse', x + h * bt, bt * .22, f + 12 + o, 104 * v); N('sub', x + h * bt, bt * .22, f + o, 90 * v)
        if stab: N('clav', x + bt / 2, .10, ac[1:], 82 * v); (q % 4 in (0, 3)) and N('stab', x + bt * .75, .16, ac, 84 * v)
        if q % 4 == 0: N('cordes', x, bt * 3.8, [m + 12 for m in ac[1:]], 66 * v)
        for p, m in RIFF:
            if int(p) == q and x + (p - q) * bt < b - .06: [N(i, x + (p - q) * bt, bt * .42, m, 96 * v * g) for i, g in lead]
PIZ = lambda a, e=.30: [N('pizz', a + k * e, .2, m, 98) for k, m in enumerate((62, 57, 58, 54, 57, 50, 57))]
DH, EB, GM, CMI = (50, 57, 62, 66), (51, 58, 63, 67), (43, 55, 58, 62), (48, 55, 60, 63); br_ = .345
TH = [(0, 81, 1), (1, 79, .5), (1.5, 78, .5), (2, 75, 1), (3, 78, .5), (3.5, 79, .5), (4, 82, 1.5), (5.5, 81, .5), (6, 79, .5), (6.5, 78, .5), (7, 75, 1), (8, 79, .5), (8.5, 81, .5), (9, 82, 1), (10, 86, 1), (11, 84, .5), (11.5, 82, .5), (12, 81, 1), (13, 78, .5), (13.5, 75, .5), (14, 74, 1.8)]
def rock(T0, n0, n1, v=1., lead=1):
    for q, m, d in TH:
        for c in range(n0 // 16, n1 // 16 + 1):
            p = q + 16 * c
            if n0 <= p < n1 and lead: a = T0 + (p - n0) * br_; d2 = min(d, n1 - p); N('zorna', a, d2 * br_, m, 100 * v); N('lead', a, d2 * br_, m, 100 * v); N('cordes', a, d2 * br_, (m, m + 12), 98 * v)
    for q in range(n0, n1):
        c = (DH, EB, GM, DH)[q // 4 % 4]; a = T0 + (q - n0) * br_
        if q % 4 == 0: N('choeur', a, min(4, n1 - q) * br_, [m + 12 for m in c[1:]], 92 * v); B(a, CR, 108)
        for h in (0, .5): [N(g, a + h * br_, br_ * .47, (c[0] - 12, c[0] - 5, c[0]), 106 * v) for g in ('gtrG', 'gtrD')]; N('basse', a + h * br_, br_ * .45, c[0] - 12, 110); B(a + h * br_, 54, 74)
        B(a, KICK, 112); (q % 2) and B(a, SN, 116); (q % 4 == 2) and B(a + .75 * br_, KICK, 100); (q % 4 == 3) and [B(a + h * br_, T1, 80) for h in (.5, .75)]
[N('basse', k * bt, .2, 26 + 12, 84) for k in range(gr(.05), gr(2.0))]; [N('flute', .1 + q * bt, .8, m, 72) for q, m in ((0, 74), (1.5, 75), (2.5, 78))]; N('celli', 0, 2.0, (38, 45), 62)
club(2.0, 5.85, .95); N('hit', 6.02, .6, (26, 38, 50), 116); N('trem', 6.02, 1.1, (62, 63, 69), 92); N('choeur', 6.02, 1.1, (50, 51, 57), 84)
PIZ(7.3, bt / 2); club(9.0, 10.1, .85, (('clav', 1.),))
N('hit', 10.15, .3, (38, 50), 92); N('trem', 10.15, 2.8, (62, 63, 68), 86); N('celli', 10.15, 2.8, (26, 27), 84); [N('piano', 10.4 + k * .42, .6, m, 64) for k, m in enumerate((87, 86, 81, 80, 75, 74))]
PIZ(13.15, bt / 2); N('trem', 14.9, 3.3, (57, 62, 63), 84); N('celli', 16.6, 1.6, (26, 33), 80); [N('vibra', 15.0 + k * .42, .5, m, 72) for k, m in enumerate((81, 80, 75, 74, 69, 70, 74))]; club(18.32, 20.6, .75, (('vibra', .9),), 1)
DEC = -.1
N('hit', 21.24, .9, (26, 38, 50), 127); N('trem', 21.24, 1.05, (74, 75, 80, 81), 108); N('cuivre', 21.24, .8, (50, 51, 56), 108); B(21.24, (KICK, CR), 118)
DEC = 0
[N('taiko', 22.25 + bt / 2 * k, .3, 38, 84 + 3 * k) for k in range(11)]; N('choeur', 22.25, 2.8, (50, 51, 57), 96); N('trem', 22.25, 2.8, (62, 63, 69), 96); [N('celli', 22.25 + bt / 2 * k, .2, (26, 38), 104) for k in range(11)]
DEC = .95
[(N('hit', a, .35, (26, 38, 50), v), B(a, (KICK, CR), 118)) for a, v in ((24.42, 116), (24.62, 120), (24.82, 127))]; N('koto', 24.3, .8, (62, 69, 74), 100); [B(25.1 + k * .06, SN, 60 + 7 * k, 'orch') for k in range(8)]
DEC = 0
club(26.95, 29.2, 1.05, (('saw', 1.), ('lead', .8))); PIZ(29.5, bt / 2); N('celli', 30.0, 1.9, (26, 33), 88); N('choeur', 30.1, 1.8, (50, 51, 57), 88)
DEC = 2.3
rock(29.7, 0, 10, 1.); N('hit', 33.45, .5, (38, 50), 118); N('koto', 33.5, .8, (62, 69, 74), 108); [N('taiko', 33.9 + .115 * k, .2, 38, 60 + 5 * k) for k in range(12)]; N('trem', 33.6, 1.8, (62, 66, 69, 74), 100); [B(34.6 + k * .08, SN, 50 + 6 * k, 'orch') for k in range(10)]
DEC = 0
club(37.8, 41.55, 1., (('vibra', 1.), ('clav', .8)))
DEC = 2.4
for i, (a, b, m) in enumerate(((40.2, 40.9, 38), (40.9, 41.5, 39), (41.5, 42.2, 42))): N('cor', a, b - a, (m, m + 7, m + 12), 108); N('choeur', a, b - a, (m + 12, m + 19), 106); N('basse', a, b - a, m - 12, 110); N('taiko', a, .5, 38, 112); N('hit', a, .4, (38, 50), 110); N('sub', a, b - a, m - 12, 100)
DEC = 0
N('trem', 44.5, 3.0, (62, 63, 69), 92); N('celli', 44.5, 3.0, (26, 27), 98); N('hit', 46.12, .9, (26, 38, 50), 116); B(46.12, (KICK, CR), 100)
N('piano', 47.25, 1.4, 38, 84); [N('piano', 47.4 + k * .34, .8, m, 66) for k, m in enumerate((81, 80, 75))]; N('celli', 48.5, 1.8, (26, 33), 84)
DEC = .75
for i, (a, b, m) in enumerate(((49.6, 50.55, 50), (50.55, 51.5, 54))):
    d = b - a; N('choeur', a, d, (m, m + 7, m + 12), 94 + 8 * i); N('cor', a, d, (m, m + 7), 98); N('cuivre', a, d, (m, m + 7, m + 12), 88 + 6 * i); N('trem', a, d, (m + 12, m + 19), 96); N('basse', a, d, m - 12, 104); N('taiko', a, .5, 38, 116); B(a, (KICK, CR), 110); [N('cordes', a + k * .11, .10, m + 12 + (0, 4, 7, 12)[k % 4], 94) for k in range(int(d / .11))]
DEC = .7
N('hit', 51.6, .7, (26, 38, 50), 118); N('choeur', 51.7, 1.6, (62, 69, 74), 98); [B(52.3 + k * .08, SN, 50 + 5 * k, 'orch') for k in range(14)]; N('trem', 51.8, 1.6, (62, 69, 74), 100)
rock(53.45, 0, 6, 1.); N('choeur', 54.9, .45, (74, 81, 86), 116); N('hit', 55.6, .25, (26, 38, 50), 127); N('hit', 56.5, .4, (26, 38, 50), 122); N('hit', 56.92, 1.0, (26, 38, 50), 126); B(56.92, (KICK, CR), 122); N('harpe', 57.0, 1., 86, 80); [N('harpe', 57.0 + k * .06, 1.0, m, 82) for k, m in enumerate((90, 86, 81, 78, 74, 69, 66, 62))]; rock(57.25, 0, 5, .9)
DEC = 0
club(59.7, 67.75, 1.05, (('saw', 1.), ('cuivre', .7))); N('hit', 67.8, .13, (26, 38, 50), 124)
# ---- rendu piste par piste
d = tempfile.mkdtemp(); n = int(FIN * R)
def rend(k):
    if not E[k]: return np.zeros((n, 2))
    ch = 9 if k in ('bat', 'orch') else 0; pr, pan = INS.get(k, (16 if k == 'bat' else 48, 64)); ev = []
    for a, du, m, v in E[k]: ev += [(a, 1, m, v), (a + du, 0, m, 0)]
    mf = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=1000000)); tr.append(mido.Message('program_change', channel=ch, program=pr)); tr.append(mido.Message('control_change', channel=ch, control=10, value=pan)); T = 0
    for a, on, m, v in sorted(ev, key=lambda e: (e[0], e[1])): x = round(a * 1000); tr.append(mido.Message('note_on', channel=ch, note=m, velocity=v, time=x - T)); T = x
    mf.save(f'{d}/{k}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.5', '-o', 'synth.reverb.room-size=.55', '-o', 'synth.reverb.level=.35', '-r', str(R), '-F', f'{d}/{k}.wav', SF, f'{d}/{k}.mid'], check=True, capture_output=True)
    w = wave.open(f'{d}/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768; o = np.zeros((n, 2)); m = min(n, len(x)); o[:m] = x[:m]; return o
from concurrent.futures import ThreadPoolExecutor
P = dict(zip(E, ThreadPoolExecutor(4).map(rend, E))); X = np.zeros((n, 2))
for k, x in P.items(): a = np.abs(x).max(1); X += x * (G[k] * .16 / (np.sqrt(np.mean(x[a > .02] ** 2)) + 1e-9) * .35 if (a > .02).any() else 0)
t = np.arange(n) / R
for a, b in ((5.88, 6.0), (20.82, 21.10), (25.19, 25.33), (41.62, 42.56), (47.0, 47.18), (56.04, 56.28), (56.60, 57.16)): a, b = vers(a), vers(a) + b - a; X *= np.where((t > a) & (t < b), .06, 1)[:, None]      # silences nets
# niveau : régulier d'une scène à l'autre, puis baissé sous les voix
NIV = [(0, .09), (2, .10), (5.8, .10), (6.1, .11), (7.2, .08), (9, .10), (10.2, .09), (13, .08), (18.3, .08), (20.6, .085), (21.1, .15), (22.1, .11), (25, .13), (25.4, .15), (26.4, .14), (29.2, .13), (29.6, .09), (31.8, .11), (32.1, .14), (35.6, .15), (35.9, .12), (37.8, .12), (41.3, .12), (42.6, .14), (44.4, .11), (46.8, .11), (47.3, .07), (48.7, .06), (50.2, .08), (51.3, .14), (52.5, .13), (56, .15), (57.7, .13), (59.7, .12), (62.7, .11), (65.5, .10), (68.1, .11)]
niv = np.interp(t, [vers(a) for a, _ in NIV], [b for _, b in NIV])
def rms(x, s): m = int(s * R); c = np.cumsum(np.r_[0, (x ** 2).mean(1)]); i = np.arange(n); a, b = np.maximum(0, i - m // 2), np.minimum(n, i + m // 2); return np.sqrt((c[b] - c[a]) / (b - a) + 1e-10)
X *= (niv / np.maximum(rms(X, 2.4), .012))[:, None]; X = np.tanh(X * 1.6) / 1.6
Q = np.load(sys.argv[2]); K = np.repeat(Q[2], 4)[:n]; K = np.pad(K, (0, n - len(K)), constant_values=99); par = K < 90; cib = .17 * 10 ** (-np.where(K < 10, 12, 17) / 20); g = np.where(par, np.minimum(1, cib / np.maximum(rms(X, .25), 1e-4)), 1.); q = 441; g = g[::q]; w = 10; pd = np.r_[np.ones(w), g, np.ones(w)]; g = np.array([pd[i:i + 2 * w + 1].min() for i in range(len(g))]); y = 1.; o = []
for v in g: y += (v - y) * (.4 if v < y else .06); o.append(y)
X *= np.interp(np.arange(n), np.arange(len(o)) * q, o)[:, None]
w = wave.open(sys.argv[1]); s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; s = np.pad(s, (0, max(0, n - len(s))))[:n]; Y = s[:, None] * .97 + X; Y[-4000:] *= np.linspace(1, 0, 4000)[:, None]
def ecrit(f, y): w = wave.open(f, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y / max(1, np.abs(y).max()), -1, 1) * 32767).astype(np.int16).tobytes())
ecrit(sys.argv[3], Y)
if len(sys.argv) > 4: ecrit(sys.argv[4], X)
v = np.repeat(Q[1], 4)[:n]; v = np.pad(v, (0, n - len(v))); r0, r1 = rms(np.stack([v, v], 1), .3), rms(X, .3)
for a in range(0, int(FIN), 5): z = (t >= a) & (t < a + 5); p = z & par & (r0 > .05); print(a, 'musique %.3f' % np.sqrt(np.mean(X[z] ** 2)), 'écart voix/musique %.1f dB' % np.median(20 * np.log10(r0[p] / r1[p])) if p.any() else '')
