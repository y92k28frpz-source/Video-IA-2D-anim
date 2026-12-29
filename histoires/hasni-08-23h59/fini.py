# Finition cinéma et montage : python fini.py DOSSIER_IMAGES SORTIE.mp4 son.m4a [pas] [début fin]   (pas > 1 : brouillon ; début fin en secondes : extrait)
# halo des lumières, légère frange de couleur, contraste, vignette, grain, agrandissement 1080×1920, sous-titres ; fabrique le flash blanc, le noir et le titre.
import sys, os, json, math, subprocess, numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
D, O, A = sys.argv[1:4]; PAS = int(sys.argv[4]) if len(sys.argv) > 4 else 1; FIN = json.load(open('plans.json'))['fin']; N = round(FIN * 24); d0, d1 = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0, FIN); W, H = 1080, 1920
PP = json.load(open('plans.json'))['PL']; deb = dict(PP); cl = lambda x: min(1, max(0, x)); y, x = np.mgrid[0:H, 0:W]; VI = (1 - .42 * np.clip(np.hypot((x - W / 2) / (W * .78), (y - H / 2) / (H * .66)), 0, 1.2) ** 2.6)[..., None].astype(np.float32); rg = np.random.default_rng(1)
GR = []
for i in range(10): a = rg.normal(0, 1, (H, W)).astype(np.float32); b = np.asarray(Image.fromarray(a).filter(ImageFilter.GaussianBlur(.9)) if 0 else Image.fromarray(a).resize((W * 2 // 3, H * 2 // 3), 1).resize((W, H), 2)); GR.append((b / b.std())[..., None])
def titre(t):      # noir, puis « 23H59 » en rouge sourd qui s'allume mal, et « NE RÉPONDS PAS »
    u = t - 86.75; im = Image.new('RGB', (W, H)); 
    if u > 0:
        d = ImageDraw.Draw(im); F1 = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf', 268); F2 = ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf', 58); f = (1 if u > .5 or math.sin(u * 97) + math.sin(u * 61) > -.2 else .15) * cl(u / .08) * (1 - cl((t - FIN + .45) / .4)); z = 1 + .012 * u
        d.text((W / 2, 880), '23H59', tuple(int(c * f) for c in (214, 22, 20)), F1, anchor='mm'); g = cl((u - .7) / .7) * (1 - cl((t - FIN + .45) / .4)); s = 'NE RÉPONDS PAS'; w = [d.textlength(c, F2) + 17 for c in s]; x_ = W / 2 - sum(w) / 2
        for c, l in zip(s, w): d.text((x_, 1080), c, tuple(int(v * g) for v in (222, 224, 230)), F2, anchor='lm'); x_ += l
        im = im.resize((int(W * z), int(H * z)), 3).crop(((int(W * z) - W) // 2, (int(H * z) - H) // 2, (int(W * z) - W) // 2 + W, (int(H * z) - H) // 2 + H))
    return im
import glob; HO = {}; [HO.update({int(a): b for a, b in json.load(open(f)).items()}) for f in glob.glob('build/cadre/*.json')]; ZO = {}
def coef(n, z=1., g=1.):      # caméra adoucie (cadre.py) : transformation sortie → image calculée, en pixels 1080×1920
    h = HO[n]; e = lambda p: (p[0] * H + W / 2, p[1] * H + H / 2); A = []; b = []
    for p, q in zip(h['calme'], h['reel']):
        p = [b_ + g * (a_ - b_) for a_, b_ in zip(p, q)]; (u, v), (x_, y_) = e([c * z for c in p]), e(q); A += [[u, v, 1, 0, 0, 0, -u * x_, -v * x_], [0, 0, 0, u, v, 1, -u * y_, -v * y_]]; b += [x_, y_]
    return np.linalg.solve(np.array(A), np.array(b))
def bords(c): return [((c[0] * u + c[1] * v + c[2]) / (c[6] * u + c[7] * v + 1), (c[3] * u + c[4] * v + c[5]) / (c[6] * u + c[7] * v + 1)) for u, v in ((0, 0), (W, 0), (W, H), (0, H))]
def zoom(n):            # un seul agrandissement par plan : juste assez pour ne jamais voir le bord
    i = max(i for i, (_, a) in enumerate(PP) if a <= n / 24 + 1e-6)
    if i not in ZO:
        a = PP[i][1]; f = PP[i + 1][1] if i + 1 < len(PP) else FIN; z = 1.; L = [m for m in HO if a <= m / 24 + 1e-6 < f]
        def ok(z, g): return all(-.5 <= x_ <= W + .5 and -.5 <= y_ <= H + .5 for m in L for x_, y_ in bords(coef(m, z, g)))
        g = 1.
        while not ok(1.075, g): g -= .08                      # correction moins forte plutôt que trop d'agrandissement
        while not ok(z, g): z += .004
        ZO[i] = (z, g)
    return ZO[i]
def image(n):
    t = n / 24
    if deb['G2'] <= t < deb['G3']: return Image.new('RGB', (W, H), tuple(int(v * (1 - cl((t - deb['G2'] - .12) / .45)) ** 1.6) for v in (244, 249, 255)))
    if t >= deb['T']: return titre(t)
    f = f'{D}/f{n:05d}.png'
    if PAS > 1 and not os.path.exists(f): return None
    im = Image.open(f).convert('RGB').resize((W, H), 1); return im.transform((W, H), Image.PERSPECTIVE, tuple(coef(n, *zoom(n))), Image.BICUBIC).filter(ImageFilter.UnsharpMask(1.8, 55, 1)) if n in HO else im
def finit(im, n):
    t = n / 24; X = np.asarray(im, np.float32) / 255; p = im.resize((W // 4, H // 4), 5); q = np.asarray(p, np.float32) / 255; l = q.max(2, keepdims=True); q = q * np.clip((l - .55) / .4, 0, 1); q8 = Image.fromarray((q * 255).astype(np.uint8)); B = sum(np.asarray(q8.filter(ImageFilter.GaussianBlur(s)).resize((W, H), 2), np.float32) / 255 * g for s, g in ((4, .22), (14, .22), (46, .26)))
    f = .55 if 73.4 < t < 81.7 else 1.; X = 1 - (1 - X) * (1 - np.clip(B * f, 0, 1)); s = 2 if t < 62 else 3                              # halo + frange
    X[..., 0] = np.roll(X[..., 0], s, 1) * .55 + X[..., 0] * .45; X[..., 2] = np.roll(X[..., 2], -s, 1) * .55 + X[..., 2] * .45
    m = X.mean(2, keepdims=True); X = m + (X - m) * 1.10; X = np.clip(X, 0, 1) ** .90; X = X + .055 * np.sin(2 * np.pi * (X - .5)) * (X > 0); X = .010 + X * .99; X[..., 2:] += .008 * (1 - m); X *= VI + (1 - VI) * cl((float(m.mean()) - .62) / .2)                       # contraste, noirs froids, vignette
    g = GR[n % 10]; g = np.roll(g, (n * 131 % H, n * 77 % W), (0, 1)); X += g * (.008 + .011 * np.clip(1 - np.abs(m - .35) * 1.8, 0, 1)) * (0 if m.max() < .004 else 1); return (np.clip(X, 0, 1) * 255 + .5).astype(np.uint8)
if __name__ == '__main__':
    subprocess.run([sys.executable, 'sous_titres.py', 'build/st.ass'], check=True); a, b = round(d0 * 24), round(d1 * 24)
    P = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(24 / PAS), '-ss', '0', '-i', '-', '-ss', str(d0), '-t', str(d1 - d0), '-i', A, '-vf', f'setpts=PTS+{d0}/TB,ass=build/st.ass:fontsdir=police,setpts=PTS-{d0}/TB', '-c:v', 'libx264', '-preset', 'medium' if PAS == 1 else 'veryfast', '-crf', '18' if PAS == 1 else '24', '-maxrate', '14M', '-bufsize', '28M', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'copy', '-movflags', '+faststart', '-shortest', O], stdin=subprocess.PIPE); der = None
    from concurrent.futures import ThreadPoolExecutor
    f = lambda n: (lambda im: None if im is None else finit(im, n))(image(n))
    with ThreadPoolExecutor(4) as E:
        L = list(range(a, b, PAS))
        for i in range(0, len(L), 16):
            for x_ in E.map(f, L[i:i + 16]): der = x_ if x_ is not None else der; P.stdin.write((der if der is not None else np.zeros((H, W, 3), np.uint8)).tobytes())
    P.stdin.close(); P.wait(); print(O)
