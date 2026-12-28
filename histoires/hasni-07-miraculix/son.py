# Son de l'épisode 4 « Slimini » (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
def pouf_(a, g=.5): pose(br(.30, 200, 3500) * np.exp(-u(.30) * 14), a, g); pose(boum(110, .14, 24), a, g * .8)
def aura_(a, b, g=.13): ambiance(a, b, lambda d: (br(d, 90, 900)[:int(d * R)] + .5 * br(d, 1500, 6000)[:int(d * R)]) * g * (.75 + .25 * np.sin(2 * np.pi * 9 * u(d)[:int(d * R)])))
for c in (2.1, 4.0, 5.4, 7.45, 10.1, 14.4, 18.6, 21.4, 25.9, 29.1, 32.4, 34.7, 37.1, 40.1, 41.6, 46.7, 50.4, 51.5, 53.9, 55.3, 58.0, 58.9, 61.7, 66.05, 68.2, 71.9, 79.2, 81.3): fouet(c, .20)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
# le public : rumeur continue + clameurs
def clameur(a, b, g=.3, d0=.12): ambiance(a, b, lambda d: (br(d, 350, 1500)[:int(d * R)] + .55 * br(d, 1500, 4200)[:int(d * R)]) * g * np.minimum(1, u(d)[:int(d * R)] / d0) * (.72 + .16 * np.sin(2 * np.pi * 2.7 * u(d)[:int(d * R)]) + .12 * np.sin(2 * np.pi * 5.3 * u(d)[:int(d * R)])))
def sifflet(a, g=.05, f=2300): x = u(.55); pose(np.sin(2 * np.pi * np.cumsum(f + 500 * np.sin(np.pi * x / .55) ** 2) / R) * np.sin(np.pi * x / .55) ** .7, a, g)
def claps(a, b, bt=60 / 98, g=.20): [pose(sum(np.pad(br(.05, 900, 5200) * np.exp(-u(.05) * 70), (int(rng.uniform(0, .03) * R), 0))[:int(.05 * R)] for _ in range(6)), x, g) for x in np.arange(a, b, bt)]
def H(nom, at, g=1.25, e=14, salle_=0): v = voix(nom); dire(rev(v, .7, .12) if salle_ else v, at, g, e)
VX = dict(s01=.25, h01=4.35, s02=5.5, h02=7.6, h03=10.45, s03=14.5, s04=18.7, h04=21.5, h05=23.55, s05=25.95, h06=29.2, j01=32.5, h07=34.8, s06=37.12, h08=40.25, s07=41.65, h09=46.75, s08=51.55, h10=53.95, s09=55.4, h11=58.12, s10=58.95, s11=61.75, h12=66.2, s12=68.25, h13=72.0, s13=75.75, j02=79.55, h14=83.65, h15=86.5)
FO = dict(h02=1.45, h04=1.45, h05=1.45, h06=1.4, h09=1.5, h12=1.5, h13=1.7, s03=1.35, s04=1.35, s07=1.4, s11=1.4, s12=1.4, s13=1.7, h15=1.5)
def tele_voix(v): y = bp(v, 280, 5200); return .35 * v + .8 * y      # la voix qui sort du poste
for nom, at in VX.items():
    if nom in ('s01', 's02'): dire(tele_voix(voix(nom)), at, 1.4, 14)
    elif nom == 's07': dire(rev(voix(nom), 1.4, .28), at, FO[nom], 14)
    else: H(nom, at, FO.get(nom, 1.3), 14, at > 12.6)
# --- la maison : craquements, coeur, boîte à musique, souffle
def grince(a, d=.7, g=.16, f0=310): x = u(d); w = 2 * np.pi * np.cumsum(f0 * (1 + .35 * np.sin(2 * np.pi * 1.3 * x) + .05 * np.sin(2 * np.pi * 31 * x))) / R; pose(np.sign(np.sin(w)) * .5 * (.5 + .5 * np.sin(2 * np.pi * 47 * x)) * np.sin(np.pi * x / d) ** .8, a, g)
def plancher(a, g=.35): pose(boum(95, .16, 22), a, g); crac(a + .02, g * .25)
def boite(a, notes, bt=.30, g=.13, faux=0):      # boîte à musique (air original)
    for q_, m_ in enumerate(notes):
        if m_: x = u(1.4); f = 440 * 2 ** ((m_ + faux * rz.uniform(-.35, .35) - 69) / 12); pose(sum(np.sin(2 * np.pi * f * h_ * x) * np.exp(-x * z_) * a_ for h_, z_, a_ in ((1, 3.2, 1), (2.76, 7, .35), (5.4, 13, .18))), a + q_ * bt, g)
