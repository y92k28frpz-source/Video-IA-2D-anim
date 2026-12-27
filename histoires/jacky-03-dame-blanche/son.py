# Son de La Dame blanche (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (1.5, 4.4, 8.1, 11.4, 16.05, 17.75, 21.5, 25.55, 32.55, 35.45, 40.2, 43.05, 48.95, 53.7, 57.3, 62.35): fouet(c, .28)
def crisse(a, d=.5, g=.2): x = u(d); w = 2 * np.pi * np.cumsum(980 + 160 * np.sin(2 * np.pi * 5 * x) - 260 * x / d) / R; pose((np.sin(w) + .6 * np.sin(1.51 * w) + .4 * np.sin(2.03 * w) + .8 * br(d, 900, 5000)[:len(x)]) * np.minimum(1, x / .04) * np.minimum(1, (d - x) / .10), a, g)
def grince(a, d=.9, g=.14): x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(260 + 240 * m + 60 * np.sin(2 * np.pi * 4 * x)) / R; pose(rev(np.sign(np.sin(w)) * (.5 + .5 * np.sin(2 * np.pi * (18 + 14 * m) * x)) * np.sin(np.pi * m) ** .5 * .5, 1.2, .3), a, g)
def souffle(a, d=1.2, g=.18): x = u(d); m = x / d; pose(rev(br(d, 500, 3200)[:len(x)] * np.sin(np.pi * m) ** 2 * (.7 + .3 * np.sin(2 * np.pi * 7 * x)), 1.4, .4), a, g)
def coup_(a, g=.5): pose(boum(44, .9, 5), a, g * 1.6); pose(gong(62, .9), a, g * .35); pose(gong(63, .9), a + .01, g * .3)
def gresille(a, d, g=.12): x = u(d); pose(br(d, 1200, 7000)[:len(x)] * (rng.random(len(x)) ** 6 + .25) * np.minimum(1, x / .02) * np.minimum(1, (d - x) / .02), a, g)
dehors = lambda d: moteur(d, 40, .11) + pluie(d, .055)
nuit = lambda d: pluie(d, .05) + .6 * vent(d)
# --- LA ROUTE, LA FEMME EN BLANC
ambiance(0, 1.5, dehors); tonnerre(.02, .55, 1.6); N_('01n', .10, 1.25); ambiance(1.5, 4.4, dedans); essuie(1.55, 4.3); coup_(3.05, .30); souffle(3.1, 1.2, .14)
ambiance(4.4, 6.25, lambda d: moteur(d, 24, .06) + pluie(d, .05)); dire(voix('02de'), 4.45, 1.35, 14); goutter(4.5, 6.2, .10, .5)
ambiance(6.25, 8.1, dedans); H('03h', 6.30, 1.3); pose(boum(90, .2, 18) + .6 * br(.2, 200, 3000) * np.exp(-u(.2) * 24), 7.98, .6)
# --- LA LEGENDE
N_('04n', 8.15, 1.25); ambiance(8.1, 9.95, dedans); ambiance(9.95, 11.4, nuit); coup_(9.98, .5); tonnerre(10.0, .5)
N_('05n', 11.42, 1.25); ambiance(11.4, 13.2, dedans); [battement(a, .6) for a in (11.5, 12.3)]; ambiance(13.2, 15.0, nuit); crisse(13.22, .55, .16); cogne(13.80, 40, 1.1); debris(13.82, 9, .35); verre_(13.84, .20, 14); fouet(14.5, .4, .4)
ambiance(15.0, 21.5, dedans); essuie(15.05, 17.6); H('06h', 15.05, 1.35); pouf_(15.75, .3)
# --- LE SIEGE VIDE, LE RETRO
N_('07n', 16.10, 1.25); battement(16.6, .6); coup_(17.80, .85); ricane(17.95, .16); N_('08n', 19.30, 1.25); [(battement(a, .7), coup_(a, g)) for a, g in ((19.3, .35), (20.05, .5), (20.8, .7))]; souffle(20.7, .9, .16)
# --- LA RADIO
gresille(21.45, .25, .16); ambiance(21.5, 25.55, dedans); gresille(21.7, 3.8, .035); dire(voix('09re'), 21.60, 1.25, 14); gresille(25.40, .16, .15); coup_(24.05, .28)
H('10h', 25.60, 1.35); ambiance(25.55, 28.86, dedans); essuie(25.7, 28.8); N_('11n', 27.20, 1.2)
# --- REGARDE-MOI
pose(br(.03, 1500, 9000), 29.72, 1.1); cogne(29.72, 34, 2.4); hurle('r1', 29.74, .40); pose(sum(gong(m, .9) for m in (86, 87, 93)), 29.72, .10); verre_(29.74, .14, 10); dire(voix('12de'), 29.80, 1.55, 12); ambiance(29.72, 32.55, dehors)
H('13h', 31.50, 1.35, 15); essuie(31.5, 32.4)
# --- LE VIRAGE, LE CHAPEAU
ambiance(32.55, 33.7, dehors); N_('14n', 32.60, 1.3); crisse(32.75, .8, .10); ambiance(33.7, 38.62, dedans); hurle('r1', 34.05, .26); griffe_(33.95, .35); [battement(a, .7) for a in (34.6, 35.2)]; crisse(34.9, .5, .06)
pouf_(36.05, 1.1); os_(36.06, .30); pose(boum(66, .4, 9), 36.05, 1.0)
H('15h', 36.90, 1.4, 15); battement(37.75, .6)
# --- LA CEINTURE, LE RETRO TOURNE
H('16j', 38.72, 1.45, 12); cogne(38.80, 40, 1.0); eclairs(38.7, 40.1, 12, .18); aura_(38.65, 40.2, .11); ambiance(38.62, 46.42, dedans)
N_('17n', 40.30, 1.3); [(fouet(a, .8, .26), pouf_(a + .06, .7)) for a in (40.45, 40.72, 40.99)]; pose(tek(1500), 41.25, .8); pose(br(.05, 2000, 9000) * np.exp(-u(.05) * 60), 41.26, .8)
grince(42.05, .45, .07); pose(tek(1100), 42.55, .7); coup_(43.10, .8); hurle('r1', 43.45, .42); montee(43.3, 1.15, .28, 200, 1600)
# --- L'AIRBAG GEANT
H('18j', 44.60, 1.5, 11); cogne(44.7, 36, 1.2); eclairs(44.5, 46.4, 14, .2); aura_(44.5, 46.42, .12); montee(44.8, 1.6, .40, 60, 1400)
pose(tek(1300), 46.74, .9)
pose(br(.03, 1500, 9000), 46.94, 1.3); frappe(46.95, 32, 3.0); pose(boum(26, 1.4, 2.6), 46.95, 2.); pose(gong(38, .9), 46.96, .6); pose(boum(56, .5, 7), 47.12, 1.1)
cogne(47.50, 34, 1.7); pschit(47.5, 1.3, .45); pose(rev(voix('r1', .1, 1.1, .3), 1., .3), 47.55, .42); x_ = u(1.35); pose(np.sin(2 * np.pi * np.cumsum(1500 - 950 * (x_ / 1.35) ** 1.5) / R) * np.sin(np.pi * x_ / 1.35) ** .6, 47.65, .09); N_('19n', 47.90, 1.35); ambiance(47.5, 48.95, dehors)
ambiance(48.95, 57.3, nuit); cogne(49.55, 48, 1.3); debris(49.6, 5, .25); glisse(49.6, .08)
# --- LA VIEILLE DAME
N_('20n', 50.30, 1.2); grince(50.45, 1.1, .11); H('21h', 51.90, 1.35); dire(voix('22v'), 53.80, 1.35, 14); coup_(55.62, .3); souffle(56.3, 1., .10)
# --- LA PHOTO
N_('23n', 57.35, 1.25); ambiance(57.3, 60.8, lambda d: .5 * nuit(d)); frotte(57.6, 57.95, .16, .16); [battement(a, .75) for a in (58.6, 59.3)]; coup_(59.98, .9)
H('24h', 60.90, 1.4); ambiance(60.8, 64.78, nuit)
N_('25n', 62.40, 1.25); souffle(63.9, .9, .10)
pose(br(.03, 1500, 9000), 64.94, 1.2); cogne(64.94, 32, 2.6); hurle('r1', 64.95, .5, .6, .15); pose(sum(gong(m, .6) for m in (86, 87, 93)), 64.94, .12)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
