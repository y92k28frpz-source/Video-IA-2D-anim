# Musique de « Slimini » : raï original (rai.py) calé sur le montage. python3 musique.py sons.wav bus.npy sortie.wav [musique.wav]
from montage import FIN
from rai import rendu, ecrit, R, MES
import sys, wave, numpy as np
n = int(FIN * R); t = np.arange(n) / R; X = np.zeros((n, 2))
def place(a, b, en, sec, d0=.01, g=1.): L = b - a; Y = rendu([(0, L, en, sec)] if isinstance(sec, str) else sec, L + 1.2)[:int(L * R)]; m = int(d0 * R); Y[:m] *= np.linspace(0, 1, m)[:, None]; e = int(.02 * R); Y[-e:] *= np.linspace(1, 0, e)[:, None]; i = int(a * R); m = min(len(Y), n - i); X[i:i + m] += Y[:m] * g
place(0, 11.9, .4, 'A', .1)
place(12.55, 27.6, .6, 'B', .1)
place(27.6, 41.6, .5, 'A', .1)
place(41.6, 46.6, .3, 'A', .2)
place(46.7, 58.0, .5, 'A', .1)
place(58.0, 61.7, .5, 'A', .1)
place(61.7, 64.6, 1., 'B', .02)
place(66.05, 70.0, .6, 'B', .02)
place(70.0, 79.2, 1., 'B', .2)
place(79.2, 88.8, .6, 'A', .3)
NIV = [(0, .07), (4, .08), (10.8, .075), (11.7, .04), (12.6, .05), (13.0, .10), (14.4, .085), (18.6, .08), (41.4, .08), (41.8, .035), (46.5, .035), (46.9, .075), (55, .08), (61.6, .08), (61.8, .15), (64.4, .15), (64.6, 0), (66.0, 0), (66.2, .08), (68.2, .12), (69.9, .10), (70.4, .06), (72.0, .09), (75.2, .10), (76.9, .11), (77.6, .06), (79.2, .07), (82.6, .09), (85.7, .09), (87.7, .12), (88.0, .15), (88.7, .15), (88.8, 0), (89.4, 0)]
niv = np.interp(t, *zip(*NIV))
def rms(x, s): m = int(s * R); c = np.cumsum(np.r_[0, (x ** 2).mean(1)]); i = np.arange(n); a, b = np.maximum(0, i - m // 2), np.minimum(n, i + m // 2); return np.sqrt((c[b] - c[a]) / (b - a) + 1e-10)
X *= (niv / np.maximum(rms(X, 1.2), .02))[:, None]; X = np.tanh(X * 1.6) / 1.6
# plus bas sous les voix (moins quand il chante)
Q = np.load(sys.argv[2]); K = np.repeat(Q[2], 4)[:n]; K = np.pad(K, (0, n - len(K)), constant_values=99); chant = t < 0; par = K < 90; cib = .17 * 10 ** (-np.where(chant, 7, 13) / 20); g = np.where(par, np.minimum(1, cib / np.maximum(rms(X, .25), 1e-4)), 1.); q = 441; g = g[::q]; w = 10; pd = np.r_[np.ones(w), g, np.ones(w)]; g = np.array([pd[i:i + 2 * w + 1].min() for i in range(len(g))]); y = 1.; o = []
for v in g: y += (v - y) * (.4 if v < y else .06); o.append(y)
X *= np.interp(np.arange(n), np.arange(len(o)) * q, o)[:, None]
w = wave.open(sys.argv[1]); s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; s = np.pad(s, (0, max(0, n - len(s))))[:n]
sil = np.where((t > 75.24) & (t < 75.385), .03, 1); s = s * sil; X *= sil[:, None]       # silence net avant la rayon
Y = s[:, None] * .97 + X; Y[-3000:] *= np.linspace(1, 0, 3000)[:, None]; MU = float(__import__('os').environ.get('MUSIQUE', 1)); Y = Y if MU else s[:, None] * np.ones(2) * .97; ecrit(sys.argv[3], Y / max(1, np.abs(Y).max()))
if len(sys.argv) > 4: ecrit(sys.argv[4], X)
