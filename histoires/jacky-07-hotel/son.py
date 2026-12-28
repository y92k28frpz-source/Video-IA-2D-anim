# Son de L’hôtel des 100 portes ép. 01 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (1.6, 6.4, 7.95, 11.5, 13.5, 16.5, 19.7, 26.4, 29.6, 32.9, 36.7, 40.2, 48.2, 51.5): fouet(c, .20)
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
    for x in np.arange(a, b, .33): z_ = voix('r3', .1 + .9 * rng.random(), 2.2, .2)[::-1]; z_ = z_[:int(.9 * R)]; q_ = np.linspace(0, 1, len(z_)); pose(bp(z_, 900, 6500) * np.sin(np.pi * q_), x, g * rng.uniform(.5, 1.2))
def chair_(a, d=.6, g=.5):      # peau qui se déchire
    x = u(d); w_ = (rng.random(len(x)) ** 9 > .55) * 1.; pose(br(d, 300, 5200)[:len(x)] * np.convolve(w_, np.exp(-np.arange(300) / 60), 'same').clip(0, 1.6) * np.minimum(1, x / .02) * np.exp(-x * 2), a, g); [goutte(a + .06 + .07 * q, g * .25) for q in range(5)]; pose(boum(70, .3, 10), a, g)
def hurlement(a, d=1.2, g=.4):      # cri inhumain, plusieurs gorges
    x = u(d); m_ = x / d
    for f in (310, 327, 466, 622, 659): w_ = 2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(np.pi * m_ ** .6) + .05 * np.sin(2 * np.pi * (6 + f / 130) * x)) + 30 * bp(rng.standard_normal(len(x)), 5, 60)) / R; pose(rev((np.sin(w_) + .6 * np.sin(2 * w_) + .5 * np.sin(3.01 * w_)) * (.55 + .45 * np.sin(2 * np.pi * (37 + f / 40) * x)) * np.minimum(1, x / .03) * (1 - m_) ** .5, 1.6, .4), a, g * .22)
    pose(br(d, 700, 6000)[:len(x)] * np.minimum(1, x / .03) * (1 - m_), a, g * .5)
