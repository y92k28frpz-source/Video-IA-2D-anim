# La Daronne 01. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
# python3 musique.py sons.wav bus.npy sortie.wav   (sons.wav, bus.npy : sorties de son.py)
# Il faut : fluidsynth + fluid-soundfont-gm (FluidR3, licence MIT), pip install mido
from montage import vers as VERS, FIN
import sys, json, subprocess, tempfile, wave, numpy as np, mido
R = 44100; SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; rng = np.random.default_rng(4)
INS = dict(bois=(115, 72), vibra=(11, 56), harpe=(46, 50), cuatro=(24, 80), piano=(0, 60), koto=(107, 40), shami=(106, 88), flute=(77, 64), trem=(44, 50), cordes=(48, 76), celli=(42, 40), pizz=(45, 80), choeur=(52, 64), cor=(60, 50), cuivre=(61, 74), gtrG=(30, 14), gtrD=(30, 114), lead=(29, 64), basse=(34, 64), hit=(55, 64), taiko=(116, 64), rhodes=(4, 58), sub=(38, 64), zorna=(111, 70), qanun=(15, 52))   # programme, panoramique
G = dict(bois=.8, vibra=.95, harpe=1., cuatro=1.05, piano=1.05, koto=1., shami=1.05, flute=1., trem=.8, cordes=.8, celli=1., pizz=.9, choeur=.75, cor=.9, cuivre=.95, gtrG=.62, gtrD=.62, lead=.72, basse=.95, hit=.75, taiko=1.1, rhodes=.9, sub=.8, zorna=.8, qanun=1.1, bat=1.0, orch=.9)
E = {k: [] for k in [*INS, 'bat', 'orch']}
vers = VERS; BRUT = 0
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
# mode hijaz (ré mi♭ fa# sol la si♭ do) ; la danse bat à .46 s
bt = .46
AIR = [(0, 74, .5), (.5, 75, .5), (1, 78, 1), (2, 79, .5), (2.5, 78, .5), (3, 75, 1), (4, 78, .5), (4.5, 79, .5), (5, 81, 1), (6, 82, .5), (6.5, 81, .5), (7, 79, 1), (8, 81, .5), (8.5, 82, .5), (9, 84, .5), (9.5, 82, .5), (10, 81, .5), (10.5, 79, .5), (11, 78, 1), (12, 79, .5), (12.5, 78, .5), (13, 75, .5), (13.5, 78, .5), (14, 74, 1.8)]
def fete(a, b, inst, v=92, oct=0, basse=1, perc=1, z=0):
    k = z; a0 = a - z * bt
    while a0 + k * bt < b - .05:
        x = a0 + k * bt; q = k % 16; f = (38, 38, 43, 38)[q // 4]
        for m0, m, d in AIR:
            if int(m0) == q and x + (m0 - q) * bt < b - .08:
                for i, g in inst: N(i, x + (m0 - q) * bt, d * bt * .92, m + oct, v * g)
        if basse: N('basse', x, bt * .8, f if k % 2 == 0 else f + 7, 92 * basse); N('cuatro', x + bt / 2, .14, (f + 24, f + 28, f + 31), 54)
        if perc: B(x, KICK, 92 * perc) if k % 2 == 0 else B(x, 39, 70 * perc); B(x + bt / 2, 54, 52 * perc)
        k += 1
AIR = [(0, 74, .75), (.75, 78, .25), (1, 79, .5), (1.5, 78, .5), (2, 75, .5), (2.5, 74, .5), (3, 70, 1), (4, 69, .5), (4.5, 70, .5), (5, 74, .5), (5.5, 75, .5), (6, 78, 1), (7, 75, 1), (8, 79, .75), (8.75, 81, .25), (9, 82, .5), (9.5, 81, .5), (10, 79, .5), (10.5, 78, .5), (11, 75, 1), (12, 78, .5), (12.5, 75, .5), (13, 74, .5), (13.5, 73, .5), (14, 74, 1.8)]
MARCHE = [('pizz', 1.), ('cuatro', .9)]
# le combat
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
fete(0, 5.85, [('qanun', 1.), ('pizz', .8), ('zorna', .45)], 94, 0, 1, 1.); N('hit', 0, .5, (26, 38, 50), 118)
N('celli', 5.95, 5.3, (26, 38), 70); N('choeur', 5.95, 3.6, (50, 57), 60); [N('flute', 6.0 + q * .46, .8, m, 72) for q, m in ((0, 74), (1.5, 75), (2.5, 78), (4, 75), (5.5, 74), (7, 70), (8.5, 69))]; N('trem', 9.9, 1.45, (62, 63, 68), 88); N('hit', 10.3, .6, (26, 38, 50), 108)
[N('pizz', 11.45 + k * .41, .2, m, 100) for k, m in enumerate((62, 57, 58, 54, 57, 50))]
N('hit', 14.1, .8, (26, 38, 50), 116); N('choeur', 14.1, 2.2, (50, 51, 57), 92); N('trem', 14.1, 2.2, (62, 63), 82)
fete(16.42, 18.5, MARCHE, 88, -12, .8, .5)
N('choeur', 18.55, 2.65, (50, 51, 57), 94); N('trem', 18.55, 2.65, (74, 75), 84); [N('taiko', 18.6 + .33 * k, .3, 38, 80 + 4 * k) for k in range(8)]
fete(21.27, 23.2, MARCHE, 88, -12, .8, .5); N('hit', 23.3, .8, (26, 38, 50), 122); N('cor', 23.3, 3.4, (38, 45, 51), 100); N('choeur', 23.3, 3.4, (50, 57, 63), 104); [N('taiko', 23.3 + .345 * k, .3, 38, 92 + 2 * k) for k in range(10)]
[N('pizz', 26.8 + k * .31, .2, m, 100) for k, m in enumerate((62, 57, 58, 54, 57, 50, 57))]
rock(29.05, 0, 10, 1.); fete(32.5, 40.3, [('zorna', .7), ('cuatro', 1.), ('pizz', .8)], 96, 0, 1, 1.)
N('piano', 41.7, 1.8, 38, 80); [N('piano', 42.2 + k * .38, .8, m, 62) for k, m in enumerate((81, 80, 75, 74))]; N('trem', 44.0, 2.0, (50, 51), 74); N('celli', 44.0, 2.0, (26, 27), 92)
for i, (a, b, m) in enumerate(((46.0, 46.5, 50), (46.5, 47.05, 51))): N('choeur', a, b - a, (m, m + 7, m + 12), 98 + 8 * i); N('cor', a, b - a, (m, m + 7), 100); N('trem', a, b - a, (m + 12, m + 19), 100); N('taiko', a, .4, 38, 116); [B(a + k * .09, SN, 56 + 8 * k, 'orch') for k in range(5)]
N('hit', 47.05, 1., (26, 38, 50), 127); B(47.05, (KICK, CR), 126); N('choeur', 47.05, 1.0, (62, 66, 69, 74), 112); N('cuivre', 47.05, .95, (50, 57, 62, 66), 108)
rock(48.05, 0, 10, 1.); N('hit', 51.5, .6, (26, 38, 50), 124); N('choeur', 51.5, 1.75, (50, 51, 57, 63), 108); N('trem', 51.5, 1.75, (62, 63, 69), 104); [N('taiko', 51.5 + .11 * k, .2, 38, 60 + 4 * k) for k in range(16)]
rock(53.3, 0, 10, 1.); rock(57.6, 0, 8, 1.); N('hit', 60.2, .5, (38, 50), 118); N('choeur', 60.2, 1.45, (62, 69, 74), 112); N('trem', 60.2, 1.45, (74, 81), 108); [B(60.3 + k * .085, SN, 50 + 5 * k, 'orch') for k in range(15)]
N('hit', 61.68, .5, (26, 38, 50), 127); N('hit', 62.31, .7, (26, 38, 50), 127); B(62.31, (KICK, CR), 124); N('cuivre', 62.31, .7, (50, 57, 62), 110)
for i, (a, b, m) in enumerate(((63.0, 65.1, 50), (65.1, 67.8, 51), (67.8, 69.1, 54))):
    d = b - a; N('choeur', a, d, (m, m + 7, m + 12), 96 + 6 * i); N('cor', a, d, (m, m + 7), 98); N('cuivre', a, d, (m, m + 7, m + 12), 92 + 6 * i); N('basse', a, d, m - 12, 104); N('taiko', a, .5, 38, 118); B(a, (KICK, CR), 114)
    for k in range(int(d / .115)): N('cordes', a + k * .115, .10, m + 12 + (0, 4, 7, 12)[k % 4], 94); (k % 3 == 0) and B(a + k * .115, KICK, 96)
N('piano', 69.12, 1.6, 38, 80); [N('pizz', 69.3 + k * .36, .2, m, 84) for k, m in enumerate((74, 73, 70, 69, 66, 63))]
N('choeur', 71.65, 2.4, (57, 64, 69), 110); N('cor', 71.65, 2.4, (45, 52, 57), 108); N('cuivre', 71.65, 2.4, (57, 61, 64), 100); [B(71.7 + k * .12, SN, 40 + 4 * k, 'orch') for k in range(19)]; [N('cordes', 71.65 + k * .12, .11, 69 + (0, 4, 7, 12)[k % 4] + k // 8, 98) for k in range(20)]; N('choeur', 74.05, .85, (74, 81, 86), 118)
N('hit', 75.25, .25, (26, 38, 50), 127); N('hit', 75.87, 1., (26, 38, 50), 127); B(75.87, (KICK, CR), 124); rock(75.87, 0, 5, 1.); N('choeur', 77.55, .4, (50, 57, 62, 66), 92)
fete(77.97, 86.1, [('cuatro', 1.), ('pizz', .8), ('flute', .6)], 90, -12, .9, .7); fete(86.1, 88.6, [('qanun', 1.), ('pizz', .8)], 92, 0, 1, .9); N('hit', 88.76, .2, (26, 38, 50), 122)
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
for a, b in ((40.72, 41.66), (46.97, 47.04), (61.60, 61.67), (74.95, 75.24), (75.50, 75.85)): a, b = vers(a), vers(a) + b - a; X *= np.where((t > a) & (t < b), .06, 1)[:, None]      # silences nets
# niveau : régulier d'une scène à l'autre, puis baissé sous les voix
NIV = [(0, .12), (5.8, .11), (6, .085), (11.3, .09), (11.5, .10), (14, .10), (14.2, .11), (16.3, .10), (16.5, .085), (18.5, .10), (18.7, .115), (21.1, .11), (21.3, .085), (23.2, .10), (23.4, .13), (26.7, .11), (26.9, .085), (28.9, .10), (29.1, .14), (32.5, .13), (40.3, .12), (41.7, .06), (45.8, .08), (46, .12), (47.1, .15), (62.9, .15), (63, .145), (69, .14), (69.2, .075), (71.5, .10), (71.7, .14), (77.6, .14), (78, .09), (89, .10)]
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
