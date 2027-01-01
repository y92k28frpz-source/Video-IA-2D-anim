# LE PALAIS DES MIROIRS : salle d'or et de marbre noir ; les glaces sont posées par la scène juste derrière les arcs. x ±5 ; z -7,5 … 5 ; haut 6,6. Échelle des personnages.
import sys; ICI_ = __file__.rsplit('/', 1)[0]; sys.path.insert(0, ICI_); from commun import *
s = neuf(); R = random.Random(21); X, Z0, Z1, H = 5., -7.5, 5., 6.6; B = 2.5; Hm = 4.7
_m = open(ICI_ + '/maison.py').read(); exec('def laque(' + _m.split('def laque(')[1].split('sauge = ')[0]); exec('def emi(' + _m.split('def emi(')[1].split('\n')[0])
def plan(l, h, m, pos, rot, n=1): return surf(lambda u, v: ((u - .5) * l, (v - .5) * h, 0), n, n, m, pos=pos, rot=rot)
orV = metal('orV', '#d09a3c', .26); orP = metal('orP', '#a8741f', .36); crist = laque('cristal', '#e8f0ff', .06, .0)
# marbre noir veiné d'or ; sol : grande étoile incrustée
def marbre(nom, a, b, v, rug=.12, e=1.): m = Mat(nom, rug=rug); w = m.bruit(1.1 * e, 8, .62, dis=1.6); f = m.op('ABSOLUTE', m.op('SUBTRACT', w, .5)); q = m.op('SUBTRACT', 1, m.op('MULTIPLY', f, 70, cl=True), cl=True); w2 = m.bruit(3.1 * e, 7, .6, dis=1.2); q2 = m.op('SUBTRACT', 1, m.op('MULTIPLY', m.op('ABSOLUTE', m.op('SUBTRACT', w2, .52)), 60, cl=True), cl=True); m.c = m.mix(m.op('MULTIPLY', q2, .22), m.mix(m.op('MULTIPLY', q, .6), m.mix(m.bruit(2 * e, 5), a, b), v), v); m.r = m.op('MULTIPLY_ADD', m.bruit(8, 5), .10, rug - .04); return m
noirM = marbre('noirM', '#0b0b12', '#1a1826', '#b08a4a').fin(); blancM = marbre('blancM', '#cfc8d8', '#a89fb8', '#6a5a78', .16, 1.4).fin(); vertM = marbre('vertM', '#0c3a3a', '#145a58', '#c8a050', .14, 1.6).fin()
def etoiles():
    n = 4096; L, P = 2 * X, Z1 - Z0; im = Image.new('L', (n, int(n * P / L)), 0); d = ImageDraw.Draw(im); px = lambda x, z: ((x + X) / L * n, (z - Z0) / P * im.height); k = n / L
    def et(x, z, r, q, m, a, c): d.polygon([(px(x, z)[0] + math.cos(a + i * PI / m) * r * k * (q if i % 2 else 1), px(x, z)[1] + math.sin(a + i * PI / m) * r * k * (q if i % 2 else 1)) for i in range(2 * m)], fill=c)
    for x0 in range(-4, 5):
        for z0 in range(-6, 5): x, z = x0 * 1.25, -1.25 + z0 * 1.25; ( math.hypot(x, z + 1.25) > 2.6) and (et(x, z, .34, .765, 8, PI / 8, 130), et(x, z, .315, .765, 8, PI / 8, 0), et(x, z, .20, .5, 8, 0, 255), et(x, z, .10, .6, 8, 0, 130))
    for r, q, m, a, c in [(2.45, .96, 48, 0, 130), (2.38, .96, 48, 0, 0), (2.28, .62, 16, 0, 255), (2.16, .60, 16, 0, 0), (1.95, .765, 8, PI / 8, 130), (1.86, .765, 8, PI / 8, 0), (1.55, .55, 8, 0, 255), (1.42, .52, 8, 0, 130), (1.20, .5, 8, 0, 0), (.80, .765, 8, PI / 8, 130), (.70, .765, 8, PI / 8, 255), (.45, .5, 8, 0, 0)]: et(0, -1.25, r, q, m, a, c)
    for e, c in [(.20, 130), (.235, 0), (.29, 255), (.31, 0)]: a, b = px(-X + e, Z0 + e), px(X - e, Z1 - e); d.rectangle([*a, *b], outline=c, width=int(.03 * k))
    return im.convert('RGB').transpose(Image.FLIP_TOP_BOTTOM) if 0 else im.convert('RGB')
