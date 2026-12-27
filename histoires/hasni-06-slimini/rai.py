# Raï sentimental original (années 90, Oran) composé pour l'épisode 02 : aucune mélodie existante reprise.
# rendu(plan, FIN) → audio stéréo ; plan = [(début, fin, énergie 0…1, couplet 'A' | 'B')] ; essai : python3 rai.py sortie.wav [durée]
import sys, subprocess, tempfile, wave, numpy as np, mido
from concurrent.futures import ThreadPoolExecutor
R = 44100; SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; BT = 60 / 98; MES = 4 * BT
#            programme, panoramique, volume
INS = dict(accord=(21, 50, .95), violon=(40, 78, .80), nappe=(50, 64, .55), basse=(33, 64, 1.0), guit=(24, 90, .70), cuivre=(62, 40, .55), piano=(4, 34, .60), cloche=(11, 88, .45), bat=(0, 64, 1.0))
# ré mineur avec passage hijaz (la majeur : do dièse, si bémol)
AC = [(38, (57, 62, 65)), (43, (58, 62, 67)), (48, (55, 60, 64)), (41, (57, 60, 65)), (46, (58, 62, 65)), (43, (55, 58, 62)), (45, (57, 61, 64)), (45, (55, 61, 64))]
# phrases en temps dans deux mesures : (temps, note, durée)
A = [[(0, 69, 1.5), (1.5, 70, .5), (2, 69, .5), (2.5, 67, .5), (3, 65, 1), (4.5, 67, .5), (5, 69, .5), (5.5, 70, .5), (6, 74, 1.75)], [(0, 72, 1.5), (1.5, 70, .5), (2, 69, 1), (3, 67, .5), (3.5, 65, .5), (4, 69, 2), (6.5, 67, .5), (7, 65, .5), (7.5, 64, .5)],
     [(0, 65, 1), (1, 67, .5), (1.5, 69, .5), (2, 70, 1.5), (3.5, 69, .5), (4, 67, 1), (5, 70, .5), (5.5, 69, .5), (6, 67, 1.75)], [(0, 64, .75), (.75, 65, .25), (1, 67, .5), (1.5, 70, .5), (2, 69, 1.5), (3.5, 70, .25), (3.75, 69, .25), (4, 67, .5), (4.5, 65, .5), (5, 64, .5), (5.5, 61, .5), (6, 62, 2)]]
B = [[(0, 74, .75), (.75, 76, .25), (1, 77, 1), (2, 76, .5), (2.5, 74, .5), (3, 72, .5), (3.5, 74, .5), (4, 74, 1), (5, 72, .5), (5.5, 70, .5), (6, 70, 1.5)], [(0, 76, .75), (.75, 74, .25), (1, 72, 1), (2, 74, .5), (2.5, 76, .5), (3, 72, 1), (4, 77, 1), (5, 76, .5), (5.5, 74, .5), (6, 72, .5), (6.5, 69, 1.25)],
     [(0, 70, .5), (.5, 72, .5), (1, 74, 1.5), (2.5, 72, .5), (3, 70, .5), (3.5, 69, .5), (4, 70, 1), (5, 67, .5), (5.5, 69, .5), (6, 70, 1.5)], [(0, 73, .5), (.5, 74, .5), (1, 76, .5), (1.5, 79, .5), (2, 77, .5), (2.5, 76, .5), (3, 74, .5), (3.5, 73, .5), (4, 70, .5), (4.5, 69, .5), (5, 67, .5), (5.5, 64, .5), (6, 62, 1.75)]]
