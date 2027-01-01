# Son de La Daronne 04 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
F_ = lambda q, at, g=1.3, e=14: dire(voix('f%s' % q), at, g, e)
bas = lambda f: rev(bp(voix(f), 180, 2600) * 1.5, 1.5, .38)      # la voix qui monte du rez-de-chaussée
def miroir_(a, g=.5): pose(rev(sum(np.sin(2 * np.pi * f * u(1.6) * (1 + .002 * np.sin(2 * np.pi * 5 * u(1.6)))) * np.exp(-u(1.6) * q) for f, q in ((1975, 2.4), (2960, 3), (3951, 4), (5274, 5))) * np.minimum(1, u(1.6) / .02), 1.6, .4), a, g * .22)
def craque(a, n0=8, g=.4, e=.5): [(pose(br(.03, 2500, 12000) * np.exp(-u(.03) * 90), a + x, g), pose(boum(rng.uniform(900, 2200), .03, 90), a + x, g * .5)) for x in np.sort(rng.uniform(0, e, n0))]
def rembobine(a, d=.62, g=.5): x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(600 + 2600 * m + 500 * np.sin(2 * np.pi * 17 * x)) / R; pose((np.sign(np.sin(w)) * .25 + br(d, 1500, 9000)[:len(x)] * .8) * np.sin(np.pi * m) ** .5 * (.6 + .4 * np.sign(np.sin(2 * np.pi * 23 * x))), a, g)
def vole(a, b, g=.7): d = b - a; x = u(d); m = x / d; pose(br(d, 300, 5000)[:len(x)] * m ** 1.6 * (.45 + .55 * np.abs(np.sin(2 * np.pi * 5.5 * x))), a, g)
def claque(a, g=1.): pose(br(.02, 1500, 9000), a - .005, g * .9); pose(br(.10, 900, 8000) * np.exp(-u(.10) * 36), a, g * 1.5); pose(boum(150, .18, 20), a, g * 1.1)
for c in (5.2, 10.2, 13.15, 14.6, 16.0, 18.25, 19.1, 20.0, 21.55, 23.85, 25.75, 27.4, 28.6, 31.2, 32.4, 34.9, 37.05, 41.5, 44.0, 45.75, 48.9, 51.1, 52.15, 56.6, 58.0, 60.2, 61.5, 63.6): fouet(c, .28)
# --- L'ACCROCHE : le câlin… le sourire… la claquette
ambiance(0, 7.7, piece); pose(rev(verre_note(), 1.6, .4), 0, .13); N_(1, .12, 1.42, 14); battement(.45, .45); battement(1.0, .6)
cogne(1.34, 30, 2.1); miroir_(1.36, .7); craque(1.46, 16, .30, .5); grogne(1.40, .95, .55, 46); montee(1.45, .9, .5, 90, 1500); [os_(x, .32) for x in (1.5, 1.64, 1.8)]; aura_(1.35, 2.5, .13)
vole(2.35, 2.79, 1.1); claque(2.79, 1.4); frappe(2.80, 46, 2.6); verre_(2.81, 1.4, 46); craque(2.9, 10, .35, .35)
cogne(3.2, 40, 1.1); DA(1, 3.25, 1.5, 14); ding(3.72, .12)
N_(2, 5.25, 1.46, 14); aura_(6.5, 7.7, .16); cogne(6.55, 30, 1.9); miroir_(6.57, .7); [os_(x, .55) for x in (6.68, 6.76, 6.85)]; craque(6.9, 9, .4, .7); grogne(6.6, 1.05, .45, 48); rembobine(7.68, .66, .55)
# --- DEUX MINUTES AVANT : le couloir noir
ambiance(8.33, 17.2, nuit); horloge(8.6, 13.0, .10); dire(bas('f1'), 8.6, 1.5, 11); [pose(boum(130, .10, 30), x, .34) for x in (8.55, 9.05, 9.55, 10.0)]; craque(9.3, 2, .12, .3)
fouet(10.5, 1.2, .26); frappe(10.56, 62, 1.7); pose(br(.25, 900, 7000) * np.exp(-u(.25) * 16), 10.57, .5); cogne(10.56, 36, 1.3)
F_(2, 11.1, 1.75, 15); battement(11.9, .5); battement(12.7, .6); miroir_(12.88, .6); cogne(12.86, 30, 1.1); aura_(12.8, 13.2, .10)
[(pose(boum(74, .22, 16), x, 1.0), pose(br(.10, 200, 1800) * np.exp(-u(.10) * 30), x, .45), craque(x + .05, 2, .16, .12)) for x in (11.95, 12.45, 12.95, 13.25, 13.60, 13.95, 14.30)]; montee(13.2, 1.35, .35, 50, 300)
cogne(14.62, 38, 1.5); DA(2, 14.75, 1.5, 14); [tch(14.95 + .70 * q, .22) for q in range(2)]
N0 = .35; [battement(x, .8) for x in (16.05, 16.55)]; pose(br(.05, 1500, 9000) * np.exp(-u(.05) * 40), 16.88, .6); pose(np.sign(np.sin(2 * np.pi * 100 * u(.12))) * .3, 16.88, .25); pose(np.sin(2 * np.pi * np.cumsum(220 * np.exp(-u(.5) * 5) + 30) / R) * np.exp(-u(.5) * 5), 16.98, .8)
# --- LES MÊMES
[pose(np.sign(np.sin(2 * np.pi * 100 * u(.05))) * .3 + br(.05, 2000, 9000), x, .35) for x in (17.35, 17.45)]; ambiance(17.3, 31.2, piece); cogne(17.46, 42, 1.3); N_(3, 17.42, 1.42, 14); fouet(17.65, .6, .3); [pose(br(.12, 600, 4000) * np.exp(-u(.12) * 30), x, .3) for x in (18.6, 18.66)]; fouet(19.45, .9, .22); claque(19.5, .45); claque(19.53, .35)
cogne(20.02, 40, 1.4); DA(3, 20.05, 1.35, 14); pose(rev(voix('f3'), .9, .2), 20.08, 1.05); [fouet(x, .6, .2) for x in (20.15, 20.62)]
N_(4, 21.6, 1.4, 14); miroir_(23.22, .6); cogne(23.25, 32, 1.4); aura_(23.1, 23.85, .10); tic(22.2, .25)
battement(23.9, .35); P_(1, 23.9, 1.45, 14); bulle_(24.75, .25); horloge(24.0, 25.7, .14)
[ding(25.82 + .09 * q, .10) for q in range(4)]; F_(4, 25.8, 1.45, 14); craque(26.75, 7, .2, .5); miroir_(26.8, .35)
DA(4, 27.45, 1.5, 14); pose(boum(110, .2, 20), 28.58, .5); tic(28.62, .3)
fouet(28.95, .9, .2); cogne(28.98, 48, 1.1); P_(2, 28.98, 1.55, 14)
# --- DÉMASQUÉE
vole(30.4, 30.69, 1.0); claque(30.69, 1.3); frappe(30.70, 46, 2.6); verre_(30.71, 1.5, 50); craque(30.8, 14, .4, .4)
ambiance(31.2, 38.9, ventre_); cogne(31.22, 28, 2.2); montee(31.25, 1.1, .6, 60, 900); [os_(31.32 + .085 * q, .55) for q in range(10)]; grogne(31.3, 1.05, .85, 44); aura_(31.2, 38.9, .11); tonnerre(31.5, .8); x_ = u(1.0); pose(np.sin(2 * np.pi * np.cumsum(120 + 420 * (x_) ** 1.5) / R) * .5 * np.sin(np.pi * x_), 31.3, .25)
eclairs(31.4, 34.6, 9, .14); J_(1, 32.45, 1.55, 14, .22); cogne(33.9, 32, 1.5)
DA(5, 34.95, 1.5, 14); ding(36.45, .12)
N_(5, 37.1, 1.46, 14); montee(37.1, .55, .5, 60, 900); cogne(37.55, 28, 2.1); [queue_(37.40 + .07 * q, .42) for q in range(9)]; eclairs(37.3, 38.8, 8, .16); craque(37.7, 12, .3, .7); grogne(37.5, .9, .5, 50)
vole(38.4, 38.92, 1.2); verre_(38.5, .6, 20); montee(38.38, .52, .6, 200, 2600); frappe(38.92, 48, 1.9); verre_(38.92, 1.6, 60)
# --- LE PALAIS DES MIROIRS
salle2 = lambda d: br(d, 80, 700)[:int(d * R)] * .05 + np.sin(2 * np.pi * 55 * u(d)[:int(d * R)]) * .03
ambiance(38.95, 54.9, salle2); N_(6, 38.99, 1.52, 13); claque(39.03, .6); montee(39.0, .34, .5, 90, 1800); cogne(39.34, 26, 2.6); pose(gong(38, .9), 39.35, .42); pschit(39.34, 1.2, .35); [queue_(39.40 + .06 * q, .40 + .02 * q) for q in range(9)]; eclairs(39.3, 43.9, 20, .15); aura_(39.0, 46.6, .12); miroir_(39.4, .5)
cogne(40.27, 36, 1.5); grogne(40.3, .9, .35, 50); [queue_(40.4 + .1 * q, .45) for q in range(5)]; montee(40.6, .9, .4, 60, 600)
pascourse(41.5, 42.05, .10, .8); montee(41.5, .58, .6, 120, 2400); fouet(42.02, 1.4, .5); frappe(42.10, 30, 3.0); pose(gong(50, .9), 42.11, .5); claque(42.10, 1.1); verre_(42.13, .9, 30); tonnerre(42.1, .9); eclairs(42.1, 42.8, 5, .2)
for h_, q_ in zip((.16, .46, .76, 1.04), (58, 50, 54, 44)): fouet(42.8 + h_ - .03, 1.1, .22); claque(42.8 + h_, 1.0); frappe(42.8 + h_ + .005, q_, 2.2); craque(42.84 + h_, 4, .3, .12)
cogne(44.02, 34, 1.6); J_(2, 44.05, 1.55, 14, .22); [fouet(44.3 + .39 * q, .45, .3) for q in range(3)]
DA(6, 45.8, 1.55, 14); souffle(46.2, 46.9, .35)
# --- LE REGARD : le silence
pose(boum(40, .5, 6), 46.86, .8); [battement(x, .55 + .12 * q) for q, x in enumerate((47.0, 47.75, 48.4))]; dire(voix('n7'), 47.55, 1.6, 16); goutte(48.72, .16)
craque(48.92, 16, .4, .8); pose(np.sin(2 * np.pi * np.cumsum(700 * np.exp(-u(.8) * 2.2) + 120) / R) * np.exp(-u(.8) * 2.4), 48.95, .22); souffle(48.9, 49.5, .4); miroir_(49.0, .4); J_(3, 49.45, 1.6, 14, .2); craque(50.3, 6, .25, .7)
# --- LA CLAQUETTE
aura_(51.15, 53.0, .15); DA(7, 51.18, 1.62, 13); montee(51.3, .8, .55, 60, 1500); [queue_(51.35 + .06 * q, .42) for q in range(9)]; cogne(51.55, 28, 2.0); pose(rev(verre_note(), 1.4, .4), 51.6, .22)
fouet(52.2, 1.0, .4); vole(52.2, 52.62, 1.3)
pose(br(.03, 1500, 9000), 52.84, 1.4); claque(52.85, 2.0); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 52.85, 2.2); frappe(52.86, 28, 3.3); pose(boum(26, 1.0, 3), 52.86, 2.); pose(gong(62, .9), 52.87, .6)
[os_(53.36 + x, .7) for x in (0, .05, .10, .16)]; verre_(53.60, 1.7, 90); verre_(53.70, 1.3, 70); verre_(53.95, .9, 50); verre_(54.3, .5, 30); cogne(53.6, 32, 2.5); tonnerre(53.6, .9, 1.4); miroir_(53.62, .8); souffle(53.7, 54.8, .4); [goutte(54.0 + .12 * q, .06) for q in range(5)]
# --- À TABLE
ambiance(54.9, 66.2, piece); [ding(x, .07) for x in (55.0, 56.35)]; P_(3, 55.15, 1.45, 14); DA(8, 56.7, 1.55, 14); pose(boum(95, .2, 18), 57.75, .6)
dire(bas('f1'), 58.45, 1.6, 11); ding(58.72, .10); cogne(58.72, 34, 1.5); miroir_(58.8, .35); horloge(59.3, 60.2, .16)
souffle(60.25, 61.0, .7); fouet(61.0, .6, .22); claque(61.12, .5)
N_(8, 61.6, 1.45, 14); [tch(x, .22) for x in (62.0, 62.75)]; miroir_(65.5, .35); battement(65.55, .5)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
