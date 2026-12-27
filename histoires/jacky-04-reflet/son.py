# Son du Reflet en retard (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (1.6, 5.35, 6.75, 8.6, 10.3, 11.75, 13.2, 19.45, 21.15, 22.98, 24.18, 25.5, 27.35, 29.05, 30.2, 31.15, 33.2, 38.4, 40.0, 42.1, 43.75, 45.4, 47.32, 49.7): fouet(c, .26)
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
# --- LE SALON : néon qui bourdonne, horloge, verre
salon_ = lambda d: .012 * (np.sign(np.sin(2 * np.pi * 100 * u(d)[:int(d * R)])) * .5 + np.sin(2 * np.pi * 200 * u(d)[:int(d * R)])) + .35 * vent(d) + .004 * rng.standard_normal(int(d * R))
def tic(a, b, g=.16): [(pose(br(.03, 2500, 9000) * np.exp(-u(.03) * 160), x, g), pose(boum(420 if k % 2 else 520, .05, 70), x, g * .8)) for k, x in enumerate(np.arange(a, b, .5))]
def cloche(a, g=.25): x = u(2.2); pose(rev(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((294, 1.6), (588, 2.4), (704, 3), (1180, 5))), 1.4, .3), a, g)
def onde(a, g=.3, d=.9): x = u(d); m = x / d; pose(rev(np.sin(2 * np.pi * np.cumsum(900 - 500 * m + 60 * np.sin(2 * np.pi * 8 * x)) / R) * np.sin(np.pi * m) ** .5 * np.exp(-x * 2) + .3 * br(d, 1500, 8000)[:len(x)] * np.exp(-x * 8), 1.2, .4), a, g)      # la vitre qui ondule comme de l'eau
def vitre_(a, g=.4): pose(boum(210, .10, 30), a, g); pose(np.sin(2 * np.pi * 1450 * u(.12)) * np.exp(-u(.12) * 40), a, g * .35)      # main sur la vitre
def couine(a, d=.3, g=.14, f0=900, f1=1500): x = u(d); m = x / d; pose((np.sin(2 * np.pi * np.cumsum(f0 + (f1 - f0) * m + 50 * np.sin(2 * np.pi * 31 * x)) / R)) * np.sin(np.pi * m) ** .7, a, g)
def ciseaux(a, g=.3): [pose(br(.07, 3500, 14000) * np.exp(-u(.07) * 45) + .4 * np.sin(2 * np.pi * 5200 * u(.07)) * np.exp(-u(.07) * 50), a + k * .13, g) for k in (0, 1)]
def pas_(a, g=.28): pose(boum(150, .08, 40), a, g); pose(br(.06, 1500, 7000) * np.exp(-u(.06) * 60), a, g * .6)
ambiance(0, 14.58, salon_); tic(.05, 14.5); cloche(.02, .22); N_('01n', .15, 1.25); coup_(1.62, .35); onde(3.3, .07)
H('02h', 4.05, 1.4, 15); N_('03n', 5.40, 1.25); onde(6.1, .12); coup_(6.8, .4); ciseaux(7.9, .22); ciseaux(8.35, .25); [battement(a, .6) for a in (8.7, 9.5)]; grince(8.75, 1.1, .10); [grille_(a, .6) for a in (9.1, 9.3)]; ciseaux(9.75, .3)
H('04h', 10.35, 1.4, 15); fouet(11.35, .4, .4); [pas_(a) for a in (11.2, 11.42)]; N_('05n', 11.80, 1.25); coup_(11.85, .45); [battement(a, .7) for a in (12.4, 13.2, 14.0)]; grille_(13.82, .6); montee(13.2, 1.38, .10, 60, 420)
onde(14.95, .10, .8); grince(14.75, .9, .05); battement(15.05, .55); battement(15.55, .7)
# --- DONNE-MOI TA PLACE
pose(br(.03, 1500, 9000), 15.95, 1.1); cogne(15.95, 34, 2.4); hurle('r1', 15.97, .30); verre_(15.96, .35, 14); onde(15.97, .4); dire(voix('06r'), 16.0, 1.55, 12); ambiance(17.8, 34.85, salon_)
H('07h', 17.90, 1.4, 15); [vitre_(a, .5) for a in (17.93, 18.1)]; couine(18.5, .35, .07, 1200, 800)
N_('08n', 19.50, 1.25); [fouet(a, .5, .28) for a in (19.55, 19.75)]; pose(boum(66, .4, 9), 19.75, 1.0); ambiance(19.8, 21.1, lambda d: br(d, 200, 1400)[:int(d * R)] * .10); [onde(a, .22) for a in (19.7, 20.3)]; hurle('r3', 20.0, .10); fouet(21.6, .5, .3); ding(21.62, .10); fouet(22.02, .4, .3); ding(22.05, .14)
H('09h', 23.05, 1.45, 15); battement(23.1, .6)
# --- MARCHE LUNAIRE
H('10j', 24.25, 1.5, 12); cogne(24.28, 40, 1.0); eclairs(24.2, 25.4, 12, .18); aura_(24.2, 25.5, .11); [pose(br(.02, 1500, 9000), 24.23 + .22 * k, .5) for k in range(4)]
N_('11n', 25.55, 1.3); [couine(a, .30, .08, 700, 1100) for a in (25.7, 26.2, 26.7, 27.15)]; [pas_(a, .2) for a in np.arange(25.6, 27.3, .27)]; [fouet(a, .25, .2) for a in (27.5, 27.7, 27.9, 28.1)]; glisse(27.95, .3); frappe(28.36, 52, 1.3); verre_(28.4, .12, 8)
# --- L'ESQUIVE (temps de scène 60 et plus)
N_('e1n', 60.05, 1.3); [(fouet(a, .8, .26), fouet(a + .03, .4, .2)) for a in (60.42, 60.94)]; fouet(60.32, .3, .3); ambiance(60.0, 66.4, salon_)
[couine(a, .28, .09, 700, 1100) for a in (61.45, 61.85, 62.3)]; [fouet(a, .5, .22) for a in (61.52, 61.75, 61.96, 62.18, 62.4, 62.62)]; [pas_(a, .22) for a in np.arange(61.4, 62.9, .28)]
[fouet(a, .55, .22) for a in (63.0, 63.14, 63.28, 63.42)]; pose(tek(1200), 63.56, .5); ding(63.58, .22); onde(63.56, .12)
pose(rev(voix('crj'), 1.1, .22), 64.05, 1.05); pose(boum(52, .5, 8), 64.05, .8); H('e5h', 65.4, 1.45, 15)
# --- LE BOUTON
hurle('r1', 29.05, .26); N_('12n', 29.10, 1.3); [vitre_(a, .6) for a in (29.15, 29.55, 29.95)]; pose(br(.14, 1200, 9000) * np.exp(-u(.14) * 18), 30.62, 1.1); tele_(30.62, .5); [ding(a, g) for a, g in ((30.95, .12), (31.1, .08))]; [pose(np.sin(2 * np.pi * 3300 * u(.05)) * np.exp(-u(.05) * 60), a, .22) for a in (31.0, 31.1, 31.17)]
H('13h', 31.25, 1.45, 15); battement(31.3, .6); battement(32.0, .7); aura_(31.9, 33.2, .09); montee(32.1, 1.0, .12, 60, 300)
H('14j', 33.25, 1.5, 11); cogne(33.3, 36, 1.2); eclairs(33.2, 34.8, 14, .2); aura_(33.2, 34.85, .12); [(fouet(a, .6, .3), pouf_(a, .5)) for a in (33.72, 33.95, 34.17, 34.37, 34.55)]; montee(33.4, 1.44, .34, 60, 1200)
couine(35.02, .16, .10, 1500, 1900)
pose(br(.03, 1500, 9000), 35.3, 1.2); pose(boum(40, .5, 8), 35.3, 1.4)
frappe(35.9, 32, 3.0); pose(boum(26, 1.4, 2.6), 35.9, 2.); pose(gong(38, .9), 35.91, .5); fouet(36.1, 1., .7); plouf(35.95, .7); couine(35.95, .55, .16, 500, 1900); hurle('r1', 35.98, .30)
# --- LE MIROIR EST VIDE
ambiance(36.5, 54.0, salon_); N_('15n', 36.60, 1.35); [goutte(a, .18) for a in np.arange(36.8, 39.6, .31)]; [ding(a, .12) for a in (37.0, 37.7, 38.2)]; frotte(38.5, 39.3, .16, .3)
N_('16n', 40.05, 1.25); [pas_(a, .30) for a in np.arange(40.1, 42.0, .42)]; fouet(40.45, .3, .3); tic(40.0, 54.0, .13)
coup_(42.2, .5); N_('17n', 42.20, 1.3); battement(42.9, .7); montee(42.3, .95, .10, 60, 500); ding(43.2, .2); [(tele_(a, .5), coup_(a, .3)) for a in (43.85, 44.2)]; ricane(44.6, .10)
sg = .5; coup_(45.42, .7); N_('18n', 45.45, 1.35); [vitre_(45.5 + k * .39, .55) for k in range(4)]; onde(45.5, .15)
H('19h', 47.40, 1.45, 15); grince(47.4, .5, .06); ciseaux(49.1, .22)
N_('20n', 49.80, 1.25); [battement(a, .7) for a in (51.0, 51.8, 52.4)]; grille_(52.25, .6); montee(51.6, 1.05, .12, 60, 500)
pose(br(.03, 1500, 9000), 52.75, 1.1); cogne(52.75, 34, 2.4); hurle('r1', 52.77, .40); verre_(52.76, .35, 14); pose(boum(30, .4, 9), 53.6, 1.4)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
