# Son de La Daronne 01 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (1.75, 3.45, 5.95, 8.2, 9.9, 11.4, 12.6, 14.05, 16.4, 18.55, 19.9, 21.25, 23.3, 26.75, 27.75, 30.3, 32.5, 34.3, 37.1, 38.65, 48.0, 49.7, 51.5, 53.3, 54.65, 55.7, 56.65, 60.2, 63, 65.1, 66.5, 67.8, 69.1, 71.6, 73.05, 80.45, 83.55, 86.1): fouet(c, .30)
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
# --- ACCROCHE
cogne(0, 34, 1.6); dire(voix('n1', .22), .02, 1.32); aura_(0, 5.9, .13); ambiance(0, 5.9, vent); eclairs(.05, 1.7, 9, .16); [fouet(x, .22) for x in (.5, .95, 1.4, 2.2, 2.9)]; pose(rev(voix('j1', .1, .9, .3), 1., .3), 1.75, .28); [os_(x, .22) for x in (2.0, 2.4, 2.8)]
DA(1, 3.52, 1.42, 15); cogne(5.25, 44, 1.1)
# --- UNE HEURE AVANT
tele_(5.95, .5); ambiance(5.95, 14.05, nuit); N_(2, 5.98, 1.25); souffle(6.0, 7.8, .34); souffle(8.2, 9.9, .30); pose(gong(57, .7), 7.8, .25); laser(7.75, .3, 900, 200, .4); [pose(br(.2, 300, 2600) * np.sin(np.pi * u(.20) / .2) ** 2, x, .22) for x in (8.5, 8.9, 9.4)]
cogne(10.3, 36, 1.3); pose(gong(45, .8), 10.3, .22); pose(voix('j2', .1, 1.0, .3), 10.35, .16); [pose(boum(150, .10, 34) + .4 * br(.10, 700, 5000) * np.exp(-u(.10) * 46), x, .9) for x in (11.45, 11.86, 12.27)]; N_(3, 11.28, 1.25); ding(12.7, .10)
# --- ELLE LUI PARLE
aura_(14.05, 29, .10); cogne(14.1, 38, 1.2); J_(1, 14.0, 1.4); battement(15.9, .7); DA(2, 16.45, 1.3, 13); horloge(16.5, 18.5)
N_(4, 18.54, 1.28); [os_(18.7 + .14 * q, .5) for q in range(8)]; fouet(18.8, .6, .5); fouet(19.3, .6, .5); coule(19.9, 21.2, .13, 200, 2600); [goutte(x, .22) for x in np.arange(20.0, 21.2, .16)]
DA(3, 21.32, 1.3, 13); cogne(23.3, 36, 1.5); J_(2, 23.32, 1.42); eclairs(23.4, 26.7, 14, .16); souffle(23.3, 26.6, .3); tonnerre(23.35, .8); tonnerre(25.1, .7); [fouet(x, .3) for x in (23.9, 24.5, 25.4, 26.0)]
DA(4, 26.80, 1.35, 13); [pose(boum(190, .06, 40) + .3 * br(.06, 900, 5000) * np.exp(-u(.06) * 60), x, .7) for x in np.arange(27.8, 28.9, .24)]
# --- IL SORT
montee(28.6, .5, .4); cogne(29.05, 30, 2.4); pschit(29.05, 1.6, .4); N_(5, 29.05, 1.32); eclairs(29.1, 32.4, 20, .2); aura_(29, 43.7, .10); cogne(30.35, 34, 2.0); pose(rev(voix('j5', 0, 1.0, .3), 1.2, .3), 31.05, .5); debris(30.4, 10, .5); tonnerre(31.1, .9)
# --- LA BAGARRE TRANQUILLE
fouet(32.8, .6, .4); pouf_(32.92, .8); pouf_(33.98, .7); ding(33.0, .12); fouet(33.75, .4)
fouet(34.55, 1.0, .3); frappe(34.80, 60, .6); [pose(br(.18, 700, 6000) * np.sin(np.pi * u(.18) / .18) ** 2, x, .3) for x in (34.35, 35.0, 35.3)]
N_(6, 35.5, 1.28); fouet(35.9, 1., .3); pose(verre_note()[:int(.6 * R)], 36.03, .22); frappe(36.02, 50, 1.5); eclairs(36.05, 37.0, 9, .2); [pose(boum(240, .05, 50), x, .5) for x in (37.35, 37.55, 37.75)]; glisse(37.45, .3); ding(38.0, .22)
DA(5, 38.70, 1.3, 13); fouet(39.7, .8); frappe(39.85, 52, 1.5); [glisse(x, .20) for x in (39.95, 40.12)]
# --- LA FAUTE
fouet(40.75, .5); crac(40.85, 1.7); crac(40.88, 1.3); crac(40.94, .8); pose(boum(50, .5, 7), 40.85, 1.7); pose(br(.12, 1500, 9000) * np.exp(-u(.12) * 30), 40.85, 1.1)
[pose(boum(900 - 90 * q, .05, 60), x, .35 - .05 * q) for q, x in enumerate((41.25, 41.36, 41.44, 41.5))]
N_(7, 41.55, 1.15); [battement(x, .8) for x in (42.3, 43.0, 43.7, 44.4, 45.1, 45.7)]; DA(6, 43.92, 1.5, 15); montee(44.9, 1.1, .4, 40, 500)
# --- LA TRANSFORMATION
cogne(46.0, 32, 1.4); aura_(46.0, 77.4, .13); montee(46.1, .95, .6, 60, 1800); DA(12, 46.35, 1.5, 12); eclairs(46.1, 51.4, 26, .18); cogne(47.05, 26, 2.6); pose(gong(38, .9), 47.06, .45); pschit(47.06, 1.6, .4); debris(47.1, 12, .4)
N_(11, 48.05, 1.32); [queue_(48.15 + .085 * q, .42 + .02 * q) for q in range(9)]; cogne(48.75, 34, 1.7); pose(gong(50, .9), 48.76, .35); [queue_(x, .3) for x in (49.9, 50.5, 51.1)]
# --- LE VRAI COMBAT
J_(5, 51.55, 1.5, 12); montee(51.6, 1.6, .5, 50, 1600); eclairs(51.6, 53.2, 16, .22); tonnerre(51.6, .8)
N_(10, 53.3, 1.35); [boule_(53.34 + x, 1.) for x in (.10, .48, .84)]; [fouet(53.34 + x, .9, .3) for x in (.34, .72, 1.08)]; [frappe(53.34 + x, 48, 1.0) for x in (.60, .98, 1.3)]
[fouet(54.65 + x, 1.0, .2) for x in (.10, .30, .50, .70, .90)]; [pose(boum(60, .16, 20), 54.67 + x, .9) for x in (.10, .30, .50, .70, .90)]
griffe_(55.95, .9); fouet(56.0, 1.1, .5); queue_(56.2, .6); pouf_(56.62, .8)
DA(14, 56.62, 1.4, 13)
N_(12, 57.6, 1.35)
for q in range(5): x = 57.6 + .26 * q; tele_(x + .01, .5); frappe(x + .06, 58 - 3 * q, 1.25)
queue_(59.0, .7); fouet(59.2, .8, .3); frappe(59.52, 34, 2.4); debris(59.52, 12, .5); fouet(59.72, .8, .3); frappe(59.96, 30, 2.6); debris(59.97, 14, .55)
DA(13, 60.28, 1.55, 11); montee(60.25, 1.0, .5, 120, 2600); [fouet(60.3 + .11 * q, .3 + .03 * q, .16) for q in range(9)]; eclairs(60.3, 61.2, 12, .22)
fouet(61.5, 1.2, .5); frappe(61.68, 30, 3.0); pose(gong(38, .9), 61.69, .5); montee(61.7, .33, .7, 200, 3000); eclairs(61.7, 62.1, 10, .3); cogne(62.31, 28, 2.6); debris(62.32, 18, .7); verre_(62.33, .5, 14)
# --- ELLE COMPTE
dire(rev(voix('d7', 0, .70, .10), 1.3, .22), 63.10, 1.55, 11); cogne(63.2, 30, 1.9); pose(gong(45, .9), 63.4, .3); N_(8, 65.15, 1.32); tonnerre(65.1, 1.); [cogne(x, 38, .8) for x in (65.4, 65.8, 66.2)]; debris(65.2, 10, .4); [pose(boum(180, .08, 34), x, .8) for x in np.arange(66.6, 67.8, .24)]
DA(8, 67.90, 1.6, 11); cogne(67.98, 28, 2.1); pose(gong(43, .9), 68.0, .35); J_(3, 69.12, 1.3, 14, .08); [battement(x, .7) for x in (69.2, 69.9, 70.6, 71.3)]
DA(9, 71.70, 1.55, 11); montee(71.8, 1.2, .55, 60, 1600); eclairs(71.7, 75.0, 24, .22); glisse(73.2, .4); cogne(73.3, 34, 1.4); montee(73.1, .9, .5, 50, 900); fouet(74.2, .8, .5)
DA(10, 74.05, 1.6, 11); fouet(74.98, 1.2, .3)
pose(br(.03, 1500, 9000), 75.24, 1.3); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 75.25, 2.2); frappe(75.25, 30, 3.2); pose(boum(26, 1.4, 2.6), 75.25, 2.); pose(gong(38, .9), 75.26, .6); pose(boum(56, .5, 7) + .5 * gong(38, .5), 75.5, 1.4)
[os_(75.61 + x, .7) for x in (0, .05, .11, .17)]; verre_(75.62, .5, 14); verre_(75.86, 1.5, 70); verre_(75.98, .9, 50); verre_(76.25, .4, 30); cogne(75.87, 34, 2.4); fouet(76.1, 1., .5); laser(75.95, .35, 400, 2600, .8); pose(rev(voix('j5', 0, 1.1, .3), 1.2, .35), 75.95, .55); cogne(77.08, 40, 2.3); pose(gong(50, .9), 77.09, .45); debris(77.1, 12, .5); ding(77.35, .3)
# --- LE MATIN
ambiance(77.95, 89, lambda d: br(d, 1500, 6000)[:int(d * R)] * .010); [pose(np.sin(2 * np.pi * np.cumsum(3200 + 900 * np.sin(2 * np.pi * 14 * u(.22))) / R) * np.sin(np.pi * u(.22) / .22) ** 2, x, .06) for x in (78.05, 78.4, 79.3, 80.9, 83.7, 85.2)]
[pose(br(.36, 600, 5000) * np.sin(np.pi * u(.36) / .36) ** 2, x, .30) for x in np.arange(78.0, 80.4, .52)]; J_(4, 77.95, 1.25, 14, .04); DA(11, 80.45, 1.3, 14); pouf_(80.9, .4); ding(80.95, .16)
N_(9, 83.5, 1.25); [pose(br(.30, 600, 5000) * np.sin(np.pi * u(.30) / .30) ** 2, x, .16) for x in np.arange(83.6, 84.5, .5)]; glisse(84.52, .25); cogne(84.55, 50, .7); ding(88.65, .2); cogne(88.78, 40, 1.2)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