sol = marbre('solM', '#08080e', '#14121e', '#7a6238', .08, .7); et = sol.image(etoiles()); bw = sol.n('ShaderNodeRGBToBW'); sol.l(et, bw.inputs[0]); o_ = sol.op('GREATER_THAN', bw.outputs[0], .12); bl = sol.op('GREATER_THAN', bw.outputs[0], .7); sol.c = sol.mix(bl, sol.mix(o_, sol.c, sol.mix(sol.bruit(30, 4), '#c8933a', '#8a5f1e')), sol.mix(sol.bruit(6, 6), '#d8d0e0', '#9a90aa')); sol.me = sol.op('MULTIPLY', sol.op('SUBTRACT', o_, bl), .9); sol = sol.fin()
a = compte(); plan(2 * X, Z1 - Z0, sol, (0, 0, (Z0 + Z1) / 2), (-PI / 2, 0, 0)); groupe('sol', a, 4096, uv='plan')
# ---------------- une travée : arc polylobé, glace en retrait, colonnettes, écoinçons sculptés
def ecoin():
    n = 1024; im = Image.new('L', (n, n), 60); d = ImageDraw.Draw(im)
    for j in range(7):
        for i in range(7):
            x, y = (i + .5) * n / 7, (j + .5) * n / 7
            for r, c in [(74, 255), (62, 60), (50, 200), (38, 60), (20, 255)]: d.polygon([(x + math.cos(PI / 8 + t * PI / 8) * r * (.765 if t % 2 else 1), y + math.sin(PI / 8 + t * PI / 8) * r * (.765 if t % 2 else 1)) for t in range(16)], fill=c)
            for dx_, dy in [(1, 0), (0, 1)]: d.line([(x + dx_ * 60, y + dy * 60), (x + dx_ * 90, y + dy * 90)], fill=255, width=12)
    return im.filter(ImageFilter.GaussianBlur(1.5)).convert('RGB')
sc = Mat('sculpte', rug=.4); i_ = sc.image(ecoin(), rep=(1, 1.88)); b_ = sc.n('ShaderNodeRGBToBW'); sc.l(i_, b_.inputs[0]); v_ = b_.outputs[0]; sc.c = sc.mix(v_, '#3a2208', '#d8a648'); sc.me = sc.v(.85); sc.r = sc.op('MULTIPLY_ADD', v_, -.25, .55); sc.h = v_; sc.hd = .012; sc = sc.fin()
AW, SP, AH = .98, 2.55, 3.75
def arc(v, e=0):
    if v < .28: return (-AW - e, .30 + (SP - .30) * v / .28)
    if v > .72: return (AW + e, .30 + (SP - .30) * (1 - v) / .28)
    t = (v - .28) / .44; an = PI * (1 - t); lob = abs(math.sin(an * 4.5)); pointe = math.exp(-((t - .5) / .09) ** 2); r = (AW + e) * (.93 + .10 * lob) * (1 + .05 * pointe) if .02 < t < .98 else AW + e; return (math.cos(an) * r, SP + math.sin(an) * r * (AH - SP) / AW)
def rect(v):
    x, y = arc(v)
    if v < .28 or v > .72: return (math.copysign(B / 2, x), y)
    t = (v - .28) / .44; an = PI * (1 - t); c, q = math.cos(an), math.sin(an); k = min((B / 2) / max(abs(c), 1e-6), (Hm - SP) / max(q, 1e-6)); return (c * k, SP + q * k)
