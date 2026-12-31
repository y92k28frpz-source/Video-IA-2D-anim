# La Daronne 02. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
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
N('hit', 0, .5, (26, 38, 50), 122); rock(.02, 0, 15, 1.); N('taiko', 0, .4, 38, 118)
fete(5.22, 7.9, [('qanun', 1.), ('pizz', .8), ('flute', .6)], 90, 0, .9, .7)
N('hit', 7.97, .8, (26, 38, 50), 122); N('choeur', 7.97, 2.2, (50, 51, 57), 100); N('trem', 7.97, 2.2, (62, 63, 68), 90); N('cor', 7.97, 2.2, (38, 45), 96); [N('taiko', 8.0 + .345 * k, .3, 38, 84 + 4 * k) for k in range(6)]
N('hit', 10.5, .6, (26, 38, 50), 118); N('choeur', 10.2, 2.35, (50, 51, 57), 94); N('trem', 10.2, 2.35, (62, 63), 84)
N('hit', 12.62, .8, (26, 38, 50), 122); N('celli', 12.7, 3.2, (26, 38), 56); [N('vibra', 12.9 + k * .42, 1.2, m, 60) for k, m in enumerate((86, 81, 87, 82, 86, 81, 78, 75))]
N('hit', 16.02, .5, (26, 38, 50), 122); [N('pizz', 16.5 + k * .16, .2, m, 92) for k, m in enumerate((62, 57, 50))]
N('hit', 17.12, .7, (26, 38, 50), 112); N('choeur', 17.12, 1.2, (62, 66, 69), 92); fete(18.35, 20.5, MARCHE, 88, -12, .8, .5)
N('hit', 20.62, .8, (26, 38, 50), 116); N('choeur', 20.62, 2.1, (50, 51, 57), 96); N('trem', 20.62, 2.1, (62, 63), 84); [N('taiko', 20.65 + .345 * k, .3, 38, 86 + 2 * k) for k in range(6)]
fete(22.77, 25.3, MARCHE, 88, -12, .8, .5); N('hit', 25.42, .8, (26, 38, 50), 122); N('cor', 25.42, 2.2, (38, 45, 51), 100); N('choeur', 25.42, 2.2, (50, 57, 63), 104); [N('taiko', 25.42 + .345 * k, .3, 38, 92 + 2 * k) for k in range(6)]
[N('pizz', 27.75 + k * .33, .2, m, 100) for k, m in enumerate((62, 57, 58, 54, 57, 50))]; [N('pizz', 29.85 + k * .2, .2, m, 84) for k, m in enumerate((50, 51, 54, 57))]
N('hit', 30.92, .4, (26, 38, 50), 118); N('piano', 31.7, 1.8, 38, 78); [N('piano', 32.0 + k * .42, .8, m, 62) for k, m in enumerate((81, 80, 75, 74))]; N('trem', 34.0, 2.0, (50, 51), 74); N('celli', 34.0, 2.0, (26, 27), 92)
for i, (a, b, m) in enumerate(((36.0, 36.5, 50), (36.5, 37.03, 51))): N('choeur', a, b - a, (m, m + 7, m + 12), 98 + 8 * i); N('cor', a, b - a, (m, m + 7), 100); N('trem', a, b - a, (m + 12, m + 19), 100); N('taiko', a, .4, 38, 116); [B(a + k * .09, SN, 56 + 8 * k, 'orch') for k in range(5)]
rock(37.03, 0, 13, 1.); N('hit', 37.03, 1., (26, 38, 50), 127); [B(41.52 + k * .085, SN, 60 + 9 * k, 'orch') for k in range(4)]; N('hit', 41.92, .6, (26, 38, 50), 127); B(41.92, (KICK, CR), 124)
N('trem', 42.6, 1.6, (74, 75), 84); N('celli', 42.6, 1.6, (38, 39), 86); fete(44.22, 45.8, MARCHE, 88, -12, .8, .5)
[N('cordes', 45.95 + k * .06, .05, 90 - k, 90) for k in range(20)]; [(N('hit', x, .4, (26, 38, 50), 124), B(x, (KICK, CR), 120), N('cuivre', x, .5, (50 + j, 57 + j, 62 + j), 108)) for j, x in enumerate((47.46, 48.16, 48.76))]; rock(47.46, 0, 4, .9, 0)
N('piano', 49.25, 1.2, 38, 84); N('trem', 49.25, 1.4, (50, 51), 80); N('choeur', 50.6, .72, (57, 64, 69), 110); N('cor', 50.6, .72, (45, 52, 57), 108); [B(50.62 + k * .08, SN, 50 + 7 * k, 'orch') for k in range(8)]; N('hit', 51.34, .7, (26, 38, 50), 127); N('cuivre', 51.34, .7, (50, 57, 62, 66), 112)
N('piano', 52.1, 1.5, 38, 80); [N('pizz', 52.15 + k * .30, .2, m, 84) for k, m in enumerate((74, 73, 70, 69, 66))]
for i, (a, b, m) in enumerate(((53.75, 54.95, 50), (54.95, 56.05, 51), (56.05, 57.25, 54), (57.25, 58.88, 57))):
    d = b - a; N('choeur', a, d, (m, m + 7, m + 12), 96 + 6 * i); N('cor', a, d, (m, m + 7), 98); N('cuivre', a, d, (m, m + 7, m + 12), 92 + 6 * i); N('basse', a, d, m - 12, 104); N('taiko', a, .5, 38, 118); B(a, (KICK, CR), 114)
    for k in range(int(d / .115)): N('cordes', a + k * .115, .10, m + 12 + (0, 4, 7, 12)[k % 4], 94); (k % 3 == 0) and B(a + k * .115, KICK, 96)
N('hit', 59.0, .25, (26, 38, 50), 127); N('hit', 59.96, 1., (26, 38, 50), 127); B(59.96, (KICK, CR), 126)
rock(59.96, 0, 8, 1.1); N('cuivre', 61.0, 1.6, (62, 66, 69, 74), 110); N('choeur', 61.0, 1.6, (62, 69, 74, 78), 112)
fete(62.8, 65.6, [('cuatro', 1.), ('pizz', .8), ('flute', .6)], 90, -12, .9, .7); fete(65.6, 69.0, [('qanun', 1.), ('pizz', .8)], 92, 0, 1, .9); N('hit', 69.12, .2, (26, 38, 50), 122)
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
for a, b in ((7.86, 7.96), (12.52, 12.61), (15.94, 16.01), (30.80, 30.91), (36.96, 37.02), (41.83, 41.91), (51.27, 51.33), (58.78, 58.98), (59.35, 59.54)): a, b = vers(a), vers(a) + b - a; X *= np.where((t > a) & (t < b), .06, 1)[:, None]      # silences nets
# niveau : régulier d'une scène à l'autre, puis baissé sous les voix
NIV = [(0, .135), (5.1, .13), (5.3, .10), (7.8, .10), (8, .13), (12.5, .13), (12.7, .06), (15.9, .07), (16, .09), (18.3, .09), (20.5, .085), (20.7, .115), (22.7, .10), (22.9, .085), (25.3, .09), (25.5, .13), (27.6, .11), (27.8, .085), (30.8, .09), (31.6, .06), (34, .07), (35.9, .09), (36.1, .12), (37.1, .15), (42.3, .14), (42.7, .10), (45.8, .09), (46, .11), (49, .13), (49.3, .085), (50.6, .11), (51.9, .12), (52.2, .075), (53.6, .10), (53.8, .145), (62.5, .14), (62.9, .09), (69.4, .10)]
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
