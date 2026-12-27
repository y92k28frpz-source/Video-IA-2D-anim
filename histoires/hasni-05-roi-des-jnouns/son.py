# Son de l'épisode 3 « L'hôtel hanté » (synthèse + voix) : python3 son.py sortie.wav bus.npy
import sys
from montage import vers, FIN
D9 = FIN; src = open('../_test-baston/son.py').read(); exec(src[:src.index('# musique')].replace('D = 31.2', f'D = {D9}')); exec(src[src.index('def crac('):src.index('crac(.13')]); rz = np.random.default_rng(3); exec(src[src.index('def eclairs('):src.index('eclairs(14.0')])
POSE, DIRE = pose, dire   # à partir d'ici, tous les temps sont en « temps scène » (voir montage.py)
def pose(s, at, g=1.): POSE(s, vers(at), g)
def dire(s, at, g=1., e=13.): DIRE(s, vers(at), g, e)
BASE = voix; voix = lambda f, a=0, b=99, fin=.04: BASE('voix/' + f + '.wav', a, b, fin)
def rev(s, d=1.6, g=.35, lo=300, hi=6000): x = u(d); h = bp(rng.standard_normal(len(x)), lo, hi) * np.exp(-x * 4.2 / d); L = len(s) + len(h); w = np.fft.irfft(np.fft.rfft(s, 2 * L) * np.fft.rfft(h, 2 * L))[:L]; w *= g * np.abs(s).max() / np.abs(w).max(); w[:len(s)] += s; return w
def nappe(a, b, notes, g): d = b - a; x = u(d); e = np.minimum(1, x / .5) * np.minimum(1, (d - x) / .15); pose(sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * x + .8 * np.sin(2 * np.pi * (.21 + .07 * i) * x)) for i, m in enumerate(notes)) * e, a, g)
def tonnerre(a, g=.8, d=1.8): x = u(d); pose(br(d, 25, 260) * np.minimum(1, x / .03) * np.exp(-x * 2.2), a, g); pose(br(.25, 400, 6000) * np.exp(-u(.25) * 18), a, g * .4)
def goutte(a, g=.5): x = u(.30); pose(np.sin(2 * np.pi * np.cumsum(700 + 900 * (x / .30) ** 2) / R) * np.sin(np.pi * x / .30) ** 2, a, g)
def verre_(a, g=1., n0=22):
    pose(br(.35, 2500, 13000) * np.exp(-u(.35) * 14), a, g)
    for i in range(n0): f = rng.uniform(2600, 7800); x = u(.22); pose(np.sin(2 * np.pi * f * x) * np.exp(-x * rng.uniform(18, 45)), a + rng.exponential(.14), g * rng.uniform(.08, .28))
verre_note = lambda: sum(np.sin(2 * np.pi * f * u(1.2)) * np.exp(-u(1.2) * q) for f, q in ((2093, 3), (2637, 4), (3136, 4), (4186, 6), (5274, 7)))
def montee(a, d, g, f0=90, f1=900): x = u(d); m = x / d; pose(np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * m ** 2) / R) * m * .35 + br(d, 300, 7000) * m ** 3 * .5, a, g)
def ambiance(a, b, f):      # f(durée) : son continu, fondu aux deux bouts
    d = b - a; x = u(d); s = f(d); e = np.minimum(1, x / .04) * np.minimum(1, (d - x) / .04); pose(s[:len(x)] * e, a)