def travee(pos, ry):
    c, q = math.cos(ry), math.sin(ry); W = lambda p: (pos[0] + p[0] * c + p[2] * q, p[1], pos[2] - p[0] * q + p[2] * c); N = 200
    o = surf(lambda u, v: W((*[arc(u)[k] * (1 - v) + rect(u)[k] * v for k in (0, 1)], .16)), N, 6, sc); L_ = o.data.uv_layers['UVMap'].data
    for l in o.data.loops: w = o.matrix_world @ o.data.vertices[l.vertex_index].co; x_, z_ = w.x - pos[0], -w.y - pos[2]; L_[l.index].uv = ((x_ * c - z_ * q) / B + .5, w.z / Hm)
    surf(lambda u, v: W((*arc(u), .16 - .17 * v)), N, 3, orP)
    for e, r, z in [(.035, .030, .175), (.095, .014, .172), (.0, .012, .10)]: cable([W((*arc(i / 90, e), z)) for i in range(91)], r, orV, 220, 10)
    for i in range(30): v = .28 + .44 * (i + .5) / 30; x, y = arc(v, .066); boule(.014, orV, W((x, y, .185)), n=10)
    boite(B, .30, .22, noirM, W((0, .15, .09)), (0, ry, 0), .012); boite(B, .035, .25, orV, W((0, .315, .09)), (0, ry, 0), .010)
def colonne(pos, ry, coin=False):
    c, q = math.cos(ry), math.sin(ry); W = lambda p: (pos[0] + p[0] * c + p[2] * q, p[1], pos[2] - p[0] * q + p[2] * c)
    for dx_ in (-.135, .135): 
        p = W((dx_, 0, .30)); tour([(0, 0), (.13, 0), (.13, .10), (.11, .12), (.115, .17), (.095, .20), (.085, .24)], orV, (p[0], .30, p[2]), 32); tour([(.078, .52), (.082, 1.2), (.078, 2.30)], vertM if dx_ > 0 else blancM, (p[0], 0, p[2]), 32); tour([(.078, 0), (.09, .02), (.082, .05), (.10, .12), (.13, .22), (.15, .26), (.15, .32), (0, .32)], orV, (p[0], 2.28, p[2]), 32)
        for k in range(8): an = k * PI / 4; cable([(p[0] + .085 * math.cos(an), 2.34, p[2] + .085 * math.sin(an)), (p[0] + .12 * math.cos(an), 2.45, p[2] + .12 * math.sin(an)), (p[0] + .155 * math.cos(an), 2.50, p[2] + .155 * math.sin(an)), (p[0] + .15 * math.cos(an), 2.46, p[2] + .15 * math.sin(an))], .014, orV, 12, 8)
    boite(.62, .30, .46, noirM, W((0, .15, .24)), (0, ry, 0), .016); boite(.64, .035, .48, orV, W((0, .315, .24)), (0, ry, 0), .010); boite(.60, .07, .36, orV, W((0, 2.63, .28)), (0, ry, 0), .014); boite(.40, Hm - 2.66, .20, noirM, W((0, (Hm + 2.66) / 2, .24)), (0, ry, 0), .018)
    for y in (3.1, 3.7, 4.3): boite(.22, .22, .02, orV, W((0, y, .345)), (0, ry, PI / 4), .006); boule(.045, orV, W((0, y, .355)), (1, 1, .5), 16)
MURS = [((0, Z0), 0, 4), ((-X, (Z0 + Z1) / 2), PI / 2, 5), ((X, (Z0 + Z1) / 2), -PI / 2, 5), ((0, Z1), PI, 4)]
for k, ((cx, cz), ry, n) in enumerate(MURS):
    a = compte(); c, q = math.cos(ry), math.sin(ry)
    for i in range(n): x = (i - (n - 1) / 2) * B; travee((cx + x * c, 0, cz - x * q), ry)
    for i in range(1, n): x = (i - n / 2) * B; colonne((cx + x * c, 0, cz - x * q), ry)
    groupe(f'arcs{k}', a, 4096 if k < 3 else 2048)
