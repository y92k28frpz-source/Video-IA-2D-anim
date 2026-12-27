# Son de la Machine enchaînée ép. 01 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (1.15, 3.95, 5.5, 6.72, 8.2, 10.15, 18.4, 19.5, 24.9, 28.3, 29.95, 32.7, 35.5, 37.4, 40.4, 46.0, 49.6, 51.2, 54.9, 58.6, 60.4): fouet(c, .24)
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
# --- ACCROCHE
ambiance(0, 3.95, muette_); coup_(.02, .5); geant_(.05, 1.0, .32, 48); N_('01n', .15, 1.25); renifle(1.25, .34); renifle(1.85, .30); ventre_(2.38, 1.0); H('02h', 2.85, 1.4, 15)
# --- LA MACHINE
ambiance(3.95, 14.9, foire_); [pas_(a, .22) for a in np.arange(4.1, 5.4, .42)]; N_('03n', 4.05, 1.25); chaine_(4.4, 5, .14, .12)
chaine_(5.55, 9, .30, .06); frappe(6.12, 60, 1.6); chaine_(6.12, 26, .75, .022); chaine_(6.45, 12, .3, .04); eclairs(6.1, 6.5, 5, .14)
N_('04n', 6.75, 1.25); grille_(6.80, .6); grille_(6.98, .6); [ding(6.98 + .14 * q, .07) for q in range(4)]; [cran(a, .42) for a in np.arange(7.25, 8.1, .085)]; [pose(boum(rng.uniform(180, 320), .06, 45), a, .16) for a in np.arange(7.1, 8.2, .05)]
cran(8.42, .8); etire_(8.45, .5, .05, 900, 500); pouf_(8.93, .7); ding(8.95, .2); pose(rev(verre_note(), 1.4, .3), 9.2, .10); geant_(9.4, .6, .10, 90)
H('05h', 10.25, 1.4, 15)
# --- LA BOULE S'OUVRE, LE PORTAIL
montee(12.0, .42, .35, 90, 900); cran(12.40, 1.1); frappe(12.44, 46, 1.5); pose(rev(verre_note(), 1.8, .4), 12.44, .28); eclairs(12.45, 13.2, 8, .16); portail_(12.44, 13.3, .10)
frappe(13.30, 30, 2.8); pose(boum(26, 1.6, 2.4), 13.30, 1.8); pose(gong(38, .9), 13.3, .5); portail_(13.25, 15.98, .30); ambiance(13.3, 15.95, lambda d: 2.6 * vent(d)); eclairs(13.4, 15.8, 14, .16); [chaine_(a, 4, .12) for a in (13.8, 14.5)]
fouet(15.05, .7, .5); montee(14.9, 1.05, .40, 70, 1100); pschit(15.9, .6, .35); portail_(15.95, 16.9, .34); [fouet(a, .5, .3) for a in (16.15, 16.4, 16.65)]; pose(boum(40, .8, 5), 15.98, 1.4)
# --- LA VILLE MUETTE
ambiance(16.9, 21.9, muette_); pschit(16.92, .5, .25); pouf_(17.22, .8); portail_(16.9, 17.8, .10); N_('06n', 17.0, 1.25); [pas_(a, .07) for a in np.arange(18.5, 19.5, .40)]; geant_(18.9, .9, .08, 44)
[pas_(a, .10) for a in (20.85, 21.12)]; couic(21.40, .75);
# --- J'AI ENTENDU
battement(22.35, .55); battement(22.95, .65)
pose(br(.03, 1500, 9000), 23.30, 1.2); cogne(23.31, 32, 2.6); geant_(23.3, 1.3, .60, 58); pose(sum(gong(m, .9) for m in (86, 87, 93)), 23.30, .10); dire(voix('07g'), 23.35, 1.55, 12); ambiance(23.3, 31.1, muette_)
H('08h', 25.0, 1.4, 15); renifle(26.0, .16)
# --- LES POINGS, LA DANSE
N_('09n', 26.95, 1.3); fouet(27.2, .8, .4); frappe(27.32, 34, 2.3); debris(27.36, 6, .4); [(fouet(a - .12, .6, .3), frappe(a, 42, 1.3)) for a in (28.65, 29.15, 29.65)]; geant_(28.4, 1.2, .16, 60)
H('10j', 30.0, 1.55, 12); cogne(30.05, 40, 1.2); eclairs(30.0, 30.9, 10, .2); aura_(30.0, 31.0, .10)
[pose(boum(48, .25, 12), a, .14) for a in (31.4, 31.72, 32.04, 32.36)]
# --- ECHO
ambiance(32.7, 46.0, muette_); H('11j', 32.8, 1.5, 12); eclairs(32.7, 33.6, 8, .16); aura_(32.7, 34.5, .08); pose(br(.02, 1500, 9000) * np.exp(-u(.02) * 60), 33.66, 1.6); pose(boum(420, .07, 40), 33.66, .9); [pose(br(.02, 1500, 9000) * np.exp(-u(.02) * 60), 33.66 + .16 * q, .8 * .6 ** q) for q in range(1, 6)]; onde(33.7, .24)
onde(34.55, .20, .8); [pose(br(.02, 1500, 9000) * np.exp(-u(.02) * 60), a, .6) for a in (35.0, 35.16, 35.32)]; geant_(35.0, .5, .20, 72)
fouet(35.85, .9, .4); pose(br(.10, 500, 9000) * np.exp(-u(.10) * 22), 35.92, 2.0); frappe(35.92, 50, 2.0); N_('12n', 35.75 + .20, 1.35); [ding(36.3 + .16 * q, .05) for q in range(6)]; geant_(36.1, .9, .28, 80)
# --- LE CHAPEAU
geant_(37.45, .6, .30, 56); fouet(37.8, .7, .4); frappe(37.98, 58, 1.5); etire_(38.0, .35, .16, 700, 260); pouf_(38.0, .8); etire_(38.7, .30, .05, 400, 600)
H('13h', 39.3, 1.5, 15); battement(39.2, .7); battement(40.0, .8); aura_(40.4, 42.1, .08); battement(40.5, .8); etire_(40.7, .18, .12, 400, 1200); H('14h', 40.95, 1.5, 14); montee(41.2, .9, .16, 50, 320)
H('15j', 42.2, 1.55, 11); cogne(42.25, 36, 1.3); eclairs(42.1, 44.0, 16, .2); aura_(42.1, 44.05, .13); montee(42.5, 1.5, .34, 60, 1300)
pose(br(.03, 1500, 9000), 44.12, 1.1); pose(boum(40, .4, 9), 44.12, 1.3)
# --- LE CRI
pose(rev(voix('crj'), 1.2, .22), 44.60, 1.15); pose(boum(46, .8, 6), 44.60, 1.4); pose(boum(30, 1.2, 3), 45.35, 1.3); geant_(45.4, .7, .35, 95); verre_(45.42, .22, 14)
# --- IL REND LES SONS
gonfle(46.0, .35, .6); etire_(45.95, .42, .2, 200, 900); frappe(46.36, 38, 1.8); pose(gong(50, .9), 46.36, .3); N_('16n', 46.9, 1.35); [note_(46.45 + .085 * q, (74, 78, 81, 86, 83, 90, 81, 86, 78, 93)[q % 10], .11) for q in range(34)]; [oiseau(a, .10) for a in (46.7, 47.1, 47.7, 48.4, 48.9, 49.3)]; geant_(46.4, .9, .16, 110)
ambiance(47.5, 53.1, lambda d: foule_(d) * .9); rires(47.7, 49.7, .09); ding(48.0, .12); [pose(gong(74, .9), a, .10) for a in (48.0, 49.0, 50.2, 51.4)]
H('17g', 49.8, 1.5, 14); oiseau(50.9, .10); H('18h', 51.3, 1.45, 15); rires(51.3, 53.1, .06); youyou(51.4, .8, 1250, .06); [derb(51.25, 53.1, .115, .32, 1)]; [note_(51.3 + .11 * q, (86, 90, 93, 81)[q % 4], .06) for q in range(16)]
# --- RETOUR
ambiance(53.2, 60.4, foire_); portail_(53.2, 53.7, .16); N_('19n', 53.4, 1.25); pouf_(54.08, .5); ding(54.1, .12); chaine_(54.95, 24, .5, .032); frappe(55.7, 66, .8); chaine_(55.72, 6, .4, .02); cran(55.86, .4)
grille_(56.68, .6); battement(56.8, .7); battement(57.7, .8); grince(56.95, .5, .10); geant_(57.15, 1.2, .16, 40); dire(rev(voix('20c'), 1.8, .45), 57.2, 1.6, 12)
[pas_(a, .26) for a in np.arange(58.65, 60.3, .42)]; H('21h', 58.75, 1.45, 15); battement(59.6, .4)
# --- LA QUESTION
ambiance(60.4, 64.25, foire_); N_('22n', 60.45, 1.25); [(ding(a, .12), pouf_(a, .25)) for a in (61.38, 61.88, 62.38)]; [pose(boum(120, .08, 36), a, .3) for a in np.arange(62.95, 63.7, .09)]; battement(63.0, .8); battement(63.5, .9); cran(63.76, 1.); etire_(63.76, .4, .16, 200, 500); portail_(63.75, 64.27, .22)
cogne(64.27, 32, 1.8)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