def moteur(d, f=34, g=.10): x = u(d); w = 2 * np.pi * np.cumsum(f * (1 + .04 * np.sin(2 * np.pi * .7 * x) + .02 * np.sin(2 * np.pi * 3.1 * x))) / R; return g * (np.sin(w) + .6 * np.sin(2 * w + .4) + .5 * np.sin(3 * w) + .3 * np.sin(5 * w)) * (.85 + .15 * np.sin(w / 2)) + g * .30 * br(d, 60, 500)[:len(x)]
def pluie(d, g=.05, hi=7000): x = u(d); return g * br(d, 900, hi)[:len(x)]
def essuie(a, b): [pose(br(.30, 500, 2400) * np.sin(np.pi * u(.30) / .30) ** 2, k, .10) for k in np.arange(a, b, .604)]
dedans = lambda d: moteur(d) + pluie(d, .035, 3200)
def fouet(a, g=.38, d=.32): x = u(d); m = x / d; pose(br(d, 350, 6500)[:len(x)] * np.sin(np.pi * m ** 1.4) ** 2, a - d * .55, g)
def os_(a, g=.7): crac(a, g); crac(a + .05, g * .6); pose(boum(120, .12, 30), a, g * .7)
def cogne(a, f=42, g=1.4): pose(boum(f, 1., 4), a, g); pose(br(.4, 60, 5000) * np.exp(-u(.4) * 12), a, g * .7)
def battement(a, g=.8): pose(boum(48, .25, 14), a, g); pose(boum(44, .25, 14), a + .22, g * .7)
def tele_(a, g=.8): x = u(.16); pose(np.sin(2 * np.pi * np.cumsum(2600 - 2200 * x / .16) / R) * np.exp(-x * 16) * .45 + br(.16, 1500, 9000)[:len(x)] * np.exp(-x * 30), a, g); pose(boum(70, .2, 18), a, g * .8)
def hurle(n, a, g, d=.8, r=.2): pose(rev(voix(n), d, r), a, g)
def griffe_(a, g=.5): fouet(a, g * 1.3, .26); x = u(.22); pose(sum(np.sin(2 * np.pi * f * x * (1 - .25 * x / .22)) for f in (3100, 4270, 5530)) * np.sin(np.pi * x / .22) ** 2, a - .08, g * .10); pose(br(.18, 2500, 11000) * np.sin(np.pi * u(.18) / .18) ** 2, a - .07, g * .5)
def frappe(a, f=52, g=1.7): pose(br(.02, 1500, 9000), a, g * .5); pose(boum(f, .7, 6) + .9 * br(.7, 90, 6000) * np.exp(-u(.7) * 14), a, g); crac(a + .01, g * .4)
def galop(a, b): [(pose(boum(rng.uniform(80, 120), .12, 28), k, .6), pose(br(.09, 400, 3500) * np.exp(-u(.09) * 40), k, .35)) for k in np.arange(a, b, .118)]
def laser(a, g=.4, f0=3200, f1=300, d=.22): x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(f1 + (f0 - f1) * (1 - m) ** 2) / R; pose((np.sin(w) + .4 * np.sin(2.01 * w)) * np.sin(np.pi * m ** .6) ** 2 * .5 + br(d, 2500, 12000)[:len(x)] * np.exp(-x * 20) * .4, a, g)
def bullet(a, d, g=.5): x = u(d); m = x / d; pose(np.sin(2 * np.pi * np.cumsum(170 - 120 * np.sin(np.pi * m)) / R) * np.sin(np.pi * m) * .9 + br(d, 80, 600)[:len(x)] * np.sin(np.pi * m) ** 2 * .7, a, g)
# --- instruments de la fête : derbouka, youyous, foule
doum = lambda g=1.: g * (boum(82, .34, 11))
def tek(f=640): x = u(.12); return .5 * np.sin(2 * np.pi * f * x) * np.exp(-x * 55) + .8 * br(.12, 1500, 9000)[:len(x)] * np.exp(-x * 60)
def derb(a, b, bt=.23, g=.5, plus=0):      # maqsum ; plus : roulements
    k = 0
    while a + k * bt < b - .02:
        q = k % 8; x = a + k * bt
        if q in (0, 4): pose(doum(), x, g)
        elif q in (1, 3, 6): pose(tek(), x, g * .8)
        else: pose(tek(820), x, g * .28)
        if plus: pose(tek(900), x + bt / 2, g * .35 * plus)
        k += 1
