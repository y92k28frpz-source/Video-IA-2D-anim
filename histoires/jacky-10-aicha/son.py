# Son de Aïcha Kandicha ép. 01 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
def murmure(a, b, g=.16): [pose(voix('05b', .1 + .5 * rng.random(), 2.6, .3) * (.5 + .5 * rng.random()), x, g) for x in np.arange(a, b, .9)]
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
def ricane(a, g=.2): pose(voix('05b', .1, 1.2, .3), a, g)
# --- la machine, les chaînes, le géant
def chaine_(a, n0=8, g=.4, e=.05):
    for q in range(n0): f = rng.uniform(1500, 4200); x = u(.10); pose(sum(np.sin(2 * np.pi * f * w * x) for w in (1, 1.47, 2.13)) * np.exp(-x * rng.uniform(35, 70)) * .4 + br(.10, 2500, 9000)[:len(x)] * np.exp(-x * 80) * .5, a + q * e + rng.uniform(0, .03), g * rng.uniform(.4, 1))
def cran(a, g=.4): pose(br(.03, 1200, 7000) * np.exp(-u(.03) * 90), a, g); pose(boum(210, .06, 50), a, g * .8)
def geant_(a, d=.9, g=.4, f0=62): x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(f0 * (1 + .15 * np.sin(np.pi * m) + .04 * np.sin(2 * np.pi * 7 * x))) / R; pose(rev((np.sign(np.sin(w)) * .5 + np.sin(w * 2.01) * .6 + br(d, 80, 700)[:len(x)] * .7) * (.6 + .4 * np.sin(2 * np.pi * 23 * x)) * np.sin(np.pi * m) ** .6, 1.2, .3), a, g)
def renifle(a, g=.3): [pose(br(.16, 700, 4200) * np.sin(np.pi * u(.16) / .16) ** 2, a + q * .20, g) for q in range(3)]
def ventre_(a, g=.6): x = u(.75); f = 85 + 45 * np.sin(2 * np.pi * 2.6 * x) + 30 * np.sin(2 * np.pi * 7.3 * x); w = 2 * np.pi * np.cumsum(f) / R; pose((np.sin(w) + .5 * np.sin(2 * w) + .3 * np.sin(3 * w)) * (.5 + .5 * np.sin(2 * np.pi * 13 * x)) * np.sin(np.pi * x / .75) ** .7, a, g)
def couic(a, g=.5): x = u(.24); f = 1300 + 900 * np.sin(np.pi * x / .24) + 70 * np.sin(2 * np.pi * 43 * x); pose((np.sin(2 * np.pi * np.cumsum(f) / R) + .4 * np.sin(4 * np.pi * np.cumsum(f) / R)) * np.sin(np.pi * x / .24) ** .5, a, g)
def portail_(a, b, g=.2): ambiance(a, b, lambda d: g * (np.sin(2 * np.pi * np.cumsum(70 + 18 * np.sin(2 * np.pi * 3.2 * u(d))) / R) + .5 * np.sin(2 * np.pi * np.cumsum(141 + 30 * np.sin(2 * np.pi * 5.1 * u(d))) / R) + 1.1 * br(d, 200, 3200)[:len(u(d))] * (.6 + .4 * np.sin(2 * np.pi * 4.4 * u(d)))))
def oiseau(a, g=.12):
    for q in range(3): x = u(.09); f = rng.uniform(2600, 3600); pose(np.sin(2 * np.pi * np.cumsum(f + 900 * np.sin(np.pi * x / .09)) / R) * np.sin(np.pi * x / .09), a + q * .11, g)
