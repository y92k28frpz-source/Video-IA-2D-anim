# L'APPARTEMENT DE LA DARONNE, réaliste : cuisine ouverte sur le salon, la nuit. x ±3,4 ; z -2,8 … 3,2 ; haut 2,75.
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from commun import *
s = neuf(); R = random.Random(4); X, Z0, Z1, H = 3.4, -2.8, 3.2, 2.75
# ---------------- images dessinées
def carreau():
    n = 1024; im = Image.new('RGB', (n * 2, n * 2), '#d9cdb8'); d = ImageDraw.Draw(im)
    def et(x, y, r, k, m, a, c): d.polygon([(x + math.cos(a + i * PI / m) * r * (k if i % 2 else 1), y + math.sin(a + i * PI / m) * r * (k if i % 2 else 1)) for i in range(2 * m)], fill=c)
    for j in range(2):
        for i in range(2):
            x, y = (i + .5) * n, (j + .5) * n; et(x, y, n * .46, .765, 8, PI / 8, '#2f5560'); et(x, y, n * .40, .765, 8, PI / 8, '#d9cdb8'); et(x, y, n * .33, .60, 8, 0, '#a8512f'); et(x, y, n * .20, .62, 8, PI / 8, '#d9cdb8'); et(x, y, n * .13, .6, 8, 0, '#2f5560'); et(x, y, n * .05, .6, 8, 0, '#c9993f')
    for j in range(3):
        for i in range(3): x, y = i * n, j * n; et(x, y, n * .27, .60, 4, 0, '#a8512f'); et(x, y, n * .20, .60, 4, 0, '#d9cdb8'); et(x, y, n * .13, .6, 4, 0, '#2f5560')
    return im
def brocart(a, b, c):
    n = 1024; im = Image.new('RGB', (n, n), a); d = ImageDraw.Draw(im)
    for j in range(5):
        for i in range(5):
            x, y = i * n / 4 + (j % 2) * n / 8, j * n / 4
            for q in (1, .72, .44): L = [(x + math.cos(t * .0982) * n * .118 * q * (1 + .22 * math.cos(t * .0982 * 4)), y + math.sin(t * .0982) * n * .118 * q * (1 + .22 * math.cos(t * .0982 * 4))) for t in range(64)]; d.polygon(L, fill=b if q != .72 else a, outline=c, width=5)
            for t in range(6): u = t * PI / 3; d.ellipse([x + math.cos(u) * 26 - 11, y + math.sin(u) * 26 - 11, x + math.cos(u) * 26 + 11, y + math.sin(u) * 26 + 11], fill=c)
    return im
def tapisI():
    w, h = 1536, 1024; im = Image.new('RGB', (w, h), '#e6dcc6'); d = ImageDraw.Draw(im)
    for k, c in [(0, '#7a2a24'), (34, '#e6dcc6'), (54, '#2b3a4a'), (74, '#e6dcc6')]: d.rectangle([k, k, w - k, h - k], fill=c)
    for i in range(6):
        for j in range(4):
            x, y = 150 + i * 247, 160 + j * 235
            for r, c in [(104, '#7a2a24'), (80, '#e6dcc6'), (58, '#2b3a4a'), (34, '#c98a3a')]: d.polygon([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], fill=c)
    return im
