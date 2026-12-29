# Recale les lèvres sur le son réel (les lettres horodatées comptaient aussi les indications de ton) : python3 voix/levres.py  → pistes.json. Mots placés d'après l'énergie de l'enregistrement.
import json, wave, numpy as np
P = json.load(open('pistes.json')); VOY = 'aAEeiOowu@'
def mots(L):
    o = []
    for f, a, b in L:
        nv = sum(c in VOY for c in f); nc = len(f) - nv; dc = min(.075, (b - a) * .5 / max(1, nc)); dv = (b - a - nc * dc) / max(1, nv); t = a
        for c in f: d = dv if c in VOY else dc; o.append([round(t, 3), c, 1, round(t + d, 3)]); t += d
        o.append([round(b, 3), '-', 1, round(b + .02, 3)])
    return o
def suite(n, t): return [q for q in P[n] if q[0] >= t]
N = dict(h01=mots([('a', .02, .52), ('a', .60, 1.16), ('a', 1.24, 1.78), ('sami', 1.84, 2.38), ('AfE', 2.45, 2.86), ('trAkij', 2.92, 3.40)]),
 h02=mots([('atA', .28, 1.03), ('j@', 1.22, 1.36), ('mE', 1.37, 1.52), ('just', 1.53, 1.72), ('la', 1.73, 1.86), ('jEma', 1.88, 2.28)]), h03=mots([('E', .02, .42)]) + suite('h03', .5), h04=mots([('sE', .02, .33), ('sE', .42, 1.0), ('ki', 1.18, 1.50), ('sa', 1.56, 2.02)]),
 h05=mots([('nO', .10, .64), ('nO', .72, .95), ('nO', 1.0, 1.17), ('nO', 1.22, 1.36), ('rEstlama', 1.42, 1.98), ('rEst', 2.04, 2.56), ('lama', 2.64, 3.28)]), h06=P['h06'],
 h07=mots([('ada', .02, .41), ('mkawud', .46, .83), ('ada', .90, 1.12), ('mkawut', 1.16, 1.54)]) + suite('h07', 1.56), h08=mots([('a', .04, 1.0), ('a', 1.06, 1.86)]) + suite('h08', 1.9),
 h09=mots([('ka', .04, 1.44), ('rAn', 1.46, 2.60), ('ti', 2.72, 4.15)]), h10=mots([('ka', .02, 1.92), ('a', 2.0, 3.86)]))
for n, L in N.items():
    L = [['n' == q[1] and 't' or q[1] == 'd' and 't' or q[1] == 'p' and 'm' or q[1], q] for q in L]; P[n] = [[q[0], c, q[2], q[3]] for c, q in L]
    w = wave.open(f'voix/{n}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; R = w.getframerate()
    for q in P[n]:
        if q[1] in VOY: e = np.sqrt((x[int(q[0] * R):max(int(q[0] * R) + 400, int(q[3] * R))] ** 2).mean()); q[2] = round(float(np.clip(e / .145, .45, 1.1)), 2)
    assert all(a[0] <= b[0] for a, b in zip(P[n], P[n][1:])), n
json.dump(P, open('pistes.json', 'w'))
