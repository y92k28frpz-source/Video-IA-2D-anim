# Son de La boîte de nuit des jnouns (synthèse + voix) : python3 son.py sortie.wav bus.npy
import sys
from montage import vers, FIN
D9 = FIN; src = open('../_test-baston/son.py').read(); exec(src[:src.index('# musique')].replace('D = 31.2', f'D = {D9}')); exec(src[src.index('def crac('):src.index('crac(.13')]); rz = np.random.default_rng(3); exec(src[src.index('def eclairs('):src.index('eclairs(14.0')])
POSE, DIRE = pose, dire   # à partir d'ici, tous les temps sont en « temps scène » (voir montage.py)
DEC = 0.   # décalage du bloc en cours (secondes)
def pose(s, at, g=1.): POSE(s, vers(at + DEC), g)
def dire(s, at, g=1., e=13.): DIRE(s, vers(at + DEC), g, e)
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
def murmure(a, b, g=.16): [pose(voix('r3', .1 + .5 * rng.random(), 2.6, .3) * (.5 + .5 * rng.random()), x, g) for x in np.arange(a, b, .9)]
for c in (2.0, 4.05, 5.6, 7.2, 9.0, 10.15, 11.7, 13.05, 14.85, 16.6, 18.3, 22.2, 23.4, 26.45, 27.8, 29.35, 32.0, 33.9, 37.8, 40.1, 45.7, 47.2, 48.4, 59.7, 62.75, 65.4): fouet(c, .28)
H = lambda n, at, g=1.2, e=14: dire(voix(n), at, g, e)
def tch(a, g=.6): pose(br(.10, 1200, 9000) * np.exp(-u(.10) * 30), a, g); pose(boum(170, .10, 30), a, g * .8)          # canne qui cogne le sol
def pouf_(a, g=.5): pose(br(.30, 200, 3500) * np.exp(-u(.30) * 14), a, g); pose(boum(110, .14, 24), a, g * .8)
def aura_(a, b, g=.13): ambiance(a, b, lambda d: (br(d, 90, 900)[:int(d * R)] + .5 * br(d, 1500, 6000)[:int(d * R)]) * g * (.75 + .25 * np.sin(2 * np.pi * 9 * u(d)[:int(d * R)])))
# --- eau, vapeur, savon
def coule(a, b, g=.16, lo=500, hi=7000): ambiance(a, b, lambda d: (br(d, lo, hi)[:int(d * R)] + .8 * br(d, 150, 900)[:int(d * R)]) * g * (.8 + .2 * np.sin(2 * np.pi * 7 * u(d)[:int(d * R)])))
def plouf(a, g=1.): pose(br(.9, 200, 6000) * np.exp(-u(.9) * 5) * np.minimum(1, u(.9) / .015), a, g); pose(boum(70, .4, 9), a, g); [goutte(a + .1 + rng.exponential(.22), g * .25) for _ in range(10)]
def pschit(a, d=1., g=.4): x = u(d); pose(br(d, 2500, 13000)[:len(x)] * np.minimum(1, x / .03) * np.exp(-x * 3 / d), a, g)
def frotte(a, b, e=.137, g=.5): [pose(br(.11, 900 if k % 2 else 1400, 8000) * np.sin(np.pi * u(.11) / .11) ** 1.5, x, g) for k, x in enumerate(np.arange(a, b, e))]
def glisse(a, g=.3): x = u(.38); pose(np.sin(2 * np.pi * np.cumsum(500 + 1500 * (x / .38) ** 1.5) / R) * np.sin(np.pi * x / .38) ** 1.3 + .15 * br(.38, 1500, 7000)[:len(x)], a, g); pose(boum(95, .16, 20) + .5 * br(.16, 200, 2500) * np.exp(-u(.16) * 26), a + .42, g * 2.2)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
def goutter(a, b, g=.14, e=.6):
    t0 = a
    while t0 < b: goutte(t0, g * rng.uniform(.5, 1.2)); t0 += rng.exponential(e) + .12
salle = lambda d: br(d, 80, 700)[:int(d * R)] * .06
N_ = H
BT = 60 / 118
def rayure(a, g=.5):      # disque qu'on raye
    x = u(.42); f = 500 + 2600 * np.abs(np.sin(2 * np.pi * 3.1 * x)) * np.exp(-x * 2); pose((np.sin(2 * np.pi * np.cumsum(f) / R) * .5 + br(.42, 900, 7000)[:len(x)] * .8) * np.abs(np.sin(2 * np.pi * 3.1 * x)) ** .6 * np.exp(-x * 2.2), a, g)