def note_(a, m, g=.12): x = u(.8); f = 440 * 2 ** ((m - 69) / 12); pose((np.sin(2 * np.pi * f * x) + .4 * np.sin(4 * np.pi * f * x) * np.exp(-x * 4)) * np.exp(-x * 5) * np.minimum(1, x / .005), a, g)
def crisse(a, d=.5, g=.2): x = u(d); w = 2 * np.pi * np.cumsum(980 + 160 * np.sin(2 * np.pi * 5 * x) - 260 * x / d) / R; pose((np.sin(w) + .6 * np.sin(1.51 * w) + .4 * np.sin(2.03 * w) + .8 * br(d, 900, 5000)[:len(x)]) * np.minimum(1, x / .04) * np.minimum(1, (d - x) / .10), a, g)
def grince(a, d=.9, g=.14): x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(260 + 240 * m + 60 * np.sin(2 * np.pi * 4 * x)) / R; pose(rev(np.sign(np.sin(w)) * (.5 + .5 * np.sin(2 * np.pi * (18 + 14 * m) * x)) * np.sin(np.pi * m) ** .5 * .5, 1.2, .3), a, g)
def souffle(a, d=1.2, g=.18): x = u(d); m = x / d; pose(rev(br(d, 500, 3200)[:len(x)] * np.sin(np.pi * m) ** 2 * (.7 + .3 * np.sin(2 * np.pi * 7 * x)), 1.4, .4), a, g)
def coup_(a, g=.5): pose(boum(44, .9, 5), a, g * 1.6); pose(gong(62, .9), a, g * .35); pose(gong(63, .9), a + .01, g * .3)
def gresille(a, d, g=.12): x = u(d); pose(br(d, 1200, 7000)[:len(x)] * (rng.random(len(x)) ** 6 + .25) * np.minimum(1, x / .02) * np.minimum(1, (d - x) / .02), a, g)
dehors = lambda d: moteur(d, 40, .11) + pluie(d, .055)
nuit = lambda d: pluie(d, .05) + .6 * vent(d)
# --- LA FETE FORAINE, LE BALLON
foire_ = lambda d: .9 * vent(d) + pluie(d, .006)
def etire_(a, d=.9, g=.2, f0=260, f1=900): x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * m + 40 * np.sin(2 * np.pi * 17 * x)) / R; pose((np.sin(w) + .5 * np.sign(np.sin(w * .5)) * np.sin(3 * w)) * (.55 + .45 * np.sin(2 * np.pi * (26 + 20 * m) * x)) * np.sin(np.pi * m) ** .5 * .6 + br(d, 1500, 6000)[:len(x)] * np.sin(np.pi * m) * .15, a, g)      # caoutchouc qui couine
def gonfle(a, d=.6, g=.25): x = u(d); m = x / d; pose(br(d, 600, 5000)[:len(x)] * np.sin(np.pi * m ** .7) ** 1.5 + .35 * np.sin(2 * np.pi * np.cumsum(120 + 260 * m) / R) * np.sin(np.pi * m), a, g)
def eclate(a, g=1.): pose(br(.03, 800, 14000) * np.exp(-u(.03) * 60), a, g * 1.3); pose(br(.18, 300, 7000) * np.exp(-u(.18) * 30), a, g); pose(boum(95, .20, 18), a, g)
def grille_(a, g=.5): pose(boum(120, .08, 40), a, g); pose(br(.05, 1500, 9000) * np.exp(-u(.05) * 70), a, g); x = u(.14); pose(np.sign(np.sin(2 * np.pi * 100 * x)) * np.exp(-x * 14) * .25, a, g * .6)      # la lumière qui claque
def rires(a, b, g=.12):      # enfants : petits cris de joie synthétiques
    for y in np.arange(a, b, .16): f = rng.uniform(620, 1100); x = u(.17); w = 2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(np.pi * x / .17))) / R; pose((np.sin(w) + .6 * np.sin(2 * w) + .35 * np.sin(3 * w) + .2 * np.sin(4 * w)) * np.sin(np.pi * x / .17) ** 1.2, y + rng.uniform(-.05, .05), g * rng.uniform(.5, 1))