def youyou(a, d=1.3, f=1050, g=.2): x = u(d); w = f * (1 + .10 * np.sign(np.sin(2 * np.pi * 11.5 * x)) * .8 + .04 * x / d); p = 2 * np.pi * np.cumsum(w) / R; pose(rev((np.sin(p) + .45 * np.sin(2 * p) + .22 * np.sin(3 * p)) * (.65 + .35 * np.sin(2 * np.pi * 23 * x)) * np.minimum(1, x / .06) * np.minimum(1, (d - x) / .2), 1.2, .30), a, g)
foule_ = lambda d: br(d, 250, 1800)[:int(d * R)] * (.7 + .3 * np.sin(2 * np.pi * 3.1 * u(d)[:int(d * R)])) * .10
vent = lambda d: br(d, 120, 700)[:int(d * R)] * .16 * (.6 + .4 * np.sin(2 * np.pi * .35 * u(d)[:int(d * R)]))
feu = lambda d: br(d, 60, 900)[:int(d * R)] * .16
def pas(a, b, e=.5, g=.22): [pose(br(.12, 400, 3000) * np.sin(np.pi * u(.12) / .12) ** 2, x, g) for x in np.arange(a, b, e)]
def sable(a, d, g=.6): x = u(d); pose(br(d, 700, 8000)[:len(x)] * np.sin(np.pi * x / d) ** 1.5, a, g)
def debris(a, n=9, g=.5): [pose(boum(rng.uniform(60, 130), .2, 20) + .7 * br(.2, 150, 2500) * np.exp(-u(.2) * 24), a + rng.exponential(.18), g) for _ in range(n)]
def pouf_(a, g=.5): pose(br(.30, 200, 3500) * np.exp(-u(.30) * 14), a, g); pose(boum(110, .14, 24), a, g * .8)
def aura_(a, b, g=.13): ambiance(a, b, lambda d: (br(d, 90, 900)[:int(d * R)] + .5 * br(d, 1500, 6000)[:int(d * R)]) * g * (.75 + .25 * np.sin(2 * np.pi * 9 * u(d)[:int(d * R)])))
for c in (2.0, 6.8, 9.1, 12.3, 15.9, 19.45, 22.6, 35.35, 39.0, 43.3, 47.15, 52.3, 59.1, 62.7, 65.9, 70.3, 76.4): fouet(c, .22)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
# le public : rumeur continue + clameurs
def clameur(a, b, g=.3, d0=.12): ambiance(a, b, lambda d: (br(d, 350, 1500)[:int(d * R)] + .55 * br(d, 1500, 4200)[:int(d * R)]) * g * np.minimum(1, u(d)[:int(d * R)] / d0) * (.72 + .16 * np.sin(2 * np.pi * 2.7 * u(d)[:int(d * R)]) + .12 * np.sin(2 * np.pi * 5.3 * u(d)[:int(d * R)])))
def sifflet(a, g=.05, f=2300): x = u(.55); pose(np.sin(2 * np.pi * np.cumsum(f + 500 * np.sin(np.pi * x / .55) ** 2) / R) * np.sin(np.pi * x / .55) ** .7, a, g)
def claps(a, b, bt=60 / 98, g=.20): [pose(sum(np.pad(br(.05, 900, 5200) * np.exp(-u(.05) * 70), (int(rng.uniform(0, .03) * R), 0))[:int(.05 * R)] for _ in range(6)), x, g) for x in np.arange(a, b, bt)]
def H(nom, at, g=1.25, e=14, salle_=0): v = voix(nom); dire(rev(v, .7, .12) if salle_ else v, at, g, e)
VX = dict(h01=9.65, p01=12.35, h02=15.95, p02=19.5, p03=22.65, h03=31.35, p04=35.4, h04=39.6, p05=43.35, h05=47.2, p06=52.35, h06=55.2, h07=60.65, h08=62.8, h09=78.35)
FO = dict(h01=1.5, h03=1.35, h06=1.35, h07=1.45, h09=1.5)
for nom, at in VX.items(): H(nom, at, FO.get(nom, 1.25), 14, at > 77 or nom in ('h01',))
# --- la maison : craquements, coeur, boîte à musique, souffle
def grince(a, d=.7, g=.16, f0=310): x = u(d); w = 2 * np.pi * np.cumsum(f0 * (1 + .35 * np.sin(2 * np.pi * 1.3 * x) + .05 * np.sin(2 * np.pi * 31 * x))) / R; pose(np.sign(np.sin(w)) * .5 * (.5 + .5 * np.sin(2 * np.pi * 47 * x)) * np.sin(np.pi * x / d) ** .8, a, g)
def plancher(a, g=.35): pose(boum(95, .16, 22), a, g); crac(a + .02, g * .25)
def boite(a, notes, bt=.30, g=.13, faux=0):      # boîte à musique (air original)
    for q_, m_ in enumerate(notes):
        if m_: x = u(1.4); f = 440 * 2 ** ((m_ + faux * rz.uniform(-.35, .35) - 69) / 12); pose(sum(np.sin(2 * np.pi * f * h_ * x) * np.exp(-x * z_) * a_ for h_, z_, a_ in ((1, 3.2, 1), (2.76, 7, .35), (5.4, 13, .18))), a + q_ * bt, g)