AIR = (86, 89, 93, 92, 89, 86, 85, 86, 82, 85, 86, 81)
def souffle(a, b, g=.16): ambiance(a, b, lambda d: g * (br(d, 60, 420)[:int(d * R)] + .35 * br(d, 500, 1500)[:int(d * R)] * (.5 + .5 * np.sin(2 * np.pi * .4 * u(d)[:int(d * R)]))))
def drone(a, b, notes=(26, 33, 38, 39), g=.030): nappe(a, b, notes, g)
def cri_(a, d=.6, g=.22, f=900): x = u(d); w = 2 * np.pi * np.cumsum(f * (1 + .5 * x / d + .08 * np.sin(2 * np.pi * 37 * x))) / R; pose(rev((np.sin(w) + .5 * np.sin(2.03 * w) + .3 * np.sin(3.1 * w)) * np.sin(np.pi * x / d) ** .5, .8, .3), a, g)
def bois_(a, g=1.): pose(boum(120, .25, 16) + .8 * br(.25, 200, 3500) * np.exp(-u(.25) * 22), a, g); crac(a + .01, g * .5); crac(a + .07, g * .3)
def rock(a, b, g=.32): [(pose(doum(1.2), x, g), pose(doum(), x + .306, g * .8), pose(tek(300), x + .612, g), pose(tek(300), x + .918, g * .8)) for x in np.arange(a, b - .9, 1.2245)]
def toc(a, g=1.6): pose(boum(150, .16, 24) + .9 * br(.16, 300, 3800) * np.exp(-u(.16) * 34), a, g); pose(boum(72, .25, 14), a, g * .8)
def jnoun(a, d=1.2, g=.26, f=620):      # cri de jnoun : hurlement qui se déchire, avec un grondement dessous
    x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(f * (1 + .75 * np.sin(np.pi * m) + .07 * np.sin(2 * np.pi * 29 * x) + .03 * np.sin(2 * np.pi * 71 * x))) / R; s_ = (np.sin(w) + .6 * np.sin(1.51 * w) + .45 * np.sin(2.02 * w) + .3 * np.sin(3.07 * w)) * (.7 + .3 * np.sin(2 * np.pi * 41 * x)) + .7 * br(d, 900, 5200)[:len(x)] * np.sin(np.pi * m); pose(rev(np.tanh(s_ * 1.4) * np.sin(np.pi * m) ** .6, 1.8, .55), a, g); w2 = 2 * np.pi * np.cumsum(70 + 26 * np.sin(np.pi * m)) / R; pose(np.sign(np.sin(w2)) * (.5 + .5 * np.sin(2 * np.pi * 23 * x)) * np.sin(np.pi * m) * .5, a, g * .7)
def murmure(nom, at, f, g=.22): v = voix(nom)[::-1]; y_ = np.interp(np.arange(0, len(v) - 1, f), np.arange(len(v)), v); pose(rev(bp(y_, 500, 5000), 1.6, .6), at, g)
def bat_(a, b, g=.10): [(pose(br(.05, 700, 4200) * np.sin(np.pi * u(.05) / .05) ** 2, x, g * rng.uniform(.5, 1.2))) for x in np.arange(a, b, .062)]; [pose(np.sin(2 * np.pi * 5200 * u(.05) * (1 - 2 * u(.05))) * np.sin(np.pi * u(.05) / .05) ** 2, x, g * .5) for x in np.arange(a, b, .31)]
def cles(a, g=.12): [pose(sum(np.sin(2 * np.pi * f * u(.16)) * np.exp(-u(.16) * 34) for f in (3900 * q_, 5300 * q_, 7100 * q_)), a + k_, g) for k_, q_ in ((0, 1), (.06, 1.1), (.11, .93), (.19, 1.05), (.27, .98))]
def neige_(d): return br(d, 900, 12000)[:int(d * R)] * (.7 + .3 * np.sign(np.sin(2 * np.pi * 17 * u(d)[:int(d * R)])))
def tissu_(a, g=.5): pose(br(.22, 500, 6500) * np.sin(np.pi * u(.22) / .22) ** 2, a, g)
def rires(a, d=1.2, g=.16):      # le public du plateau rit
    for i in range(16): f0 = rz.uniform(170, 420); a0 = a + rz.uniform(0, d * .35); [pose(bp(np.sign(np.sin(2 * np.pi * f0 * (1.15 - .02 * j) * u(.09))) * .4 + rz.standard_normal(len(u(.09))) * .5, 400, 3200) * np.sin(np.pi * u(.09) / .09) ** 2, a0 + j * rz.uniform(.13, .17), g * rz.uniform(.3, 1) * (1 - j * .13)) for j in range(int(rz.uniform(3, 7)))]
