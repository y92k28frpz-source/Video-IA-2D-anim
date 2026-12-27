# Son de l'épisode 2 « Super Hamrawi » (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (3.2, 7.7, 9.9, 11.4, 15.2, 19.05, 22.3, 25.05, 28.5, 32.4, 36.1, 42.0, 44.1, 47.05, 49.55, 50.9, 54.4, 57.85, 59.35, 63.2, 66.3, 69.5, 71.1, 76.3, 80.6, 82.15, 83.9): fouet(c, .24)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
# le public : rumeur continue + clameurs
def clameur(a, b, g=.3, d0=.12): ambiance(a, b, lambda d: (br(d, 350, 1500)[:int(d * R)] + .55 * br(d, 1500, 4200)[:int(d * R)]) * g * np.minimum(1, u(d)[:int(d * R)] / d0) * (.72 + .16 * np.sin(2 * np.pi * 2.7 * u(d)[:int(d * R)]) + .12 * np.sin(2 * np.pi * 5.3 * u(d)[:int(d * R)])))
def sifflet(a, g=.05, f=2300): x = u(.55); pose(np.sin(2 * np.pi * np.cumsum(f + 500 * np.sin(np.pi * x / .55) ** 2) / R) * np.sin(np.pi * x / .55) ** .7, a, g)
def claps(a, b, bt=60 / 98, g=.20): [pose(sum(np.pad(br(.05, 900, 5200) * np.exp(-u(.05) * 70), (int(rng.uniform(0, .03) * R), 0))[:int(.05 * R)] for _ in range(6)), x, g) for x in np.arange(a, b, bt)]
# bip : le gros mot est coupé et couvert
def bip(v, a, b):
    i, j = int(a * R), int(b * R); v = v.copy(); m = 220; niv_ = np.sqrt(np.mean(v[max(0, i - R // 3):i] ** 2)); s_ = np.sin(2 * np.pi * 1000 * np.arange(j - i) / R) * niv_ * 1.15; s_[:m] *= np.linspace(0, 1, m); s_[-m:] *= np.linspace(1, 0, m); v[i:j] = s_; return v
BIP = dict(h03=(2.41, 2.66), h05=(1.52, 1.78), h06=(1.42, 1.62), h15=(.42, .66))
def H(nom, at, g=1.25, e=14, salle_=0): v = voix(nom); v = bip(v, *BIP[nom]) if nom in BIP else v; dire(rev(v, .7, .12) if salle_ else v, at, g, e)
VX = dict(h00=.3, h01=3.95, h02=9.95, p01=11.5, h03=15.25, p02=19.08, h04=22.4, h05=30.0, a01=34.2, h06=36.15, a02=40.25, h07=42.1, a03=44.8, h08=47.1, h09=51.0, h10=56.2, a04=60.95, h11=63.3, h12=66.85, a05=69.5, h13=71.12, a06=78.35, h14=80.62, a07=82.2, h15=85.65)
FO = dict(h00=1.35, h02=1.45, h07=1.4, h09=1.4, h10=1.4, h12=1.5, h13=1.55, a01=1.35, a02=1.45, a03=1.4, a04=1.5, a05=1.4)
for nom, at in VX.items(): H(nom, at, FO.get(nom, 1.25), 13 if nom in ('h12', 'a03', 'a04') else 14, at > 28 or at < 3)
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
# --- ACCROCHE
aura_(0, 3.2, .10); drone(0, 3.2); cri_(1.75, .7, .13); claps(.1, 3.1, g=.14); [bois_(a, .25) for a in (.6, 1.9, 2.7)]
# --- LE STUDIO
pouf_(8.0, .30); pouf_(8.4, .25); fouet(9.02, .35, .2); bois_(9.34, 1.5); pose(boum(210, .2, 16), 9.36, 1.0); bois_(9.52, .5); pouf_(9.7, .3)
ding(12.9, .12); ambiance(13.2, 15.2, lambda d: .05 * br(d, 1200, 6000)[:int(d * R)]); boite(13.25, AIR, .22, .11, 1); drone(13.2, 15.2, (38, 39, 45), .035); eclairs(14.25, 14.7, 5, .18); cri_(14.26, .5, .20, 1200); battement(13.4, .7)
pouf_(22.72, .5); pose(boum(260, .08, 40), 22.76, .5)
# --- LA MAISON
souffle(25.05, 44.1, .13); drone(25.05, 44.1, (26, 33, 38, 41), .026); tonnerre(25.46, 1.3, 2.0); tonnerre(26.12, .9, 1.6); tonnerre(27.6, .9, 1.8); [plancher(a, .32) for a in np.arange(25.3, 28.5, .46)]; [plancher(a, .4) for a in (28.6, 29.0)]
grince(28.75, .6, .10, 240); cogne(29.41, 48, 2.2); bois_(29.41, 1.8); debris(29.45, 5, .3); pose(boum(1500, .03, 80), 29.62, .4)
[plancher(a, .36) for a in np.arange(32.5, 33.8, .46)]; boite(32.5, AIR, .34, .10, .5); grince(33.9, 1.0, .13, 420); battement(33.4, .8); battement(34.0, .7); os_(34.72, .4); drone(33.8, 36.1, (50, 51, 57), .018)
eclairs(39.5, 39.75, 4, .25); fouet(39.58, .7, .3); pose(boum(70, .5, 8), 39.6, 1.0); tele_(40.12, .9); cogne(40.14, 38, 1.7); cri_(40.12, .35, .20, 1100); battement(39.2, .9); aura_(40.1, 44.1, .07)
# --- LE SALON
[eclairs(44.1 + q_ * .1, 44.2 + q_ * .1, 2, .15) for q_ in range(3)]; verre_(44.42, 1.2, 40); verre_(44.55, .8, 24); cogne(44.43, 36, 2.2); [bois_(44.7 + .22 * q_, .45) for q_ in range(5)]; aura_(44.45, 50.0, .13); drone(44.4, 50.0, (26, 32, 38), .034); eclairs(45.4, 47.0, 10, .14); bullet(44.6, 1.6, .3)
cri_(48.28, .55, .24, 1000); fouet(48.55, 1.3, .36); bullet(48.5, .7, .45); fouet(49.9, .8, .22)
pose(br(.03, 1500, 9000), 50.0, 1.2); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 50.01, 2.2); frappe(50.01, 66, 2.0); [fouet(a, .4, .2) for a in (50.2, 50.36)]; cogne(50.55, 52, 1.6); debris(50.58, 5, .3)
claps(51.0, 52.7, g=.2); youyou(51.6, 1.1, 1150, .10)
battement(52.8, .9); montee(52.85, .65, .30, 60, 900); cri_(53.45, .7, .26, 850); cogne(53.55, 36, 1.8); aura_(52.8, 56.1, .10); [bois_(a, .35) for a in (53.0, 53.2, 53.4)]
[(fouet(a, 1.0, .32), bullet(a - .05, .4, .3)) for a in (54.75, 55.18, 55.60, 55.85)]; [(bois_(a, .95), debris(a + .03, 5, .3)) for a in (55.02, 55.44, 55.86, 56.10)]; verre_(55.32, .9, 26)
# --- MOULOUDIA : le chant du stade (choeur fait avec la voix du héros)
rock(56.2, 59.35, .55); clameur(56.1, 59.4, .30, .15); claps(56.2, 59.3, .306, .22); sifflet(57.2, .06); sifflet(58.7, .07, 2600); youyou(58.2, 1.2, 1200, .10)
CH = voix('h10')
for q_ in range(14):
    f_ = rz.uniform(.93, 1.08); L_ = CH[:int(1.74 * R)] if q_ % 3 else CH; y_ = np.interp(np.arange(0, len(L_) - 1, f_), np.arange(len(L_)), L_); y_ = y_ - np.convolve(y_, np.ones(60) / 60, 'same') * .3; pose(rev(y_, .9, .35), 56.2 + rz.uniform(.03, .12), .12)
# --- LA GEANTE
montee(59.4, .95, .45, 40, 500); [cogne(59.5 + .17 * q_, 52 - 4 * q_, 1.0) for q_ in range(6)]; cri_(59.6, 1.1, .20, 420); aura_(59.4, 63.2, .16); drone(59.35, 66.3, (24, 31, 36, 37), .034); [cogne(a, 34, 1.1) for a in (60.95, 62.15)]; eclairs(61.0, 63.0, 10, .14)
aura_(63.2, 66.3, .05); [pose(boum(1400, .03, 90), a, .22) for a in (63.5, 63.9, 64.3, 64.7, 65.1)]; crac(65.60, .55); pose(br(.05, 1500, 9000) * np.exp(-u(.05) * 60), 65.61, .5); pose(br(.07, 700, 5000) * np.sin(np.pi * u(.07) / .07), 65.86, .9)
# --- SUPER HAMRAWI
montee(66.3, .45, .5, 50, 700); cogne(66.78, 34, 2.4); pose(gong(38, .9), 66.8, .5); aura_(66.8, 72.8, .16); eclairs(66.8, 69.4, 20, .20); [cogne(67.0 + .3 * k_, 44 - 3 * k_, .8) for k_ in range(5)]; [crac(66.9 + .13 * q_, .5) for q_ in range(9)]; debris(67.0, 12, .4); montee(71.2, 1.55, .6, 80, 2200); fouet(72.5, 1.1, .4)
pose(br(.03, 1500, 9000), 72.90, 1.4); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 72.91, 2.3); frappe(72.91, 32, 3.2); pose(boum(26, 1.4, 2.6), 72.91, 2.1); pose(gong(38, .9), 72.92, .6); pose(boum(56, .5, 7) + .5 * gong(38, .5), 73.17, 1.3); pose(boum(48, .5, 7), 73.45, 1.0)
cogne(74.16, 40, 1.5); fouet(74.4, 1.0, .4); cogne(74.65, 40, 2.6); bois_(74.65, 2.2); bois_(74.75, 1.4); debris(74.7, 14, .5); [bois_(a, .7) for a in (74.98, 75.12, 75.24)]; verre_(75.15, .5, 14); grince(75.5, .7, .10, 380)
# --- LA CHUTE
fouet(76.65, .5, .2); pouf_(76.68, .5); crac(77.68, .55); pose(br(.07, 700, 5000) * np.sin(np.pi * u(.07) / .07), 78.0, .9)
boite(78.35, AIR[:7], .32, .08); souffle(83.9, 87.0, .07); tonnerre(84.2, .5, 1.4); [plancher(a, .22) for a in np.arange(84.0, 85.5, .4)]; claps(82.3, 85.4, g=.12); youyou(82.9, 1.2, 1150, .12); ding(86.7, .30); cogne(87.17, 40, 1.0)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
