# Le reflet en retard. Musique originale façon anime, calée sur le montage (temps en secondes de la vidéo finale).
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
# --- horreur : cordes serrées, piano de boîte à musique (ré mineur)
BM = [(0, 86), (1, 81), (2, 77), (3, 81), (4, 82), (5, 77), (6, 74), (7, 73)]
def boite(a, b, e=.42, v=62, i=('vibra',)):
    k = 0
    while a + k * e < b: [N(j, a + k * e, .6, BM[k % 8][1], v) for j in i]; k += 1
def tapis(a, d, notes, v=80): N('trem', a, d, notes, v); N('celli', a, d, (notes[0] - 24, notes[0] - 12), v)
def sting(a, v=116): N('hit', a, .8, (26, 38, 50), v); N('trem', a, .9, (74, 75, 80, 81), v - 12); N('cuivre', a, .6, (50, 51, 56), v - 12)
def pouls(a, b, e=.30, v=88, n=(38, 38, 39, 38)): [(N('celli', a + k * e, .16, (n[k % 4], n[k % 4] - 12), v), N('taiko', a + k * e, .2, 38, v - 14)) for k in range(int((b - a) / e))]
# --- fête foraine : valse de manège détraquée (orgue de barbarie = clavinet + vibraphone + flûte), ré mineur
VAL = [(0, 74), (1, 77), (2, 81), (3, 82), (4, 81), (5, 77), (6, 76), (7, 73), (8, 69), (9, 74), (10, 73), (11, 74)]
def manege(a, b, e=.26, v=78, faux=0, i=('clav', 'vibra')):
    k = 0
    while a + k * e < b - .05:
        x = a + k * e; q = k % 12; [N(j, x, e * .9, VAL[q][1] + (faux and k % 5 == 3), v) for j in i]
        ac = ((50, 57, 62, 65), (50, 57, 62, 65), (45, 57, 61, 67), (50, 57, 62, 65))[q // 3]; N('pizz', x, .2, ac[0] if q % 3 == 0 else ac[1:], v * (.95 if q % 3 == 0 else .72)); k += 1
sting(0, 86); boite(.2, 4.0, .36, 72, ('vibra', 'harpe')); tapis(1.6, 2.4, (62, 65, 69), 62)
PIZ(4.1, .16); tapis(5.4, 3.2, (62, 63, 68), 80); sting(6.78, 100); pouls(6.8, 10.2, .28, 82); tapis(8.6, 1.7, (62, 63, 69), 86); [N('flute', 8.7 + k * .2, .22, 70 + k, 66 + 3 * k) for k in range(8)]
PIZ(10.4, .17); sting(11.80, 106); pouls(11.9, 14.5, .25, 88); tapis(11.8, 1.4, (62, 63, 68), 86); [N('trem', 13.2 + k * .34, .34, (73 + k, 74 + k), 78 + 8 * k) for k in range(4)]
sting(15.95, 127); B(15.95, (KICK, CR), 118); N('choeur', 15.95, 1.6, (62, 63, 69), 112); PIZ(17.9, .19)
pouls(19.45, 22.9, .23, 98, (38, 39, 42, 39)); N('choeur', 19.45, 1.8, (50, 51, 57), 94); tapis(19.45, 1.8, (62, 63, 69), 92); [B(19.45 + .46 * k, (KICK, SN)[k % 2], 98) for k in range(7)]; N('koto', 21.6, .8, (62, 69), 98); N('koto', 22.04, .8, (63, 70), 98); PIZ(23.05, .15)
N('hit', 24.28, .4, (26, 38, 50), 120); B(24.28, (KICK, CR), 116); N('koto', 24.2, .8, (62, 69, 74), 108); [N('taiko', 24.4 + .115 * k, .2, 38, 64 + 5 * k) for k in range(9)]
club(25.42, 28.2, 1.); N('hit', 28.36, .4, (38, 50), 118); N('piano', 28.4, .7, (26, 38), 92)
sting(29.05, 116); pouls(29.1, 30.55, .23, 100); N('hit', 30.62, .5, (38, 50), 118)
[N('piano', 31.25 + k * .34, .8, n_, 66) for k, n_ in enumerate((81, 80, 75, 74))]; N('celli', 31.2, 2., (26, 33), 88); N('choeur', 32.0, 1.2, (50, 57, 62), 90)
N('hit', 33.3, .6, (26, 38, 50), 122); N('koto', 33.25, .8, (62, 69, 74), 104); rock(33.45, 0, 4, 1.); [B(34.15 + k * .06, SN, 50 + 5 * k, 'orch') for k in range(11)]
N('hit', 35.3, .3, (26, 38, 50), 127); B(35.3, (KICK, CR), 124); N('choeur', 35.3, .5, (74, 81, 86), 116)
N('hit', 35.9, .6, (26, 38, 50), 127); B(35.9, (KICK, CR), 124); rock(36.25, 0, 11, 1.); N('harpe', 38.2, .8, (86, 90, 93), 96)
club(40.0, 42.0, .8, (('rhodes', .9),)); sting(42.2, 118); tapis(42.2, 3.1, (62, 63, 68), 84); pouls(42.3, 45.3, .28, 82); [N('trem', 43.8 + k * .38, .38, (73 + k, 74 + k), 80 + 7 * k) for k in range(4)]
sting(45.42, 122); N('choeur', 45.4, 1.8, (50, 51, 57), 98); pouls(45.6, 47.2, .23, 90)
[N('harpe', 47.4 + k * .28, 1., n_, 80) for k, n_ in enumerate((62, 69, 74, 77, 74, 69, 62, 69))]; N('cordes', 47.4, 2.2, (62, 65, 69), 58)
boite(49.8, 52.6, .36, 66, ('vibra',)); tapis(49.8, 2.8, (62, 63, 68), 74); [N('trem', 51.4 + k * .3, .3, (73 + k, 74 + k), 78 + 8 * k) for k in range(4)]; sting(52.75, 127); N('choeur', 52.75, .8, (62, 63, 69), 114)
# l'esquive : funk à 118, tout s'arrête pour le cri
sting(60.0, 100); club(60.1, 62.9, 1.); [B(62.95 + k * .07, (SN, T1, T2)[k % 3], 70 + 5 * k) for k in range(9)]; N('harpe', 63.56, .8, (86, 90, 93), 96); N('hit', 64.05, .4, (50, 62, 66), 118); B(64.05, (KICK, CR), 112); PIZ(65.35, .15); N('trem', 66.1, .3, (74, 75), 84)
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
for a, b in ((14.60, 15.93), (34.86, 35.28), (35.70, 35.88), (52.62, 52.74), (63.72, 64.03)): a, b = vers(a), vers(a) + b - a; X *= np.where((t > a) & (t < b), .06, 1)[:, None]      # silences nets
# niveau : régulier d'une scène à l'autre, puis baissé sous les voix
NIV = sorted([(60, .13), (60.2, .15), (62.9, .15), (63.6, .10), (65.2, .08), (66.1, .10), (0, .12), (3.9, .09), (5.3, .11), (8.6, .12), (10.3, .08), (11.8, .12), (14.5, .10), (15.9, .17), (17.7, .08), (19.4, .13), (22.9, .08), (24.2, .13), (25.5, .15), (28.3, .14), (29, .14), (31, .08), (33.2, .13), (35.3, .16), (36.6, .14), (39.9, .12), (42.2, .12), (45.4, .13), (47.2, .08), (49.7, .10), (52.6, .12), (52.8, .17), (54, .12)], key=lambda q: vers(q[0]))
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