def oh_(a, d=1.0, g=.10): [pose(sum(np.sin(2 * np.pi * f * h_ * u(d) * (1 + .05 * np.sin(np.pi * u(d) / d))) * q_ for h_, q_ in ((1, 1), (2, .7), (3, .5), (4, .2))) * np.sin(np.pi * u(d) / d) ** .8, a + rz.uniform(0, .1), g * .25) for f in rz.uniform(150, 390, 9)]
def larsen(a, d, g=.10, f=2900): x = u(d); pose(np.sin(2 * np.pi * np.cumsum(f * (1 + .10 * x / d + .01 * np.sin(2 * np.pi * 7 * x))) / R) * np.minimum(1, x / .2) * np.minimum(1, (d - x) / .05), a, g)
def note_(a, m, d=.5, g=.1): x = u(d); f = 440 * 2 ** ((m - 69) / 12); pose(sum(np.sin(2 * np.pi * f * h_ * x) * q_ for h_, q_ in ((1, 1), (2, .5), (3, .3))) * np.minimum(1, x / .01) * np.exp(-x * 3.5), a, g)
# --- SCENE 1 : chez Hasni
tele_(.02, .7); ambiance(0, 4.0, lambda d: neige_(d) * .010); ambiance(5.4, 7.45, lambda d: neige_(d) * .010); [note_(.05 + i * .12, m, .5, .10) for i, m in enumerate((74, 78, 81))]
tissu_(4.15, .35); pose(boum(420, .05, 60), 4.9, .3); tissu_(7.55, .7); bois_(7.62, .7); fouet(7.75, .5, .26); pose(boum(260, .1, 30), 7.80, .6); plancher(8.8, .5); fouet(8.95, .5, .26)
fouet(10.30, .45, .26); ding(10.55, .16); montee(10.95, .78, .42, 80, 1400); aura_(10.95, 11.74, .16); eclairs(11.0, 11.7, 8, .22); tele_(11.75, 1.8); pose(br(.45, 2200, 12000) * np.exp(-u(.45) * 8), 11.75, .9)
# --- SCENE 2 : le plateau, BOUM
clameur(12.0, 12.56, .10); montee(12.15, .40, .22, 300, 2400); tele_(12.60, 1.6); frappe(12.61, 34, 3.4); cogne(12.62, 28, 3.4); tonnerre(12.64, 1.8, 1.8); debris(12.8, 8, .4); pose(br(1.0, 60, 2200) * np.exp(-u(1.0) * 4.5), 12.61, 1.3); oh_(12.85, 1.2, .5); aura_(12.7, 14.4, .10); souffle(13.3, 14.4, .10); battement(13.75, .6)
clameur(14.45, 18.5, .10, .5); sifflet(16.3); [pose(boum(120, .12, 28), a, .55) for a in np.arange(14.9, 16.4, .35)]; [(pose(boum(105, .1, 30), a, .75), tissu_(a, .12)) for a in np.arange(16.45, 18.1, .2095)]; claps(16.4, 18.5, .21, .10)
tissu_(18.65, .4); [pose(br(.07, 2500, 8000) * np.sin(np.pi * u(.07) / .07), a, .16) for a in np.arange(18.9, 20.1, .157)]; note_(20.40, 50, .5, .22); note_(20.85, 45, .7, .22); pose(boum(420, .05, 60), 20.92, .3)
fouet(21.52, .55, .26); pose(boum(90, .3, 10), 22.85, .7); oh_(23.05, .5, .35); fouet(23.6, .4, .26); fouet(24.6, .35, .26); tissu_(26.8, .3); rires(27.7, 1.2, .14); tissu_(27.75, .4); fouet(30.05, .5, .26); plancher(31.2, .5); bois_(31.35, .6); pouf_(31.36, .5); tissu_(31.0, .4); rires(31.5, .8, .12)
# --- SCENE 3 : le face-à-face
fouet(34.85, .5, .26); pose(boum(420, .05, 60), 35.95, .3); oh_(37.0, .5, .22); clameur(37.1, 40.1, .03, .4); fouet(40.6, .3, .26)
larsen(41.62, .5, .05); clameur(41.7, 46.5, .05, .6); verre_(43.35, .30, 10); [crac(a, .35) for a in (44.0, 44.12, 44.9)]; larsen(45.3, 1.35, .13); verre_(46.45, .8, 26); tele_(46.62, .8)
eclairs(46.75, 47.3, 3, .06); fouet(48.1, .4, .26); [pose(boum(420, .05, 60), a, .2) for a in (48.95, 49.15, 49.35)]; rires(50.45, 1.0, .30); rires(50.7, .7, .2); fouet(51.6, .25, .26); tissu_(52.0, .2); rires(53.25, .6, .12); pose(boum(260, .08, 40), 54.0, .5); note_(54.95, 48, .4, .16)
# --- SCENE 4 : la tendance
fouet(55.7, .5, .26); ding(55.9, .20); rires(57.95, .1, .05); pose(boum(260, .08, 40), 58.72, .4); [(pose(br(.03, 1500, 7000), a, .22), pose(boum(900, .03, 80), a, .15)) for a in (59.2, 59.55, 59.9, 60.2)]; pose(boum(420, .05, 60), 60.72, .4); plancher(60.75, .4); [ding(a, .10) for a in (60.95, 61.2, 61.45)]
[ding(a, .05) for a in (62.3, 62.9, 63.5, 64.1)]; clameur(61.7, 64.55, .05, .3); claps(61.75, 64.4, 60 / 98, .16)
souffle(64.6, 66.05, .07); battement(64.85, 1.0); battement(65.5, 1.1); [note_(65.05 + i * .13, m, .3, .06) for i, m in enumerate((60, 59))]; fouet(66.7, .6, .28); oh_(68.0, .4, .3); claps(68.3, 69.9, 60 / 98, .14); plancher(69.2, .4)
montee(70.4, 1.4, .24, 60, 340); eclairs(70.9, 71.85, 7, .14); pose(boum(48, .5, 7), 70.55, 1.0); drone(70.2, 75.2, (26, 33, 38), .040)
aura_(71.9, 75.24, .14); eclairs(72.0, 75.1, 18, .20); tele_(72.70, 1.3); cogne(72.70, 34, 2.2); tonnerre(72.72, 1.2, 1.8); debris(73.9, 10, .4); montee(73.9, 1.32, .62, 60, 1500); pose(br(1.4, 30, 180) * np.sin(np.pi * u(1.4) / 1.4) ** .7, 73.85, 1.3)
frappe(75.40, 28, 4.2); cogne(75.41, 24, 3.8); laser(75.40, .9, 1800, 90, .8); tonnerre(75.42, 2.0, 1.8); ambiance(75.40, 77.00, lambda d: (br(d, 50, 700)[:int(d * R)] + .5 * br(d, 1200, 7000)[:int(d * R)]) * .42 * (.8 + .2 * np.sign(np.sin(2 * np.pi * 27 * u(d)[:int(d * R)]))))
frappe(76.92, 26, 4.2); cogne(76.93, 22, 4.2); bois_(76.94, 2.6); debris(76.98, 24, 1.0); verre_(77.0, .5); pose(br(1.8, 40, 2000) * np.exp(-u(1.8) * 3), 76.92, 1.7); debris(77.7, 7, .3); ding(78.40, .34); souffle(77.7, 79.2, .08)
# --- SCENE 5 : la signature
debris(79.3, 3, .14); tissu_(81.5, .35); pose(boum(420, .05, 60), 82.05, .35); tissu_(82.6, .3); fouet(83.55, .25, .26); fouet(86.0, .4, .4); ding(87.84, .36); tele_(88.78, .9); cogne(88.78, 40, 1.4)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