def ville():
    w, h = 2048, 2048; im = Image.new('RGB', (w, h)); a = np.zeros((h, w, 3), np.float32); y = np.linspace(0, 1, h)[:, None, None]; a[:] = np.array([.010, .018, .05]) * (1 - y) + np.array([.10, .085, .13]) * y ** 2; im = Image.fromarray((lin(a) * 255).astype(np.uint8)); d = ImageDraw.Draw(im); q = random.Random(2)
    for _ in range(160): x, v = q.random() * w, q.random() * h * .5; r = q.random() * 1.8 + .5; d.ellipse([x - r, v - r, x + r, v + r], fill='#c8d4f0')
    for k, (b, f) in enumerate([(1050, '#0c1024'), (1300, '#090c1c'), (1560, '#060814')]):
        x = -40
        while x < w:
            l = q.randint(150, 330); t = b - q.randint(0, 330); d.rectangle([x, t, x + l, h], fill=f); e = 22 + 6 * k
            for yy in range(t + 24, h, int(e * 1.9)):
                for xx in range(x + 16, x + l - e, int(e * 1.5)):
                    if q.random() < .20: d.rectangle([xx, yy, xx + e * .62, yy + e], fill=q.choice(['#ffc070', '#ffd89a', '#ff9f4a', '#bcd4ff', '#e8a860']))
            x += l + q.randint(-20, 60)
    m = Image.new('RGB', (w, h)); k = ImageDraw.Draw(m); k.ellipse([1360, 230, 1560, 430], fill='#fff2d0'); im = Image.fromarray(np.maximum(np.asarray(im.filter(ImageFilter.GaussianBlur(3))), np.asarray(m.filter(ImageFilter.GaussianBlur(2))))); g = m.filter(ImageFilter.GaussianBlur(90)); return Image.fromarray(np.clip(np.asarray(im).astype(int) + np.asarray(g) // 2, 0, 255).astype(np.uint8))
lin = lin2s
def texte(w, h, fond, L, bord=None):
    im = Image.new('RGB', (w, h), fond); d = ImageDraw.Draw(im)
    if bord: d.rectangle([8, 8, w - 9, h - 9], outline=bord, width=8)
    for t, y, c, p in L: d.text((w / 2, y), t, font=police('Montserrat-800-normal.ttf', p), fill=c, anchor='mm')
    return im
# ---------------- matières
def use(m, a=.12, e=3): m.c = m.mix(m.op('MULTIPLY', m.bruit(e, 8, .65), a * 2), m.c, m.mix(1, m.c, '#6a5a48', 'MULTIPLY')); return m
mur = Mat('mur', '#d8c3a2', .88); mur.c = m1 = mur.mix(mur.rampe(mur.bruit(1.3, 5), [(.35, 0), (.7, 1)]), '#d6bf9b', '#cbb18a'); mur.h = mur.op('ADD', mur.op('MULTIPLY', mur.bruit(95, 3), .8), mur.op('MULTIPLY', mur.bruit(7, 5), 1.6)); mur.hd = .0022; use(mur, .10, 1.7); mur = mur.fin()
plaf = Mat('plafond', '#e6dfd2', .92); plaf.h = plaf.bruit(60, 4); plaf.hd = .0015; plaf = plaf.fin()
sol = Mat('sol', rug=.3); b = sol.image(carreau(), rep=(17, 15)); b2 = sol.bruit(2.2, 8, .7); u = sol.n('ShaderNodeUVMap', uv_map='UVMap'); sm = sol.n('ShaderNodeVectorMath', operation='MULTIPLY'); sm.inputs[1].default_value = (34, 30, 1); sol.l(u.outputs[0], sm.inputs[0]); jo = sol.voro(1, 'DISTANCE_TO_EDGE', sm.outputs[0], al=0.); jt = sol.op('LESS_THAN', jo, .013)
fl = sol.n('ShaderNodeVectorMath', operation='FLOOR'); sol.l(sm.outputs[0], fl.inputs[0]); wn = sol.n('ShaderNodeTexWhiteNoise', noise_dimensions='2D'); sol.l(fl.outputs[0], wn.inputs[0]); tv = sol.op('MULTIPLY_ADD', wn.outputs[0], .22, .80); cc = sol.mix(1, b, sol.mix(tv, '#000000', '#ffffff'), 'MULTIPLY'); cc = sol.mix(sol.op('MULTIPLY', b2, .45), cc, sol.mix(1, cc, '#a08c70', 'MULTIPLY')); sol.c = sol.mix(jt, cc, '#7d7061'); sol.r = sol.op('ADD', sol.op('MULTIPLY_ADD', b2, .34, .12), sol.op('MULTIPLY', jt, .5)); sol.h = sol.op('ADD', sol.op('MULTIPLY', jt, -1.), sol.op('MULTIPLY', b2, .25)); sol.hd = .0016; sol = sol.fin()
def zel(nom, tons, n=(1, 1), joint='#c9c1b2'):
    m = Mat(nom, rug=.12); u = m.n('ShaderNodeUVMap', uv_map='UVMap'); q = m.n('ShaderNodeVectorMath', operation='MULTIPLY'); q.inputs[1].default_value = (*n, 1); m.l(u.outputs[0], q.inputs[0]); q = q.outputs[0]; f = m.n('ShaderNodeVectorMath', operation='FLOOR'); m.l(q, f.inputs[0]); w = m.n('ShaderNodeTexWhiteNoise', noise_dimensions='2D'); m.l(f.outputs[0], w.inputs[0]); j = m.op('LESS_THAN', m.voro(1, 'DISTANCE_TO_EDGE', q, al=0.), .022)
    m.c = m.mix(j, m.mix(m.op('MULTIPLY', m.bruit(26, 6), .35), m.rampe(w.outputs[0], [(i / (len(tons) - 1), t) for i, t in enumerate(tons)]), '#f4efe0'), joint); fr = m.n('ShaderNodeVectorMath', operation='FRACTION'); m.l(q, fr.inputs[0]); sp = m.n('ShaderNodeSeparateXYZ'); m.l(fr.outputs[0], sp.inputs[0]); sw = m.n('ShaderNodeSeparateXYZ'); m.l(w.outputs[1], sw.inputs[0])
    tilt = m.op('ADD', m.op('MULTIPLY', sp.outputs[0], m.op('SUBTRACT', sw.outputs[0], .5)), m.op('MULTIPLY', sp.outputs[1], m.op('SUBTRACT', sw.outputs[1], .5))); m.h = m.op('ADD', m.op('ADD', m.op('MULTIPLY', j, -1.2), m.op('MULTIPLY', tilt, 1.6)), m.op('MULTIPLY', m.bruit(18, 4), .7)); m.hd = .0022; m.r = m.op('ADD', m.op('MULTIPLY', j, .7), m.op('MULTIPLY_ADD', m.bruit(30, 4), .16, .06)); return m.fin()
zell = zel('zellige', ['#0f5a56', '#1c7a70', '#2b9184', '#0c4a4c', '#3aa595'], (26, 8.2))
def boisM(nom, a, b, c, axe='x', rug=.45, e=1.):
    m = Mat(nom, rug=rug); k = {'x': (1.1 * e, 13 * e, 13 * e), 'y': (13 * e, 13 * e, 1.1 * e), 'z': (13 * e, 1.1 * e, 13 * e)}[axe]; v = m.pos(k); g = m.bruit(1.3, 8, .62, v, .6); f = m.bruit(9, 4, .7, v); q = m.rampe(g, [(.28, a), (.5, b), (.72, c)]); m.c = m.mix(m.op('MULTIPLY', f, .35), q, m.mix(1, q, a, 'MULTIPLY')); m.h = m.op('ADD', g, m.op('MULTIPLY', f, .6)); m.hd = .0009; m.r = m.op('MULTIPLY_ADD', f, .25, rug - .12); return m.fin()
noyer = boisM('noyer', '#2a160d', '#5a3420', '#7b4c2e'); noyerY = boisM('noyerY', '#2a160d', '#5a3420', '#7b4c2e', 'y'); chene = boisM('chene', '#7c5632', '#a87c4c', '#c49a66'); cheneY = boisM('cheneY', '#7c5632', '#a87c4c', '#c49a66', 'y')
def laque(nom, c, rug=.38, sale=.10, e=5): m = Mat(nom, c, rug); g = m.bruit(e, 8, .68); m.c = m.mix(m.op('MULTIPLY', g, sale * 2), m.c, m.mix(1, m.c, '#8a7258', 'MULTIPLY')); m.r = m.op('MULTIPLY_ADD', g, .22, rug - .1); m.h = m.bruit(140, 2); m.hd = .00018; return m.fin()
def metal(nom, c, rug=.25): m = Mat(nom, c, rug, 1.); g = m.bruit(22, 6, .7); m.r = m.op('MULTIPLY_ADD', g, .22, rug - .1); m.c = m.mix(m.op('MULTIPLY', m.bruit(6, 7), .35), m.c, m.mix(1, m.c, '#7a6a58', 'MULTIPLY')); return m.fin()
sauge = laque('sauge', '#5f7562'); creme = laque('creme', '#e9dcc0', .22, .05); blanc = laque('blanc', '#ece7dc', .32, .06); inox = metal('inox', '#c2c4c6', .28); laiton = metal('laiton', '#d0a252', .24); alu = metal('alu', '#c8c6c2', .34); noir = laque('noir', '#17181b', .28, .02); caout = laque('caoutchouc', '#2a2a2c', .6)
gran = Mat('granit', rug=.16); v1 = gran.voro(95, 'F1', sortie='Color'); sx = gran.n('ShaderNodeSeparateXYZ'); gran.l(v1, sx.inputs[0]); gran.c = gran.mix(gran.op('MULTIPLY', gran.bruit(9, 6), .4), gran.rampe(sx.outputs[0], [(0, '#1b1a1a'), (.35, '#3b3835'), (.7, '#5a544c'), (1, '#a59a88')]), '#2a2725'); gran.r = gran.op('MULTIPLY_ADD', gran.bruit(12, 5), .2, .08); gran = gran.fin()
def tissu(nom, im=None, col='#888888', rep=(1, 1), rug=.9, tr=900, fort=.0011):
    m = Mat(nom, col, rug); u = m.n('ShaderNodeUVMap', uv_map='UVMap'); q = m.n('ShaderNodeVectorMath', operation='MULTIPLY'); q.inputs[1].default_value = (rep[0], rep[1], 1); m.l(u.outputs[0], q.inputs[0])
    if im is not None: m.c = m.image(im, rep=rep)
    p = m.n('ShaderNodeSeparateXYZ'); m.l(m.pos(tr), p.inputs[0]); tis = m.op('MULTIPLY', m.op('SINE', m.op('ADD', p.outputs[0], p.outputs[1])), m.op('SINE', m.op('ADD', p.outputs[2], p.outputs[1]))); g = m.bruit(7, 8, .7); m.c = m.mix(m.op('MULTIPLY', g, .40), m.c, m.mix(1, m.c, '#8a7a68', 'MULTIPLY')); m.h = m.op('ADD', m.op('MULTIPLY', tis, .35), m.op('MULTIPLY', g, 2.2)); m.hd = fort; return m.fin()
bord = tissu('brocart', brocart('#6e1a22', '#8a2a2c', '#c29a4c'), rep=(3, 1)); bordC = tissu('brocartC', brocart('#1f4a50', '#2c626a', '#d0a860')); bordO = tissu('brocartO', brocart('#b8862e', '#c99a44', '#6e1a22')); rid = tissu('rideau', col='#a8553a', rug=.85); voile = tissu('lin', col='#dccfb8'); tap = tissu('tapis', tapisI(), rug=1., tr=520, fort=.006); torch = tissu('torchon', texte(256, 256, '#e8e0d0', []), rug=.95)
def verre(nom, c, rug=.05): return laque(nom, c, rug + .1, .0)
def emi(nom, c, f): m = Mat(nom, '#000000', .3, 0, c, f); return m.fin()
plante = Mat('plante', '#2f5a2c', .42); plante.c = plante.mix(plante.bruit(9, 4), '#1f4a22', '#5d8a3e'); plante = plante.fin(); terre = laque('terre', '#a5583a', .75, .2)
# ---------------- murs et sol
def plan(l, h, m, pos, rot, n=1): return surf(lambda u, v: ((u - .5) * l, (v - .5) * h, 0), n, n, m, pos=pos, rot=rot)
a = compte(); plan(2 * X, Z1 - Z0, sol, (0, 0, (Z0 + Z1) / 2), (-PI / 2, 0, 0)); groupe('sol', a, 4096, uv='plan')
fx0, fx1, fy0, fy1 = -.12, 1.08, .95, 2.30
a = compte(); L = [(-X, fx0, 0, H), (fx1, X, 0, H), (fx0, fx1, 0, fy0), (fx0, fx1, fy1, H)]
for x0, x1, y0, y1 in L: plan(x1 - x0, y1 - y0, mur, ((x0 + x1) / 2, (y0 + y1) / 2, Z0), (0, 0, 0))
for (l, h, p, r) in [(.22, fy1 - fy0, (fx0, (fy0 + fy1) / 2, Z0 - .11), (0, PI / 2, 0)), (.22, fy1 - fy0, (fx1, (fy0 + fy1) / 2, Z0 - .11), (0, -PI / 2, 0)), (fx1 - fx0, .22, ((fx0 + fx1) / 2, fy1, Z0 - .11), (PI / 2, 0, 0)), (fx1 - fx0, .22, ((fx0 + fx1) / 2, fy0, Z0 - .11), (-PI / 2, 0, 0))]: plan(l, h, mur, p, r)
groupe('murfond', a, 2048)
a = compte(); plan(Z1 - Z0, H, mur, (-X, H / 2, .2), (0, PI / 2, 0)); plan(Z1 - Z0, H, mur, (X, H / 2, .2), (0, -PI / 2, 0)); plan(2 * X, H, mur, (0, H / 2, Z1), (0, PI, 0)); groupe('murs', a, 2048)
a = compte(); plan(2 * X, Z1 - Z0, plaf, (0, H, .2), (PI / 2, 0, 0)); groupe('plafond', a, 1024, uv='plan')
# ---------------- boiseries : plinthes, porte, fenêtre
a = compte()
for l, p, r in [(2 * X, (0, .05, Z0 + .009), 0), (6, (-X + .009, .05, .2), PI / 2), (6, (X - .009, .05, .2), PI / 2), (2 * X, (0, .05, Z1 - .009), 0)]: boite(l, .10, .018, blanc, p, (0, r, 0), .004)
xm, ym = (fx0 + fx1) / 2, (fy0 + fy1) / 2
for x in (fx0 + .03, fx1 - .03, xm): boite(.06 if x != xm else .085, fy1 - fy0, .06, blanc, (x, ym, Z0 - .13), b=.010)
for y in (fy0 + .03, fy1 - .03): boite(fx1 - fx0, .06, .06, blanc, (xm, y, Z0 - .13), b=.010)
boite(fx1 - fx0 + .16, .035, .20, blanc, (xm, fy0 - .012, Z0 + .02), b=.008); boite(.02, .11, .03, inox, (xm, ym - .05, Z0 - .085), b=.006); boite(.02, .02, .11, inox, (xm, ym, Z0 - .06), b=.006)
# porte d'entrée (mur de devant)
boite(.96, 2.12, .05, noyerY, (-1.6, 1.06, Z1 - .02), b=.006)
for y, h in [(1.52, .86), (.52, .72)]:
    for x in (-1.82, -1.38): boite(.34, h, .02, noyerY, (x, y, Z1 - .052), b=.010)
for x in (-2.12, -1.08): boite(.09, 2.2, .07, blanc, (x, 1.10, Z1 - .03))
boite(1.13, .09, .07, blanc, (-1.6, 2.19, Z1 - .03)); boule(.026, laiton, (-1.22, 1.02, Z1 - .10)); tour([(0, 0), (.03, 0), (.03, .01), (.012, .014), (.012, .05), (0, .05)], laiton, (-1.22, 1.02, Z1 - .046), rot=(-PI / 2, 0, 0))
groupe('boiseries', a, 2048)
# rideaux
a = compte(); cable([(fx0 - .38, 2.46, Z0 + .11), (xm, 2.46, Z0 + .11), (fx1 + .30, 2.46, Z0 + .11)], .013, laiton, 8); boule(.028, laiton, (fx0 - .39, 2.46, Z0 + .11)); boule(.028, laiton, (fx1 + .31, 2.46, Z0 + .11))
for sg, x0, x1 in [(-1, fx0 - .36, fx0 + .17), (1, fx1 + .28, fx1 - .16)]:
    def f(u, v, x0=x0, x1=x1, sg=sg): k = 1 - .30 * math.exp(-((v - .42) / .20) ** 2); w = (x1 - x0) * (.0 + u * k); return (x0 + w, .06 + 2.39 * v, Z0 + .11 + (.040 + .012 * math.sin(u * 9)) * math.sin(u * 2 * PI * 6.5 + .6 * math.sin(v * 5 + sg)) * (1.15 - .4 * v) * (.65 + .35 * k))
    surf(f, 150, 60, rid, ep=.003); tour([(.0, 0), (.0, 0)], laiton) if 0 else None
    boite(.30, .045, .10, bordO, ((x0 + (x1 - x0) * .36), .06 + 2.39 * .42, Z0 + .11), (0, 0, sg * .10), b=.018)
groupe('rideaux', a, 2048)
# ---------------- la cuisine : x -2.52 … -.42
a = compte(); K0, K1 = -2.50, -.46; KL = K1 - K0; Kx = (K0 + K1) / 2; plan(KL + .08, .62, zell, (Kx, 1.22, Z0 + .008), (0, 0, 0)); groupe('credence', a, 2048, uv='plan')
a = compte(); boite(KL + .06, .04, .64, gran, (Kx, .90, Z0 + .32), b=.008); boite(KL, .76, .54, sauge, (Kx, .50, Z0 + .28), b=.004); boite(KL, .10, .50, noir, (Kx, .06, Z0 + .25), b=.003); n = 4; w = KL / n
for i in range(n):
    x = K0 + (i + .5) * w
    if i == 2: # four
        boite(w - .012, .70, .035, noir, (x, .50, Z0 + .565), b=.008); boite(w - .11, .36, .012, verre('vitre', '#050506'), (x, .46, Z0 + .588), b=.02); cable([(x - .19, .73, Z0 + .59), (x - .19, .73, Z0 + .63), (x + .19, .73, Z0 + .63), (x + .19, .73, Z0 + .59)], .009, inox, 40)
        for k in range(5): tour([(0, 0), (.017, 0), (.015, .022), (0, .022)], inox, (x - .17 + k * .085, .80, Z0 + .583), 24, (PI / 2, 0, 0))
        continue
    for (y, h) in ([(.50, .70)] if i != 0 else [(.735, .22), (.50, .22), (.265, .22)]):
        boite(w - .012, h, .028, sauge, (x, y, Z0 + .562), b=.004); boite(w - .10, h - .09, .008, sauge, (x, y, Z0 + .578), b=.004); cable([(x - .05, y + h * .5 - .06, Z0 + .58), (x - .05, y + h * .5 - .06, Z0 + .605), (x + .05, y + h * .5 - .06, Z0 + .605), (x + .05, y + h * .5 - .06, Z0 + .58)], .006, laiton, 30)
# meubles hauts + hotte + étagère
for i in (0, 3):
    x = K0 + (i + .5) * w; boite(w - .004, .74, .32, sauge, (x, 1.92, Z0 + .16), b=.004); 
    for sg in (-1, 1): boite(w / 2 - .010, .72, .022, sauge, (x + sg * w / 4, 1.92, Z0 + .333), b=.004); boite(w / 2 - .085, .62, .008, sauge, (x + sg * w / 4, 1.92, Z0 + .346), b=.004); boule(.013, laiton, (x + sg * .035, 1.64, Z0 + .360))
xh = K0 + 2.5 * w; surf(lambda u, v: ((-1 if u < .5 else 1) * 0 + [-.25, .25, .25, -.25, -.25][min(4, round(u * 4))] * (1 - .62 * v ** .55), .34 * v, [.42, .42, 0, 0, .42][min(4, round(u * 4))] * (1 - .55 * v ** .55)), 4, 10, inox, pos=(xh, 1.60, Z0 + .01)); boite(.52, .05, .44, inox, (xh, 1.585, Z0 + .22), b=.005); boite(.20, .85, .19, inox, (xh, 2.34, Z0 + .10), b=.003); boite(.30, .006, .06, emi('spot', '#ffd9a0', 6), (xh, 1.557, Z0 + .24), b=0)
xs = K0 + 1.5 * w
for y in (1.62, 1.98): boite(w - .02, .028, .22, chene, (xs, y, Z0 + .12), b=.005)
POTS = [('#a33a1c', 0), ('#c9852a', 1), ('#5a6a2a', 2), ('#7a4a24', 3), ('#d8b04a', 4)]
for k, (c, i) in enumerate(POTS): x = xs - .18 + k * .09; tour([(0, 0), (.032, 0), (.035, .01), (.035, .085), (.028, .10), (.028, .105), (0, .105)], laque(f'pot{k}', c, .15, .3, 40), (x, 1.635, Z0 + .12), 32); tour([(0, 0), (.031, 0), (.031, .018), (0, .018)], chene, (x, 1.742, Z0 + .12), 32)
for k in range(3): boite(.07 + .01 * k, .20 - .02 * k, .10, laque(f'boite{k}', ['#b5422c', '#d8a63c', '#2f6670'][k], .4, .1), (xs - .16 + k * .10, 2.095 - .01 * k, Z0 + .11), (0, .1 * k - .1, 0), b=.005)
tour([(0, 0), (.055, 0), (.085, .05), (.09, .09), (.084, .09), (.078, .05), (0, .012)], blanc, (xs + .16, 1.995, Z0 + .12))
groupe('cuisine', a, 4096)
a = compte() # ustensiles
xe = K0 + .5 * w; boite(.42, .012, .36, inox, (xe, .922, Z0 + .31), b=.004); surf(lambda u, v: (max(-1, min(1, 1.35 * math.cos(u * 2 * PI))) * .17 * (1 - .12 * v), -.0 - .02 * v, max(-1, min(1, 1.35 * math.sin(u * 2 * PI))) * .14 * (1 - .12 * v)), 48, 4, caout, fu=True, pos=(xe, .934, Z0 + .31)); cable([(xe, .92, Z0 + .09), (xe, 1.10, Z0 + .09), (xe, 1.22, Z0 + .10), (xe, 1.25, Z0 + .17), (xe, 1.22, Z0 + .24), (xe, 1.17, Z0 + .245)], .011, inox, 50); boite(.02, .02, .09, inox, (xe + .035, .98, Z0 + .11), (0, .5, 0), b=.006); tour([(0, 0), (.024, 0), (.02, .03), (0, .03)], inox, (xe, .925, Z0 + .09))
boite(.50, .014, .48, noir, (xh, .925, Z0 + .31), b=.006)
for i, (dx_, dz) in enumerate([(-.12, .12), (.12, .12), (-.12, -.11), (.12, -.11)]):
    c = (xh + dx_, .935, Z0 + .31 + dz); tour([(0, 0), (.040, 0), (.040, .010), (.030, .014), (0, .014)], caout, c)
    for k in range(4): boite(.085, .008, .010, caout, (c[0] + .055 * math.cos(k * PI / 2), .957, c[2] + .055 * math.sin(k * PI / 2)), (0, -k * PI / 2, 0), b=.002)
# couscoussier + tajine + théière
cx, cz = xh - .12, Z0 + .43; tour([(0, 0), (.108, 0), (.125, .02), (.13, .15), (.128, .17), (.112, .19), (.112, .20)], alu, (cx, .962, cz)); tour([(.108, 0), (.128, .02), (.142, .13), (.146, .135), (.146, .145), (.13, .145)], alu, (cx, 1.157, cz)); tour([(.144, 0), (.12, .035), (.05, .06), (.012, .066), (.012, .08), (.022, .085), (.022, .10), (0, .105)], alu, (cx, 1.300, cz))
for sg in (-1, 1): cable([(cx + sg * .13, 1.06, cz - .03), (cx + sg * .17, 1.065, cz - .02), (cx + sg * .17, 1.065, cz + .02), (cx + sg * .13, 1.06, cz + .03)], .007, alu, 24); cable([(cx + sg * .14, 1.25, cz - .03), (cx + sg * .18, 1.255, cz - .02), (cx + sg * .18, 1.255, cz + .02), (cx + sg * .14, 1.25, cz + .03)], .007, alu, 24)
tour([(0, 0), (.09, 0), (.115, .035), (.118, .05), (.10, .05), (.085, .02), (0, .012)], terre, (xh + .13, .962, Z0 + .20)); tour([(.102, 0), (.085, .05), (.045, .12), (.022, .17), (.018, .19), (.026, .20), (.026, .215), (0, .222)], terre, (xh + .13, 1.008, Z0 + .20))
xp = K0 + 3.5 * w; tour([(0, 0), (.10, 0), (.13, .04), (.15, .09), (.144, .09), (.12, .045), (0, .015)], laque('bol', '#2c5f73', .16, .05), (xp - .02, .922, Z0 + .30))
for k in range(7): an = k * 1.05; q = (xp - .02 + .065 * math.cos(an) * (k < 6), .99 + .045 * (k == 6), Z0 + .30 + .065 * math.sin(an) * (k < 6)); boule(.036, laque(f'fruit{k}', ['#d9691e', '#e0962a', '#c8451f'][k % 3], .42, .15, 30), q, (1, .94, 1), 28)
boite(.035, .26, .20, cheneY, (xp + .19, 1.06, Z0 + .09), (.12, .25, 0), b=.008)
tour([(0, 0), (.05, 0), (.055, .12), (.050, .13), (.045, .12), (0, .02)], terre, (xs + .10, .922, Z0 + .13))
for k in range(5): an = k * 1.3; cable([(xs + .10, .95, Z0 + .13), (xs + .10 + .02 * math.cos(an), 1.06, Z0 + .13 + .02 * math.sin(an)), (xs + .10 + .045 * math.cos(an), 1.15 + .02 * (k % 2), Z0 + .13 + .035 * math.sin(an))], .006, cheneY if k % 2 else inox, 12, 8, ray=lambda v: 1 + 2.2 * max(0, v - .8) * 5)
tour([(0, 0), (.028, 0), (.03, .01), (.03, .16), (.012, .20), (.012, .23), (0, .23)], laque('huile', '#b08a1e', .1, .02), (xs - .14, .922, Z0 + .10)); tour([(0, 0), (.026, 0), (.028, .01), (.028, .13), (.011, .17), (.011, .19), (0, .19)], laque('vinaigre', '#3a1410', .1, .02), (xs - .07, .922, Z0 + .09))
surf(lambda u, v: ((u - .5) * .17 + .006 * math.sin(v * 9), -.34 * v, .008 * math.sin(u * 15 + v * 2) * (1 + v)), 40, 20, tissu('tor', texte(300, 600, '#e6ddca', [], '#a8322a'), rug=.95), pos=(xh, .735, Z0 + .648), ep=.003)
groupe('ustensiles', a, 2048)
# ---------------- le frigo : caisse, porte ouverte (à part), intérieur rempli
FX, FZ, FL, FH, FP = -2.98, Z0 + .37, .70, 1.80, .64
a = compte(); boite(FL, .05, FP, creme, (FX, FH - .025 + .05, FZ), b=.02); boite(FL, .10, FP, creme, (FX, .08, FZ), b=.01)
for sg in (-1, 1): boite(.045, FH - .06, FP, creme, (FX + sg * (FL / 2 - .0225), FH / 2 + .05, FZ), b=.010)
inte = Mat('interieur', '#f2efe6', .35).fin(); boite(FL - .08, FH - .1, .03, inte, (FX, FH / 2 + .05, FZ - FP / 2 + .02), b=.004)
for sg in (-1, 1): boite(.012, FH - .14, FP - .05, inte, (FX + sg * (FL / 2 - .052), FH / 2 + .05, FZ), b=.003)
boite(FL - .1, .012, FP - .05, inte, (FX, FH - .02, FZ), b=.003); vit = laque('clayette', '#cfe0e0', .08, 0)
for y in (.42, .74, 1.06, 1.38): boite(FL - .115, .012, FP - .13, vit, (FX, y, FZ - .03), b=.003); boite(FL - .115, .022, .012, inox, (FX, y, FZ - .03 + (FP - .13) / 2), b=.003)
boite(FL - .12, .22, FP - .14, laque('bac', '#dfe9e8', .15, 0), (FX, .27, FZ - .03), b=.02)
def bout(x, y, z, r, h, c, cap='#b5281e', rug=.2, et=None):
    tour([(0, 0), (r * .94, 0), (r, .008), (r, h * .62), (r * .42, h * .86), (r * .40, h), (0, h)], laque(f'bt{len(TOUT)}', c, rug, 0), (x, y, z), 32); tour([(0, 0), (r * .46, 0), (r * .46, .018), (0, .018)], laque(f'bc{len(TOUT)}', cap, .3, 0), (x, y + h - .006, z), 28)
    if et: tour([(r * 1.012, 0), (r * 1.012, h * .30)], laque(f'be{len(TOUT)}', et, .5, 0), (x, y + h * .18, z), 32)
def pot(x, y, z, r, h, c, cap, et=None):
    tour([(0, 0), (r * .95, 0), (r, .006), (r, h), (0, h)], laque(f'pt{len(TOUT)}', c, .15, 0), (x, y, z), 32); tour([(0, 0), (r * 1.04, 0), (r * 1.04, .016), (0, .016)], laque(f'pc{len(TOUT)}', cap, .3, 0), (x, y + h, z), 32)
    if et: tour([(r * 1.01, 0), (r * 1.01, h * .5)], laque(f'pe{len(TOUT)}', et, .5, 0), (x, y + h * .2, z), 32)
y1, y2, y3, y4 = .426, .746, 1.066, 1.386
bout(FX - .22, y4, FZ + .08, .040, .26, '#f0eee6', '#2a5aa0', .4, '#2a5aa0'); bout(FX - .13, y4, FZ + .02, .040, .26, '#f0eee6', '#2a5aa0', .4, '#2a5aa0'); bout(FX + .22, y4, FZ + .06, .038, .27, '#c86a1a', '#e08a2a', .12, '#f0e6d0'); boite(.20, .07, .15, laque('oeufs', '#b9a988', .9, .2), (FX + .04, y4 + .036, FZ + .06), b=.01)
for i in range(3):
    for j in range(2): boule(.022, laque(f'oeuf{i}{j}', '#d8a67c', .5, .1), (FX - .02 + i * .06, y4 + .080, FZ + .03 + j * .06), (1, 1.2, 1), 20)
mar = laque('marmite', '#b2351f', .18, .05); tour([(0, 0), (.115, 0), (.13, .02), (.13, .125), (.134, .13), (0, .13)], mar, (FX - .13, y3, FZ + .02), 48); tour([(.134, 0), (.11, .025), (.02, .045), (.014, .055), (.024, .065), (.02, .08), (0, .082)], mar, (FX - .13, y3 + .13, FZ + .02), 48); pot(FX + .10, y3, FZ + .10, .040, .10, '#6a1a1e', '#e8e0d0', '#f0e6d0'); pot(FX + .20, y3, FZ + .04, .044, .12, '#8a9a3a', '#c9a23a', '#f0e6d0'); pot(FX + .12, y3, FZ - .06, .044, .13, '#d89a2a', '#3a3a3a')
pl_ = laque('platoreil', '#e8e2d4', .15, 0); tour([(0, 0), (.13, 0), (.155, .02), (.158, .026), (.12, .012), (0, .010)], pl_, (FX + .08, y2, FZ + .04), 48)
gat = Mat('gateau', '#c98a42', .6); gat.c = gat.mix(gat.bruit(60, 5), '#a5622a', '#e0ae66'); gat = gat.fin()
for k in range(9): an = k * .7; q = .085 if k < 6 else .03; boite(.055, .035, .04, gat, (FX + .08 + q * math.cos(an), y2 + .028 + .03 * (k >= 6), FZ + .04 + q * math.sin(an)), (0, an, 0), b=.010)
boite(.13, .09, .19, laque('beurre', '#d8b23a', .35, .05), (FX - .20, y2 + .046, FZ + .04), (0, .1, 0), b=.008); boite(.12, .06, .17, laque('fromage', '#c23a2a', .4, .05), (FX - .19, y2 + .121, FZ + .03), (0, -.12, 0), b=.008)
for k in range(5): boule(.040, laque(f'tom{k}', ['#b9281a', '#c93a1e'][k % 2], .16, .05), (FX - .20 + k * .085, y1 + .038, FZ + .09 - .06 * (k % 2)), (1, .9, 1), 28)
boule(.075, laque('salade', '#5d8a35', .6, .4, 40), (FX + .17, y1 + .07, FZ - .03), (1, .9, 1), 32); boule(.055, laque('citron', '#d8b82a', .4, .1), (FX - .05, y1 + .045, FZ - .07), (1.2, .85, .85), 28)
boite(.10, .05, .03, emi('ampoule', '#fff0d0', 9), (FX, FH - .045, FZ + .12), b=.006)
groupe('frigo', a, 2048)
# la porte : charnière à gauche, en (FX - FL/2, 0, FZ + FP/2). Construite fermée ; on en fait deux exemplaires cuits à leur place
def porte(ang):
    a0 = compte(); x0 = FX - FL / 2; z0 = FZ + FP / 2 + .004; boite(FL, FH - .05, .055, creme, (FX, FH / 2 + .075, z0 + .032), b=.018, seg=4); boite(FL - .09, FH - .15, .02, inte, (FX, FH / 2 + .075, z0 - .004), b=.008); cable([(FX + FL / 2 - .06, .98, z0 + .06), (FX + FL / 2 - .06, 1.0, z0 + .10), (FX + FL / 2 - .06, 1.34, z0 + .10), (FX + FL / 2 - .06, 1.36, z0 + .06)], .012, inox, 40)
    im = texte(620, 800, '#f4e6a8', [('APRÈS 20 H', 150, '#a81c28', 84), ('C’EST FERMÉ', 262, '#a81c28', 80), ('MÊME POUR TOI', 440, '#2a2a3a', 66), ('SURTOUT TOI', 540, '#2a2a3a', 72), ('Maman', 690, '#2a2a3a', 58)]); boite(.19, .245, .002, Mat('mot%d' % len(TOUT), rug=.9).__class__.fin((lambda m: (setattr(m, 'c', m.image(im)), m)[1])(Mat('mot_%d' % len(TOUT), rug=.9))), (FX - .04, 1.42, z0 + .0615), (0, 0, .05), b=0)
    for x, y, c in [(FX - .04, 1.53, '#b5281e'), (FX - .20, 1.20, '#2a6a9a'), (FX + .02, 1.12, '#3a8a4a'), (FX - .14, 1.05, '#d8a02a')]: tour([(0, 0), (.016, 0), (.013, .010), (0, .011)], laque(f'aim{len(TOUT)}', c, .3, 0), (x, y, z0 + .060), 24, (PI / 2, 0, 0))
    ds = texte(500, 400, '#f7f4ea', []); d = ImageDraw.Draw(ds); d.ellipse([60, 40, 150, 130], fill='#f0b429'); d.rectangle([260, 170, 430, 330], fill='#c9553a'); d.polygon([(240, 175), (345, 80), (450, 175)], fill='#4a6a9a'); d.line([(130, 330), (130, 210)], fill='#333', width=8); d.ellipse([95, 140, 165, 210], outline='#333', width=8); d.line([(80, 250), (180, 250)], fill='#333', width=8); d.line([(20, 335), (480, 335)], fill='#4a8a3a', width=12); boite(.16, .128, .002, (lambda m: (setattr(m, 'c', m.image(ds)), m.fin())[1])(Mat('dess%d' % len(TOUT), rug=.9)), (FX - .15, 1.13, z0 + .0615), (0, 0, -.06), b=0)
    for y in (.36, .72, 1.10):
        boite(FL - .14, .07, .075, laque(f'bal{len(TOUT)}', '#d6e4e4', .12, 0), (FX, y, z0 - .050), b=.008)
        for k in range(5):
            if (k + round(y * 10)) % 4 == 3: continue
            x = FX - .22 + k * .11; bout(x, y + .02, z0 - .050, .029, .20 + .02 * (k % 2), ['#ece8de', '#d8542a', '#e0a02a', '#ece8de', '#e8b84a'][k], ['#2a5aa0', '#1a1a1a', '#3a7a3a', '#c8a02a', '#b5281e'][k], .2, ['#c23a2a', '#f0e6d0', '#f0e6d0', '#f0e6d0', '#3a6aa0'][k])
    N = [o for o in D.objects if o not in a0]; Mx = Matrix.Translation(Vector(T((x0, 0, z0)))) @ Matrix.Rotation(-ang, 4, 'Z') @ Matrix.Translation(-Vector(T((x0, 0, z0))))
    for o in N:
        if o.parent is None: o.matrix_world = Mx @ o.matrix_world
    return a0
a = porte(0.); groupe('porteF', a, 1024, etats=['soir']); a = porte(1.85); groupe('porteO', a, 1024, etats=['frigo'])
# ---------------- coin télé (à droite de la fenêtre) : meuble, cadres, plante
TX = 2.28; a = compte(); boite(1.55, .05, .42, noyer, (TX, .52, Z0 + .25), b=.008); boite(1.55, .04, .42, noyer, (TX, .16, Z0 + .25), b=.006); boite(1.49, .34, .02, noyer, (TX, .34, Z0 + .06), b=.003)
for x in (-.76, 0, .76): boite(.03, .36, .40, noyerY, (TX + x, .34, Z0 + .25), b=.005)
for x in (-.70, .70):
    for z in (.10, .40): tour([(0, 0), (.013, 0), (.020, .14), (0, .14)], laiton, (TX + x, 0, Z0 + z), 20)
boite(.71, .30, .018, noyer, (TX + .38, .34, Z0 + .45), b=.005); boule(.012, laiton, (TX + .10, .34, Z0 + .468)); boite(.34, .05, .24, noir, (TX - .40, .21, Z0 + .27), b=.012); boite(.08, .006, .004, emi('led', '#3a9aff', 3), (TX - .48, .212, Z0 + .392), b=0)
for k in range(6): boite(.022 + .006 * (k % 3), .19 - .02 * (k % 2), .14, laque(f'liv{k}', ['#8a2a24', '#2a4a6a', '#c0923a', '#3a5a3a', '#5a2a4a', '#d8ccb0'][k], .7, .2), (TX - .20 + k * .032, .275 - .01 * (k % 2), Z0 + .30), b=.003)
def cadre(x, y, l, h, im, m, z=Z0 + .012, rot=0): boite(l, h, .022, m, (x, y, z), (0, rot, 0), b=.006); d_ = .0115; mm = Mat(f'cad{len(TOUT)}', rug=.25); mm.c = mm.image(im); mm = mm.fin(); nx, nz = math.sin(rot), math.cos(rot); plan(l - .06, h - .06, mm, (x + nx * (d_ + .001), y, z + nz * (d_ + .001)), (0, rot, 0))
def portrait(): im = Image.new('RGB', (600, 760), '#c9b48c'); d = ImageDraw.Draw(im); [d.ellipse([300 - r, 330 - r, 300 + r, 330 + r], fill=(201 + (330 - r) // 12, 180 + (330 - r) // 12, 140 + (330 - r) // 10)) for r in range(330, 0, -6)]; d.pieslice([90, 500, 510, 1040], 180, 360, fill='#5a2a34'); d.rectangle([262, 400, 338, 530], fill='#a8744e'); d.ellipse([205, 200, 395, 450], fill='#b98058'); d.pieslice([175, 150, 425, 430], 180, 360, fill='#2a6a70'); d.ellipse([185, 210, 230, 420], fill='#2a6a70'); d.ellipse([370, 210, 415, 420], fill='#2a6a70'); d.arc([240, 300, 285, 335], 200, 340, fill='#2a1810', width=7); d.arc([315, 300, 360, 335], 200, 340, fill='#2a1810', width=7); d.arc([265, 360, 335, 405], 20, 160, fill='#8a2a2a', width=8); return im.filter(ImageFilter.GaussianBlur(2.2))
def desert():
    im = Image.new('RGB', (900, 620)); d = ImageDraw.Draw(im); [d.line([(0, y), (900, y)], fill=(int(60 + 180 * y / 620), int(70 + 90 * y / 620), int(120 - 30 * y / 620))) for y in range(620)]; d.ellipse([600, 250, 700, 350], fill='#ffe0a0')
    for y0, c, p in [(380, '#b5683a', 0), (440, '#9a4e2a', 2), (510, '#6e3420', 4)]: d.polygon([(0, 620)] + [(x, y0 + 45 * math.sin(x * .008 + p) + 14 * math.sin(x * .021 + p)) for x in range(0, 901, 10)] + [(900, 620)], fill=c)
    return im.filter(ImageFilter.GaussianBlur(1.5))
cadre(TX - .42, 1.88, .30, .38, portrait(), laiton); cadre(TX + .10, 1.94, .52, .38, desert(), noyer); 
tour([(0, 0), (.09, 0), (.12, .10), (.125, .22), (.115, .235), (.105, .22), (0, .20)], terre, (X - .22, 0, Z0 + .95), 48)
for k in range(17):
    an, hh, rr = k * 2.4, .55 + .5 * R.random(), .16 + .14 * R.random(); bx, bz = X - .22, Z0 + .95; ca, sa = math.cos(an), math.sin(an); ca *= .75
    cable([(bx, .2, bz), (bx + ca * rr * .4, .2 + hh * .6, bz + sa * rr * .4), (bx + ca * rr, .2 + hh, bz + sa * rr)], .004, plante, 14, 8); surf(lambda u, v: ((v * .26 + 0) * ca * .8 - sa * (u - .5) * .15 * math.sin(PI * min(1, v * 1.02)) ** .7, .02 + .10 * v - .30 * v * v + .02 * abs(u - .5), (v * .26) * sa * .8 + ca * (u - .5) * .15 * math.sin(PI * min(1, v * 1.02)) ** .7), 6, 14, plante, pos=(bx + ca * rr, .2 + hh, bz + sa * rr), ep=.0015)
groupe('cointele', a, 2048)
# ---------------- banquettes du salon (mur de droite), table basse, tapis, lampe
a = compte(); SX = X - .40; Lz = 2.7; zc = 1.55
boite(.76, .20, Lz, noyer, (SX, .14, zc), b=.012); boite(.76, .17, Lz - .02, bord, (SX - .01, .33, zc), b=.050, seg=6)
for k in range(5):
    z = zc - Lz / 2 + .27 + k * .54; coussin(.52, .42, .20, bordC if k % 2 else bord, (X - .13, .60, z), (0, -PI / 2, 0)); 
for k, z in enumerate((zc - 1.02, zc + .05, zc + 1.05)): coussin(.36, .36, .16, bordO, (X - .30, .57, z), (-.15, -PI / 2 + .25 * (k - 1), 0))
cadre(X - .012, 1.62, .74, .52, desert(), laiton, zc, -PI / 2)
groupe('banquette', a, 4096)
a = compte(); surf(lambda u, v: ((u - .5) * 2.1, .012 + .004 * math.sin(u * 11) * math.sin(v * 8), (.5 - v) * 1.45), 90, 60, tap, pos=(1.05, 0, 1.05), rot=(0, .06, 0), ep=.012)
for i in range(120):
    for sg in (-1, 1): z = (i / 119 - .5) * 1.42; cable([(1.05 + sg * 1.05, .012, 1.05 + z), (1.05 + sg * 1.075, .010, 1.05 + z + .004 * R.random()), (1.05 + sg * 1.10, .003, 1.05 + z + .012 * (R.random() - .5))], .0028, voile, 4, 5)
groupe('tapis', a, 2048)
a = compte(); tx, tz = 1.95, 1.35; tour([(0, 0), (.36, 0), (.385, .02), (.392, .032), (.385, .032), (.36, .012), (0, .010)], laiton, (tx, .40, tz), 90)
for k in range(6): an = k * PI / 3; cable([(tx + .30 * math.cos(an), .40, tz + .30 * math.sin(an)), (tx + .16 * math.cos(an + .5), .20, tz + .16 * math.sin(an + .5)), (tx + .29 * math.cos(an + 1), .0, tz + .29 * math.sin(an + 1))], .014, noyerY, 20)
tour([(0, 0), (.045, 0), (.05, .006), (.075, .04), (.078, .075), (.05, .115), (.036, .13), (.038, .135), (.03, .15), (.008, .165), (.008, .175), (.014, .18), (.010, .195), (0, .198)], inox, (tx - .02, .412, tz - .06), 60); cable([(tx + .05, .465, tz - .06), (tx + .10, .49, tz - .06), (tx + .125, .55, tz - .06), (tx + .15, .565, tz - .06)], .010, inox, 24, ray=lambda v: 1.4 - .7 * v); cable([(tx - .06, .53, tz - .06), (tx - .13, .545, tz - .06), (tx - .14, .49, tz - .06), (tx - .09, .455, tz - .06)], .007, inox, 30)
for k in range(4): an = .5 + k * .62; tour([(0, 0), (.021, 0), (.022, .004), (.026, .07), (.024, .07), (.021, .010), (0, .008)], laque(f'ver{k}', ['#3a7a5a', '#7a2a3a', '#2a4a7a', '#8a6a2a'][k], .08, 0), (tx + .22 * math.cos(an), .412, tz + .22 * math.sin(an)), 32); tour([(.0265, 0), (.0275, .008)], laiton, (tx + .22 * math.cos(an), .455, tz + .22 * math.sin(an)), 32)
# lampadaire + suspension
lx, lz = X - .28, -.28 + .1; tour([(0, 0), (.15, 0), (.15, .012), (.03, .03), (.012, .05), (.012, 1.45), (0, 1.45)], laiton, (lx, 0, lz), 40); aba = Mat('abat', '#d8b888', .9, 0, '#ff9c48', 1.7); aba.h = aba.bruit(120, 3); aba.hd = .001; tour([(.20, 0), (.13, .28)], aba.fin(), (lx, 1.36, lz), 56)
groupe('salon', a, 2048)
a = compte(); cable([(0, H, .4), (0, H - .2, .4), (0, H - .42, .4)], .006, noir, 8); sus = metal('susp', '#c49648', .3)
def aj(u, v): r = .17 * math.sin(PI * (.12 + .80 * v)) ** .8; return (r * math.cos(u * 2 * PI), -.15 + .30 * v, .4 * 0 + r * math.sin(u * 2 * PI))
g_ = surf(aj, 40, 18, sus, fu=True, pos=(0, H - .56, .4)); bm = bmesh.new(); bm.from_mesh(g_.data); bm.faces.ensure_lookup_table(); tr = [f for i, f in enumerate(bm.faces) if 2 < i // 40 < 15 and ((i % 40) + (i // 40) * 2) % 4 in (0, 1) and (i // 40) % 3 != 2]; bmesh.ops.delete(bm, geom=tr, context='FACES'); bm.to_mesh(g_.data); bm.free(); modif(g_, 'SOLIDIFY', thickness=.004); boule(.05, emi('bulbe', '#ffc27a', 8), (0, H - .56, .4), n=24); tour([(0, 0), (.05, 0), (.06, .03), (0, .03)], sus, (0, H - .03, .4))
# interrupteur, prise, horloge à 3 h
boite(.08, .08, .012, blanc, (-.30, 1.10, Z0 + .006), b=.004); boite(.035, .055, .010, blanc, (-.30, 1.10, Z0 + .014), (.08, 0, 0), b=.003); boite(.08, .08, .012, blanc, (1.42, .30, Z0 + .006), b=.004)
ho = Image.new('RGB', (800, 800), '#f2ead6'); d = ImageDraw.Draw(ho)
for k in range(60): q = k * PI / 30; r0 = 330 if k % 5 else 300; d.line([(400 + r0 * math.sin(q), 400 - r0 * math.cos(q)), (400 + 355 * math.sin(q), 400 - 355 * math.cos(q))], fill='#2a2420', width=6 if k % 5 else 14)
for k in range(1, 13): q = k * PI / 6; d.text((400 + 245 * math.sin(q), 400 - 245 * math.cos(q)), str(k), font=police('Montserrat-800-normal.ttf', 74), fill='#2a2420', anchor='mm')
d.line([(400, 400), (585, 400)], fill='#1a1614', width=26); d.line([(400, 400), (400, 120)], fill='#1a1614', width=17); d.line([(400, 400), (270, 610)], fill='#b5281e', width=7); d.ellipse([376, 376, 424, 424], fill='#1a1614')
hm = Mat('horl', rug=.2); hm.c = hm.image(ho); tour([(.0, 0), (.155, 0), (.165, .015), (.155, .035), (.14, .028)], noyerY, (-.29, 1.86, Z0 + .002), 64, (PI / 2, 0, 0)); plan(.29, .29, hm.fin(), (-.29, 1.86, Z0 + .026), (0, 0, 0))
groupe('divers', a, 1024)
# ---------------- la télé (objet mobile), écran éclaté
a = compte(); boite(1.16, .67, .035, noir, (TX, .985, Z0 + .22), b=.010); boite(.40, .06, .05, noir, (TX, .93, Z0 + .195), b=.01); boite(.05, .10, .03, noir, (TX, .61, Z0 + .22), b=.006); boite(.44, .016, .22, noir, (TX, .554, Z0 + .24), b=.006)
q = random.Random(7); W_, H_ = 1600, 900; ec = Image.new('RGB', (W_, H_), '#060709'); d = ImageDraw.Draw(ec); px, py = 930, 380
for k in range(24): x = q.random() * W_; w_ = q.choice([2, 3, 5, 9, 26]); d.rectangle([x, 0, x + w_, H_], fill=q.choice(['#12506a', '#7a1a4a', '#6a6a1e', '#1a6a4a', '#2a3a8a', '#0a0c10']))
d.polygon([(0, 640), (520, 560), (700, 900), (0, 900)], fill='#030304'); d.polygon([(1600, 0), (1600, 250), (1290, 190), (1200, 0)], fill='#0a1a2a')
for k in range(30):
    an = k * 2 * PI / 30 + q.random() * .15; x, y = px, py; P_ = [(x, y)]
    for i in range(9): an += (q.random() - .5) * .42; l = 30 + q.random() * 110; x += math.cos(an) * l; y += math.sin(an) * l; P_.append((x, y))
    d.line(P_, fill='#cfd8e0' if k % 3 else '#8a98a6', width=q.choice([2, 2, 3, 4]))
for r in (40, 85, 150, 240, 360): d.line([(px + r * (.75 + .5 * q.random()) * math.cos(i * PI / 13), py + r * (.75 + .5 * q.random()) * math.sin(i * PI / 13)) for i in range(27)], fill='#9aa6b2', width=2)
d.polygon([(px + math.cos(i * .52) * (26 + 22 * q.random()), py + math.sin(i * .52) * (26 + 22 * q.random())) for i in range(12)], fill='#e8eef2')
em = Mat('ecran', rug=.10); ti = em.image(ec); em.c = ti; em.e = ti; em.ei = .35; plan(1.12, .63, em.fin(), (TX, .985, Z0 + .2382), (0, 0, 0)); groupe('tele', a, 1024)
# ---------------- ville dehors
a = compte(); vm = Mat('ville', '#000000', 1, 0, '#ffffff', 1.); vm.e = vm.image(ville()); plan(9, 9, vm.fin(), (.8, 2.6, Z0 - 6), (0, 0, 0)); groupe('ville', a, 2048, uv='plan', etats=[])
# ---------------- lumières : deux ambiances
s.world.node_tree.nodes['Background'].inputs[0].default_value = (.02, .03, .08, 1); s.world.node_tree.nodes['Background'].inputs[1].default_value = .5
LUM = {'soir': [lampe('POINT', (0, H - .56, .4), '#ffca94', 105, .05), lampe('AREA', (0, H - .80, .4), '#ffd0a0', 85, vers=(0, 0, .4), taille=(.3, .3)), lampe('POINT', (lx, 1.30, lz), '#ffa45c', 34, .06), lampe('POINT', (lx, 1.75, lz), '#ffa45c', 22, .06), lampe('AREA', (xh, 1.55, Z0 + .24), '#ffd09a', 7, vers=(xh, .9, Z0 + .28), taille=(.3, .08)), lampe('SUN', (-2, 4.6, -9), '#8fb0ff', 1.2, .02, vers=(1.2, 0, .6)), lampe('AREA', (.48, 1.65, Z0 - .3), '#7a98ff', 14, vers=(.6, .9, 2), taille=(1.2, 1.35))],
       'frigo': [lampe('AREA', (FX, FH - .06, FZ + .12), '#fff0d8', 6, vers=(FX, 0, FZ + .16), taille=(.4, .2)), lampe('AREA', (FX, 1.0, FZ + .10), '#ffeccb', 15, vers=(FX + .45, .75, 2), taille=(.5, 1.5)), lampe('SUN', (-2, 4.6, -9), '#8fb0ff', 2.0, .02, vers=(1.2, 0, .6)), lampe('AREA', (.48, 1.65, Z0 - .3), '#6a8cff', 34, vers=(.4, .8, 2), taille=(1.2, 1.35)), lampe('POINT', (1.9, 1.9, 2.4), '#5a78ff', 5, .5)]}
from cuisson import tout; tout('maison', LUM, {'soir': ['porteO'], 'frigo': ['porteF']}, ['abat', 'bulbe', 'spot'], 'frigo')
