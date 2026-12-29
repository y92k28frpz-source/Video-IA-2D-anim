# Son de La nonne ép. 01 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (1.5, 3.05, 7.4, 9.0, 12.9, 27.45, 31.4, 37.0, 38.8, 47.6, 50.8, 52.4, 54.3): fouet(c, .20)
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
# --- le couvent : cloche fêlée, bougies soufflées, cire, tissu
def cloche_(a, g=.5, f0=196.): x = u(4.2); pose(rev(sum(w_ * np.sin(2 * np.pi * f0 * r_ * x + .4 * np.sin(2 * np.pi * 1.3 * x)) * np.exp(-x * q_) for r_, w_, q_ in ((.5, .8, .7), (1, 1, 1.0), (1.19, .7, 1.3), (1.5, .5, 1.7), (2.02, .7, 1.9), (2.67, .35, 3), (4.1, .2, 6))) * np.minimum(1, x / .004), 2.2, .35), a, g * .35); pose(br(.03, 1200, 8000) * np.exp(-u(.03) * 80), a, g * .5)
def eteint(a, g=.5): x = u(.34); pose(br(.34, 500, 6000)[:len(x)] * np.exp(-x * 11), a, g); pose(boum(66, .4, 9), a, g * 1.3); pschit(a + .06, .7, g * .22)
def allume(a, g=.3): x = u(.30); pose(br(.30, 300, 3500)[:len(x)] * np.sin(np.pi * x / .30) ** .7, a, g); pose(boum(90, .2, 14), a, g)
def tissu(a, d=.5, g=.2): x = u(d); pose(br(d, 900, 7000)[:len(x)] * np.sin(np.pi * x / d) ** 1.2 * (.6 + .4 * np.sin(2 * np.pi * 21 * x)), a, g)
def vieux_choeur(a, b, g=.05):      # chant lointain, voyelle fermée, un peu faux
    d = b - a; x = u(d); e_ = np.minimum(1, x / .5) * np.minimum(1, (d - x) / .3)
    for m_ in (50, 57, 58, 62): w_ = 2 * np.pi * 440 * 2 ** ((m_ - 69) / 12) * x + 2.2 * np.sin(2 * np.pi * 4.7 * x + m_); pose(rev((np.sin(w_) + .5 * np.sin(2 * w_) + .16 * np.sin(3 * w_)) * e_, 2.4, .5), a, g)
