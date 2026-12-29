# Son de « 23H59 » en stéréo : python3 son.py SORTIE.wav   (MUSIQUE=0 : sans piano ni cordes). Tout est synthétisé, sauf les voix et les respirations.
import sys, os, json, wave, numpy as np
J = json.load(open('plans.json')); FIN = J['fin']; V = J['VOIX']; R = 44100; N = int(FIN * R); MU = float(os.environ.get('MUSIQUE', 1)); rg = np.random.default_rng(8)
SEC = np.zeros((N + R * 6, 2)); REV = np.zeros_like(SEC); GR = np.zeros_like(SEC); MUS = np.zeros_like(SEC); MREV = np.zeros_like(SEC); VX = np.zeros_like(SEC); VREV = np.zeros_like(SEC)
u = lambda d: np.arange(int(d * R)) / R
def bruit(d, lo=20, hi=16000, p=0):
    n = int(d * R); X = np.fft.rfft(rg.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / R); X *= (1 / (1 + (lo / np.maximum(f, 1)) ** 4)) * (1 / (1 + (f / hi) ** 4)) * (np.maximum(f, 20) / 500) ** p; x = np.fft.irfft(X, n); return x / (x.std() + 1e-9) * .25
def filtre(x, lo=20, hi=20000): n = len(x); X = np.fft.rfft(x, 2 * n); f = np.fft.rfftfreq(2 * n, 1 / R); return np.fft.irfft(X / np.sqrt(1 + (lo / np.maximum(f, .1)) ** 6) / np.sqrt(1 + (f / hi) ** 6), 2 * n)[:n]
def pose(s, a, g=1., p=0., r=.2, B=(None, None)):      # p : -1 gauche … +1 droite ; r : envoi vers la grande réverbération
    s = np.asarray(s, float); i = int(a * R); A = np.pi / 4 * (1 + np.asarray(p)); s = s if s.ndim == 2 else np.stack([s * np.cos(A), s * np.sin(A)], 1) * 1.414 if np.ndim(p) == 0 else np.stack([s * np.cos(A[:len(s)]), s * np.sin(A[:len(s)])], 1) * 1.414
    s = s[:max(0, len(SEC) - i)]; (SEC if B[0] is None else B[0])[i:i + len(s)] += s * g; (REV if B[1] is None else B[1])[i:i + len(s)] += s * g * r
env = lambda x, d, a=.05, b=.1: np.minimum(1, x / a) * np.minimum(1, np.maximum(0, d - x) / b)
boum = lambda f, d, k, f2=.45: np.sin(2 * np.pi * np.cumsum(f * (f2 + (1 - f2) * np.exp(-u(d) * 14))) / R) * np.exp(-u(d) * k)
def st(d, *a, **k): return np.stack([bruit(d, *a, **k), bruit(d, *a, **k)], 1)
def tenue(a, b, s, g, r=.2, f0=.4, f1=.4, B=(None, None)): d = b - a; e = env(u(d), d, f0, f1); L = min(len(s), len(e)); pose((s[:L].T * e[:L]).T, a, g, 0, r, B)
def choc(a, g=1., f=46, d=1.4, r=.5, p=0): pose(np.tanh(boum(f, d, 3.2) * 1.8) + .6 * bruit(d, 40, 2200) * np.exp(-u(d) * 9), a, g, p, r); pose(bruit(.05, 1200, 9000) * np.exp(-u(.05) * 90), a, g * .8, p, r)
def verre(a, g=1., n=26, p=0, r=.4):
    pose(bruit(.5, 2200, 15000) * np.exp(-u(.5) * 11), a, g, p, r)
    for _ in range(n): f = rg.uniform(2300, 8200); x = u(.35); pose((np.sin(2 * np.pi * f * x) + .5 * np.sin(2 * np.pi * f * 1.53 * x)) * np.exp(-x * rg.uniform(14, 40)), a + rg.exponential(.20), g * rg.uniform(.04, .16), np.clip(p + rg.uniform(-.8, .8), -1, 1), r)