def onde(a, g=.3, d=.9): x = u(d); m = x / d; pose(rev(np.sin(2 * np.pi * np.cumsum(900 - 500 * m + 60 * np.sin(2 * np.pi * 8 * x)) / R) * np.sin(np.pi * m) ** .5 * np.exp(-x * 2) + .3 * br(d, 1500, 8000)[:len(x)] * np.exp(-x * 8), 1.2, .4), a, g)      # la vitre qui ondule comme de l'eau
def couine(a, d=.3, g=.14, f0=900, f1=1500): x = u(d); m = x / d; pose((np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * m + 50 * np.sin(2 * np.pi * 31 * x)) / R)) * np.sin(np.pi * m) ** .7, a, g)
def pas_(a, g=.28): pose(boum(150, .08, 40), a, g); pose(br(.06, 1500, 7000) * np.exp(-u(.06) * 60), a, g * .6)
muette_ = lambda d: vent(d) * .35
# --- l'hôtel : couloir vide, horloge, bois, chairs, chuchotements
couloir_ = lambda d: vent(d) * .32 + br(d, 40, 160)[:int(d * R)] * .10 * (.7 + .3 * np.sin(2 * np.pi * .23 * u(d)[:int(d * R)]))
piece_ = lambda d: br(d, 35, 140)[:int(d * R)] * .15 * (.6 + .4 * np.sin(2 * np.pi * .4 * u(d)[:int(d * R)])) + br(d, 300, 1400)[:int(d * R)] * .012
def tic(a, b, g=.10, e=.5): [(pose(br(.02, 2000, 8000) * np.exp(-u(.02) * 200), x, g), pose(boum(900 if q % 2 else 700, .03, 90), x, g * .7)) for q, x in enumerate(np.arange(a, b, e))]
def souffles(a, b, g=.10, e=1.7):      # respiration tout près
    for x in np.arange(a, b, e): d = u(.75); pose(rev(br(.75, 350, 1900)[:len(d)] * np.sin(np.pi * d / .75) ** 2, .8, .25), x, g); pose(rev(br(.6, 250, 1200)[:len(u(.6))] * np.sin(np.pi * u(.6) / .6) ** 2, .8, .25), x + .85, g * .7)
def chuchot(a, b, g=.12):      # dizaines de voix à l'envers, sans mot
    for x in np.arange(a, b, .33): z_ = voix('02b', .1 + .5 * rng.random(), 2.2, .2)[::-1]; z_ = z_[:int(.9 * R)]; q_ = np.linspace(0, 1, len(z_)); pose(bp(z_, 900, 6500) * np.sin(np.pi * q_), x, g * rng.uniform(.5, 1.2))
def chair_(a, d=.6, g=.5):      # peau qui se déchire
    x = u(d); w_ = (rng.random(len(x)) ** 9 > .55) * 1.; pose(br(d, 300, 5200)[:len(x)] * np.convolve(w_, np.exp(-np.arange(300) / 60), 'same').clip(0, 1.6) * np.minimum(1, x / .02) * np.exp(-x * 2), a, g); [goutte(a + .06 + .07 * q, g * .25) for q in range(5)]; pose(boum(70, .3, 10), a, g)
def hurlement(a, d=1.2, g=.4):      # cri inhumain, plusieurs gorges
    x = u(d); m_ = x / d
    for f in (310, 327, 466, 622, 659): w_ = 2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * m_ ** .6) + .05 * np.sin(2 * np.pi * (6 + f / 130) * x)) + 30 * bp(rng.standard_normal(len(x)), 5, 60)) / R; pose(rev((np.sin(w_) + .6 * np.sin(2 * w_) + .5 * np.sin(3.01 * w_)) * (.55 + .45 * np.sin(2 * np.pi * (37 + f / 40) * x)) * np.minimum(1, x / .03) * (1 - m_) ** .5, 1.6, .4), a, g * .22)
    pose(br(d, 700, 6000)[:len(x)] * np.minimum(1, x / .03) * (1 - m_), a, g * .5)
