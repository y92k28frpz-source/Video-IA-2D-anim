# Son de l'épisode 5 « Miraculix » (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (3.3, 5.7, 9.4, 14.0, 16.35, 17.67, 21.5, 24.42, 25.6, 30.4, 32.35, 34.0, 35.35, 39.65, 40.75, 42.6, 49.65, 51.0, 53.05, 56.2, 65.4, 72.7, 76.7, 81.85): fouet(c, .20)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
# le public : rumeur continue + clameurs
def clameur(a, b, g=.3, d0=.12): ambiance(a, b, lambda d: (br(d, 350, 1500)[:int(d * R)] + .55 * br(d, 1500, 4200)[:int(d * R)]) * g * np.minimum(1, u(d)[:int(d * R)] / d0) * (.72 + .16 * np.sin(2 * np.pi * 2.7 * u(d)[:int(d * R)]) + .12 * np.sin(2 * np.pi * 5.3 * u(d)[:int(d * R)])))
def sifflet(a, g=.05, f=2300): x = u(.55); pose(np.sin(2 * np.pi * np.cumsum(f + 500 * np.sin(np.pi * x / .55) ** 2) / R) * np.sin(np.pi * x / .55) ** .7, a, g)
def claps(a, b, bt=60 / 98, g=.20): [pose(sum(np.pad(br(.05, 900, 5200) * np.exp(-u(.05) * 70), (int(rng.uniform(0, .03) * R), 0))[:int(.05 * R)] for _ in range(6)), x, g) for x in np.arange(a, b, bt)]
def H(nom, at, g=1.25, e=14, salle_=0): v = voix(nom); dire(rev(v, .7, .12) if salle_ else v, at, g, e)
VX = dict(h06b=-4.30, h07b=-2.45, h00=.05, p01=2.1, h01=3.45, p02=5.8, h02=9.5, p03=14.05, h03=16.4, p04=17.72, h04=20.78, p05=22.0, h05=25.65, h06=28.98, c01=32.4, m01=34.05, h07=37.3, v01=39.7, h08=40.8, h09=43.1, v02=46.6, c02=49.7, h10=51.05, h11=53.1, h12=56.25, m02=63.3, h13=65.45, p06=71.35, h14=72.75, p07=76.75, p08=78.95, h15=82.55)
FO = dict(h06b=1.6, h07b=1.5, h00=1.1, h01=1.45, h04=1.45, h06=1.4, h07=1.5, h09=1.8, v02=1.3, h10=1.4, h12=1.4, h14=1.4, h15=1.5, c01=1.35, m01=1.35)
for nom, at in VX.items():
    if nom[-1] == 'b': dire(rev(voix(nom[:3]), .9, .16), at, FO[nom], 14); continue
    if nom in ('h00', 'h09'): dire(rev(voix(nom), 1.4, .28), at, FO[nom], 14)
    elif nom == 'v02': v = voix(nom); dire(rev(v * np.linspace(1, .25, len(v)), 1.8, .5), at, 1.3, 14)
    else: H(nom, at, FO.get(nom, 1.3), 14, 30.4 < at < 69.8)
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
def roucoule(a, g=.22, f=300, n=3): [pose(rev(np.sin(2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(np.pi * u(.24) / .24))) / R) * (.55 + .45 * np.sin(2 * np.pi * 27 * u(.24))) * np.sin(np.pi * u(.24) / .24) ** .8, .5, .2), a + k_ * .23, g) for k_ in range(n)]
def monstre(a, d=.8, g=.4): x = u(d); w = 2 * np.pi * np.cumsum(120 * (1 + .5 * np.sin(np.pi * x / d))) / R; pose(rev(np.tanh(1.6 * (np.sin(w) + .6 * np.sin(2.02 * w) + .5 * br(d, 300, 3000)[:len(x)])) * (.55 + .45 * np.sin(2 * np.pi * 23 * x)) * np.sin(np.pi * x / d) ** .6, 1.4, .35), a, g)
def ailes_(a, b, g=.4, e=.35): [pose(br(.22, 120, 1600) * np.sin(np.pi * u(.22) / .22) ** 2, x, g) for x in np.arange(a, b, e)]
def zzz(a, b, g=.03, f=560): ambiance(a, b, lambda d: g * np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .05 * np.sin(2 * np.pi * 4.3 * u(d)) + .03 * np.sin(2 * np.pi * 9.1 * u(d)))) / R)) * (.7 + .3 * np.sin(2 * np.pi * 6 * u(d))))
def boom_tp(a, g=1.): tele_(a, 1.8 * g); frappe(a + .01, 38, 2.4 * g); pose(br(.45, 2200, 12000) * np.exp(-u(.45) * 8), a, .7 * g)
rien = 0
# --- ACCROCHE (temps négatifs) : téléportation, pigeon géant, retour en arrière
frappe(-4.39, 40, 1.8); aura_(-4.4, -3.48, .22); eclairs(-4.38, -3.5, 14, .24); montee(-4.35, .86, .5, 90, 1700); boom_tp(-3.46, 1.2); boom_tp(-3.00, 1.3); debris(-2.8, 10, .45); monstre(-2.85, .75, .5); ailes_(-2.9, -.1, .30, .42); souffle(-3.1, -.05, .06)
x_ = u(.42); f_ = (x_ / .42) ** 2; pose(br(.42, 400, 9000)[:len(x_)] * f_, -.44, .5); pose(np.sin(2 * np.pi * np.cumsum(300 + 2600 * f_) / R) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 24 * x_))) * x_ / .42, -.44, .14); pose(boum(60, .6, 7), -.01, 1.3)
# --- SCENE 1 : le studio
ding(.02, .08); tissu_(3.35, .4); pose(boum(420, .05, 60), 3.62, .45); tissu_(5.0, .2); fouet(7.7, .3, .26); fouet(11.35, .35, .26); tissu_(13.15, .35); pose(boum(420, .05, 60), 13.45, .35); fouet(14.2, .25, .26); tissu_(16.5, .3); note_(20.95, 74, .4, .06)
# --- SCENE 2 : Netflouz
pose(boum(520, .05, 60), 21.62, .5); tele_(21.72, .5); [note_(21.75 + i * .09, m, .7, .09) for i, m in enumerate((57, 64, 69))]; [pose(boum(620, .04, 70), a, .4) for a in (22.55, 22.8)]; [note_(23.30 + i * .07, m, .8, .08) for i, m in enumerate((69, 73, 76, 81))]; ding(23.55, .12); fouet(24.55, .3, .26)
fouet(28.0, .35, .26); fouet(28.80, .45, .26); ding(28.95, .16); montee(28.98, .64, .35, 80, 1400); aura_(28.95, 29.64, .15); eclairs(29.0, 29.6, 7, .2); boom_tp(29.64)
# --- SCENE 3 : les toits de Paname
souffle(30.4, 42.6, .05); ailes_(30.4, 31.15, .8); monstre(30.55, .6, .5); frappe(31.18, 30, 3.2); tonnerre(31.2, 1.2, 1.4); debris(31.3, 12, .6); monstre(31.38, .85, .45); ailes_(32.4, 34, .22, .5); [plancher(a, .25) for a in (32.5, 33.2, 34.2, 34.9)]; debris(33.4, 4, .2)
zzz(35.35, 36.5, .035); [pose(bp(np.sign(np.sin(2 * np.pi * (250 - 9 * i_) * u(.10))) * .4 + rz.standard_normal(len(u(.10))) * .35, 350, 3000) * np.sin(np.pi * u(.10) / .10) ** 2, 35.45 + i_ * .15, .26) for i_ in range(6)]
boom_tp(36.80, 1.2); debris(36.95, 6, .3); zzz(39.65, 40.72, .022); fouet(39.8, .35, .26); fouet(40.85, .4, .26); tissu_(41.8, .3); roucoule(38.35, .06, 210, 2)
montee(42.85, 1.1, .26, 60, 340); eclairs(42.9, 43.9, 10, .16); pose(boum(48, .5, 7), 42.8, 1.0); drone(42.7, 45.1, (26, 33, 38), .035); aura_(43.05, 45.1, .13); cogne(43.08, 34, 1.6); eclairs(43.95, 45.05, 14, .18); montee(43.95, 1.15, .5, 60, 1500); debris(44.0, 8, .35); pose(br(1.1, 30, 180) * np.sin(np.pi * u(1.1) / 1.1) ** .7, 44.0, 1.2)
frappe(45.13, 28, 3.8); cogne(45.14, 24, 3.4); laser(45.13, .9, 1800, 90, .8); tonnerre(45.15, 1.6, 1.8); ambiance(45.13, 46.62, lambda d: (br(d, 50, 700)[:int(d * R)] + .5 * br(d, 1200, 7000)[:int(d * R)]) * .36 * (.8 + .2 * np.sign(np.sin(2 * np.pi * 27 * u(d)[:int(d * R)])))); monstre(45.5, .7, .3)
frappe(46.60, 26, 3.8); cogne(46.61, 22, 3.8); debris(46.66, 20, .9); pose(br(1.4, 40, 2000) * np.exp(-u(1.4) * 3), 46.6, 1.3); x_ = u(1.3); pose(np.sin(2 * np.pi * np.cumsum(1500 - 900 * x_ / 1.3) / R) * np.sin(np.pi * x_ / 1.3) ** .6, 46.85, .07); ding(48.05, .30)
pouf_(48.22, .4); ailes_(48.3, 48.9, .16, .10); pose(boum(200, .08, 30), 48.88, .4); roucoule(49.02, .20, 330, 2); roucoule(49.35, .16, 350, 1)
# --- les masques, le bisou
fouet(51.1, .3, .26); fouet(53.15, .35, .26); tissu_(55.0, .3); tissu_(55.28, .6); [ding(55.34 + i * .09, .13) for i in range(3)]; souffle(49.6, 69.3, .035); fouet(56.3, .4, .26)
tissu_(60.3, .2); battement(60.5, .5); battement(61.05, .6); battement(61.55, .7); pose(br(.06, 1800, 6000) * np.sin(np.pi * u(.06) / .06) ** 2, 62.03, .55); pose(boum(700, .05, 50), 62.06, .45); [note_(62.12 + i * .09, m, .9, .08) for i, m in enumerate((76, 81, 85, 88))]; ding(62.15, .16)
tissu_(63.5, .2); fouet(66.5, .3, .26); fouet(68.0, .3, .26); fouet(68.85, .4, .26); montee(68.9, .42, .28, 80, 1400); boom_tp(69.34); roucoule(69.52, .18, 330, 1)
# --- SCENE 4 : retour au studio
boom_tp(70.22, 1.1); fouet(75.4, .25, .26); tissu_(76.85, .3); fouet(79.05, .35, .4); fouet(82.0, .3, .4); ding(83.95, .36); tele_(85.04, .9); cogne(85.04, 40, 1.4)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
