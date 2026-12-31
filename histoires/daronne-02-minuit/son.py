# Son de La Daronne 02 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
def murmure(a, b, g=.16): [pose(voix('r3', .1 + .5 * rng.random(), 2.6, .3) * (.5 + .5 * rng.random()), x, g) for x in np.arange(a, b, .9)]
for c in (1.9, 3.65, 5.2, 6.5, 7.95, 10.1, 11.2, 14.5, 15.8, 17.1, 18.3, 20.6, 22.75, 25.4, 27.7, 29.55, 30.4, 36, 37.2, 38.6, 41.1, 42.5, 44.2, 49.2, 50.6, 52.05, 53.7, 54.9, 56, 57.9, 62.75, 63.9, 65.55, 67.3): fouet(c, .30)
H = lambda n, at, g=1.2, e=14: dire(voix('h%d' % n), at, g, e)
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
# --- LA COURSE : dix, neuf, huit, sept
cogne(0, 34, 1.7); N_(1, .08, 1.28); ambiance(0, 5.2, vent); aura_(0, 5.2, .10); pascourse(.05, 5.1); [(cloche(x, .20), tic(x, .5)) for x in (.02, .95, 1.95, 2.95, 4.2)]; [debris(x, 7, .30) for x in (.4, 1.1, 1.8, 2.4, 3.0, 3.6, 4.3)]; cogne(1.95, 40, 1.0); cogne(3.0, 36, 1.1); montee(3.0, .65, .4, 60, 900)
dire(rev(voix('p1'), 1.1, .25), 3.72, 1.35, 12); eclairs(3.7, 5.1, 8, .12); montee(4.5, .65, .4, 100, 1600)
# --- LA PORTE
cogne(5.22, 44, 1.2); pose(rev(verre_note(), 1.4, .3), 5.22, .16); ambiance(5.2, 7.95, lambda d: foule_(d) * .7); youyou(5.35, 1.1, 1050, .06); N_(2, 5.3, 1.26); [pose(np.sin(2 * np.pi * f * u(.07)) * np.exp(-u(.07) * 30), x, .13) for x, f in ((6.55, 988), (6.68, 1319), (6.95, 784), (7.1, 988), (7.3, 1175), (7.42, 1568), (7.62, 1319))]
# --- LE GARDIEN
cogne(7.97, 30, 2.0); tonnerre(7.97, .9); debris(8.0, 14, .5); aura_(7.95, 10.1, .13); ambiance(7.95, 10.1, vent); N_(3, 8.0, 1.3); eclairs(8.0, 10.1, 9, .15); [(tic(x, .5), cogne(x, 40, .45)) for x in (8.4, 9.0, 9.5)]; montee(9.2, .85, .4, 50, 700)
# --- TROIS SECONDES : la main, le temps s'arrête
griffe_(10.45, 1.0); frappe(10.52, 50, 1.6); os_(10.55, .6); cloche(10.12, .30); aura_(10.1, 12.6, .12); J_(1, 10.25, 1.45, 14); eclairs(10.5, 12.5, 10, .16); cogne(11.2, 36, 1.3); battement(11.6, .7); battement(12.2, .7)
cogne(12.62, 26, 2.6); pose(gong(38, .9), 12.63, .5); x_ = u(1.3); pose(np.sin(2 * np.pi * np.cumsum(420 * np.exp(-x_ * 2.4) + 38) / R) * np.exp(-x_ * 1.8), 12.62, .55); pschit(12.64, 1.2, .3); N_(4, 12.78, 1.32); ambiance(12.7, 16.0, lambda d: br(d, 2500, 9000)[:int(d * R)] * .012); [tic(x, .35) for x in (13.2,)]
# --- LA CLAQUETTE
[fouet(14.55 + .14 * q, .22 + .07 * q, .20) for q in range(9)]; souffle(14.5, 16.0, .28); montee(14.6, 1.38, .45, 200, 1800); frappe(16.02, 44, 2.5); verre_(16.03, .5, 14); pose(gong(62, .7), 16.03, .35); ding(16.1, .25); os_(16.05, .8); N_(5, 16.42, 1.35); pouf_(16.75, .9); glisse(16.55, .3)
# --- ELLE REVIENT
cogne(17.12, 38, 1.5); pose(rev(verre_note(), 1.6, .4), 17.12, .22); aura_(17.1, 18.3, .12); [pouf_(x, .55) for x in (17.35, 17.8, 18.2)]; DA(1, 18.35, 1.35, 13); pouf_(19.62, .5)
cogne(20.62, 34, 1.6); tonnerre(20.62, .8); J_(2, 20.65, 1.4); eclairs(20.7, 22.6, 10, .15); aura_(20.6, 22.75, .12)
DA(2, 22.8, 1.35, 13); fouet(24.0, .5); [pose(br(.05, 1500, 9000) * np.exp(-u(.05) * 50), 24.05 + .045 * q, .22) for q in range(20)]; [pose(boum(1300, .03, 80), 24.05 + .09 * q, .16) for q in range(9)]; ding(25.02, .28)
cogne(25.42, 30, 2.0); pose(gong(45, .8), 25.42, .3); J_(3, 25.45, 1.45); eclairs(25.5, 27.6, 14, .18); aura_(25.4, 27.7, .15); tonnerre(26.4, .7); debris(26.0, 10, .35)
DA(3, 27.75, 1.35, 13); pose(boum(150, .3, 9), 29.5, .5); [pose(np.sin(2 * np.pi * np.cumsum(f * (1 - .25 * u(.22) / .22)) / R) * np.exp(-u(.22) * 6), 29.6 + .2 * q, .22) for q, f in enumerate((392, 370, 349, 277))]
# --- LE COUSCOUS
[pouf_(x, .7) for x in (29.8, 30.2)]; fouet(30.85, .6, .4); pose(boum(70, .4, 9), 30.92, 1.6); crac(30.93, 1.2); plouf(30.92, .8); sable(30.92, .7, .8); [os_(30.95 + x, .4) for x in (.03, .10)]
N_(6, 31.7, 1.35); [battement(x, .75) for x in (31.8, 32.5, 33.2, 34.0, 34.8, 35.5)]; [goutte(x, .3) for x in (33.1, 33.5)]; DA(4, 34.2, 1.5, 14); montee(34.9, 1.1, .45, 40, 700)
# --- MODE DARONNE
cogne(36.02, 32, 1.4); aura_(36, 62, .12); N_(7, 36.3, 1.35); montee(36.1, .95, .6, 60, 1800); eclairs(36.1, 42.4, 26, .17); cogne(37.03, 26, 2.6); pose(gong(38, .9), 37.04, .45); pschit(37.04, 1.4, .4); debris(37.1, 12, .4); [queue_(37.25 + .085 * q, .40 + .02 * q) for q in range(9)]
[laser(38.6 + x, .5) for x in (.12, .50, .86)]; [fouet(38.6 + x, 1.0, .3) for x in (.32, .70, 1.06)]; [verre_(38.6 + x, .35, 9) for x in (.42, .80, 1.18)]
[fouet(40.0 + x, 1.0, .2) for x in (.10, .30, .50, .70, .90)]; [pose(boum(60, .16, 20), 40.02 + x, .9) for x in (.10, .30, .50, .70, .90)]
queue_(41.35, .7); montee(41.2, .68, .6, 120, 2200); fouet(41.8, 1.3, .5); frappe(41.92, 32, 3.0); pose(gong(50, .9), 41.93, .5); os_(41.95, .9); debris(42.1, 12, .5)
# --- LE TEMPS REMBOBINÉ
J_(4, 42.62, 1.45, 13); [pose(boum(900, .02, 90), 42.8 + .07 * q, .30) for q in range(18)]; montee(43.0, 1.15, .4, 1200, 200); DA(5, 44.25, 1.38, 13); queue_(44.4, .5); ding(45.5, .2)
def rembo(a, d, g=.6): x = u(d); pose(np.sin(2 * np.pi * np.cumsum(500 + 1700 * x / d + 260 * np.sin(2 * np.pi * 17 * x)) / R) * .35 * np.sin(np.pi * x / d) ** .5 + br(d, 1200, 8000)[:len(x)] * .5 * np.sin(np.pi * x / d), a, g)
N_(8, 46.0, 1.35); rembo(45.92, .75); [rembo(x, .24, .6) for x in (47.72, 48.37)]
for x in (47.46, 48.16, 48.76): fouet(x - .08, 1.1, .3); frappe(x, 34, 2.4); pose(gong(56, .7), x + .01, .3); os_(x + .03, .8)
# --- L'HEURE
cogne(49.22, 36, 1.4); DA(6, 49.3, 1.42, 13); [os_(x, .45) for x in (49.6, 49.9, 50.2)]
souffle(50.6, 51.3, .5); montee(50.65, .68, .6, 40, 900); [os_(50.8 + .11 * q, .4) for q in range(5)]; crac(51.33, 2.0); crac(51.38, 1.6); frappe(51.34, 26, 2.8); cloche(51.35, .9); verre_(51.4, .6, 20); debris(51.45, 16, .55)
J_(5, 52.12, 1.4, 13, .08); [battement(x, .7) for x in (52.2, 52.9, 53.4)]
# --- ELLE COMPTE
DA(7, 53.8, 1.6, 11); cogne(53.85, 30, 1.9); cloche(53.86, .6); tonnerre(53.9, .8); debris(54.0, 10, .4)
DA(8, 55.02, 1.62, 11); cogne(55.05, 28, 2.1); cloche(55.06, .65); tonnerre(55.1, .9)
DA(9, 56.12, 1.65, 11); cogne(56.15, 26, 2.2); cloche(56.16, .7); montee(56.2, 1.6, .6, 50, 2200); eclairs(56.1, 58.8, 18, .22)
DA(10, 57.32, 1.65, 11); fouet(57.3, .8, .5); fouet(58.75, 1.3, .3)
pose(br(.03, 1500, 9000), 58.98, 1.3); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 58.99, 2.2); frappe(59.0, 30, 3.2); pose(boum(26, 1.2, 2.6), 59.0, 2.); pose(gong(38, .9), 59.01, .6)
[os_(59.32 + x, .7) for x in (0, .05, .11, .17)]; verre_(59.55, 1.5, 70); verre_(59.68, .9, 50); cogne(59.56, 34, 2.0); fouet(59.75, 1., .4)
frappe(59.96, 26, 3.2); cloche(59.97, 1.0); debris(59.98, 40, .8); verre_(60.0, .9, 40); tonnerre(60.0, 1.2, 2.2); debris(60.5, 24, .5)
# --- 2027
for x in (60.75, 61.05, 61.4, 61.7, 61.95): montee(x - .35, .4, .12, 600, 2400); pose(boum(48, .6, 6), x + .12, 1.0); pose(br(.6, 700, 9000) * np.exp(-u(.6) * 7), x + .12, .45); [pose(br(.03, 3000, 12000), x + .3 + q_, .12) for q_ in rng.uniform(0, .7, 14)]
youyou(61.2, 1.3, 1050, .10); ambiance(61.0, 62.75, lambda d: foule_(d) * 1.3)
# --- LE MATIN
ambiance(62.75, 69.4, lambda d: br(d, 1500, 6000)[:int(d * R)] * .010); [pose(np.sin(2 * np.pi * np.cumsum(3200 + 900 * np.sin(2 * np.pi * 14 * u(.22))) / R) * np.sin(np.pi * u(.22) / .22) ** 2, x, .06) for x in (62.9, 63.4, 65.0, 66.7, 68.8)]
sable(63.3, .5, .12); [sable(x, .24, .20) for x in np.arange(63.95, 67.2, .32)]; J_(6, 62.85, 1.3, 14, .04); DA(11, 63.98, 1.4, 14); pouf_(64.0, .4); N_(9, 65.6, 1.3); ding(68.6, .22); cogne(69.12, 40, 1.2)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
