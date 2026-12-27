# Musique de « L'hôtel hanté » : raï original (rai.py) calé sur le montage. python3 musique.py sons.wav bus.npy sortie.wav [musique.wav]
from montage import FIN
from rai import rendu, ecrit, R, MES
import sys, wave, numpy as np
n = int(FIN * R); t = np.arange(n) / R; X = np.zeros((n, 2))
def place(a, b, en, sec, d0=.01, g=1.): L = b - a; Y = rendu([(0, L, en, sec)] if isinstance(sec, str) else sec, L + 1.2)[:int(L * R)]; m = int(d0 * R); Y[:m] *= np.linspace(0, 1, m)[:, None]; e = int(.02 * R); Y[-e:] *= np.linspace(1, 0, e)[:, None]; i = int(a * R); m = min(len(Y), n - i); X[i:i + m] += Y[:m] * g
place(0, 2.0, 1., 'B')
place(2.0, 8.95, .5, 'A', .15)
# la cassette s'arrête quand il se lève ; petit raï doux pendant qu'ils parlent
i, L = int(8.70 * R), int(.24 * R); v = np.linspace(1, .15, L); p = np.minimum(np.cumsum(v), L - 1); X[i:i + L] = np.stack([np.interp(p, np.arange(L), X[i:i + L, c]) for c in (0, 1)], 1); X[i + L:int(8.96 * R)] = 0
place(10.6, 26.2, .4, 'A', .3)
place(31.3, 39.0, .5, 'A', .1)
place(39.0, 54.4, .4, 'A', .2)
place(56.3, 59.1, .5, 'A', .1)
place(59.1, 62.7, 1., 'B')
place(62.7, 65.9, .4, 'A', .1)
place(65.9, 70.4, .8, 'B')
place(70.4, 77.7, .4, 'A', .5)
place(77.7, 81.2, .7, 'A', .1)
place(81.2, 84.0, 1., 'B')
NIV = [(0, .07), (1.9, .07), (2.1, .15), (6.6, .14), (7, .10), (10.6, .07), (26, .07), (31.3, .085), (38.9, .07), (39.2, .075), (54.4, .07), (56.4, .09), (59, .11), (59.2, .15), (62.6, .14), (62.9, .085), (65.8, .085), (66.1, .15), (70.0, .13), (70.6, .045), (77.6, .045), (77.9, .08), (81.1, .08), (81.4, .10), (84, .10)]
niv = np.interp(t, *zip(*NIV))
def rms(x, s): m = int(s * R); c = np.cumsum(np.r_[0, (x ** 2).mean(1)]); i = np.arange(n); a, b = np.maximum(0, i - m // 2), np.minimum(n, i + m // 2); return np.sqrt((c[b] - c[a]) / (b - a) + 1e-10)
X *= (niv / np.maximum(rms(X, 1.2), .02))[:, None]; X = np.tanh(X * 1.6) / 1.6
# plus bas sous les voix (moins quand il chante)
Q = np.load(sys.argv[2]); K = np.repeat(Q[2], 4)[:n]; K = np.pad(K, (0, n - len(K)), constant_values=99); chant = t < 0; par = K < 90; cib = .17 * 10 ** (-np.where(chant, 7, 13) / 20); g = np.where(par, np.minimum(1, cib / np.maximum(rms(X, .25), 1e-4)), 1.); q = 441; g = g[::q]; w = 10; pd = np.r_[np.ones(w), g, np.ones(w)]; g = np.array([pd[i:i + 2 * w + 1].min() for i in range(len(g))]); y = 1.; o = []
for v in g: y += (v - y) * (.4 if v < y else .06); o.append(y)
X *= np.interp(np.arange(n), np.arange(len(o)) * q, o)[:, None]
w = wave.open(sys.argv[1]); s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; s = np.pad(s, (0, max(0, n - len(s))))[:n]
s = s * np.where((t > 30.28) & (t < 30.36), .03, 1)       # silence net avant la tête à la caméra
Y = s[:, None] * .97 + X; Y[-3000:] *= np.linspace(1, 0, 3000)[:, None]; MU = float(__import__('os').environ.get('MUSIQUE', 1)); Y = Y if MU else s[:, None] * np.ones(2) * .97; ecrit(sys.argv[3], Y / max(1, np.abs(Y).max()))
if len(sys.argv) > 4: ecrit(sys.argv[4], X)