def poing_(a, g=1.): pose(boum(52, .7, 6), a, g * 1.7); pose(br(.18, 80, 2600) * np.exp(-u(.18) * 26), a, g); pose(rev(br(.08, 200, 1800) * np.exp(-u(.08) * 40), 1.4, .5), a, g * .4); chaine_(a + .02, 7, g * .35, .03)
def clef_(a, g=.3): ding(a, g * .5); chaine_(a, 3, g, .035)
# --- ACCROCHE
ambiance(0, 4.75, piece_); cogne(.02, 36, 1.0); grince(.05, .8, .10); N_('01n', .10, 1.30); souffles(.3, 3.0, .07); [os_(a, .35) for a in (1.72, 1.95, 2.12)]; chuchot(1.7, 3.1, .10); H('02h', 3.30, 1.45, 15)
# --- LE HALL
tonnerre(4.78, .55, 1.6); ambiance(4.75, 11.5, lambda d: couloir_(d) + pluie(d, .012, 3000)); tic(4.9, 9.6, .10); N_('03n', 4.80, 1.25); grince(6.5, .9, .10); tonnerre(6.72, .7, 1.6); [clef_(a, .10) for a in (6.8, 7.0, 7.15, 7.35)]
[pose(boum(rng.uniform(300, 520), .04, 70), a, .12) for a in np.arange(8.0, 8.85, .07)]; clef_(8.88, .4); fouet(9.05, .3, .3); clef_(9.42, .7); [ding(9.42 + .11 * q, .16 * .6 ** q) for q in range(4)]
H('04h', 9.75, 1.45, 15); tic(10.0, 11.4, .07)
# --- LE COULOIR
ambiance(11.5, 18.0, couloir_); [pas_(a, .26) for a in np.arange(11.6, 13.4, .42)]; etire_(11.7, 1.7, .07, 70, 140); grince(12.2, 1.0, .10); chuchot(12.0, 14.5, .08); souffles(11.8, 13.4, .08)
cran(13.52, .6); grince(13.55, .95, .30); pose(boum(40, 1., 4), 13.6, .8); [pas_(a, .10) for a in (14.15, 14.42, 14.68)]; battement(13.6, .5); battement(14.3, .6); os_(15.02, .4); dire(voix('05f'), 15.15, 1.5, 13); murmure(15.3, 16.3, .05)
H('06h', 16.6, 1.5, 15); couine(17.8, .15, .04)
# --- LE PIÈGE
cogne(18.02, 40, 1.6); cran(18.05, 1.); ambiance(18.0, 23.0, piece_); tic(18.4, 21.8, .10); souffles(18.3, 21.8, .11, 1.4); [os_(a, .4) for a in (18.75, 18.95)]; [battement(a, .5) for a in (18.8, 19.6)]
pose(rev(verre_note(), 1.6, .4), 20.02, .16); fouet(20.25, .35, .5); pose(br(.03, 1500, 9000), 20.40, .9); cogne(20.40, 34, 2.2); pose(sum(gong(m, .9) for m in (74, 75, 81)), 20.40, .12); [battement(a, .7) for a in (20.95, 21.45)]
grince(21.95, .9, .16); [os_(a, .5) for a in (22.25, 22.45, 22.62)]; souffles(21.95, 22.6, .16)
pose(br(.03, 1500, 9000), 23.02, 1.3); chair_(22.99, .55, .9); cogne(23.02, 30, 2.6); hurlement(23.02, 1.5, .55); dire(voix('07m'), 23.05, 1.6, 11); ambiance(23.0, 29.6, piece_); hurlement(24.6, .5, .07)
H('08h', 24.75, 1.5, 15)
# --- LA BAGARRE
etire_(26.42, .8, .26, 180, 700); fouet(26.75, .9, .4); frappe(26.9, 60, 1.1); [os_(a, .4) for a in (26.5, 26.62, 26.74)]; [pose(br(.35, 500, 3000) * np.sin(np.pi * u(.35) / .35) ** 2, a, .20) for a in (26.95, 27.45, 27.9)]; hurlement(26.9, .9, .14); [fouet(a, .6, .3) for a in (27.3, 27.75, 28.3)]
pose(rev(voix('crj'), 1.2, .22), 28.45, 1.15); [fouet(a, .45, .3) for a in (28.95, 29.35)]
H('09j', 29.95, 1.6, 12); cogne(30.0, 38, 1.4); eclairs(29.9, 30.9, 10, .2); aura_(29.8, 31.0, .10); montee(30.5, .5, .24, 90, 900)
frappe(31.05, 46, 1.6); [(cran(31.12 + .085 * q, .55), fouet(31.12 + .085 * q, .18, .12)) for q in range(8)]; [etire_(31.15 + .2 * q, .2, .05, 900, 1500) for q in range(3)]; N_('10n', 31.15, 1.35); hurlement(31.9, .9, .16); [os_(a, .35) for a in (32.0, 32.3, 32.6)]
# --- LE MUR DE VISAGES, LE CHAPEAU
ambiance(32.9, 36.7, piece_); chair_(33.0, .9, .8); crisse(33.0, .7, .16); chuchot(33.3, 35.2, .30); hurlement(33.45, 1.6, .26); cogne(33.4, 34, 1.6)
fouet(35.42, .8, .3); frappe(35.52, 60, 1.4); grince(35.6, .4, .10); chair_(36.04, .5, .8); chaine_(36.05, 4, .1); pouf_(36.1, .6); [fouet(a, .2, .2) for a in (36.2, 36.35)]
battement(36.72, .6); H('11h', 36.85, 1.5, 15); battement(37.6, .7); battement(38.2, .8)
# --- LA CLÉ GÉANTE (silence, puis montée)
battement(39.1, .9); battement(39.7, 1.0); clef_(38.95, .25); montee(39.3, .88, .24, 60, 700); eclairs(39.6, 40.1, 6, .14)
cogne(40.25, 34, 2.0); pose(gong(38, .9), 40.25, .45); H('12j', 40.60, 1.65, 11); eclairs(40.3, 42.0, 16, .2); aura_(40.25, 42.0, .13); pose(rev(verre_note(), 1.8, .4), 40.4, .18); montee(41.6, .85, .36, 80, 1400); fouet(42.2, 1., .4)
pose(br(.03, 1500, 9000), 42.52, 1.2); pose(boum(40, .4, 9), 42.52, 1.3)
frappe(43.22, 44, 2.0); chair_(43.22, .3, .5); eclairs(43.2, 44.3, 12, .2); hurlement(43.3, .6, .18)
[cran(43.84 + .035 * q, .8) for q in range(4)]; pose(br(.03, 1500, 9000), 43.99, 1.6); frappe(43.99, 30, 3.0); pose(boum(26, 1.8, 2.2), 43.99, 1.9); pose(gong(50, .9), 43.99, .35); pschit(44.0, .8, .4)
# --- LES VISAGES S'ENVOLENT
ambiance(44.4, 46.4, lambda d: vent(d) * 1.1); [souffle(a, .9, .16) for a in (44.45, 44.9, 45.4)]; [note_(44.45 + .11 * q, (74, 78, 81, 85, 86, 90)[q % 6], .09) for q in range(18)]; [fouet(a, .2, .3) for a in np.arange(44.5, 46.2, .19)]; hurlement(44.45, .8, .10)
ambiance(46.4, 51.5, lambda d: piece_(d) * .5); pose(rev(verre_note(), 1.8, .4), 46.42, .14); [souffle(a, .6, .10) for a in (46.7, 47.2, 47.6)]
dire(voix('13f'), 48.4, 1.5, 14); H('14h', 50.0, 1.5, 15)
# --- LA CLÉ RETOURNE AU TABLEAU, LA PORTE 100
ambiance(51.5, 53.2, couloir_); tic(51.6, 53.1, .10); fouet(51.98, .4, .3); [clef_(a, .12) for a in (52.0, 52.2)]; clef_(52.42, .5); [clef_(52.6 + .2 * q, .14 * .7 ** q) for q in range(3)]
ambiance(53.2, 59.0, couloir_); poing_(53.50, 1.1); poing_(54.10, 1.3); poing_(54.65, 1.5); grince(54.75, .5, .08)
ambiance(54.9, 59.0, lambda d: .7 * piece_(d)); v15 = voix('15v'); dire(rev(bp(v15, 160, 4200) * 1.5, 1.6, .22), 55.0, 1.8, 17); pose(boum(30, 2.4, 1.6), 55.0, .6); poing_(57.0, .7); battement(56.4, .5)
[battement(a, .6) for a in (57.75, 58.4)]; [crisse(a, .35, .05) for a in (57.9, 58.45)]
# --- LA QUESTION
ambiance(59.0, 64.6, couloir_); N_('16n', 59.0, 1.30); [(clef_(59.0 + a, .30), pose(boum(60, .3, 12), 59.0 + a, .5)) for a in (1.05, 1.36, 2.28)]; tic(59.1, 63.1, .06)
chaine_(63.32, 12, .5, .03); frappe(63.72, 60, 1.1); chaine_(63.72, 10, .6, .02); grince(63.80, .62, .30); souffles(63.9, 64.3, .22, 2.); [os_(a, .4) for a in (64.1, 64.25, 64.38)]; pose(br(.03, 1500, 9000), 64.62, .8); cogne(64.62, 32, 2.0)
GARDE, M = M, np.zeros_like(M)      # grands sursauts : au-dessus de tout, jamais baissés par la voix
pose(br(.05, 900, 12000) * np.exp(-u(.05) * 40), 23.0, .5); hurlement(23.0, 1.0, .30); pose(boum(34, .9, 5), 23.0, .6); hurlement(33.4, .8, .15); pose(boum(30, 1.2, 4), 43.99, .5); pose(boum(36, .8, 5), 20.40, .4); hurlement(20.40, .35, .15)
SUR, M = M, GARDE
M = np.tanh(M * 1.05); B = mixe(M, V, K); B = B + SUR; X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
