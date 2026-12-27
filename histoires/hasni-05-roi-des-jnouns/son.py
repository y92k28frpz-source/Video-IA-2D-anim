# Son de l'épisode 3 partie 2 « Le roi des jnouns » (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (1.75, 4.0, 7.5, 9.5, 13.55, 16.2, 23.15, 28.6, 34.1, 38.2, 45.75, 49.5, 53.4, 61.0, 74.2, 76.3, 90.2, 95.9, 99.95): fouet(c, .20)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
# le public : rumeur continue + clameurs
def clameur(a, b, g=.3, d0=.12): ambiance(a, b, lambda d: (br(d, 350, 1500)[:int(d * R)] + .55 * br(d, 1500, 4200)[:int(d * R)]) * g * np.minimum(1, u(d)[:int(d * R)] / d0) * (.72 + .16 * np.sin(2 * np.pi * 2.7 * u(d)[:int(d * R)]) + .12 * np.sin(2 * np.pi * 5.3 * u(d)[:int(d * R)])))
def sifflet(a, g=.05, f=2300): x = u(.55); pose(np.sin(2 * np.pi * np.cumsum(f + 500 * np.sin(np.pi * x / .55) ** 2) / R) * np.sin(np.pi * x / .55) ** .7, a, g)
def claps(a, b, bt=60 / 98, g=.20): [pose(sum(np.pad(br(.05, 900, 5200) * np.exp(-u(.05) * 70), (int(rng.uniform(0, .03) * R), 0))[:int(.05 * R)] for _ in range(6)), x, g) for x in np.arange(a, b, bt)]
def H(nom, at, g=1.25, e=14, salle_=0): v = voix(nom); dire(rev(v, .7, .12) if salle_ else v, at, g, e)
VX = dict(h01=2.0, p01=7.6, h02=9.6, h03=16.3, h04=23.2, h05=30.2, h06=34.45, h07=45.85, h07b=48.3, h08=53.5, p02=58.9, h09=63.4, h10=71.05, h11=76.35, p03=90.3, p04=98.25, h12=100.0, h13=103.9)
FO = dict(h01=1.5, h03=1.45, h05=1.45, h06=1.45, h10=1.6, h11=1.6, p02=1.5, h13=1.5)
for nom, at in VX.items(): H(nom, at, FO.get(nom, 1.3), 14, 7 < at < 95)
# voix des jnouns : la voix, la même une octave plus bas dessous, grand écho
def grave(v, f): L = len(v); F = 1024; H_ = 256; w_ = np.hanning(F); o = np.zeros(L + F); nrm = np.zeros(L + F) + 1e-6; [(o.__setitem__(slice(p_, p_ + F), o[p_:p_ + F] + np.interp(np.arange(F) * f + p_ + F * (1 - f) / 2, np.arange(L + F), np.pad(v, (0, F))) * w_), nrm.__setitem__(slice(p_, p_ + F), nrm[p_:p_ + F] + w_)) for p_ in range(0, L - F // 2, H_)]; return (o / nrm)[:L]
def J_(nom, at, g=1.4, bas=.55, ec=.22): v = voix(nom); q_ = grave(v, .56); y_ = v + bas * q_ / max(1e-6, np.abs(q_).max()) * np.abs(v).max(); dire(rev(np.tanh(y_ / np.abs(y_).max() * 1.5) * np.abs(v).max(), 1.7, ec), at, g, 14)
J_('v01', 13.7, 1.35, .6, .35); J_('m01', 21.0, 1.5, .5); J_('r01', 43.1, 1.55); J_('r02', 49.6, 1.55); J_('r03', 66.5, 1.6); J_('r04', 74.25, 1.55)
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
# --- SCENE 1 : devant l'hôtel, la porte
pose(br(.05, 1500, 9000), .17, 1.0); tonnerre(.18, 1.7, 2.2); jnoun(.35, 1.3, .30); jnoun(1.2, .9, .16, 880); tonnerre(1.07, 1.2, 1.4); drone(0, 6.5, (26, 33, 38, 39), .040); souffle(0, 6.5, .18); bat_(.4, 2.0, .14)
tonnerre(2.67, .9, 1.8); jnoun(3.75, 1.0, .12, 500); cri_(1.6, .6, .08, 1300)
grince(4.12, 1.2, .24, 210); [plancher(a, .34) for a in (4.9, 5.35, 5.8, 6.2)]; fouet(6.60, .9, .3); bois_(6.64, 2.2); cogne(6.64, 40, 2.2); debris(6.75, 4, .25); battement(7.1, .8); cles(6.75, .05)
drone(7.5, 13.5, (26, 33, 38), .018); battement(8.2, .7); battement(8.9, .7)
# la voix dans le couloir
souffle(13.5, 18.8, .20); drone(13.5, 23.1, (26, 33, 38, 39), .045); murmure('p01', 13.6, .7, .25); eclairs(13.6, 16.0, 8, .16); battement(14.6, .8); battement(15.4, .9); murmure('h03', 18.0, .62, .25)
# --- SCENE 2 : le jnoun géant
[(pose(boum(46, .5, 7), a, 1.5), plancher(a, .5)) for a in (18.95, 19.4, 19.86, 20.3, 20.72)]; jnoun(19.2, 1.2, .10, 300); souffle(20.9, 23.1, .22); battement(21.4, .7)
[pose(boum(46, .5, 7), a, 1.2) for a in (25.35, 26.0)]; drone(25.2, 28.6, (26, 33, 38, 39), .035)
jnoun(27.24, .95, .75, 640); cri_(27.3, .7, .30, 1000); [pose(boum(50, .3, 10), a, 1.6) for a in np.arange(27.78, 28.6, .19)]; montee(27.8, .8, .4, 80, 900)
montee(28.75, .85, .20, 300, 2600); eclairs(28.95, 29.6, 5, .15); tele_(29.62, 1.8); pose(br(.55, 2200, 12000) * np.exp(-u(.55) * 7), 29.62, .9); fouet(29.9, .9, .3); griffe_(29.92, .7); tele_(30.02, 1.4); pose(br(.4, 2200, 12000) * np.exp(-u(.4) * 9), 30.02, .55)
fouet(31.75, 1.0, .34); laser(31.65, .25, 500, 2400, .3); frappe(32.02, 40, 3.0); cogne(32.03, 34, 2.4); jnoun(32.1, .7, .45, 780)
cogne(32.77, 34, 3.0); bois_(32.78, 2.2); debris(32.80, 16, .9); pose(br(1.0, 60, 2600) * np.exp(-u(1.0) * 5), 32.78, 1.4); debris(33.4, 6, .3)
claps(34.15, 36.2, g=.16); [tissu_(a, .12) for a in (34.5, 35.1, 35.7)]
# --- SCENE 3 : les portes, la foule, le roi
montee(35.95, .85, .35, 50, 500); [(bois_(a, 1.8), grince(a, .5, .12, q_)) for a, q_ in ((36.80, 260), (36.84, 330), (36.88, 200))]; cogne(36.82, 36, 2.6); jnoun(37.2, 1.2, .22, 700); jnoun(37.6, 1.3, .20, 460); jnoun(38.3, 1.4, .24, 560); jnoun(39.1, 1.2, .18, 820); cri_(38.6, .8, .12, 1200); drone(36.6, 43.0, (24, 31, 36, 37), .055)
pose(br(4.5, 30, 160) * np.minimum(1, u(4.5) / .4) * np.minimum(1, (4.5 - u(4.5)) / .6), 38.2, .9); grince(40.6, 1.9, .30, 95); grince(41.1, 1.5, .18, 140); [pose(boum(38, .7, 5), a, 2.2) for a in (41.0, 41.7, 42.4)]; cogne(42.95, 32, 2.0)
drone(43.0, 45.7, (24, 31, 36, 37), .045); aura_(43.0, 45.7, .05); souffle(45.7, 49.4, .10); drone(49.5, 53.3, (24, 31, 36, 37), .045); aura_(49.5, 53.3, .05); [pose(boum(260, .08, 40), a, .35) for a in (56.27,)]
jnoun(56.33, .95, .85, 300); jnoun(56.36, .8, .4, 520); montee(56.7, .75, .5, 60, 700); frappe(57.50, 34, 3.6); cogne(57.51, 28, 3.4); tonnerre(57.55, 2.2, 1.8); debris(57.6, 16, .8); fouet(57.75, .9, .4)
fouet(58.1, .9, .3); cogne(58.30, 40, 3.0); bois_(58.31, 2.2); debris(58.4, 14, .7); pouf_(58.65, 1.0)
drone(59.0, 61.0, (26, 33, 38), .025); debris(61.15, 3, .16); tissu_(61.3, .35); tissu_(61.95, .6); tissu_(62.12, .5); pose(boum(420, .05, 60), 62.95, .35); [plancher(a, .25) for a in (61.4, 61.65)]
# --- SCENE 4 : la boule noire, Super Karantika
drone(66.0, 70.2, (24, 30, 36, 37), .055); montee(66.1, 2.5, .60, 40, 420); aura_(66.0, 69.4, .16); eclairs(66.3, 69.3, 12, .28); jnoun(68.62, .55, .55, 340); laser(68.85, .8, 1400, 60, .7); montee(68.95, .55, .5, 90, 700)
eclairs(69.7, 70.05, 4, .16); tele_(70.10, 1.9); pose(br(.5, 2200, 12000) * np.exp(-u(.5) * 7), 70.10, .9); laser(70.3, .8, 900, 80, .22); frappe(70.52, 34, 3.2); cogne(70.53, 28, 3.0); debris(70.6, 14, .7); pose(br(.9, 60, 1800) * np.exp(-u(.9) * 5), 70.53, 1.4)
tele_(71.03, 1.4); cogne(71.12, 34, 2.6); aura_(71.05, 79.65, .20); eclairs(71.1, 74.1, 14, .24); [crac(a, .8) for a in (71.3, 71.42, 71.6, 72.95, 73.1)]; tonnerre(71.15, 1.6, 2.6); debris(72.95, 18, .7); pose(br(1.6, 30, 200) * np.sin(np.pi * u(1.6) / 1.6), 72.7, 1.3); bois_(73.3, 1.2)
drone(74.2, 76.3, (24, 31, 36, 37), .03); eclairs(76.4, 79.1, 9, .16); cogne(78.02, 40, 1.4)
eclairs(79.3, 79.6, 4, .2); tele_(79.69, 1.9); pose(br(.28, 2200, 12000) * np.exp(-u(.28) * 14), 79.69, .7)
tele_(80.02, 1.5); fouet(80.45, 1.2, .36); pose(br(.02, 1500, 9000), 80.75, 1.6); frappe(80.76, 30, 3.6); battement(81.1, .8)
frappe(81.55, 30, 4.2); cogne(81.56, 26, 4.0); tonnerre(81.58, 2.2, 2.0); jnoun(81.62, .9, .5, 420); cogne(81.89, 34, 3.4); bois_(81.9, 2.6); debris(81.95, 20, 1.0); verre_(82.0, .4)
x_ = u(.42); pose(np.sin(2 * np.pi * np.cumsum(900 - 620 * x_ / .42) / R) * np.sin(np.pi * x_ / .42) * .5, 82.82, .4); frappe(83.25, 28, 4.0); cogne(83.26, 24, 4.0); debris(83.35, 18, .9); pose(br(1.4, 40, 1800) * np.exp(-u(1.4) * 4), 83.25, 1.6)
tele_(84.66, 1.7); pose(br(.4, 2200, 12000) * np.exp(-u(.4) * 9), 84.66, .7); tissu_(84.9, .6); [crac(a, 1.0) for a in (85.02, 85.10, 85.5)]; jnoun(85.05, 1.35, .50, 360); jnoun(86.62, .6, .35, 520)
pouf_(86.62, 2.6); pose(br(1.0, 90, 2600) * np.exp(-u(1.0) * 4), 86.62, 1.8); tele_(86.62, .8)
[(pouf_(87.58 + .026 * ((j_ * 7) % 26), .9)) for j_ in range(0, 26, 2)]; cri_(87.7, .8, .14, 1200); jnoun(87.9, .8, .12, 900); bois_(89.0, 1.6); cogne(89.02, 50, 1.4)
souffle(89.1, 90.4, .05)
# --- SCENE 5 : la veste, la voiture, le clin d'oeil
tissu_(94.0, .5); tissu_(94.3, .6); tissu_(94.46, .45); pose(boum(420, .05, 60), 95.0, .30)
ambiance(95.9, 106.18, lambda d: moteur(d, 38, .08)); fouet(96.6, .25, .5); [fouet(a, .12, .4) for a in (97.9, 99.2, 100.8, 102.4, 104.2)]
ding(105.32, .34); tele_(106.18, .9); cogne(106.18, 40, 1.4)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