def larsen(a, d=.7, g=.12): x = u(d); m = x / d; pose((np.sin(2 * np.pi * (2350 * x + 30 * np.sin(2 * np.pi * 6 * x))) + .4 * np.sin(2 * np.pi * 4710 * x)) * m ** 1.5 * np.minimum(1, (d - x) / .03), a, g)
def basse_(a, g=1.8): pose(boum(38, 1.1, 3.2), a, g); pose(boum(62, .5, 7), a, g * .7); pose(br(.5, 40, 900) * np.exp(-u(.5) * 9), a, g * .4)
def temps_(a, b, g=.5): [pose(boum(58, .20, 16), k * BT, g) for k in range(int(np.ceil(a / BT)), int(b / BT))]
def pieds_(a, b, g=.3): [pose(br(.10, 200, 2600) * np.exp(-u(.10) * 38) + .6 * boum(120, .10, 34), k * BT + d, g) for k in range(int(np.ceil(a / BT)), int(b / BT)) for d in (0, .02, .045)]
def grillons(a, b, g=.05): [pose(np.sin(2 * np.pi * 4300 * u(.05)) * np.sin(np.pi * u(.05) / .05), x + d, g) for x in np.arange(a, b, .55) for d in (0, .07, .14)]
def ricane(a, g=.2): pose(voix('r3', .1, 1.4, .3), a, g)
# --- LE DEBUT : devant la boîte, puis la règle du jeu
ambiance(0, 2.0, vent); temps_(0, 2.0, .35); N_('a1n', .05); pas(.12, 1.95, .5, .24); [tch(a, .35) for a in (.3, 1.3)]; [pose(tek(900), a, .10) for a in (.6, 1.4)]
ambiance(2.0, 7.2, foule_); pieds_(2.0, 5.55, .28); youyou(2.05, 1.1, 1000, .05); N_('a2n', 3.95); [glisse(a, .10) for a in (4.35, 4.95)]
fouet(5.95, .8, .36); cogne(6.02, 44, 1.3); pose(gong(62, .8), 6.02, .30); pose(gong(74, .9), 6.03, .16); debris(6.05, 5, .25); ricane(6.45, .16); hurle('r1', 6.5, .14)
H('a3h', 7.3, 1.25); ambiance(7.2, 9.0, vent); temps_(7.2, 9.0, .25); ambiance(9.0, 20.8, foule_); pas(9.05, 10.1, .5, .22); [tch(a, .35) for a in (9.2, 10.0)]
# --- LE MIROIR, LE BARMAN
nappe(10.15, 13.0, (38, 39, 45), .10); [battement(a, .6) for a in (10.4, 11.3, 12.2)]; N_('b1n', 10.15, 1.2); ding(13.12, .07); H('06h', 13.15)
dire(rev(voix('b3m'), .5, .08), 15.0, 1.25, 14); battement(15.9, .7); pose(gong(62, .8), 16.66, .16); battement(17.2, .7); [pose(gong(m, .4), a, .05) for m, a in ((74, 17.0), (69, 17.5), (74, 17.95))]
H('b4h', 18.4, 1.3); rayure(20.62, .20)
DEC = -.1
tele_(20.90, 1.1); rayure(20.92, .35); [pose(np.sin(2 * np.pi * 60 * u(.10)) * .3 + br(.10, 2000, 9000) * .25, a, .3) for a in (20.98, 21.10)]; battement(21.05, .9); [os_(a, .7) for a in (21.22, 21.27, 21.33)]; pose(boum(180, .12, 26), 21.24, 1.1); pose(sum(gong(m, .9) for m in (86, 87, 93)), 21.24, .10); battement(21.75, 1.); montee(21.8, .54, .3)
DEC = 0
# --- LA BASTON
N_('c1n', 22.25, 1.25); galop(22.3, 25.0); ricane(22.35, .28); ricane(23.4, .26); ricane(24.2, .22); hurle('r1', 23.3, .26)
DEC = .95
H('10j', 24.3, 1.45, 12); montee(24.2, .30, .3, 60, 400); [basse_(a, g) for a, g in ((24.42, 1.6), (24.62, 1.6), (24.82, 1.9))]; eclairs(24.4, 25.5, 8, .16); aura_(24.4, 25.6, .10)
DEC = 0
N_('c3n', 26.5, 1.3); [(tch(a, .8), basse_(a, 1.3)) for a in (26.87, 27.37)]; eclairs(26.87, 27.7, 6, .12); pieds_(27.4, 35.7, .30); [pose(boum(38, .5, 6), k * BT, .7) for k in range(55, 58)]; youyou(28.3, .9, 950, .05)
H('c5h', 29.45, 1.25)
DEC = 1.9
sable(27.8, 1.2, .35); aura_(27.9, 29.7, .09); pose(gong(45, .9), 28.1, .14)
DEC = 2.3
N_('13n', 29.75, 1.3)
for j in range(8): a = 29.7 + .46 * j; a < 33.2 and (fouet(a + .10, .6, .22), frappe(a + .13, 58 + 5 * (j % 3), 1.05), fouet(a + .32, .4, .3))
debris(30.6, 8, .4); hurle('r1', 31.75, .32); debris(32.6, 8, .4); ricane(31.0, .18)
# --- LA REPETITION
H('14j', 33.5, 1.4, 12); [pose(np.sin(2 * np.pi * 1900 * u(.10)) * np.minimum(1, (.10 - u(.10)) / .02) * .4 + br(.10, 1500, 8000) * .1, a, .14) for a in (35.40, 35.52)]; ambiance(33.4, 40.2, lambda d: salle(d) * .5)
DEC = 0
N_('c8n', 37.75, 1.25); pieds_(35.8, 41.55, .40); [pose(br(.05, 900, 9000) * np.exp(-u(.05) * 60), k * BT, .5) for k in range(72, 82) if k % 2]
pouf_(41.2, .7); rayure(41.6, .45); grillons(41.85, 42.5, .06); goutte(42.2, .12)
# --- LE PATRON
DEC = 2.4
cogne(40.2, 32, 2.4); debris(40.2, 14, .6); larsen(40.0, .4, .10); dire(rev(voix('d1m'), .7, .12), 40.4, 1.5, 14); [cogne(a, 40, .8) for a in (40.9, 41.4, 41.9)]; pschit(40.25, 1.4, .3)
ambiance(40.2, 54.8, lambda d: moteur(d, 41, .035))
DEC = 0; N_('d2n', 44.5, 1.35); DEC = 1.7
pose(rev(voix('r1', 0, .7, .2), .8, .2), 44.0, .28); montee(44.05, .33, .3); coule(44.38, 45.15, .30, 300, 5000); plouf(44.42, .9); [goutte(a, .22) for a in (45.2, 45.35, 45.5)]
[goutte(a, .30) for a in (45.8, 46.35, 46.9, 47.35, 47.8, 48.6)]; pose(boum(60, .5, 8), 45.52, .7); battement(46.6, .7); battement(47.45, .8)
DEC = .7
H('20h', 48.0, 1.35, 15)
cogne(49.9, 38, 1.4); montee(49.7, 1.8, .45, 50, 900); aura_(49.8, 54.8, .13); eclairs(50.0, 51.4, 12, .2); pose(gong(45, .9), 49.9, .2)
# --- LE MICRO GEANT
larsen(51.45, .30, .10); H('22j', 51.75, 1.5, 11); cogne(51.95, 36, 1.3); montee(51.9, 1.0, .45, 60, 900); eclairs(51.6, 53.4, 14, .2); [cogne(51.95 + .28 * k, 44 - 3 * k, .8 + .1 * k) for k in range(5)]
montee(53.45, 1.85, .6, 80, 2400); fouet(53.7, .9, .4); fouet(54.85, 1., .5); eclairs(53.5, 55.3, 14, .2); hurle('r1', 54.5, .30)
pose(br(.03, 1500, 9000), 55.59, 1.3); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 55.60, 2.2); frappe(55.60, 32, 3.0); pose(boum(26, 1.4, 2.6), 55.60, 2.); pose(gong(38, .9), 55.61, .6); pose(boum(56, .5, 7) + .5 * gong(38, .5), 55.76, 1.2)
cogne(56.5, 34, 1.8); fouet(56.7, 1., .4); pose(rev(voix('r1', .1, 1.1, .3), 1., .3), 56.52, .5); cogne(56.92, 46, 2.2); verre_(56.93, 1.0, 40); pose(gong(50, .9), 56.93, .35); debris(57.0, 8, .4); [verre_(a, .16, 6) for a in (57.4, 57.75, 58.1)]; N_('d5n', 56.85, 1.35, 13)
DEC = 0
# --- TOUT LE MONDE DANSE
ambiance(59.7, 67.82, foule_); pieds_(59.7, 67.6, .34); youyou(59.65, 1.2, 1050, .06); H('e1h', 59.85, 1.25); N_('25n', 62.8, 1.25); youyou(64.4, .9, 980, .05); H('26h', 65.55, 1.35, 15); pouf_(66.2, .5); [verre_(a, .06, 4) for a in (61.0, 63.6)]; cogne(67.8, 40, 1.2)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