a = compte()
for x in (-X, X):
    for z in (Z0, Z1): boite(.5, Hm, .5, noirM, (x, Hm / 2, z), b=.03); [boite(.56, .06, .56, orV, (x, y, z), b=.014) for y in (.32, 2.63, 4.6)]
# frise, corniche, cintre du plafond
fr = Mat('frise', rug=.14)
def frise():
    im = Image.new('RGB', (2048, 256), '#0d2f3a'); d = ImageDraw.Draw(im)
    for i in range(8):
        x = (i + .5) * 256
        for r, c, m in [(116, '#d8a648', 8), (106, '#123f4c', 8), (84, '#e8dcc8', 8), (72, '#7a1f4a', 8), (44, '#d8a648', 8), (34, '#0d2f3a', 8), (18, '#e8dcc8', 8)]: d.polygon([(x + math.cos(PI / 8 + t * PI / m) * r * (.765 if t % 2 else 1), 128 + math.sin(PI / 8 + t * PI / m) * r * (.765 if t % 2 else 1)) for t in range(2 * m)], fill=c)
        d.polygon([(i * 256, 60), (i * 256 + 44, 128), (i * 256, 196), (i * 256 - 44, 128)], fill='#d8a648'); d.polygon([(i * 256, 82), (i * 256 + 30, 128), (i * 256, 174), (i * 256 - 30, 128)], fill='#7a1f4a')
    return im
fr.c = fr.image(frise(), rep=(4, 1)); fr = fr.fin()
for (cx, cz), ry, n in MURS:
    c, q = math.cos(ry), math.sin(ry); W = lambda p: (cx + p[0] * c + p[2] * q, p[1], cz - p[0] * q + p[2] * c); l = n * B
    plan(l, .62, fr, W((0, Hm + .40, .14)), (0, ry, 0)); boite(l, .10, .34, orV, W((0, Hm + .03, .14)), (0, ry, 0), .03); boite(l, .09, .40, orV, W((0, Hm + .76, .16)), (0, ry, 0), .03); boite(l, .16, .56, orP, W((0, Hm + .90, .20)), (0, ry, 0), .05)
    for i in range(int(l / .25)): boite(.10, .12, .16, orV, W(((i + .5) * .25 - l / 2, Hm + .80, .42)), (0, ry, 0), .02)
    surf(lambda u, v: W(((u - .5) * l, Hm + .96 + .94 * math.sin(v * PI / 2), .30 + 1.1 * (1 - math.cos(v * PI / 2)))), 4, 14, noirM)
groupe('corniche', a, 2048)
# plafond : caissons dorés en étoile
a = compte()
def caiss():
    n = 2048; im = Image.new('L', (n, n), 40); d = ImageDraw.Draw(im); k = 4
    for j in range(k):
        for i in range(k):
            x, y = (i + .5) * n / k, (j + .5) * n / k; S_ = n / k
            for r, c in [(.495, 255), (.455, 40), (.40, 200), (.36, 40), (.26, 255), (.225, 90), (.12, 255)]: d.polygon([(x + math.cos(PI / 8 + t * PI / 8) * S_ * r * (.765 if t % 2 else 1), y + math.sin(PI / 8 + t * PI / 8) * S_ * r * (.765 if t % 2 else 1)) for t in range(16)], fill=c)
            d.line([(x - S_ / 2, y), (x - S_ * .40, y)], fill=255, width=20); d.line([(x + S_ / 2, y), (x + S_ * .40, y)], fill=255, width=20); d.line([(x, y - S_ / 2), (x, y - S_ * .40)], fill=255, width=20); d.line([(x, y + S_ / 2), (x, y + S_ * .40)], fill=255, width=20)
    return im.filter(ImageFilter.GaussianBlur(2)).convert('RGB')
