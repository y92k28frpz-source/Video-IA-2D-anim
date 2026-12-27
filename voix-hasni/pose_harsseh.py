# Met le « Harsseh ! Harsseh ! » officiel de Hasni dans une réplique, sans changer sa durée.
# python3 voix-hasni/pose_harsseh.py histoires/X nom debut fin [arrivee]   (debut-fin : ancien passage effacé ; arrivee : début du nouveau)
import sys, os, json, wave, numpy as np
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
def lis(f): w = wave.open(f); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float), w.getframerate()
H, nom, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); d = float(sys.argv[5]) if len(sys.argv) > 5 else a
x, R = lis(f'{H}/voix/{nom}.wav'); h, _ = lis(ICI + 'harsseh.wav'); x = x.copy(); i, j, k = int(a * R), min(len(x), int(b * R)), int(d * R)
rms = lambda s: np.sqrt((s[np.abs(s) > 300] ** 2).mean())
h = h * rms(x) / rms(h) * 1.15; h *= min(1, 31000 / np.abs(h).max()); f = int(.012 * R)
if i > f: x[i - f:i] *= np.linspace(1, 0, f)
x[i:j] = 0
if j < len(x) - f: x[j:j + f] *= np.linspace(0, 1, f)
assert k + len(h) <= len(x) + int(.02 * R), 'réplique trop courte'; h = h[:len(x) - k]; x[k:k + len(h)] += h
w = wave.open(f'{H}/voix/{nom}.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes(np.clip(x, -32000, 32000).astype(np.int16).tobytes()); w.close()
P = json.load(open(f'{H}/pistes.json')); L = [[round(q[0] + d, 3), q[1], q[2], round(q[3] + d, 3)] for q in json.load(open(ICI + 'harsseh.json'))]
avant = [q for q in P[nom] if q[0] < a - .03]; avant = [[q[0], q[1], q[2], min(q[3], round(d - .02, 3))] for q in avant]; apres = [q for q in P[nom] if q[0] >= b - .02]
P[nom] = avant + L + apres; t = f'{H}/pistes.json.tmp'; json.dump(P, open(t, 'w')); os.replace(t, f'{H}/pistes.json'); print(nom, round(len(x) / R, 2), P[nom])