nef = lambda d: couloir_(d) + .5 * piece_(d)
# --- ACCROCHE
ambiance(0, 5.4, nef); cogne(.02, 36, 1.0); N_('01n', .12, 1.30); eteint(.40, .7); eteint(.85, .8); poing_(.86, .8); souffles(.95, 3.0, .10, 1.5); [os_(a, .30) for a in (1.72, 1.95, 2.12)]; tissu(1.9, .9, .14); chuchot(1.7, 3.0, .12); eteint(2.55, .8); battement(2.0, .5)
H('02h', 3.12, 1.5, 15)
# --- LE COUVENT, LA CLOCHE
tonnerre(5.42, .6, 1.8); ambiance(5.4, 11.0, lambda d: pluie(d, .050) + vent(d) * .8); cloche_(5.55, .35); N_('03n', 5.5, 1.25); tonnerre(5.98, .6, 1.8); tonnerre(6.9, .6, 1.4); grince(6.3, .8, .08)
[cloche_(a, g_) for a, g_ in ((7.55, .9), (8.16, .7), (8.76, .9))]; [grince(a, .5, .08) for a in (7.7, 8.3)]
H('04h', 9.05, 1.5, 15); [tonnerre(a, .5, 1.3) for a in (9.64, 10.56)]; pose(gong(41, .9), 9.62, .14)
# --- LE COULOIR AUX SEPT BOUGIES
ambiance(11.0, 19.6, nef); [pas_(a, .26) for a in np.arange(11.05, 12.9, .42)]; vieux_choeur(11.2, 14.4, .05); tonnerre(12.2, .35, 1.2)
N_('05n', 12.75, 1.28); tissu(13.0, 1.5, .10); souffles(13.1, 14.4, .09)
[(eteint(14.6 + b_, .9), poing_(14.6 + b_ + .03, .7 + .25 * q), pose(boum(38, .8, 5), 14.6 + b_, 1.)) for q, b_ in enumerate((.28, .70, 1.12))]; hurlement(15.72, .5, .08); [os_(a, .4) for a in (15.80, 15.98)]
eteint(16.76, .7); [battement(a, .5) for a in (16.4, 17.2)]; souffles(16.9, 17.6, .14)
chuchot(17.7, 19.4, .16); souffles(17.8, 19.4, .12, 1.4); [os_(a, .4) for a in (18.0, 18.35, 18.75, 18.95, 19.1)]; tissu(18.7, .8, .22); montee(18.7, .72, .16, 60, 500); eteint(19.42, 1.)
# --- LE SILENCE
ambiance(19.75, 25.70, lambda d: piece_(d) * .5); battement(20.3, .45); battement(21.2, .45); grince(20.6, .7, .035)
goutte(22.18, .8); pose(boum(240, .08, 30), 22.18, .5); [os_(a, .22) for a in (22.55, 23.0)]; H('06h', 23.25, 1.5, 15)
[os_(a, .5) for a in (24.35, 24.62, 24.95, 25.12, 25.25)]; crisse(24.5, .7, .07); souffles(24.35, 25.2, .16); tissu(25.0, .6, .22); chuchot(24.9, 25.5, .16)
# --- « REGARDE-MOI ! »
pose(br(.03, 1500, 9000), 25.80, 1.3); fouet(25.86, 1., .3); cogne(25.82, 30, 2.6); hurlement(25.80, 1.6, .34); chair_(25.84, .5, .5); dire(voix('07a'), 25.95, 2.3, 15); [couine(26.06 + .06 * q, .09, .06, 500, 900) for q in range(6)]; ambiance(25.8, 29.7, nef)
H('08h', 27.50, 1.5, 15); [os_(a, .22) for a in (28.1, 28.9)]; souffles(27.6, 29.0, .06)
# --- L'ESQUIVE
hurlement(29.72, .7, .14); [fouet(a, .6, .3) for a in (29.82, 30.95, 31.25, 31.5, 31.9, 32.1, 32.4)]; pose(rev(voix('crj'), 1.2, .22), 29.95, 1.15); [pose(br(.35, 500, 3000) * np.sin(np.pi * u(.35) / .35) ** 2, a, .20) for a in (30.3, 30.75, 31.2)]; [os_(a, .35) for a in (31.5, 31.9, 32.4)]; frappe(32.5, 60, .8)
# --- TSUKIAKARI
H('09j', 33.40, 1.6, 12); cogne(33.42, 38, 1.4); eclairs(33.1, 34.5, 12, .2); aura_(33.0, 34.7, .10); montee(33.9, .78, .26, 90, 900)
cogne(34.85, 40, 1.7); pose(rev(verre_note(), 1.8, .4), 34.86, .2); [allume(34.86 + .11 * q, .34) for q in range(7)]; [note_(34.88 + .11 * q, (74, 78, 81, 85, 86, 90, 93)[q], .10) for q in range(7)]; N_('10n', 34.80, 1.35); hurlement(35.3, 1.2, .16); pschit(35.4, 1.1, .20)
# --- LE GANT
fouet(37.02, .8, .3); frappe(37.18, 60, 1.2); chaine_(37.18, 3, .1); gresille(37.62, 1.15, .30); pschit(37.6, 1., .3); ricane(37.9, .16); hurlement(37.9, .5, .05); gresille(38.8, 1.2, .08)
H('11h', 38.90, 1.5, 15); battement(39.6, .7); battement(40.4, .8); battement(41.2, .9)
# --- KYODAI BOSHI (silence, puis montée)
tissu(42.0, .3, .25); fouet(42.15, .4, .4); battement(42.45, 1.); battement(42.95, 1.); montee(42.6, .74, .22, 60, 700); eclairs(42.5, 43.3, 8, .14)
cogne(43.50, 34, 2.0); pose(gong(38, .9), 43.50, .45); H('12j', 43.60, 1.65, 11); eclairs(43.5, 45.3, 16, .2); aura_(43.4, 45.3, .13); montee(44.7, .62, .36, 80, 1400)
pose(br(.03, 1500, 9000), 45.42, 1.2); pose(boum(40, .4, 9), 45.42, 1.3)
sifflet = u(.42); pose(np.sin(2 * np.pi * np.cumsum(1500 - 1100 * sifflet / .42) / R) * sifflet / .42, 46.16, .22); hurlement(46.15, .42, .14)
pose(br(.03, 1500, 9000), 46.62, 1.6); frappe(46.62, 30, 3.0); pose(boum(26, 1.8, 2.2), 46.62, 1.9); pose(gong(50, .9), 46.62, .35); debris(46.7, 9, .4); [eteint(46.64 + .01 * q, .2) for q in range(4)]
ambiance(47.0, 49.0, lambda d: piece_(d) * .7); pschit(47.65, 1.3, .30); [tissu(a, .5, .10) for a in (47.8, 48.3)]
# --- LES SEPT SŒURS
[allume(49.0 + .10 * q, .30) for q in range(7)]; [note_(49.02 + .10 * q, (74, 78, 81, 85, 86, 90, 93)[q], .12) for q in range(7)]; ambiance(49.0, 54.3, lambda d: piece_(d) * .5); vieux_choeur(49.2, 52.3, .045); [souffle(a, .8, .10) for a in (49.3, 49.9)]
dire(voix('13s'), 50.90, 1.5, 14); H('14h', 52.45, 1.5, 15)
# --- LE CHAPEAU VIDE, LA HUITIÈME BOUGIE
ambiance(54.3, 61.1, nef); grince(54.6, .8, .16); tissu(54.65, .7, .2); pose(boum(48, 1., 4), 55.35, .7); battement(55.7, .5)
[pas_(a, .2) for a in (56.32, 56.7)]; N_('15n', 56.40, 1.30); eteint(57.34, .9); pose(boum(38, 1., 4), 57.36, 1.); eteint(58.05, .5); poing_(58.06, 1.); [os_(a, .4) for a in (58.4, 58.6)]; souffles(58.1, 58.8, .16)
chuchot(59.0, 60.4, .22); souffles(59.0, 60.2, .18, 1.2); [os_(a, .5) for a in (59.4, 59.62, 59.9, 60.15, 60.3)]; tissu(59.4, .9, .28); battement(59.2, .8); battement(59.9, .9)
pose(br(.03, 1500, 9000), 60.56, 1.4); cogne(60.56, 30, 2.6); hurlement(60.55, .50, .5); chair_(60.58, .4, .6); cran(61.05, 1.); cogne(61.05, 32, 1.6)
GARDE, M = M, np.zeros_like(M)      # grands sursauts : au-dessus de tout, jamais baissés par la voix
pose(br(.05, 900, 12000) * np.exp(-u(.05) * 40), 25.80, .5); hurlement(25.80, .38, .34); pose(boum(34, .9, 5), 25.80, .6); pose(boum(36, .8, 5), .86, .35); hurlement(15.72, .4, .12); pose(boum(30, 1.2, 4), 46.62, .5); pose(boum(36, .8, 5), 58.06, .4); hurlement(60.55, .5, .28)
SUR, M = M, GARDE
M = np.tanh(M * 1.05); B = mixe(M, V, K); B = B + SUR; X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