ca = Mat('caisson', rug=.4); i_ = ca.image(caiss(), rep=(1.6, 2)); b_ = ca.n('ShaderNodeRGBToBW'); ca.l(i_, b_.inputs[0]); v_ = b_.outputs[0]; ca.c = ca.mix(v_, '#12103a', '#e0ac4a'); ca.me = ca.op('MULTIPLY', v_, .9); ca.r = ca.v(.38); ca.h = v_; ca.hd = .03; ca = ca.fin(); plan(2 * X - 2.6, Z1 - Z0 - 2.6, ca, (0, H, (Z0 + Z1) / 2), (PI / 2, 0, 0)); groupe('plafond', a, 2048)
# ---------------- lustres : couronnes d'or, bougies électriques, pampilles
a = compte(); bu = emi('bulbe', '#ffd08a', 9); LU = [(0, 4.35, -3.6, 1.), (0, 4.55, 1.6, .8)]
for x, y, z, e in LU:
    cable([(x, H, z), (x, (H + y) / 2, z), (x, y + .3 * e, z)], .018, orV, 10)
    for r, dy, n in [(.95, 0, 18), (.62, .42, 12), (.30, .78, 6)]:
        r *= e; yy = y + dy * e; L_ = [(x + r * math.cos(i * PI / 24), yy, z + r * math.sin(i * PI / 24)) for i in range(49)]; cable(L_, .022 * e, orV, 120, 10); cable([(p[0], p[1] - .06 * e, p[2]) for p in L_], .010 * e, orV, 120, 8)
        for i in range(n):
            an = i * 2 * PI / n; px, pz = x + r * math.cos(an), z + r * math.sin(an); tour([(0, 0), (.034 * e, .008), (.040 * e, .03), (.012, .03), (.012, .10), (0, .10)], orV, (px, yy + .01, pz), 16); boule(.024 * e, bu, (px, yy + .145, pz), (1, 1.6, 1), 14)
            for k in range(4): boule(.016 * e, crist, (px, yy - .09 * e - k * .045 * e, pz), (1, 1.35, 1), 8)
            an += PI / n; P_ = [(x + r * math.cos(an + d_ * PI / n), yy - .07 * e - .08 * e * (1 - d_ * d_), z + r * math.sin(an + d_ * PI / n)) for d_ in (-.8, -.4, 0, .4, .8)]; [boule(.013 * e, crist, p, n=8) for p in P_]
        for i in range(6): an = i * PI / 3; cable([(x + r * math.cos(an), yy, z + r * math.sin(an)), (x + r * .6 * math.cos(an), yy + .20 * e, z + r * .6 * math.sin(an)), (x + .02 * math.cos(an), y + 1.1 * e, z + .02 * math.sin(an))], .009 * e, orV, 24, 8)
    boule(.09 * e, crist, (x, y - .30 * e, z), (1, 1.3, 1), 24); tour([(0, 0), (.05 * e, .02), (.16 * e, .16 * e), (.05 * e, .34 * e), (.03, 1.15 * e)], orV, (x, y - .2 * e, z), 32)
groupe('lustres', a, 4096)
s.world.node_tree.nodes['Background'].inputs[0].default_value = (.06, .04, .14, 1); s.world.node_tree.nodes['Background'].inputs[1].default_value = .5
L = []
for x, y, z, e in LU: L += [lampe('POINT', (x + .6 * e * math.cos(k * PI / 2 + .4), y + .22 * e, z + .6 * e * math.sin(k * PI / 2 + .4)), '#ffc27c', 95 * e, .12) for k in range(4)] + [lampe('AREA', (x, y - .5, z), '#ffd09a', 190 * e, vers=(x, 0, z), taille=(1.2, 1.2))]
L += [lampe('AREA', (sg * (X - .7), .5, z), '#8a5aff', 42, vers=(sg * X, 4.5, z), taille=(1.6, .3)) for sg in (-1, 1) for z in (-5, -1.25, 2.5)] + [lampe('AREA', (x, .5, Z0 + .7), '#6a6aff', 42, vers=(x, 4.5, Z0), taille=(1.6, .3)) for x in (-2.5, 2.5)] + [lampe('POINT', (0, 5.9, -1), '#6a4aff', 70, .6)]
from cuisson import tout; tout('miroirs', {'palais': L}, {})