AIR = (86, 89, 93, 92, 89, 86, 85, 86, 82, 85, 86, 81)
def souffle(a, b, g=.16): ambiance(a, b, lambda d: g * (br(d, 60, 420)[:int(d * R)] + .35 * br(d, 500, 1500)[:int(d * R)] * (.5 + .5 * np.sin(2 * np.pi * .4 * u(d)[:int(d * R)]))))
def drone(a, b, notes=(26, 33, 38, 39), g=.030): nappe(a, b, notes, g)
def cri_(a, d=.6, g=.22, f=900): x = u(d); w = 2 * np.pi * np.cumsum(f * (1 + .5 * x / d + .08 * np.sin(2 * np.pi * 37 * x))) / R; pose(rev((np.sin(w) + .5 * np.sin(2.03 * w) + .3 * np.sin(3.1 * w)) * np.sin(np.pi * x / d) ** .5, .8, .3), a, g)
def bois_(a, g=1.): pose(boum(120, .25, 16) + .8 * br(.25, 200, 3500) * np.exp(-u(.25) * 22), a, g); crac(a + .01, g * .5); crac(a + .07, g * .3)
def rock(a, b, g=.32): [(pose(doum(1.2), x, g), pose(doum(), x + .306, g * .8), pose(tek(300), x + .612, g), pose(tek(300), x + .918, g * .8)) for x in np.arange(a, b - .9, 1.2245)]
def toc(a, g=1.6): pose(boum(150, .16, 24) + .9 * br(.16, 300, 3800) * np.exp(-u(.16) * 34), a, g); pose(boum(72, .25, 14), a, g * .8)
def jnoun(a, d=1.2, g=.26, f=620):      # cri de jnoun : hurlement qui se déchire, avec un grondement dessous
    x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(f * (1 + .75 * np.sin(np.pi * m) + .07 * np.sin(2 * np.pi * 29 * x) + .03 * np.sin(2 * np.pi * 71 * x))) / R; s_ = (np.sin(w) + .6 * np.sin(1.51 * w) + .45 * np.sin(2.02 * w) + .3 * np.sin(3.07 * w)) * (.7 + .3 * np.sin(2 * np.pi * 41 * x)) + .7 * br(d, 900, 5200)[:len(x)] * np.sin(np.pi * m); pose(rev(np.tanh(s_ * 1.4) * np.sin(np.pi * m) ** .6, 1.8, .55), a, g); w2 = 2 * np.pi * np.cumsum(70 + 26 * np.sin(np.pi * m)) / R; pose(np.sign(np.sin(w2)) * (.5 + .5 * np.sin(2 * np.pi * 23 * x)) * np.sin(np.pi * m) * .5, a, g * .7)