def poing_(a, g=1.): pose(boum(52, .7, 6), a, g * 1.7); pose(br(.18, 80, 2600) * np.exp(-u(.18) * 26), a, g); pose(rev(br(.08, 200, 1800) * np.exp(-u(.08) * 40), 1.4, .5), a, g * .4); chaine_(a + .02, 7, g * .35, .03)
def clef_(a, g=.3): ding(a, g * .5); chaine_(a, 3, g, .035)
# --- le couvent : cloche fêlée, bougies soufflées, cire, tissu
def cloche_(a, g=.5, f0=196.): x = u(4.2); pose(rev(sum(w_ * np.sin(2 * np.pi * f0 * r_ * x + .4 * np.sin(2 * np.pi * 1.3 * x)) * np.exp(-x * q_) for r_, w_, q_ in ((.5, .8, .7), (1, 1, 1.0), (1.19, .7, 1.3), (1.5, .5, 1.7), (2.02, .7, 1.9), (2.67, .35, 3), (4.1, .2, 6))) * np.minimum(1, x / .004), 2.2, .35), a, g * .35); pose(br(.03, 1200, 8000) * np.exp(-u(.03) * 80), a, g * .5)
def eteint(a, g=.5): x = u(.34); pose(br(.34, 500, 6000)[:len(x)] * np.exp(-x * 11), a, g); pose(boum(66, .4, 9), a, g * 1.3); pschit(a + .06, .7, g * .22)
def allume(a, g=.3): x = u(.30); pose(br(.30, 300, 3500)[:len(x)] * np.sin(np.pi * x / .30) ** .7, a, g); pose(boum(90, .2, 14), a, g)
def tissu(a, d=.5, g=.2): x = u(d); pose(br(d, 900, 7000)[:len(x)] * np.sin(np.pi * x / d) ** 1.2 * (.6 + .4 * np.sin(2 * np.pi * 21 * x)), a, g)
def vieux_choeur(a, b, g=.05):      # chant lointain, voyelle fermée, un peu faux
    d = b - a; x = u(d); e_ = np.minimum(1, x / .5) * np.minimum(1, (d - x) / .3)
    for m_ in (50, 57, 58, 62): w_ = 2 * np.pi * 440 * 2 ** ((m_ - 69) / 12) * x + 2.2 * np.sin(2 * np.pi * 4.7 * x + m_); pose(rev((np.sin(w_) + .5 * np.sin(2 * w_) + .16 * np.sin(3 * w_)) * e_, 2.4, .5), a, g)
nef = lambda d: couloir_(d) + .5 * piece_(d)
# --- la gare : ongles sur le carrelage (« teke teke »), trains, passage à niveau
def ongle(a, g=.5, f=1.): x = u(.09); pose((np.sin(2 * np.pi * 1250 * f * x) + .6 * np.sin(2 * np.pi * 2630 * f * x)) * np.exp(-x * 75) * .5 + br(.09, 1800, 10000)[:len(x)] * np.exp(-x * 90), a, g); pose(boum(165 * f, .09, 34), a, g * 1.1)
def teke_(a, g=.6): ongle(a, g, 1.12); ongle(a + .015, g * .4, 1.4); ongle(a + .125, g * .85, .86); ongle(a + .14, g * .35, 1.05)
def course(a, b, e, g0, g1): k_ = np.arange(a, b, e); [ongle(x, g0 + (g1 - g0) * q / len(k_), (1.12, .86)[q % 2]) for q, x in enumerate(k_)]
def klaxon(a, d=1., g=.3, f=(311, 370, 466)): x = u(d); m = x / d; pose(rev(sum(np.sin(2 * np.pi * np.cumsum(h_ * (1 - .05 * m ** 3)) / R + .3 * np.sin(2 * np.pi * h_ * 2 * x)) for h_ in f) * np.minimum(1, x / .04) * np.minimum(1, (d - x) / .10), 1.8, .35), a, g * .45)
def trainp(a, b, g=.6, e=.11):      # passage : souffle, grondement, roues sur les joints
    ambiance(a, b, lambda d: g * (br(d, 40, 380)[:int(d * R)] * 1.3 + .55 * br(d, 500, 5000)[:int(d * R)] * (.7 + .3 * np.sin(2 * np.pi * 9 * u(d)[:int(d * R)]))))
    for x in np.arange(a + .05, b - .06, e * 4): [(pose(boum(74, .12, 24), x + h_, g * 1.1), pose(br(.05, 900, 6000) * np.exp(-u(.05) * 60), x + h_, g * .5)) for h_ in (0, e)]
