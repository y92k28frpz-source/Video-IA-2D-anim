# Son de La Daronne 03 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
N_ = lambda n, at, g=1.18, e=14: dire(voix('n%d' % n), at, g, e)
DA = lambda q, at, g=1.3, e=14: dire(voix('d%s' % q), at, g, e)
J_ = lambda q, at, g=1.3, e=14, r=.14: dire(rev(voix('j%d' % q), .9, r), at, g, e)
def souffle(a, b, g=.2): d = b - a; x = u(d); pose((br(d, 120, 1400)[:len(x)] + .5 * br(d, 1500, 7000)[:len(x)]) * np.sin(np.pi * x / d) ** 1.2, a, g)
def boule_(a, g=.9): laser(a, g * .5, 1800, 160, .30); pose(boum(70, .3, 10), a, g * .6)
def queue_(a, g=.5): fouet(a, g, .42); souffle(a - .2, a + .3, g * .35)
nuit = lambda d: br(d, 90, 600)[:int(d * R)] * .045
def horloge(a, b, g=.2): [pose(boum(1500 if q % 2 else 1150, .03, 90), x, g) for q, x in enumerate(np.arange(a, b, .5))]
def pascourse(a, b, e=.25, g=.55): [(pose(boum(105, .10, 34), x, g), pose(br(.07, 500, 5000) * np.exp(-u(.07) * 50), x, g * .5)) for x in np.arange(a, b, e)]
def cloche(a, g=.5): pose(rev(gong(98, 1.) , 1.4, .3), a, g)
def tic(a, g=.6): pose(boum(1500, .03, 90), a, g); pose(boum(1150, .03, 90), a + .5, g * .8)
# --- le cœur du petit (105 battements par minute, comme à l'image), le ventre, le sirop
def coeur(a, b, g=.7):
    for q in range(int(np.ceil(a * 1.75)), int(b * 1.75) + 1):
        x0 = q / 1.75
        if a <= x0 < b: pose(boum(46, .34, 9), x0, g * 1.5); pose(boum(40, .26, 12), x0 + .137, g)
def gargouille(a, d=.8, g=.4): x = u(d); w = 95 + 60 * np.sin(2 * np.pi * 3.1 * x + rng.uniform(0, 6)) + 40 * np.sin(2 * np.pi * 7.7 * x); pose(np.sin(2 * np.pi * np.cumsum(w) / R) * (.5 + .5 * np.sin(2 * np.pi * 13 * x)) ** 2 * np.sin(np.pi * x / d) ** .7, a, g)
def bulle_(a, g=.6): x = u(.12); pose(np.sin(2 * np.pi * np.cumsum(420 + 1500 * (x / .12) ** 1.6) / R) * np.sin(np.pi * x / .12) ** .8, a, g); pose(br(.09, 2500, 12000) * np.exp(-u(.09) * 50), a + .06, g * .7)
def visqueux(a, g=.6, d=.35): x = u(d); pose(br(d, 200, 2200)[:len(x)] * (.5 + .5 * np.sin(2 * np.pi * 38 * x * (1 + x))) * np.sin(np.pi * x / d) ** .8, a, g); [goutte(a + rng.uniform(0, d), g * .3) for _ in range(5)]
def grogne(a, d, g=.5, f=62): x = u(d); w = 2 * np.pi * np.cumsum(f * (1 + .15 * np.sin(2 * np.pi * 2.3 * x) + .08 * np.sin(2 * np.pi * 27 * x))) / R; pose(np.tanh(2.5 * (np.sin(w) + .7 * np.sin(2.02 * w) + .5 * np.sin(3.1 * w))) * (.6 + .4 * np.sin(2 * np.pi * 31 * x)) * np.sin(np.pi * x / d) ** .5 + br(d, 100, 1200)[:len(x)] * .4 * np.sin(np.pi * x / d), a, g)
def rot(a, d=1.35, g=1.1):
    x = u(d); m = x / d; f = 118 - 46 * m + 16 * np.sin(2 * np.pi * 5.3 * x) + rng.standard_normal(len(x)).cumsum() / 90 % 9; w = 2 * np.pi * np.cumsum(f) / R; z_ = np.sign(np.sin(w)) * np.abs(np.sin(w)) ** .3 + .8 * np.sin(2 * w) + .5 * np.sin(3 * w + 1); z_ *= .55 + .45 * np.sin(2 * np.pi * (24 + 9 * np.sin(2 * np.pi * 2.1 * x)) * x)
    y = bp(z_, 90, 900) + 1.1 * bp(z_, 500, 1100) + .5 * bp(z_, 1500, 2600) + .25 * br(d, 200, 3000)[:len(x)]; pose(rev(np.tanh(1.8 * y / np.abs(y).max() * 1.6) * np.minimum(1, x / .03) * np.minimum(1, (d - x) / .25), 1.2, .22), a, g)