def rendu(plan, FIN, graine=5):
    rng = np.random.default_rng(graine); E = {k: [] for k in INS}
    def N(k, t, d, ns, v): [E[k].append((max(0, t + rng.uniform(-.006, .006)), d, int(m), int(np.clip(v + rng.integers(-6, 7), 1, 122)))) for m in (ns if hasattr(ns, '__iter__') else [ns])]
    for a, b, en, sec in plan:
        m = 0
        while a + m * MES < b - .05:
            x = a + m * MES; bas, ac = AC[m % 8]; ok = lambda t: t < b - .04; P = (A if sec == 'A' else B)[(m % 8) // 2]
            for i, (q, n) in enumerate(((0, bas), (1.5, bas), (2, bas + 7), (3, bas + 12), (3.5, bas + 7))): ok(x + q * BT) and N('basse', x + q * BT, BT * .5, n, 96 + 8 * (i == 0))
            N('nappe', x, min(MES * .98, b - x), ac, 58)
            # contretemps du raï : claves de guitare et de clavier
            for q in (.5, 1.5, 2.5, 3.5): ok(x + q * BT) and (N('guit', x + q * BT, BT * .28, [n + 0 for n in ac], 70), N('piano', x + q * BT, BT * .22, [n + 12 for n in ac[1:]], 50))
            for q, d, n in P:                                                       # accordéon puis réponse du violon
                t0 = q - 4 * (m % 2)
                if 0 <= t0 < 4 and ok(x + t0 * BT):
                    t = x + t0 * BT; du = min(d * BT * .96, b - t); 
                    if d >= .5 and rng.random() < .45: N('accord', t, .055, n + 1, 78); N('accord', t + .055, du - .05, n, 96)
                    else: N('accord', t, du, n, 96)
                    if sec == 'B' or en > .7: N('violon', t, du, n + (0 if sec == 'B' else 12), 74)
            if m % 2 == 1: [ok(x + (3 + k * .25) * BT) and N('cloche', x + (3 + k * .25) * BT, .3, n, 62) for k, n in enumerate((74, 77, 81, 86))]
            if en > .75 and m % 4 == 0: N('cuivre', x, .16, [n + 12 for n in ac], 88); ok(x + .75 * BT) and N('cuivre', x + .75 * BT, .22, [n + 12 for n in ac], 92)
            # boîte à rythmes et derbouka
            K = lambda q, n, v: ok(x + q * BT) and N('bat', x + q * BT, .1, n, v)
            for q in (0, 1.5, 2) if en < .75 else (0, .75, 1.5, 2, 3.25): K(q, 36, 104)
            for q in (1, 3): K(q, (38, 39), 92)
            for i in range(8): K(i * .5, 42 if i % 4 != 3 else 46, 66 if i % 2 == 0 else 48)
            for q, n, v in ((0, 64, 84), (.75, 62, 60), (1, 63, 74), (1.75, 62, 54), (2, 64, 80), (2.5, 63, 66), (3, 63, 74), (3.25, 62, 52), (3.5, 63, 62), (3.75, 62, 54)): K(q, n, v * (.75 + .3 * en))
            for i in range(16): K(i * .25, 54 if i % 4 == 2 else 70, 40)
            if m % 8 == 7: [K(3 + k * .25, n, 88 + 5 * k) for k, n in enumerate((48, 47, 45, 43))]
            if m % 8 == 0: K(0, 49, 78)
            m += 1
    d = tempfile.mkdtemp(); n = int(FIN * R)
    def piste(k):
        if not E[k]: return np.zeros((n, 2))
        pr, pan, vol = INS[k]; ch = 9 if k == 'bat' else 0; ev = []
        for a, du, m, v in E[k]: ev += [(a, 1, m, v), (a + max(du, .03), 0, m, 0)]
        mf = mido.MidiFile(ticks_per_beat=1000); tr = mido.MidiTrack(); mf.tracks.append(tr); tr.append(mido.MetaMessage('set_tempo', tempo=1000000)); tr.append(mido.Message('program_change', channel=ch, program=pr)); tr.append(mido.Message('control_change', channel=ch, control=10, value=pan)); T = 0
        for a, on, m, v in sorted(ev, key=lambda e: (e[0], e[1])): x = round(a * 1000); tr.append(mido.Message('note_on', channel=ch, note=m, velocity=v, time=x - T)); T = x
        mf.save(f'{d}/{k}.mid'); subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.5', '-o', 'synth.reverb.room-size=.6', '-o', 'synth.reverb.level=.4', '-r', str(R), '-F', f'{d}/{k}.wav', SF, f'{d}/{k}.mid'], check=True, capture_output=True)
        w = wave.open(f'{d}/{k}.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32768; o = np.zeros((n, 2)); m = min(n, len(x)); o[:m] = x[:m]; a = np.abs(o).max(1); return o * vol * .05 / (np.sqrt(np.mean(o[a > .01] ** 2)) + 1e-9)
    X = sum(ThreadPoolExecutor(3).map(piste, INS)); return np.tanh(X * 1.5) / 1.5
def ecrit(f, y): w = wave.open(f, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
if __name__ == '__main__':
    X = rendu([(0, 8 * MES, .5, 'A'), (8 * MES, 16 * MES, 1., 'B')], 16 * MES + 1.5); X *= .85 / np.abs(X).max(); X[-R:] *= np.linspace(1, 0, R)[:, None]; ecrit(sys.argv[1], X); print(len(X) / R)
