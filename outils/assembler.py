"""python3 outils/assembler.py histoires/X Nom-De-La-Video : colle les morceaux rendus, ajoute son et sous-titres, puis contrôle le résultat.
→ histoires/X/build/Nom-De-La-Video.mp4 (1080×1920) et build/controle.png (une image par seconde)"""
import subprocess, sys, os, glob, numpy as np
H = os.path.abspath(sys.argv[1]) + '/'; B = H + 'build/'; sys.path.insert(0, H); import montage; from montage import FIN
INS = getattr(montage, 'INS', None); N = round(getattr(montage, 'FIN0', FIN) * 30); L = sorted((tuple(map(int, os.path.basename(f)[:-4].split('_'))) for f in glob.glob(B + 'u/*_*.mp4') if 'tmp' not in f)); x = 0
for a, b in L:
    if a != x: sys.exit(f'trou ou doublon dans les morceaux : attendu {x}, trouvé {a}')
    x = b
if x != N: sys.exit(f'il manque la fin : {x} images sur {N}')
open(B + 'liste.txt', 'w').write(''.join(f"file '{B}u/{a}_{b}.mp4'\n" for a, b in L)); O = B + sys.argv[2] + '.mp4'
ENT = ['-r', '30', '-f', 'concat', '-safe', '0', '-i', B + 'liste.txt', '-i', B + 'son.m4a']; FIL = 'setpts=N/30/TB'; ass = f'ass={B}st.ass:fontsdir={H}police[v]'
if INS:      # scène ajoutée (voir outils/inserer.sh)
    LI = sorted(tuple(map(int, os.path.basename(f)[:-4].split('_'))) for f in glob.glob(B + 'i/*_*.mp4') if 'tmp' not in f)
    if [q[0] for q in LI] != [INS[1]] + [q[1] for q in LI[:-1]] or LI[-1][1] != INS[2]: sys.exit(f'scène ajoutée incomplète : {LI}')
    open(B + 'liste2.txt', 'w').write(''.join(f"file '{B}i/{a}_{b}.mp4'\n" for a, b in LI)); ENT += ['-r', '30', '-f', 'concat', '-safe', '0', '-i', B + 'liste2.txt']
    FIL = f"setpts=N/30/TB,split[p][q];[p]trim=end_frame={INS[0]},setpts=PTS-STARTPTS[p];[q]trim=start_frame={INS[0]},setpts=PTS-STARTPTS[q];[2:v]setpts=N/30/TB[r];[p][r][q]concat=n=3,setpts=N/30/TB"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ENT, '-filter_complex', f'[0:v]{FIL},{ass}', '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'copy', '-movflags', '+faststart', O], check=True)
print(O, subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=width,height,nb_read_packets:format=duration,size', '-of', 'csv=p=0', O], capture_output=True, text=True).stdout.split())
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', O, '-vf', 'scale=54:96,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout; X = np.frombuffer(r, np.uint8).reshape(-1, 96, 54).astype(float); d = lambda a, b: np.abs(X[a] - X[b]).mean()
for i in range(2, len(X) - 2):
    a, b, c = d(i - 1, i), d(i, i + 1), d(i - 1, i + 1)
    if min(a, b) > 9 and c < .55 * min(a, b): print('image isolée à regarder : %.2f s' % (i / 30))
    if a < .02: print('image figée : %.2f s' % (i / 30))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', O, '-vf', f'fps=1,scale=216:-1,tile=10x{-(-int(FIN) // 10)}', '-frames:v', '1', B + 'controle.png'], check=True); print(B + 'controle.png')
