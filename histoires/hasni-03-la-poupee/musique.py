# Musique de « Super Hamrawi » : raï original (rai.py) calé sur le montage. python3 musique.py sons.wav bus.npy sortie.wav [musique.wav]
from montage import FIN
from rai import rendu, ecrit, R, MES
import sys, wave, numpy as np
n = int(FIN * R); t = np.arange(n) / R; X = np.zeros((n, 2))
def place(a, b, en, sec, d0=.01, g=1.): L = b - a; Y = rendu([(0, L, en, sec)] if isinstance(sec, str) else sec, L + 1.2)[:int(L * R)]; m = int(d0 * R); Y[:m] *= np.linspace(0, 1, m)[:, None]; e = int(.02 * R); Y[-e:] *= np.linspace(1, 0, e)[:, None]; i = int(a * R); m = min(len(Y), n - i); X[i:i + m] += Y[:m] * g
place(0, 3.2, 1., 'B')
place(3.2, 9.34, .5, 'A', .15)
place(10.0, 13.2, .5, 'A', .2)
place(15.2, 25.05, .5, 'A', .1)
# petit raï de fond dans la maison (demandé) : doux, sous la peur
place(13.2, 15.2, .4, 'A', .1)
place(25.05, 44.1, .4, 'A', .3)
place(44.45, 50.0, .5, 'B', .1)
place(59.35, 66.3, .4, 'A', .1)
place(74.7, 76.3, .5, 'A', .3)
place(78.3, 82.2, .4, 'A', .1)
place(50.9, 59.35, 1., [(0, 2 * MES, 1., 'B'), (2 * MES, 99, 1., 'B')])
place(66.76, 72.82, 1., 'B')
place(76.3, 78.3, .7, 'A')
place(82.2, 87.2, 1., 'B')
# la bande qui s'arrête quand la chaise tombe
i, L = int(9.10 * R), int(.24 * R); v = np.linspace(1, .15, L); p = np.minimum(np.cumsum(v), L - 1); X[i:i + L] = np.stack([np.interp(p, np.arange(L), X[i:i + L, c]) for c in (0, 1)], 1)
NIV = [(0, .15), (3.1, .15), (3.3, .12), (9.3, .12), (10, .085), (13.1, .085), (13.3, .06), (15.1, .06), (15.3, .085), (24.9, .085), (25.3, .065), (44.0, .065), (44.5, .08), (50.0, .08), (50.8, .15), (52.7, .15), (52.9, .10), (54.3, .12), (54.6, .15), (59.2, .15), (59.5, .07), (66.2, .07), (66.7, .15), (72.8, .16), (74.7, .08), (76.3, .11), (78.2, .10), (78.4, .075), (82.1, .075), (82.3, .13), (87.2, .13)]
niv = np.interp(t, *zip(*NIV))
def rms(x, s): m = int(s * R); c = np.cumsum(np.r_[0, (x ** 2).mean(1)]); i = np.arange(n); a, b = np.maximum(0, i - m // 2), np.minimum(n, i + m // 2); return np.sqrt((c[b] - c[a]) / (b - a) + 1e-10)
X *= (niv / np.maximum(rms(X, 1.2), .02))[:, None]; X = np.tanh(X * 1.6) / 1.6
# plus bas sous les voix (moins quand il chante)
Q = np.load(sys.argv[2]); K = np.repeat(Q[2], 4)[:n]; K = np.pad(K, (0, n - len(K)), constant_values=99); chant = ((t > 3.9) & (t < 7.7)) | ((t > 56.2) & (t < 59.3)); par = K < 90; cib = .17 * 10 ** (-np.where(chant, 7, 13) / 20); g = np.where(par, np.minimum(1, cib / np.maximum(rms(X, .25), 1e-4)), 1.); q = 441; g = g[::q]; w = 10; pd = np.r_[np.ones(w), g, np.ones(w)]; g = np.array([pd[i:i + 2 * w + 1].min() for i in range(len(g))]); y = 1.; o = []
for v in g: y += (v - y) * (.4 if v < y else .06); o.append(y)
X *= np.interp(np.arange(n), np.arange(len(o)) * q, o)[:, None]
w = wave.open(sys.argv[1]); s = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; s = np.pad(s, (0, max(0, n - len(s))))[:n]
s = s * np.where((t > 72.80) & (t < 72.892), .05, 1)       # silence net avant la droite
Y = s[:, None] * .97 + X; Y[-3000:] *= np.linspace(1, 0, 3000)[:, None]; MU = float(__import__('os').environ.get('MUSIQUE', 1)); Y = Y if MU else s[:, None] * np.ones(2) * .97; ecrit(sys.argv[3], Y / max(1, np.abs(Y).max()))
if len(sys.argv) > 4: ecrit(sys.argv[4], X)