def murmure(nom, at, f, g=.22): v = voix(nom)[::-1]; y_ = np.interp(np.arange(0, len(v) - 1, f), np.arange(len(v)), v); pose(rev(bp(y_, 500, 5000), 1.6, .6), at, g)
def bat_(a, b, g=.10): [(pose(br(.05, 700, 4200) * np.sin(np.pi * u(.05) / .05) ** 2, x, g * rng.uniform(.5, 1.2))) for x in np.arange(a, b, .062)]; [pose(np.sin(2 * np.pi * 5200 * u(.05) * (1 - 2 * u(.05))) * np.sin(np.pi * u(.05) / .05) ** 2, x, g * .5) for x in np.arange(a, b, .31)]
def cles(a, g=.12): [pose(sum(np.sin(2 * np.pi * f * u(.16)) * np.exp(-u(.16) * 34) for f in (3900 * q_, 5300 * q_, 7100 * q_)), a + k_, g) for k_, q_ in ((0, 1), (.06, 1.1), (.11, .93), (.19, 1.05), (.27, .98))]
def neige_(d): return br(d, 900, 12000)[:int(d * R)] * (.7 + .3 * np.sign(np.sin(2 * np.pi * 17 * u(d)[:int(d * R)])))
def tissu_(a, g=.5): pose(br(.22, 500, 6500) * np.sin(np.pi * u(.22) / .22) ** 2, a, g)
# --- ACCROCHE : orage, cris, chauves-souris
pose(br(.05, 1500, 9000), .13, 1.0); tonnerre(.14, 1.7, 2.0); jnoun(.30, 1.3, .30); drone(0, 2.0, (26, 33, 38, 39), .045); souffle(0, 2.0, .20); bat_(.5, 2.0); eclairs(.1, .5, 6, .2); tonnerre(1.02, 1.0, 1.0)
# --- CHEZ HASNI
[pouf_(a, .10) for a in (4.75,)]; tissu_(5.5, .10)
pose(br(.35, 300, 1600) * np.sin(np.pi * u(.35) / .35) ** 2, 5.6, .30)
[toc(a) for a in (6.90, 7.25, 7.60)]; [toc(a, 1.0) for a in (9.10, 9.34)]
tissu_(8.32, .45); fouet(8.35, .5, .25); [plancher(a, .4) for a in (8.75, 8.95)]
grince(9.38, .2, .10, 420); fouet(9.56, .8, .24); cogne(9.68, 60, 1.1); bois_(9.68, 1.2)
bois_(22.52, .7); tissu_(22.75, .35); ding(23.0, .10)
# --- LA VIDEO : grésillement, pas, cri, coupure
ambiance(26.2, 30.75, lambda d: .030 * br(d, 1500, 7000)[:int(d * R)] + .05 * np.sin(2 * np.pi * 50 * u(d)[:int(d * R)]) + .025 * np.sin(2 * np.pi * 150 * u(d)[:int(d * R)])); tele_(26.2, .5); drone(26.6, 30.3, (26, 32, 38, 39), .040)
[plancher(a, .30) for a in np.arange(26.45, 28.6, .449)]; battement(28.0, .7); battement(28.75, .9); battement(29.3, 1.1); murmure('p06', 27.9, .72, .30); montee(28.5, 1.22, .35, 60, 800)
pose(br(.03, 1500, 9000), 29.74, 1.2); tele_(29.74, 1.0); cogne(29.75, 34, 2.0); jnoun(30.37, .75, .60, 900); cogne(30.38, 40, 2.4); battement(30.05, .9)
ambiance(30.73, 31.28, lambda d: .20 * neige_(d)); tele_(31.26, .8)
# --- LA DISCUSSION
[pose(boum(260, .08, 40), a, .4) for a in (36.05, 45.5)]; drone(35.4, 39.0, (38, 41, 45), .016); cogne(39.12, 60, .7); drone(43.3, 47.0, (38, 41, 45), .016)
[plancher(a, .32) for a in (54.62, 55.1, 55.55)]; fouet(55.3, .4, .22); fouet(56.55, .5, .22)
tissu_(59.18, .5); fouet(59.42, .7, .24); pose(br(.06, 700, 5000), 59.46, .9); cles(59.95, .16); cles(60.35, .09); cogne(60.70, 60, .8); cles(61.2, .10)
# --- LE DEPART
grince(62.75, .5, .08, 330); cles(63.3, .06); bois_(65.80, 1.3)
x_ = u(.6); pose(br(.6, 200, 2200) * (.5 + .5 * np.sin(2 * np.pi * 9 * x_)) * .5, 65.80, .5); ambiance(65.95, 71.6, lambda d: moteur(d, 38, .10)); fouet(66.6, .3, .5); fouet(68.0, .3, .5); [fouet(a, .16, .4) for a in (68.6, 69.3, 70.0)]
# --- L'HOTEL
souffle(70.3, 84.0, .17); drone(70.3, 77.6, (26, 33, 38, 39), .042); drone(77.6, 81.2, (26, 33, 38), .022); drone(81.2, 84.0, (24, 31, 36, 37), .05); pose(br(.4, 900, 4200) * np.sin(np.pi * u(.4) / .4), 71.45, .22); [bois_(a, .8) for a in (72.05, 72.22)]
for a_, g_ in ((70.86, 1.5), (72.76, 1.7), (74.06, 1.4), (74.36, 1.2), (75.56, 2.2), (77.11, 1.3), (78.02, .8), (81.31, 1.8), (82.91, 1.0)): tonnerre(a_, g_, 2.0); pose(br(.03, 1500, 9000), a_, g_ * .5)
jnoun(72.9, 1.4, .24, 560); jnoun(73.9, 1.1, .20, 880); jnoun(74.6, 1.5, .26, 480); jnoun(75.62, 1.6, .42, 380); cri_(73.4, .9, .12, 1300); cri_(75.0, .9, .13, 1050); murmure('h05', 72.4, .66, .30); murmure('p05', 73.9, 1.3, .20); bat_(72.3, 76.4, .16); [cogne(a, 34, 1.0) for a in (75.56,)]
murmure('p04', 76.3, .6, .35); battement(76.5, 1.0); battement(77.0, 1.2); grince(76.7, .8, .14, 240); jnoun(77.12, .62, .40, 700)
fouet(78.0, .6, .3); jnoun(80.0, 1.0, .07, 600); ding(80.42, .30)
cogne(81.30, 36, 2.0); cogne(81.52, 44, 1.8); jnoun(81.6, 1.6, .28, 420); ding(82.08, .10); bat_(81.2, 83.4, .08); tele_(83.86, .9); cogne(83.86, 40, 1.2)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