def arrive(a, d, g=.5): x = u(d); m = x / d; pose((br(d, 40, 420)[:len(x)] * 1.2 + .3 * br(d, 600, 5000)[:len(x)] * m) * m ** 2.2, a, g)
def passage(a, b, g=.10): [pose((np.sin(2 * np.pi * 698 * u(.24)) + .6 * np.sin(2 * np.pi * 1480 * u(.24))) * np.exp(-u(.24) * 9), x, g) for x in np.arange(a, b, .30)]
def neon(a, b, g=.018): ambiance(a, b, lambda d: g * (np.sign(np.sin(2 * np.pi * 100 * u(d))) * .5 + np.sin(2 * np.pi * 200 * u(d)) + .4 * br(d, 3000, 9000)[:len(u(d))]))
def souliers(a, b, e, g=.4): [(pose(boum(130, .08, 40), x, g), pose(br(.05, 1200, 6500) * np.exp(-u(.05) * 70), x, g * .8), pose(br(.05, 600, 3000) * np.exp(-u(.05) * 80), x + .07, g * .3)) for x in np.arange(a, b, e)]
def couture(a, g=.4): x = u(.10); pose(np.sin(2 * np.pi * np.cumsum(5200 - 2400 * x / .10) / R) * np.exp(-x * 30) * .5 + br(.10, 3000, 12000)[:len(x)] * np.exp(-x * 45), a, g); pose(boum(140, .10, 30), a + .03, g)
quai = lambda d: vent(d) * .55 + br(d, 35, 150)[:int(d * R)] * .12
# --- l'oued : eau, grenouilles au loin, sabots, coassement
def clapot(d): x = u(d)[:int(d * R)]; return br(d, 250, 1500)[:len(x)] * .07 * (.45 + .55 * np.sin(2 * np.pi * .43 * x + 1.3 * np.sin(2 * np.pi * .19 * x)) ** 2)
oued_ = lambda d: vent(d) * .42 + clapot(d)
def coasse(a, g=.5, f=96, d=.36): x = u(d); m = x / d; e_ = (.5 + .5 * np.sign(np.sin(2 * np.pi * (24 + 8 * m) * x))) * np.sin(np.pi * m) ** .5; z_ = np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .25 * m)) / R)) * e_; pose(rev(bp(z_, 250, 1900) * 1.6 + .25 * z_ * np.sin(2 * np.pi * 620 * x), .8, .2), a, g)
def loin(a, b, g=.035):      # grenouilles de l'autre rive
    for x in np.arange(a, b, .83): coasse(x + rng.uniform(0, .3), g * rng.uniform(.4, 1), rng.uniform(120, 190), .16)
def sabot(a, g=.6): pose(boum(210, .10, 34), a, g); pose(br(.05, 700, 5200) * np.exp(-u(.05) * 80), a, g * 1.1); pose(boum(95, .16, 22), a + .012, g * .8)
def surface(a, g=.5): pose(br(.22, 500, 5200) * np.exp(-u(.22) * 20) * np.minimum(1, u(.22) / .006), a, g); goutte(a + .03, g * .5); goutte(a + .10, g * .3)      # un pas sur l'eau
def vague(a, d=.8, g=.5): x = u(d); m = x / d; pose(br(d, 180, 4200)[:len(x)] * np.sin(np.pi * m ** .7) ** 1.4, a, g)
def dressee(a, d=1.0, g=.2):      # elle chante, presque une voix (hijaz)
    x = u(d); m = x / d
    for f, w_ in ((587, 1), (590, .7), (1175, .35), (1766, .16)): pose(rev(np.sin(2 * np.pi * np.cumsum(f * (1 + .06 * np.sin(np.pi * m) + .012 * np.sin(2 * np.pi * 5.6 * x))) / R) * np.sin(np.pi * m) ** .8, 2.2, .5), a, g * w_ * .4)
