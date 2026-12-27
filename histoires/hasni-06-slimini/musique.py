# Musique de « Le roi des jnouns » : raï original (rai.py) calé sur le montage. python3 musique.py sons.wav bus.npy sortie.wav [musique.wav]
from montage import FIN
from rai import rendu, ecrit, R, MES
import sys, wave, numpy as np
n = int(FIN * R); t = np.arange(n) / R; X = np.zeros((n, 2))
def place(a, b, en, sec, d0=.01, g=1.): L = b - a; Y = rendu([(0, L, en, sec)] if isinstance(sec, str) else sec, L + 1.2)[:int(L * R)]; m = int(d0 * R); Y[:m] *= np.linspace(0, 1, m)[:, None]; e = int(.02 * R); Y[-e:] *= np.linspace(1, 0, e)[:, None]; i = int(a * R); m = min(len(Y), n - i); X[i:i + m] += Y[:m] * g
place(0, 13.5, .4, 'A', .1)
place(13.5, 27.2, .4, 'A', .4)
place(27.2, 34.1, .7, 'B', .1)
place(34.1, 36.6, 1., 'B')
place(36.6, 45.7, .4, 'A', .4)
place(45.7, 56.3, .5, 'A', .1)
place(56.3, 61.0, .6, 'B', .1)
place(61.0, 66.0, .5, 'A', .1)
place(66.0, 71.0, .5, 'A', .3)
place(71.0, 86.6, 1., 'B', .02)
place(86.6, 95.9, .4, 'A', .4)
place(95.9, 106.2, .7, 'A', .1)
NIV = [(0, .07), (4, .08), (7.4, .07), (13.4, .06), (13.7, .04), (23, .045), (23.3, .075), (27.1, .06), (28.7, .085), (31.4, .09), (34.0, .08), (34.15, .16), (36.3, .15), (36.7, .05), (45.5, .05), (45.9, .08), (56.2, .07), (57, .06), (61, .075), (65.9, .075), (66.2, .05), (70.9, .05), (71.1, .13), (79.5, .13), (81.5, .13), (86.5, .11), (86.8, .05), (89.0, .05), (90.2, .08), (93.7, .08), (94.0, .12), (95.8, .12), (97.4, .15), (98.0, .09), (103.3, .085), (105.2, .11), (106.1, .15), (106.2, 0), (106.8, 0)]
niv = np.interp(t, *zip(*NIV))
def rms(x, s): m = int(s * R); c = np.cumsum(np.r_[0, (x ** 2).mean(1)]); i = np.arange(n); a, b = np.maximum(0, i - m // 2), np.minimum(n, i + m // 2); return np.sqrt((c[b] - c[a]) / (b - a) + 1e-10)
X *= (niv / np.maximum(rms(X, 1.2), .02))[:, None]; X = np.tanh(X * 1.6) / 1.6
# plus bas sous les voix (moins quand il chante)
Q = np.load(sys.argv[2]); K = np.repeat(Q[2], 4)[:n]; K = np.pad(K, (0, n - len(K)), constant_values=99); chant = t < 0; par = K < 90; cib = .17 * 10 ** (-np.where(chant, 7, 13) / 20); g = np.where(par, np.minimum(1, cib / np.maximum(rms(X, .25), 1e-4)), 1.); q = 441; g = g[::q]; w = 10; pd = np.r_[np.ones(w), g, np.ones(w)]; g = np.array([pd[i:i + 2 * w + 1].min() for i in range(len(g))]); y = 1.; o = []
for v in g: y += (v - y) * (.4 if v < y else .06); o.append(y)
X *= np.interp(np.arange(n), np.arange(len(o)) * q, o)[:, None]
w = wave.open(sys.argv[1]); s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; s = np.pad(s, (0, max(0, n - len(s))))[:n]
sil = np.where((t > 81.36) & (t < 81.545), .03, 1); s = s * sil; X *= sil[:, None]       # silence net avant la droite finale
Y = s[:, None] * .97 + X; Y[-3000:] *= np.linspace(1, 0, 3000)[:, None]; MU = float(__import__('os').environ.get('MUSIQUE', 1)); Y = Y if MU else s[:, None] * np.ones(2) * .97; ecrit(sys.argv[3], Y / max(1, np.abs(Y).max()))
if len(sys.argv) > 4: ecrit(sys.argv[4], X)
