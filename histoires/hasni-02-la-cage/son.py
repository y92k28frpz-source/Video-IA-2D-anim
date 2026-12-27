# Son de Cheb Hasni Prime 01 (synthèse + voix) : python3 son.py sortie.wav bus.npy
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
for c in (3.3, 9.0, 11.7, 15.9, 18.0, 19.88, 26.1, 28.62, 31.0, 33.9, 37.2, 42.9, 46.6, 49.38, 52.95, 55.1, 57.1, 63.2, 65.4): fouet(c, .26)
def ding(a, g=.2): x = u(1.); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * q) for f, q in ((2217, 4), (4434, 6), (6100, 9))), a, g)
# le public : rumeur continue + clameurs
def clameur(a, b, g=.3, d0=.12): ambiance(a, b, lambda d: (br(d, 350, 1500)[:int(d * R)] + .55 * br(d, 1500, 4200)[:int(d * R)]) * g * np.minimum(1, u(d)[:int(d * R)] / d0) * (.72 + .16 * np.sin(2 * np.pi * 2.7 * u(d)[:int(d * R)]) + .12 * np.sin(2 * np.pi * 5.3 * u(d)[:int(d * R)])))
def sifflet(a, g=.05, f=2300): x = u(.55); pose(np.sin(2 * np.pi * np.cumsum(f + 500 * np.sin(np.pi * x / .55) ** 2) / R) * np.sin(np.pi * x / .55) ** .7, a, g)
def claps(a, b, bt=60 / 98, g=.20): [pose(sum(np.pad(br(.05, 900, 5200) * np.exp(-u(.05) * 70), (int(rng.uniform(0, .03) * R), 0))[:int(.05 * R)] for _ in range(6)), x, g) for x in np.arange(a, b, bt)]
# bip : le gros mot est coupé et couvert
def bip(v, a, b):
    i, j = int(a * R), int(b * R); v = v.copy(); m = 220; niv_ = np.sqrt(np.mean(v[max(0, i - R // 3):i] ** 2)); s_ = np.sin(2 * np.pi * 1000 * np.arange(j - i) / R) * niv_ * 1.15; s_[:m] *= np.linspace(0, 1, m); s_[-m:] *= np.linspace(1, 0, m); v[i:j] = s_; return v
BIP = dict(h03=(.69, .97), h07=(.77, 1.04), h10=(1.68, 1.95), h14=(.38, .60))
def H(nom, at, g=1.25, e=14, salle_=0): v = voix(nom); v = bip(v, *BIP[nom]) if nom in BIP else v; dire(rev(v, .7, .12) if salle_ else v, at, g, e)
VX = dict(h00=.2, h01=5.55, h02=10.52, d01=11.75, h03=15.95, d02=18.05, h04=19.95, h05=22.12, h06=24.5, s01=26.15, d03=33.95, h07=35.75, t01=37.28, h08=39.12, t02=42.95, h09=46.68, t03=49.45, h10=53.02, h11=55.2, h12=57.42, d04=63.4, h13=65.6, h14=67.75)
FO = dict(h06=1.45, h12=1.5, d03=1.4, t01=1.35, t02=1.4, t03=1.4, s01=1.3, h09=1.35, h10=1.35, h00=1.35)
for nom, at in VX.items(): H(nom, at, FO.get(nom, 1.25), 13 if nom in ('h12', 't02', 't03') else 14, not (3.3 < at < 26 and nom[0] == 'h'))
# --- ACCROCHE
clameur(0, 3.3, .30); claps(.1, 3.2); sifflet(.6); sifflet(2.6, .05, 2600); youyou(1.7, 1.3, 1150, .10)
# --- LE STUDIO : le téléphone
def sonne(a, g=.20):
    for r_ in range(2):
        for q_, m_ in enumerate((76, 81, 84, 81)): x = u(.10); f = 440 * 2 ** ((m_ - 69) / 12); pose((np.sin(2 * np.pi * f * x) + .35 * np.sin(4 * np.pi * f * x)) * np.exp(-x * 9) * np.minimum(1, x / .004), a + r_ * .46 + q_ * .095, g)
    ambiance(a, a + .85, lambda d: .10 * np.sign(np.sin(2 * np.pi * 150 * u(d)[:int(d * R)])) * (np.sin(2 * np.pi * 5 * u(d)[:int(d * R)]) > 0) * .5)
sonne(8.85); sonne(9.75, .16); pose(boum(900, .05, 60), 10.44, .35); pouf_(9.2, .20)
# --- DOUMBI
clameur(11.7, 15.9, .13); clameur(18.0, 19.88, .13); [(fouet(a, .4, .2), pose(boum(120, .12, 26), a, .5)) for a in (13.98, 14.60, 15.22, 15.84)]
# --- IL PART
pose(boum(520, .05, 60), 21.60, .35); pouf_(21.82, .35); pose(boum(260, .08, 40) + .4 * br(.08, 900, 5000) * np.exp(-u(.08) * 60), 22.0, .5); fouet(22.1, .3)
montee(23.25, .45, .22); frappe(23.74, 58, 1.8); crac(23.75, 1.0); crac(23.80, .7); debris(23.78, 7, .4)
x = u(.75); pose(np.sin(2 * np.pi * np.cumsum(620 * np.exp(-x * 4.5) + 30) / R) * np.exp(-x * 1.5) * .8, 23.74, .55)      # la bande s'arrête
eclairs(23.76, 24.35, 9, .22); cogne(24.52, 60, .7)
# --- LA CAGE
clameur(26.1, 31.0, .15); clameur(27.0, 27.6, .16); clameur(29.6, 31.0, .24); derb(26.15, 31.0, .26, .36, 1); cogne(28.64, 40, .9); pose(gong(57, .9), 30.85, .35); ding(30.86, .22)
cogne(31.18, 38, 1.6); pose(br(.7, 90, 900) * np.sin(np.pi * u(.7) / .7) ** .6, 31.15, .5); montee(31.1, .85, .35, 60, 700); pose(gong(45, .9), 31.9, .30); aura_(31.4, 33.9, .14); clameur(31.5, 35.5, .36, .5); [pose(boum(150, .09, 34) + .3 * br(.09, 500, 4000) * np.exp(-u(.09) * 40), a, .55) for a in np.arange(32.45, 33.9, .42)]
youyou(32.6, 1.3, 1150, .13); sifflet(33.2, .06); clameur(35.5, 42.9, .13); aura_(35.5, 37.2, .06)
# --- PREMIER ROUND
clameur(42.9, 46.6, .17); [pose(boum(95, .14, 24) + .3 * br(.12, 200, 2500)[:int(.14 * R)].mean(), a, .9) for a in np.arange(42.95, 43.95, .19)]; fouet(44.05, 1.1, .34); bullet(44.05, .95, .5); fouet(45.55, .8, .24)
pose(br(.03, 1500, 9000), 45.59, 1.3); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 45.60, 2.2); frappe(45.60, 60, 2.6); [fouet(a, .45, .2) for a in (45.8, 45.98)]; cogne(46.22, 44, 2.2); debris(46.25, 6, .4); clameur(46.2, 49.38, .36, .2); claps(46.7, 49.3); youyou(47.0, 1.3, 1100, .12); sifflet(48.4)
# --- DEUXIEME ROUND
clameur(49.38, 52.95, .14); battement(49.5, .9); battement(50.3, .9); [pose(boum(95, .14, 24), a, .9) for a in np.arange(51.2, 51.9, .18)]; fouet(51.85, .7, .22); pose(boum(150, .12, 26), 51.93, 1.3); bullet(51.95, .45, .4); cogne(52.38, 42, 2.4); debris(52.4, 6, .4)
clameur(52.45, 55.1, .36, .2); claps(53.0, 55.0); youyou(53.3, 1.3, 1200, .12); clameur(55.1, 57.1, .10); [pose(boum(1400, .03, 90), a, .22) for a in (55.55, 55.95, 56.35, 56.75)]
# --- SUPER KARANTIKA
montee(57.1, .45, .5, 50, 700); cogne(57.58, 34, 2.4); pose(gong(38, .9), 57.6, .5); aura_(57.6, 60.0, .16); eclairs(57.6, 59.5, 18, .22); clameur(57.6, 59.5, .22); [cogne(57.8 + .3 * k_, 44 - 3 * k_, .8) for k_ in range(5)]; montee(58.4, 1.5, .6, 80, 2200); fouet(59.75, 1.1, .4)
pose(br(.03, 1500, 9000), 60.13, 1.4); pose(br(.10, 900, 9000) * np.exp(-u(.10) * 34), 60.14, 2.3); frappe(60.14, 32, 3.2); pose(boum(26, 1.4, 2.6), 60.14, 2.1); pose(gong(38, .9), 60.15, .6); pose(boum(56, .5, 7) + .5 * gong(38, .5), 60.40, 1.3)
cogne(61.27, 40, 1.6); fouet(61.4, .9, .3); cogne(61.60, 50, 2.2); pose(sum(np.sin(2 * np.pi * f_ * u(.7)) * np.exp(-u(.7) * 6) for f_ in (310, 473, 688)), 61.6, .35); cogne(62.32, 42, 1.9); debris(62.35, 7, .4); pose(gong(57, .9), 62.5, .25); clameur(61.5, 65.4, .40, .3); youyou(62.2, 1.5, 1150, .15); sifflet(62.8, .07); claps(62.4, 63.4)
# --- LA CHUTE
clameur(65.4, 69.8, .12); fouet(65.75, .5, .2); pouf_(65.78, .5); ding(68.72, .30); clameur(68.7, 69.85, .22, .2); cogne(69.84, 40, 1.0)
M = np.tanh(M * 1.05); B = mixe(M, V, K); X = limite((B + V) * 1.35); X[-3000:] *= np.linspace(1, 0, 3000)
if len(sys.argv) > 2: np.save(sys.argv[2], np.stack([B, V, K])[:, ::4].astype(np.float32))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((X * 32767).astype(np.int16).tobytes())