# --- L'APPEL
ambiance(0, 16.0, oued_); grillons(.1, 5.0, .022); loin(.3, 15.5); N_('01n', .10, 1.75); dressee(.2, 1.5, .05); surface(.55, .16); [battement(a, .35) for a in (1.8, 2.8)]
[fouet(c, .20) for c in (1.7, 3.6, 5.2, 6.8, 10.3, 14.2, 28.0, 33.8, 35.4, 45.6, 47.8)]
dire(voix('02a'), 3.70, 1.5, 13); chuchot(3.6, 5.1, .05); tissu(3.7, .6, .10)
# --- LES PIEDS
[pas_(a, .34) for a in (5.30, 5.72, 6.14, 6.56)]; [pose(br(.12, 900, 5000) * np.exp(-u(.12) * 24), a + .02, .10) for a in (5.30, 5.72, 6.14, 6.56)]; sabot(6.84, .9); pose(gong(44, .9), 6.84, .25); battement(7.2, .7); sabot(7.65, 1.); os_(7.45, .22)
H('03h', 7.95, 1.5, 15); tissu(8.0, .3, .10); sabot(9.9, .4)
# --- LES NOYÉS
N_('04n', 10.40, 1.45); coule(10.3, 14.2, .035, 200, 2500); battement(11.2, .5); battement(12.0, .6); vague(12.45, .5, .4); plouf(12.62, .55); griffe_(12.95, .5); crisse(13.0, .3, .06); grince(13.3, .5, .05); [pose(br(.1, 300, 2600) * np.exp(-u(.1) * 20), a, .30) for a in (13.3, 13.45, 13.6, 13.75)]; plouf(13.85, .5)
H('05h', 14.25, 1.5, 15); [pose(br(.12, 500, 3000) * np.sin(np.pi * u(.12) / .12) ** 2, a, .12) for a in (14.5, 14.72, 14.94, 15.16)]
# --- ELLE CHANGE
ambiance(16.0, 17.62, lambda d: oued_(d) * .35); souffles(16.0, 16.3, .12); grille_(16.35, .5); [os_(a, .75 + .1 * q) for q, a in enumerate((16.35, 16.62, 16.95, 17.22))]; chair_(16.95, .55, .35); montee(16.7, .88, .22, 60, 900)
pose(br(.03, 1500, 9000), 17.72, 1.2); cogne(17.72, 30, 2.4); hurlement(17.70, .5, .18); dire(voix('06a'), 17.78, 2.2, 15); [os_(a, .3) for a in (18.5, 18.9)]; ambiance(17.7, 27.0, oued_); loin(19.6, 21.4)
H('07h', 19.50, 1.5, 15); tissu(19.6, .5, .10)
# --- ELLE COURT SUR L'EAU
[(surface(a, .35 + .05 * q), sabot(a, .18 + .04 * q)) for q, a in enumerate(np.arange(21.5, 23.0, 1 / 4.6))]; hurlement(21.7, 1.1, .12); arrive(21.5, 1.45, .55); montee(22.2, .75, .18, 70, 900)
[(fouet(a, 1.0, .30), tissu(a + .05, .35, .22), pas_(a + .08, .4)) for a in (23.46, 24.12)]; pose(rev(voix('crj'), 1.2, .22), 23.20, 1.15); hurlement(24.05, .5, .10)
fouet(24.95, .3); hurlement(25.0, .5, .12); fouet(25.55, 1.1, .45); [pose(br(.40, 700, 4000) * np.sin(np.pi * u(.40) / .40) ** 2, a, .20) for a in (25.35, 25.7)]; crisse(25.75, .32, .08); surface(26.05, .8); vague(26.05, .5, .3)
# --- MARCHE LUNAIRE
H('08j', 26.55, 1.65, 12); aura_(26.4, 28.2, .10); eclairs(26.7, 27.9, 10, .14); cogne(27.02, 40, 1.1); surface(27.02, .8); [note_(27.02 + .06 * q, (74, 75, 78, 81, 82, 86, 87, 90)[q], .10) for q in range(8)]
ambiance(27.0, 31.5, oued_); N_('09n', 28.30, 1.45); [(surface(a, .5), note_(a, m_, .09)) for a, m_ in zip((28.05, 28.5, 28.95, 29.4, 29.85), (74, 78, 81, 86, 90))]; [(fouet(a, 1.0, .30), vague(a, .4, .25)) for a in (28.72, 29.42)]; hurlement(29.3, .5, .08)
# --- LE CHAPEAU
fouet(30.62, 1.1, .3); tissu(30.62, .4, .35); hurlement(30.45, .4, .14); [fouet(a, .16, .16) for a in (30.85, 31.03, 31.21)]; plouf(31.36, .8)
goutte(32.05, .20); vague(32.50, .25, .12); surface(32.90, .30); coasse(33.27, .75); ambiance(33.8, 41.0, oued_)
H('10h', 33.85, 1.5, 15); H('11h', 35.50, 1.5, 15); battement(35.5, .5); coasse(36.68, .40, 90, .30); battement(37.4, .6); surface(37.0, .10)
# --- LE BAIN
hurlement(38.22, .6, .20); fouet(38.42, 1., .45); tissu(38.4, .5, .3); arrive(38.25, .85, .6); plouf(39.12, 1.1); poing_(39.12, .8)
cogne(39.42, 36, 1.8); H('12j', 39.45, 1.65, 11); eclairs(39.5, 40.7, 14, .18); aura_(39.4, 41.0, .13); [surface(a, .4) for a in (39.5, 39.9)]; montee(40.25, .72, .30, 80, 1400); hurlement(40.4, .45, .10)
fouet(41.20, .8, .14)
pose(br(.03, 1500, 9000), 41.22, 1.6); frappe(41.22, 32, 3.0); pose(boum(27, 1.5, 2.6), 41.22, 1.8); pose(gong(50, .9), 41.22, .35); hurlement(41.40, .55, .16); fouet(41.55, .7, .5); plouf(41.92, .9); vague(41.95, 1.0, .35)
# --- LE CALME
ambiance(42.1, 49.3, oued_); grillons(43.9, 47.7, .02); loin(43.9, 47.6); [goutte(a, .2) for a in (42.3, 42.55)]; [goutte(42.62 + .07 * q, .16) for q in range(4)]; crisse(42.7, .3, .04); coule(43.1, 43.6, .05, 150, 1200); [goutte(43.45 + .10 * q, .22 - .03 * q) for q in range(4)]
tissu(44.35, .3, .18); pose(boum(130, .10, 34), 44.52, .4); [goutte(a, .22) for a in (44.62, 44.78, 45.0, 45.3)]; plouf(44.54, .18); H('13h', 45.75, 1.5, 15); [(goutte(45.85 + .10 * q, .14), note_(45.85 + .10 * q, (62, 63, 66, 69, 70, 74, 75, 78, 81, 82)[q], .05)) for q in range(10)]; battement(47.1, .6)
dressee(47.75, 1.3, .16); chuchot(47.8, 49.0, .07); dire(voix('02a'), 47.95, 1.7, 14); sabot(47.86, .5); battement(48.3, .8); battement(48.85, .9); montee(48.5, .78, .22, 60, 900); tissu(48.7, .3, .12)
pose(br(.03, 1500, 9000), 49.32, 1.2); cogne(49.32, 30, 2.4)
# --- LE JEU DE JACKY : étoffe, pas
[tissu(a, .28, .13) for a in (1.0, 6.0, 9.2, 15.0, 19.6, 23.5, 24.2, 27.4, 34.6, 39.6, 46.3)]
GARDE, M = M, np.zeros_like(M)      # grands sursauts : au-dessus de tout, jamais baissés par la voix
pose(br(.05, 900, 12000) * np.exp(-u(.05) * 40), 17.72, .5); hurlement(17.70, .30, .30); pose(boum(34, .9, 5), 17.72, .6); pose(boum(30, 1.2, 4), 41.22, .5); pose(boum(36, .6, 6), 49.32, .4); [sabot(a, .5) for a in (6.84, 7.65)]
SUR, M = M, GARDE
M = np.tanh(M * 1.05); B = mixe(M, V, K); B = B + SUR; X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
