# Musique de l'épisode 02 : raï original (rai.py) calé sur le montage. python3 musique.py sons.wav bus.npy sortie.wav [musique.wav]
from montage import FIN
from rai import rendu, ecrit, R, MES
import sys, wave, numpy as np
n = int(FIN * R); t = np.arange(n) / R; X = np.zeros((n, 2))
def place(a, b, en, sec, d0=.01, g=1.): L = b - a; Y = rendu([(0, L, en, sec)] if isinstance(sec, str) else sec, L + 1.2)[:int(L * R)]; m = int(d0 * R); Y[:m] *= np.linspace(0, 1, m)[:, None]; e = int(.02 * R); Y[-e:] *= np.linspace(1, 0, e)[:, None]; i = int(a * R); m = min(len(Y), n - i); X[i:i + m] += Y[:m] * g
place(0, 3.3, 1., 'B')
place(3.3, 23.74, .5, 'A', .15)
place(31.95, 60.02, 1., [(0, 4 * MES, 1., 'B'), (4 * MES, 8 * MES, .8, 'A'), (8 * MES, 99, 1., 'B')])
place(61.27, 69.88, .9, [(0, 1 * MES, 1., 'B'), (1 * MES, 99, .6, 'A')])
# la bande qui s'arrête : la musique ralentit et tombe
i, L = int(23.50 * R), int(.24 * R); v = np.linspace(1, .15, L); p = np.minimum(np.cumsum(v), L - 1); X[i:i + L] = np.stack([np.interp(p, np.arange(L), X[i:i + L, c]) for c in (0, 1)], 1)
NIV = [(0, .15), (3.2, .15), (3.4, .12), (9, .12), (9.2, .085), (21.4, .085), (21.7, .11), (23.74, .13), (31.9, .15), (35.4, .15), (35.7, .10), (42.8, .10), (43, .13), (46.6, .15), (49.3, .15), (49.6, .11), (52.9, .15), (55, .15), (55.2, .08), (57, .08), (57.4, .13), (60, .15), (61.3, .15), (63.2, .12), (69.8, .12)]
niv = np.interp(t, *zip(*NIV))
def rms(x, s): m = int(s * R); c = np.cumsum(np.r_[0, (x ** 2).mean(1)]); i = np.arange(n); a, b = np.maximum(0, i - m // 2), np.minimum(n, i + m // 2); return np.sqrt((c[b] - c[a]) / (b - a) + 1e-10)
X *= (niv / np.maximum(rms(X, 2.4), .02))[:, None]; X = np.tanh(X * 1.6) / 1.6
# plus bas sous les voix (moins quand il chante)
Q = np.load(sys.argv[2]); K = np.repeat(Q[2], 4)[:n]; K = np.pad(K, (0, n - len(K)), constant_values=99); chant = (t > 5.4) & (t < 9); par = K < 90; cib = .17 * 10 ** (-np.where(chant, 7, 13) / 20); g = np.where(par, np.minimum(1, cib / np.maximum(rms(X, .25), 1e-4)), 1.); q = 441; g = g[::q]; w = 10; pd = np.r_[np.ones(w), g, np.ones(w)]; g = np.array([pd[i:i + 2 * w + 1].min() for i in range(len(g))]); y = 1.; o = []
for v in g: y += (v - y) * (.4 if v < y else .06); o.append(y)
X *= np.interp(np.arange(n), np.arange(len(o)) * q, o)[:, None]
w = wave.open(sys.argv[1]); s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; s = np.pad(s, (0, max(0, n - len(s))))[:n]
s = s * np.where((t > 60.03) & (t < 60.125), .05, 1)       # silence net avant la droite
Y = s[:, None] * .97 + X; Y[-3000:] *= np.linspace(1, 0, 3000)[:, None]; ecrit(sys.argv[3], Y / max(1, np.abs(Y).max()))
if len(sys.argv) > 4: ecrit(sys.argv[4], X)