def pas(a, g=1., p=0, r=.5): pose(boum(74, .28, 17) * 1.1 + .5 * bruit(.28, 90, 900) * np.exp(-u(.28) * 26), a, g, p, r); pose(bruit(.06, 900, 5000) * np.exp(-u(.06) * 60), a + .012, g * .35, p, r); x = u(.4); pose(np.sin(2 * np.pi * np.cumsum(310 + 90 * np.sin(x * 9)) / R) * bruit(.4, 200, 2500) * np.sin(np.pi * x / .4) ** 3, a + .16, g * .35, p, r)
def gresil(a, g=.5, p=0, d=.12): x = u(d); pose(np.sign(np.sin(2 * np.pi * 100 * x)) * bruit(d, 1500, 9000) * (rg.random(len(x)) > .3) * env(x, d, .003, .02), a, g, p, .25)
def coeur(a, g=1.): pose(boum(52, .24, 15), a, g, 0, .05); pose(boum(46, .24, 15), a + .20, g * .7, 0, .05)
def souffle_(a, d, g, p0, p1, lo=250, hi=5000, r=.3): x = u(d); m = x / d; pose(bruit(d, lo, hi) * np.sin(np.pi * m ** 1.5) ** 2, a, g, np.linspace(p0, p1, len(x)), r)
def lis(n): w = wave.open('voix/' + n + '.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; f = w.getframerate(); return x if f == R else np.interp(np.arange(int(len(x) * R / f)) / R, np.arange(len(x)) / f, x)
def grave(x, q): return np.interp(np.arange(0, len(x) - 1, q), np.arange(len(x)), x)
def comp(x, s=.10, k=3.): e = np.sqrt(np.convolve(x * x, np.ones(441) / 441, 'same')) + 1e-5; g = np.where(e > s, (e / s) ** (1 / k - 1), 1); g = np.convolve(g, np.hanning(1323) / np.hanning(1323).sum(), 'same'); return x * g
niv = lambda x, c: x * c / (np.sqrt((x[np.abs(x) > .02] ** 2).mean()) + 1e-6)
def voix(n, a, g=1., r=.10, p=0, q=None, fin=0):     # chaîne voix : coupe-bas, présence, chaleur, compression
    x = lis(n) if q is None else grave(lis(n), q); x = filtre(x, 85, 15500); x = x + .35 * filtre(x, 2600, 6500) + .15 * filtre(x, 120, 260); x = comp(niv(x, .16)); x = niv(x, .20) * g; x = x[:int(fin * R)] * np.minimum(1, (fin - u(fin)) / .25) if fin else x; pose(np.tanh(x * 1.1), a, .95, p, r, (VX, VREV)); return x
# ---------------- la pièce : ventilation, ronflement électrique
d = 42.3; x = u(d); ronf = sum(a * np.sin(2 * np.pi * f * x + f) for f, a in ((50, .5), (100, 1), (150, .35), (200, .25), (300, .16), (400, .1))) * (1 + .12 * np.sin(2 * np.pi * .31 * x)); tenue(0, d, st(d, 70, 520, p=-.4) * 1.0 + st(d, 700, 5000) * .10, .10, .1, 1.2, .02); tenue(0, d, np.stack([ronf, ronf * .9], 1), .012, .05, .8, .02)
q = u(1.1); pose(np.sin(2 * np.pi * np.cumsum(100 * np.exp(-q * 2.6)) / R) * np.exp(-q * 1.6) + .4 * np.sin(2 * np.pi * np.cumsum(420 * np.exp(-q * 3)) / R) * np.exp(-q * 2), 42.3, .30, 0, .5)
# ---------------- téléphone
def sonne(a, n, g=1.):
    for i in range(n):
        x = u(.42); pose((np.sin(2 * np.pi * 158 * x) + .6 * np.sin(2 * np.pi * 316 * x) + .5 * bruit(.42, 150, 1800) * (np.sin(2 * np.pi * 158 * x) > .2)) * env(x, .42, .01, .03), a + i * .70, .20 * g, -.35, .1)
        for k, m in enumerate((76, 72, 69, 64)): x = u(.7); f = 440 * 2 ** ((m - 69) / 12); pose((np.sin(2 * np.pi * f * x) + .4 * np.sin(2 * np.pi * 2.76 * f * x) * np.exp(-x * 18)) * np.exp(-x * 8), a + i * .70 + k * .10, .15 * g, -.35, .35)
def bip(a): [pose(np.sin(2 * np.pi * 425 * u(.16)) * env(u(.16), .16, .01, .01), a + i * .30, .06, -.4, .1) for i in range(3)]
sonne(7.0, 2); pose(bruit(.04, 900, 7000), 8.38, .35, -.35, .1); pose(bruit(.03, 1200, 7000), 10.5, .4, -.4, .1); tenue(10.55, 13.45, st(2.9, 500, 3200), .035, .1, .02, .01); gresil(13.42, .3, -.4, .06)
sonne(26.7, 1, 1.5); pose(bruit(.04, 900, 7000), 27.48, .4, -.35, .1); tenue(27.55, 30.45, st(2.9, 500, 3200), .045, .1, .02, .01); pose(bruit(.05, 700, 7000), 30.48, .7, -.35, .15)
# ---------------- chemma : petite boîte, froissement
for a in (4.0, 4.45, 4.9): souffle_(a, .22, .10, -.1, .1, 1800, 8000, .05)
pose(boum(900, .05, 70) + .6 * bruit(.05, 2000, 9000), 5.45, .16, .2, .1); souffle_(5.65, .3, .07, .3, .1, 900, 5000, .05); pose(bruit(.09, 700, 3200) * np.sin(np.pi * u(.09) / .09), 6.22, .14, 0, .02); pose(bruit(.07, 900, 4200) * np.sin(np.pi * u(.07) / .07), 6.42, .10, 0, .02)
# ---------------- scène 2 : la silhouette, les trois coups
tenue(13.5, 25.4, st(11.9, 28, 120, p=-.5) * (.35 + .65 * np.clip(u(11.9) / 5, 0, 1))[:, None], .30, .3, 2.5, .05)
for i, a in enumerate(np.arange(14.2, 25.2, .92)): coeur(a, .30 + .05 * min(i, 6))
for a, g in ((17.95, .9), (18.35, 1.), (18.75, 1.25)): x = u(.6); pose(boum(210, .16, 26) + .5 * sum(np.sin(2 * np.pi * f * x) * np.exp(-x * k) * w for f, k, w in ((640, 22, .8), (1130, 26, .5), (1980, 30, .3)))[:int(.16 * R)] + .5 * bruit(.16, 500, 5000) * np.exp(-u(.16) * 60), a, g * .95, .05, .7)
for a in (22.02, 22.10, 22.17, 22.28): gresil(a, .5, .1, .07)
souffle_(22.36, .5, .5, .1, .7, 120, 2600, .7)
# la respiration juste derrière l'oreille droite, puis tout près
b = filtre(grave(lis('r01'), .74), 60, 7500); b = comp(niv(b, .2)); L = int(2.15 * R); pp = np.linspace(.55, .97, L); pose(b[:L] * np.linspace(.35, 1.15, L), 23.25, .85, pp, .06, (VX, VREV))
souffle_(25.36, .35, .9, .8, -.6, 300, 6000, .4); pose(lis('r04'), 25.42, .55, 0, .12, (VX, VREV))
# ---------------- scène 3
for a in np.r_[30.65, 30.8, 31.0, 31.12, 31.3, 31.6, 34.9, 35.1, 39.7, 40.0, 40.6, 41.1, 41.3]: gresil(a, .55, rg.uniform(-.7, .7), rg.uniform(.05, .14))
pose(boum(130, .12, 26) + bruit(.12, 800, 9000) * np.exp(-u(.12) * 40), 31.35, .7, -.4, .3); x = u(.6); pose(np.sin(2 * np.pi * np.cumsum(15600 - 6000 * np.exp(-x * 9)) / R) * env(x, .6, .02, .3), 31.36, .03, -.4, .1)
for a, b_, g in ((31.4, 34.6, .055), (35.7, 38.2, .10)): tenue(a, b_, st(b_ - a, 900, 11000) * (rg.random((int((b_ - a) * R), 1)) > .15), g, .1, .01, .01)
tenue(31.4, 38.2, st(6.8, 26, 90, p=-.5) * np.linspace(.4, 1.2, int(6.8 * R))[:, None], .36, .3, .8, .01)
souffle_(34.6, .4, .5, -.5, .7); souffle_(35.2, .35, .4, .7, -.5)
for a, g in ((35.72, .8), (36.36, 1.0), (37.06, 1.5)): choc(a, g * .8, 44, 1., .5); pose(st(.10, 900, 12000), a, g * .8, 0, .2)
x = u(1.14); m = x / 1.14; gr = np.sign(np.sin(2 * np.pi * np.cumsum(38 + 20 * m) / R)) * .5 + np.sin(2 * np.pi * np.cumsum(57 + 26 * m) / R); pose(np.tanh(filtre(gr, 40, 900) * 2) * m ** 1.3, 37.06, .75, 0, .25)      # râle énorme dans les enceintes
s = grave(lis('j04'), .8)[:int(1.6 * R)][::-1]; pose((niv(filtre(s, 200, 6000), .22) * np.linspace(0, 1, len(s)) ** 2)[-int(1.12 * R):], 37.07, 1.1, 0, .4)
choc(38.24, .55, 70, .5, .3); souffle_(39.3, .3, .25, -.4, .4)
x = u(1.15); m = x / 1.15; pose((bruit(1.15, 120, 1500) * .8 + .28 * np.sin(2 * np.pi * np.cumsum(880 + 260 * np.sin(x * 13) + 90 * np.sin(x * 31)) / R) * (np.sin(2 * np.pi * 7 * x) > -.2)) * np.sin(np.pi * m) ** .6, 40.48, .42, np.linspace(.1, -.6, len(x)), .4)
souffle_(41.45, .46, .7, .2, .5, 90, 1500, .4); choc(41.89, 2.0, 50, 1.8, .9, .3); pose(bruit(.25, 200, 3500) * np.exp(-u(.25) * 18), 41.89, 1.6, .3, .8); [pose(boum(rg.uniform(180, 420), .06, 50), 41.98 + i * .06, .25 / (1 + i), .3, .6) for i in range(5)]
pose(boum(160, .1, 40) + bruit(.1, 900, 6000) * np.exp(-u(.1) * 60), 42.58, .6, .4, .7); x = u(18.4); tenue(42.6, 61.0, np.stack([np.sin(2 * np.pi * 100 * x) + .5 * np.sin(2 * np.pi * 200 * x)] * 2, 1), .010, .1, .05, .005)
# ---------------- scène 4 : les pas, les lampes qui meurent
tenue(42.8, 61.0, st(18.2, 25, 110, p=-.5) * np.linspace(.4, 1.2, int(18.2 * R))[:, None], .30, .3, 1.5, .005)
for i, a in enumerate((43.0, 43.95, 44.85, 45.55)): pas(a, .55 + .16 * i, .35 - .1 * i, 1.0)
pose(niv(filtre(lis('r02'), 120, 9000), .12)[:int(2.9 * R)], 42.9, .55, -.1, .1, (VX, VREV)); souffle_(45.75, .5, .4, -.6, .6)
for i in range(3): gresil(47.42 + i * .09, .5, 0, .08)
tenue(47.45, 51.2, np.stack([np.sign(np.sin(2 * np.pi * 100 * u(3.75))) * .4 + np.sin(2 * np.pi * 200 * u(3.75))] * 2, 1), .012, .2, .02, .01)
for i in range(4): pas(47.86 + .95 * i, .95 + .12 * i, .1 * (-1) ** i, .7)
for a in (48.35, 49.30, 50.25, 51.20): pose(boum(95, .35, 11) + .8 * bruit(.35, 300, 7000) * np.exp(-u(.35) * 24), a, .85, 0, .8); gresil(a - .1, .7, 0, .1)
pose(niv(filtre(lis('r02'), 120, 9000), .12)[int(2.2 * R):int(3.7 * R)], 54.15, .85, 0, .06, (VX, VREV)); [coeur(a, .75) for a in np.arange(51.6, 55.5, .62)]
choc(56.15, 1.7, 62, 1., .5, -.35); x = u(.9); pose(sum(np.sin(2 * np.pi * f * x) * np.exp(-x * k) for f, k in ((412, 6), (683, 8), (1127, 11), (1790, 15))) * .22, 56.15, .8, -.35, .4); [pose(bruit(.03, 1500, 9000) * np.exp(-u(.03) * 90), 56.2 + rg.exponential(.2), .3, rg.uniform(-.6, .2), .3) for _ in range(12)]
# 61,0 : silence brutal, juste un sifflement d'oreille
x = u(2.2); tenue(61.05, 63.25, np.stack([np.sin(2 * np.pi * 6200 * x), np.sin(2 * np.pi * 6206 * x)], 1), .010, 0, .5, .8)
# ---------------- scène 5 : l'éveil
d = 2.7; x = u(d); m = x / d; tenue(62.3, 65.0, np.stack([np.sin(2 * np.pi * np.cumsum(34 + 40 * m ** 2 + e) / R) for e in (0, .7)], 1) * (m ** 1.5)[:, None], .55, .2, .1, .01); pose(bruit(d, 200, 8000) * m ** 4, 62.3, .8, 0, .4); pose(sum(np.sin(2 * np.pi * f * x) for f in (1046, 1568, 2093, 3136)) * m ** 3 * (.6 + .4 * np.sin(2 * np.pi * 13 * x)), 62.3, .045, 0, .8)
choc(65.0, 2.2, 40, 2.4, .7); d = 8.42; x = u(d); fl = (.7 + .2 * np.sin(2 * np.pi * 11 * x) + .1 * np.sin(2 * np.pi * 27 * x)) * np.interp(x, [0, .3, 3, 3.6, d], [1, .8, .7, .55, 1.1]); tenue(65.0, 73.42, (st(d, 50, 900) * 1.1 + st(d, 1500, 8000) * .22) * fl[:, None], .42, .3, .02, .01)
x = u(d); tenue(65.0, 73.42, np.stack([np.sin(2 * np.pi * 55 * x + 2 * np.sin(2 * np.pi * 5 * x)), np.sin(2 * np.pi * 55.6 * x + 2 * np.sin(2 * np.pi * 5.1 * x))], 1), .16, .1, .05, .01)
for a, p in ((65.4, -.3), (65.7, .4), (66.2, -.5), (66.8, .2), (67.2, 0)): choc(a, .5, 90, .4, .5, p); verre(a, .8, 22, p)
def eclair(a, g=.6): x = u(.32); pose((bruit(.32, 700, 12000) * (rg.random(len(x)) > .75) * 2.2 + .4 * np.sign(np.sin(2 * np.pi * np.cumsum(90 + 60 * rg.random(len(x))) / R))) * np.exp(-x * 9), a, g, rg.uniform(-.9, .9), .45)
for a in np.arange(65.3, 73.3, .37): eclair(a + rg.uniform(-.12, .12), rg.uniform(.22, .5))
tenue(65.4, 73.42, st(8.02, 220, 1400) * (.5 + .5 * np.sin(2 * np.pi * .45 * u(8.02)))[:, None], .30, .4, .8, .01)       # vent
for i in range(16): pose(boum(rg.uniform(90, 260), .15, 24) + .6 * bruit(.15, 300, 4000) * np.exp(-u(.15) * 30), 65.8 + rg.uniform(0, 7.2), rg.uniform(.15, .4), rg.uniform(-.9, .9), .5)
# ---------------- scène 6 : charge, tir, explosion
d = 4.5; x = u(d); m = x / d; w = 2 * np.pi * np.cumsum(70 * 2 ** (3.4 * m)) / R; pose((np.sin(w) + .5 * np.sin(2 * w + np.sin(2 * np.pi * 9 * x)) + .3 * np.sin(3.01 * w)) * (.15 + .85 * m ** 1.6) * (.75 + .25 * np.sin(2 * np.pi * (6 + 14 * m) * x)), 68.9, .26, 0, .4)
choc(68.95, .9, 50, 1.2, .5); x = u(.7); pose(np.tanh(filtre(np.sign(np.sin(2 * np.pi * np.cumsum(62 - 22 * x) / R)), 40, 700)) * env(x, .7, .1, .3), 71.4, .35, .2, .5); souffle_(71.4, .6, .4, 0, .3)
choc(73.5, 3.0, 36, 3., .6); d = 6.3; x = u(d); e = np.interp(x, [0, .05, 1.5, 4.1, 4.3, d], [1.4, 1, .85, .9, 1.2, 1.1]); tenue(73.5, 79.8, (st(d, 40, 700) * 1.2 + st(d, 1800, 9000) * .35) * (e * (.8 + .2 * np.sin(2 * np.pi * 31 * x)))[:, None], .62, .3, .005, .01)
w = 2 * np.pi * np.cumsum(82 + 6 * np.sin(2 * np.pi * 7 * x)) / R; tenue(73.5, 79.8, np.stack([np.tanh(3 * np.sin(w)), np.tanh(3 * np.sin(w * 1.006))], 1) * e[:, None], .11, .2, .01, .01); pose(np.sin(2 * np.pi * np.cumsum(2600 * np.exp(-u(.6) * 5) + 200) / R) * np.exp(-u(.6) * 4), 73.5, .4, 0, .5)
for a in np.arange(73.7, 79.7, .33): eclair(a + rg.uniform(-.1, .1), rg.uniform(.25, .5))
verre(77.72, 2.0, 70, .1, .5); choc(77.72, 1.5, 58, 1.2, .6); [(choc(a, .7, rg.uniform(50, 90), .7, .5, rg.uniform(-.7, .7))) for a in (78.1, 78.45, 78.9, 79.3)]
d = 2.6; x = u(d); choc(79.8, 4.0, 32, 2.6, .5); pose(np.tanh(st(d, 25, 1400, p=-.35) * 5) * np.exp(-x * .5)[:, None], 79.8, .95, 0, .3); verre(79.9, 1.8, 70, 0, .5); verre(80.3, 1.2, 50, .4, .5)
# ---------------- ruines
tenue(82.95, 86.6, st(3.65, 160, 800) * (.6 + .4 * np.sin(2 * np.pi * .4 * u(3.65)))[:, None], .085, .3, 1.2, .5)
for i in range(9): pose(boum(rg.uniform(300, 900), .07, 45) + .5 * bruit(.07, 900, 6000) * np.exp(-u(.07) * 50), 83.1 + rg.uniform(0, 3), rg.uniform(.05, .14), rg.uniform(-.8, .8), .9)
for a in (83.6, 84.35, 85.9): gresil(a, .22, -.4, .09)
pose(niv(filtre(lis('r03'), 90, 9000), .13), 84.7, .85, 0, .25, (VX, VREV))
choc(86.75, 1.6, 34, 2.6, .9)
# ---------------- voix
for n in ('h01', 'h02', 'h03'): voix(n, V[n], 1., .09)
voix('h04', V['h04'], .82, .08); voix('h05', V['h05'], 1.05, .16); voix('h06', V['h06'], 1.12, .16); voix('h07', V['h07'], 1.15, .16); voix('h08', V['h08'], 1.2, .3); voix('h09', V['h09'], 1.15, .28); voix('h10', V['h10'], 1.3, .4, fin=3.15); voix('hrs', V['hrs'], 1.1, .14)
def demon(n, a, g, tel=0, p=0, r=.35, fin=0):      # sa voix, plus une couche à l'octave du dessous, un chuchotement, et l'écho à l'envers qui l'annonce
    x = niv(lis(n), .2); x = x[:int(fin * R)] * np.minimum(1, (fin - u(fin)) / .3) if fin else x; L = len(x); s = grave(np.r_[x, np.zeros(L)], 1.); X = np.fft.rfft(x); bas = np.zeros(L); fr = 2048; h = np.hanning(fr)
    for i in range(0, L - fr, 512):          # octave du dessous, sans changer la durée
        F = np.fft.rfft(x[i:i + fr] * h); G = np.zeros_like(F); k = np.arange(len(F) // 2); G[k] = np.abs(F[2 * k]) * np.exp(1j * rg.uniform(-.3, .3, len(k)) + 1j * np.angle(F[2 * k]) / 2 + 1j * np.pi * k * (i // 512) * .5); bas[i:i + fr] += np.fft.irfft(G, fr) * h * .5
    ch = np.zeros(L)
    for i in range(0, L - fr, 512): F = np.abs(np.fft.rfft(x[i:i + fr] * h)); F = np.convolve(F, np.ones(24) / 24, 'same'); ch[i:i + fr] += np.fft.irfft(F * np.exp(2j * np.pi * rg.random(len(F))), fr) * h * .5
    y = filtre(x, 55, 9000) + .55 * niv(filtre(bas, 35, 600), .2) + .38 * niv(filtre(ch, 900, 9000), .2)
    if tel: t = np.tanh(filtre(x, 380, 3000) * 3) * .22; y = .62 * y + t
    y = comp(niv(y, .2), .11, 3.5); pose(np.tanh(y * 1.2), a, g, p, r, (VX, VREV)); q = filtre(y[:int(.5 * R)], 150, 4000); n_ = int(1.1 * R); ir = rg.standard_normal(n_) * np.exp(-u(1.1) * 4.5); z = np.fft.irfft(np.fft.rfft(q, len(q) + n_) * np.fft.rfft(ir, len(q) + n_)); z = z[::-1]; z = z / np.abs(z).max() * .16; e_ = min(len(z), int(.8 * R)); pose(z[-e_:] * np.linspace(0, 1, e_) ** 2, a - e_ / R, g, p, .1)
demon('j01', V['j01'], 1.05, 1, -.15, .12); demon('j02', V['j02'], 1.05, 1, -.15, .12); demon('j03', V['j03'], 1.15, 0, .05, .4); demon('j04', V['j04'] + 1.0, 1.0, 0, .15, .9, 3.4)
# ---------------- musique : piano mélancolique, cordes, qui se désaccorde quand il arrive
def piano(m, a, d=4., g=1., dec=0): f = 440 * 2 ** ((m - 69 + dec) / 12); x = u(d); s = sum(np.sin(2 * np.pi * f * k * np.sqrt(1 + .0004 * k * k) * x + k) * np.exp(-x * (.55 + .32 * k) * (f / 260) ** .4) / k ** 1.35 for k in range(1, 10)); s += .25 * bruit(d, 100, 1800) * np.exp(-x * 55); pose(s * env(x, d, .004, .3), a, .075 * g, np.clip((m - 62) / 40, -.6, .6), .9, (MUS, MREV))
TH = [(0, 45, 1), (0.05, 57, .6), (.9, 64, .7), (1.8, 72, .9), (2.7, 71, .8), (3.6, 41, .9), (3.62, 57, .6), (4.5, 60, .7), (5.4, 69, .85), (6.3, 67, .7), (7.2, 38, .9), (7.25, 57, .6), (8.1, 62, .6), (9.0, 65, .8), (9.9, 64, .7), (10.8, 40, .9), (10.85, 56, .7), (11.7, 62, .6), (12.6, 68, .8)]
for a, m, g in TH: piano(m, .15 + a, 4.5, g, 0 if a < 10.5 else -.12 * (a - 10.2))
piano(33, 13.5, 6., 1.6, -.4); piano(34, 13.52, 6., 1.2, -.4)
def cordes(a, b, L, g, f0=1., f1=.05, tr=6.5, mont=0):
    d = b - a; x = u(d); m = x / d; S = np.zeros((len(x), 2))
    for i, n in enumerate(L):
        for v in range(3): f = 440 * 2 ** ((n - 69 + mont * m + .10 * (v - 1) + .05 * np.sin(2 * np.pi * (.2 + .1 * v) * x)) / 12); w = 2 * np.pi * np.cumsum(f) / R + v * 2 + i; s = sum(np.sin(k * w) / k ** 1.1 for k in range(1, 8)); pa = (i + v / 3) / len(L) * 1.2 - .6; S += np.stack([s * (1 - pa), s * (1 + pa)], 1)
    S *= (env(x, d, f0, f1) * (.72 + .28 * np.sin(2 * np.pi * tr * x + 2 * np.sin(x))))[:, None] / len(L); pose(S, a, g, 0, .7, (MUS, MREV))
cordes(14.5, 22.3, (81, 82, 87, 88), .030, 5., .05); cordes(16., 22.3, (33, 34), .07, 3., .05, .4); cordes(28., 34.5, (44, 45, 50), .035, 4., .1, 1.); cordes(31.5, 37.05, (75, 76, 81, 82, 86), .045, 4.5, .01, 9., 3); cordes(37.05, 38.2, (87, 88, 92, 93, 94, 99), .11, .01, .01, 13., 5)
cordes(43., 51.5, (32, 33, 38), .08, 4., .5, .5); cordes(48., 55.6, (76, 77, 82, 83, 88), .040, 5., .03, 8., 2); cordes(51.6, 61., (33, 39), .09, 2., .005, .7)
cordes(65., 73.42, (33, 45, 52, 57, 60, 64), .15, .4, .01, 7.); cordes(68.6, 73.42, (69, 72, 76, 81), .09, 3., .01, 9., 2); cordes(73.5, 79.8, (29, 41, 53, 60, 65, 68, 72), .16, .01, .01, 8.)
for a in np.arange(65., 73.3, .5): pose(boum(58, .4, 9) + .3 * bruit(.4, 80, 900) * np.exp(-u(.4) * 20), a, .50, 0, .5, (MUS, MREV))
for a, m, g in ((83.4, 45, .8), (83.45, 57, .5), (84.3, 64, .6), (85.2, 72, .8), (86.75, 33, 1.3), (86.8, 45, .8)): piano(m, a, 4., g, -.1)
# ---------------- mixage
def salle(d, k, hf, s):
    r = np.random.default_rng(s); n = int(d * R); h = np.stack([r.standard_normal(n), r.standard_normal(n)], 1) * np.exp(-u(d)[:n] * k)[:, None]; h[:int(.012 * R)] = 0; h = np.stack([filtre(h[:, i], 180, hf) for i in (0, 1)], 1); return h / np.sqrt((h ** 2).sum(0))
def conv(x, h): n = 1 << int(np.ceil(np.log2(len(x) + len(h)))); return np.fft.irfft(np.fft.rfft(x, n, axis=0) * np.fft.rfft(h, n, axis=0), n, axis=0)[:len(x)]
par = np.abs(VX).max(1); par = np.maximum.reduceat(par, np.arange(0, len(par), 441)); par = np.convolve(par > .03, np.ones(18), 'same') > 0; g = 1.; o = []
for v in par: c = .50 if v else 1.; g += (c - g) * (.35 if c < g else .06); o.append(g)
duck = np.interp(np.arange(len(VX)), np.arange(len(o)) * 441, o)[:, None]
FX = SEC + conv(REV, salle(2.6, 2.6, 4500, 1)) * .55; MZ = (MUS + conv(MREV, salle(3.6, 1.9, 5200, 2)) * .8) * MU; VV = VX + conv(VREV, salle(1.5, 4.5, 6500, 3)) * .8
t = np.arange(len(VX)) / R; sil = lambda a, b, f=.004, h=.02: 1 - np.clip((t - a) / f, 0, 1) * np.clip((b - t) / h, 0, 1)
cut = sil(38.2, 38.24) * sil(60.98, 61.10) * sil(65.0 - .13, 64.995) * sil(73.42 - .02, 73.495) * np.where((t >= 81.62) & (t < 82.9), 0, 1.) * sil(13.44, 13.5)
bas = np.interp(t, [0, 7, 10, 65.12, 65.3, 68.2, 68.4, 73.6, 73.75, 76.5, 76.9], [1.5, 1.3, 1, 1, .62, .62, 1, 1, .50, .55, .85])[:, None]
Y = (FX * .85 * (duck * .7 + .3) * bas + MZ * 1.45 * duck) * cut[:, None] + VV * 1.0 * np.where((t >= 81.62) & (t < 82.9), 0, 1.)[:, None]
q = 1 + .55 * np.exp(-((t - 9) / 14) ** 4); Y *= q[:, None]                     # le début, très calme, doit rester audible au téléphone
Y = np.tanh(Y[:N] * 1.05); Y[-int(.4 * R):] *= np.linspace(1, 0, int(.4 * R))[:, None]
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(Y, -1, 1) * 32000).astype(np.int16).tobytes()); w.close()
z = lambda a, b: 20 * np.log10(np.sqrt((Y[int(a * R):int(b * R)] ** 2).mean()) + 1e-6); print([(a, round(z(a, a + 4), 1)) for a in range(0, 88, 4)])