ventre_ = lambda d: br(d, 40, 320)[:int(d * R)] * .16 * (.7 + .3 * np.sin(2 * np.pi * .45 * u(d)[:int(d * R)]))
piece = lambda d: br(d, 80, 500)[:int(d * R)] * .020
frigo_ = lambda d: (np.sin(2 * np.pi * 50 * u(d)[:int(d * R)]) + .5 * np.sin(2 * np.pi * 100 * u(d)[:int(d * R)]) + .3 * np.sin(2 * np.pi * 150 * u(d)[:int(d * R)])) * .035 + br(d, 200, 1500)[:int(d * R)] * .012
P_ = lambda q, at, g=1.35, e=13: dire(voix('p%s' % q), at, g, e)
for c in (3.15, 6.5, 8.1, 10.35, 11.3, 12.7, 18.95, 20.35, 24.1, 25.2, 27.1, 31.0, 33.4, 34.5, 37.95, 47.6, 49.85, 51.5, 59.6, 61.3, 63.35, 65.2): fouet(c, .28)
# --- L'ACCROCHE : la main noire
grogne(0, 1.6, .55, 54); visqueux(.02, 1.0, .45); cogne(0, 34, 1.5); N_(1, .08, 1.34, 14); [os_(x, .35) for x in (.22, .55, .9, 1.25)]; ambiance(0, 5.4, piece); aura_(0, 2.0, .08); x_ = u(1.7); pose(rev(sum(np.sin(2 * np.pi * np.cumsum(f * (1 + .05 * np.sin(2 * np.pi * 8 * x_))) / R) * q for f, q in ((880, 1), (1760, .5), (2640, .25))) * np.exp(-x_ * 1.4) * np.minimum(1, x_ / .03), .9, .2), 0, .10)
fouet(1.92, 1.2, .28); frappe(2.0, 48, 2.4); pose(br(.03, 1500, 9000), 1.995, 1.0); pouf_(2.01, .9); visqueux(2.05, 1.1, .30); bulle_(2.24, .8); grogne(2.05, .5, .4, 90)
DA(1, 3.2, 1.5, 14); ding(3.55, .10); montee(4.1, 1.30, .55, 80, 1500); souffle(4.6, 5.5, .6); visqueux(5.32, .9, .3)
cogne(5.45, 28, 2.0); ambiance(5.45, 6.5, ventre_); aura_(5.45, 6.5, .14); battement(5.55, .9); grogne(5.8, .72, 1.0, 48); hurle('j1', 6.02, .45, .6, .3) if 0 else None; tonnerre(6.08, .8, .5); griffe_(6.12, .7); eclairs(5.8, 6.45, 5, .15)
# --- TROIS HEURES DU MATIN
ambiance(6.5, 14.1, frigo_); [tic(x, .22) for x in (6.6, 7.6, 8.6, 9.6)]; N_(2, 6.55, 1.32); ding(8.12, .20); pose(rev(verre_note(), 1.4, .3), 8.12, .10); aura_(8.1, 8.85, .07); [pose(br(.03, 2500, 11000) * np.exp(-u(.03) * 80), 8.82 + .05 * q, .4) for q in range(3)]; crac(8.84, .55); crac(9.0, .35); goutte(9.2, .5)
cogne(9.42, 40, 1.3); DA(2, 9.45, 1.45, 14); P_(1, 10.45, 1.4); N_(3, 11.35, 1.38)
gargouille(11.4, .9, .5); montee(11.45, .7, .35, 60, 300); pose(boum(70, .4, 8), 12.05, .9); [pose(np.sin(2 * np.pi * np.cumsum(180 + 500 * (u(.4) / .4) ** 2) / R) * np.sin(np.pi * u(.4) / .4), 11.5 + .22 * q, .16) for q in range(3)]; cogne(12.35, 34, 1.4); pose(gong(74, .8), 12.36, .22); grogne(12.7, 1.3, .5, 50); aura_(12.3, 14.1, .11); gargouille(13.1, .8, .4)
# --- LA DESCENTE
souffle(14.12, 14.95, .5); montee(14.15, .68, .5, 200, 2400); fouet(14.35, 1.1, .5); bulle_(14.86, .7)
ambiance(14.95, 33.4, ventre_); frappe(15.47, 50, 1.6); visqueux(15.48, .9); N_(4, 15.12, 1.42); debris(15.5, 5, .3)
souffle(16.05, 17.6, .75); [visqueux(16.1 + .3 * q, .5, .32) for q in range(5)]; [fouet(x, .7, .4) for x in (16.4, 16.95, 17.4)]; montee(16.3, 1.25, .4, 90, 700)
frappe(17.85, 34, 2.4); debris(17.88, 12, .45); sable(17.9, .7, .5); pose(rev(verre_note(), 1.8, .5), 18.05, .20); coeur(18.3, 29.0, .28)
DA(3, 19.0, 1.42, 14); [pose(br(.05, 1500, 9000) * np.exp(-u(.05) * 50), x, .16) for x in (19.1, 19.42, 19.8, 20.2)]; cogne(21.35, 38, 1.3); gargouille(20.5, .7, .2)
# --- LA SALLE DES MENSONGES
cogne(21.97, 42, 1.1); pose(rev(verre_note(), 2.0, .5), 21.97, .16); N_(5, 22.05, 1.36); [bulle_(22.05 + .085 * q, .34) for q in range(14)]; ambiance(21.95, 29.2, lambda d: np.sin(2 * np.pi * 100 * u(d)[:int(d * R)]) * .014 + br(d, 3000, 9000)[:int(d * R)] * .005)
bulle_(24.1, .5); dire(rev(voix('p2'), .8, .22), 24.15, 1.45, 13); bulle_(25.2, .5); dire(rev(voix('p3'), .8, .22), 25.25, 1.45, 13); DA(4, 27.15, 1.48, 14)
fouet(28.36, 1.2, .26); frappe(28.45, 42, 2.2); [(bulle_(28.45 + .042 * q, .75), pschit(28.47 + .042 * q, .25, .16)) for q in range(14)]; verre_(28.5, .4, 26); souffle(28.4, 29.2, .3)
# --- LE CŒUR
coeur(29.15, 34.5, .75); cogne(29.22, 28, 2.0); grogne(29.5, 1.5, .75, 44); tonnerre(29.9, .8); debris(29.7, 14, .45); aura_(29.4, 34.5, .11); eclairs(29.6, 33.2, 12, .14); montee(29.6, 1.3, .35, 40, 400)
J_(1, 31.05, 1.5, 14); cogne(32.35, 32, 1.6); DA(5, 33.45, 1.55, 14); ambiance(34.5, 36.3, piece); P_(2 + 2, 34.55, 1.5); gargouille(35.6, .6, .3)
ambiance(36.3, 49.85, ventre_); cogne(36.32, 26, 2.4); grogne(36.35, 1.5, 1.1, 38); montee(36.3, .9, .6, 40, 900); tonnerre(36.6, 1.1); debris(36.6, 20, .55); [os_(36.5 + .11 * q, .5) for q in range(7)]; eclairs(36.4, 37.9, 8, .2); coeur(36.3, 53.5, .8); N_(6, 38.0, 1.55, 13)
# --- MODE DARONNE
aura_(39.1, 53.5, .11); N_(7, 39.18, 1.5, 13); montee(39.1, .88, .6, 60, 1800); cogne(40.0, 26, 2.6); pose(gong(38, .9), 40.01, .45); pschit(40.0, 1.3, .4); debris(40.1, 12, .4); [queue_(40.47 + .085 * q, .40 + .02 * q) for q in range(9)]; eclairs(39.2, 45.9, 24, .16)
grogne(42.0, .5, .5, 60); [laser(42.0 + x, .5) for x in (.12, .50, .86)]; [fouet(42.0 + x, 1.0, .3) for x in (.32, .70, 1.06)]; [verre_(42.0 + x, .35, 9) for x in (.42, .80, 1.18)]
[fouet(43.4 + x, 1.0, .2) for x in (.10, .30, .50, .70, .90, 1.10)]; [pose(boum(60, .16, 20), 43.42 + x, .9) for x in (.10, .30, .50, .70, .90, 1.10)]
pascourse(44.7, 45.1, .13, .7); queue_(44.95, .7); montee(44.75, .72, .6, 120, 2200); fouet(45.38, 1.3, .5); frappe(45.52, 32, 3.0); pose(gong(50, .9), 45.53, .5); os_(45.55, .9); debris(45.7, 12, .5)
fouet(46.35, 1.2, .5); grogne(46.1, .6, .9, 44); frappe(46.52, 26, 3.0); [os_(46.55 + x, .7) for x in (0, .06, .13)]; visqueux(46.55, .9, .5); debris(46.6, 20, .6); tonnerre(46.52, .9)
DA(6, 47.65, 1.5, 14); ding(49.0, .16); ambiance(49.85, 51.5, piece); P_(5, 49.92, 1.5)
ambiance(51.5, 56.0, ventre_); J_(2, 51.55, 1.5, 13); x_ = u(1.8); pose(np.sin(2 * np.pi * np.cumsum(140 + 1100 * (x_ / 1.8) ** 2) / R) * .5 * np.sin(np.pi * x_ / 1.8), 51.6, .28); pschit(51.6, 1.7, .4); [bulle_(51.7 + .16 * q, .3) for q in range(10)]
# --- LA CUILLÈRE
fouet(53.72, .9, .4); pose(rev(verre_note(), 1.6, .4), 53.85, .28); DA(7, 53.6, 1.5, 13); montee(54.0, .82, .55, 60, 1500); aura_(53.5, 54.8, .14); coeur(53.4, 54.5, .8)
DA(8, 54.9, 1.7, 11); souffle(54.9, 55.7, .35); fouet(55.72, 1.4, .4)
pose(br(.03, 1500, 9000), 56.04, 1.3); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 56.05, 2.2); frappe(56.06, 30, 3.2); pose(boum(26, 1.0, 3), 56.06, 2.); pose(gong(62, .9), 56.07, .6); ding(56.08, .4)
[os_(56.36 + x, .7) for x in (0, .05, .10, .16)]; verre_(56.60, 1.5, 70); verre_(56.72, .9, 50); cogne(56.6, 34, 2.2); fouet(56.8, 1., .4); souffle(56.7, 57.75, .8); [gargouille(56.75 + .2 * q, .5, .5) for q in range(4)]; montee(56.7, 1.0, .5, 60, 900); grogne(56.8, .85, .6, 80)
# --- LE ROT
rot(57.90); cogne(57.92, 34, 1.8); visqueux(57.95, .8); fouet(58.3, .9, .5); frappe(58.54, 60, 1.5); verre_(58.55, 1.0, 40); pose(np.sin(2 * np.pi * np.cumsum(1300 * np.exp(-u(.9) * 2.4) + 200) / R) * np.exp(-u(.9) * 2.6), 58.6, .16); bulle_(59.42, .4)
# --- GUÉRI… PRESQUE
ambiance(57.7, 68.9, piece); P_(6, 59.92, 1.4, 14); DA(9, 61.4, 1.45, 14); pose(np.sin(2 * np.pi * np.cumsum(500 * (1 - .4 * u(.35) / .35)) / R) * np.exp(-u(.35) * 5), 63.5, .16)
[os_(x, .22) for x in (63.75, 63.92)]; fouet(64.25, .7, .4); frappe(64.42, 46, 2.4); verre_(64.44, 1.1, 40); tele_(64.46, .8); debris(64.5, 10, .4); [pose(br(.03, 3000, 12000) * np.exp(-u(.03) * 60), 64.8 + q_, .2) for q_ in (0, .13, .19, .4)]
N_(8, 65.3, 1.42); [tch(x, .28) for x in (66.2, 66.7)]; ding(68.35, .2); cogne(68.82, 40, 1.0)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
