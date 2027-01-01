# LE PALIER DE LA DARONNE : couloir de l'étage, la nuit ; cage d'escalier à droite (on monte vers +z), grand miroir doré au fond. x ±1,9 ; z -4,2 … 3,4 ; haut 2,75 ; étage du bas à -2,7.
import sys; ICI_ = __file__.rsplit('/', 1)[0]; sys.path.insert(0, ICI_); from commun import *
s = neuf(); R = random.Random(8); X, Z0, Z1, H = 1.9, -4.2, 3.4, 2.75; EX, EZ = .60, -.60; BAS = -2.70
exec(open(ICI_ + '/maison.py').read().split('# ---------------- images dessinées')[1].split('# ---------------- murs et sol')[0])
exec([l for l in open(ICI_ + '/maison.py').read().split('\n') if l.startswith('def cadre(')][0].replace('z=Z0 + .012', 'z=0')); exec([l for l in open(ICI_ + '/maison.py').read().split('\n') if l.startswith('def portrait(')][0])
_m = open(ICI_ + '/maison.py').read(); exec('def desert():' + _m.split('def desert():')[1].split('cadre(TX')[0])
def plan(l, h, m, pos, rot, n=1): return surf(lambda u, v: ((u - .5) * l, (v - .5) * h, 0), n, n, m, pos=pos, rot=rot)
# parquet à chevrons et papier peint
def chevron():
    n = 2048; im = Image.new('RGB', (n, n), '#2a170c'); d = ImageDraw.Draw(im); q = random.Random(3); w, k = n / 4, 16; h = n / k
    for c in range(4):
        for j in range(-4, k + 4):
            sg = 1 if c % 2 else -1; x0, x1 = c * w, (c + 1) * w; dy = w * .5; y = j * h; t = q.choice([(122, 78, 44), (138, 90, 52), (108, 66, 36), (150, 100, 60), (128, 82, 48), (98, 60, 34)]); a, b = (y, y + dy) if sg > 0 else (y + dy, y)
            d.polygon([(x0 + 2, a + 2), (x1 - 2, b + 2), (x1 - 2, b + h - 2), (x0 + 2, a + h - 2)], fill=t)
            for g in range(9): e = h * (.08 + .1 * g); z = q.random() * .3; u0, u1 = z, min(1, z + .3 + .5 * q.random()); m = .80 + .15 * q.random(); d.line([(x0 + w * u0, a + (b - a) * u0 + e), (x0 + w * u1, a + (b - a) * u1 + e)], fill=tuple(int(v * m) for v in t), width=q.choice([2, 2, 3, 5]))
    return im
def papier():
    n = 1024; im = Image.new('RGB', (n, n), '#31565a'); d = ImageDraw.Draw(im)
    for i in range(-1, 3):
        for j in range(-1, 3):
            x, y = (i + .5 * (j % 2)) * n / 2 + n / 4, j * n / 2 + n / 4
            for r, c in [(.235, '#44706f'), (.215, '#31565a'), (.17, '#3d6868'), (.10, '#c9a25a'), (.088, '#3d6868'), (.05, '#c9a25a')]: d.polygon([(x + math.cos(t * PI / 64) * n * r * (1 + .20 * abs(math.cos(t * PI / 64 * 4)) ** .7) * .84, y + math.sin(t * PI / 64) * n * r * (1 + .20 * abs(math.cos(t * PI / 64 * 4)) ** .7) * 1.08) for t in range(128)], fill=c)
            for t in range(8): u = t * PI / 4; d.ellipse([x + math.cos(u) * 128 - 9, y + math.sin(u) * 150 - 9, x + math.cos(u) * 128 + 9, y + math.sin(u) * 150 + 9], fill='#c9a25a')
    return im
par = Mat('parquet', rug=.34); pi_ = par.image(chevron(), rep=(3.1, 6.2)); g = par.bruit(3, 7, .66); par.c = par.mix(par.op('MULTIPLY', g, .55), pi_, par.mix(1, pi_, '#8a7258', 'MULTIPLY')); par.r = par.op('MULTIPLY_ADD', g, .34, .16); bw = par.n('ShaderNodeRGBToBW'); par.l(pi_, bw.inputs[0]); par.h = par.op('ADD', par.op('MULTIPLY', par.op('GREATER_THAN', bw.outputs[0], .035), .6), par.op('MULTIPLY', g, .3)); par.hd = .0016; par = par.fin()
def pap(nom, rep): m = Mat(nom, rug=.8); i = m.image(papier(), rep=rep); g = m.bruit(1.6, 8, .68); m.c = m.mix(m.op('MULTIPLY', g, .5), i, m.mix(1, i, '#8a7a66', 'MULTIPLY')); m.h = m.op('ADD', m.op('MULTIPLY', m.bruit(210, 2), .5), m.op('MULTIPLY', m.bruit(9, 5), 1.1)); m.hd = .0011; return m.fin()
LA = .95; papL = pap('papL', (9, 2.1)); papF = pap('papF', (4.4, 2.1)); papE = pap('papE', (3.2, 2.1)); lamb = laque('lambris', '#e4dccb', .34, .10); marche = boisM('marche', '#3a1f10', '#6a4024', '#8a5a34')
# ---------------- sol : couloir + palier autour du trou de l'escalier
a = compte(); 
def dalle(x0, x1, z0, z1):
    o = plan(x1 - x0, z1 - z0, par, ((x0 + x1) / 2, 0, (z0 + z1) / 2), (-PI / 2, 0, 0)); u = o.data.uv_layers['UVMap'].data
    for p in o.data.polygons:
        for l in p.loop_indices: c = o.data.vertices[o.data.loops[l].vertex_index].co; w = o.matrix_world @ c; u[l].uv = ((w.x + X) / (2 * X), (-w.y - Z0) / (Z1 - Z0))
dalle(-X, EX, Z0, Z1); dalle(EX, X, EZ, Z1); groupe('sol', a, 4096)
a = compte(); surf(lambda u, v: ((u - .5) * .92, .011 + .003 * math.sin(u * 7) * math.sin(v * 31), (.5 - v) * 6.3), 30, 160, tissu('chemin', brocart('#6e1a22', '#8a2a2c', '#c29a4c'), rep=(1.2, 8), rug=1., tr=520, fort=.004), pos=(-.66, 0, -.72), ep=.011)
for i in range(58):
    for zz in (-.72 - 3.15, -.72 + 3.15): sg = 1 if zz > 0 else -1; x = -.66 + (i / 57 - .5) * .90; cable([(x, .012, zz), (x + .004 * R.random(), .010, zz + sg * .025), (x + .014 * (R.random() - .5), .003, zz + sg * .050)], .0028, voile, 4, 5)
groupe('tapis', a, 2048)
# ---------------- murs
a = compte(); hp = H - LA; yp = LA + hp / 2
plan(Z1 - Z0, hp, papL, (-X, yp, (Z0 + Z1) / 2), (0, PI / 2, 0)); plan(Z1 - Z0, hp, papL, (X, yp, (Z0 + Z1) / 2), (0, -PI / 2, 0)); plan(2 * X, hp, papF, (0, yp, Z1), (0, PI, 0))
plan(EZ - Z0, LA, lamb, (X, LA / 2, (EZ + Z0) / 2), (0, -PI / 2, 0))
# fond : trou de la fenêtre au-dessus de l'escalier
fx0, fx1, fy0, fy1 = .86, 1.64, 1.22, 2.26
for x0, x1, y0, y1 in [(-X, fx0, 0, H), (fx1, X, 0, H), (fx0, fx1, 0, fy0), (fx0, fx1, fy1, H)]:
    o = plan(x1 - x0, y1 - y0, papF, ((x0 + x1) / 2, (y0 + y1) / 2, Z0), (0, 0, 0)); u = o.data.uv_layers['UVMap'].data
    for p in o.data.polygons:
        for l in p.loop_indices: w = o.matrix_world @ o.data.vertices[o.data.loops[l].vertex_index].co; u[l].uv = ((w.x + X) / (2 * X), (w.z - LA) / hp)
for (l, h, p, r) in [(.22, fy1 - fy0, (fx0, (fy0 + fy1) / 2, Z0 - .11), (0, PI / 2, 0)), (.22, fy1 - fy0, (fx1, (fy0 + fy1) / 2, Z0 - .11), (0, -PI / 2, 0)), (fx1 - fx0, .22, ((fx0 + fx1) / 2, fy1, Z0 - .11), (PI / 2, 0, 0)), (fx1 - fx0, .22, ((fx0 + fx1) / 2, fy0, Z0 - .11), (-PI / 2, 0, 0))]: plan(l, h, lamb, p, r)
groupe('murs', a, 4096)
# cage d'escalier (sous le plancher) et étage du bas
a = compte(); ZB = -8.4; plan(EZ - ZB, -BAS, mur, (X, BAS / 2, (EZ + ZB) / 2), (0, -PI / 2, 0)); plan(EZ - ZB, -BAS, mur, (EX, BAS / 2, (EZ + ZB) / 2), (0, PI / 2, 0)); plan(X - EX, -BAS, mur, ((EX + X) / 2, BAS / 2, ZB), (0, 0, 0)); plan(X - EX, Z0 - ZB, plaf, ((EX + X) / 2, -.26, (Z0 + ZB) / 2), (PI / 2, 0, 0)); plan(X - EX, .26, lamb, ((EX + X) / 2, -.13, Z0), (0, 0, 0)); plan(X - EX, 3.9, sol, ((EX + X) / 2, BAS, -6.5), (-PI / 2, 0, 0)); boite(.06, .26, EZ - Z0, lamb, (EX - .01, -.12, (EZ + Z0) / 2), b=.004)
groupe('cage', a, 2048)
# ---------------- lambris, plinthes, cimaise, corniche, portes, fenêtre
a = compte()
def lam(l, pos, ry, n):
    c, q = math.cos(ry), math.sin(ry); W = lambda x, y, z: (pos[0] + x * c + z * q, pos[1] + y, pos[2] - x * q + z * c)
    plan(l, LA, lamb, W(0, LA / 2, .002), (0, ry, 0)); boite(l, .11, .024, lamb, W(0, .055, .012), (0, ry, 0), .006); boite(l, .050, .042, lamb, W(0, LA, .020), (0, ry, 0), .012); boite(l, .018, .026, lamb, W(0, LA - .055, .012), (0, ry, 0), .006); boite(l, .09, .06, lamb, W(0, H - .045, .03), (0, ry, 0), .016, 4); boite(l, .03, .09, lamb, W(0, H - .015, .045), (0, ry, 0), .008)
    w = l / n
    for i in range(n):
        x = -l / 2 + (i + .5) * w; pw, ph = w - .14, LA - .32
        for dx_, dy, L_, v in [(0, ph / 2, pw, 0), (0, -ph / 2, pw, 0), (-pw / 2, 0, ph, 1), (pw / 2, 0, ph, 1)]: boite(.026 if v else L_ + .026, L_ + .026 if v else .026, .020, lamb, W(x + dx_, .50 + dy, .008), (0, ry, 0), .007)
        boite(pw - .09, ph - .09, .012, lamb, W(x, .50, .005), (0, ry, 0), .005)
lam(Z1 - Z0, (-X, 0, (Z0 + Z1) / 2), PI / 2, 11); lam(Z1 - EZ, (X, 0, (Z1 + EZ) / 2), -PI / 2, 6); lam(EX + X, (-(X - EX) / 2, 0, Z0), 0, 4); lam(2 * X, (0, 0, Z1), PI, 5)
boite(.026, .05, EZ - Z0, lamb, (X - .012, LA, (EZ + Z0) / 2), b=.008)
def porte(pos, ry, m, pann=None):
    c, q = math.cos(ry), math.sin(ry); W = lambda x, y, z: (pos[0] + x * c + z * q, pos[1] + y, pos[2] - x * q + z * c)
    boite(.84, 2.06, .05, m, W(0, 1.03, .030), (0, ry, 0), .006)
    for y, h in [(1.50, .84), (.52, .70)]:
        for x in (-.19, .19): boite(.29, h, .022, m, W(x, y, .058), (0, ry, 0), .010); boite(.22, h - .07, .020, m, W(x, y, .066), (0, ry, 0), .012)
    for x in (-.47, .47): boite(.10, 2.16, .09, lamb, W(x, 1.08, .035), (0, ry, 0), .010)
    boite(1.08, .11, .10, lamb, W(0, 2.15, .04), (0, ry, 0), .012); tour([(0, 0), (.028, 0), (.028, .008), (.011, .012), (.011, .05), (0, .05)], laiton, W(.34, 1.0, .055), rot=(PI / 2, ry, 0)) if 0 else None; boule(.027, laiton, W(.34, 1.0, .105)); boite(.018, .018, .05, laiton, W(.34, 1.0, .075), (0, ry, 0), .004); boite(.045, .16, .008, laiton, W(.34, 1.0, .056), (0, ry, 0), .003)
    if pann: plan(pann[0], pann[1], (lambda mm: (setattr(mm, 'c', mm.image(pann[2])), mm.fin())[1])(Mat('pan%d' % len(TOUT), rug=.7)), W(0, 1.50, .0785), (0, ry, .05))
bleu = laque('bleu', '#3f6a8a', .36, .12); pan = Image.new('RGB', (900, 560), '#f4e6a8'); d = ImageDraw.Draw(pan); d.rectangle([14, 14, 886, 546], outline='#c8281e', width=16); [d.text((450, y), t, font=police('Montserrat-800-normal.ttf', p), fill=c, anchor='mm') for t, y, p, c in [('CHAMBRE PRIVÉE', 120, 82, '#2a2a3a'), ('INTERDIT', 260, 128, '#c8281e'), ('aux sœurs, aux profs', 385, 62, '#2a2a3a'), ('et aux jnouns', 465, 62, '#2a2a3a')]]
porte((-X, 0, .95), PI / 2, bleu, (.36, .224, pan)); porte((-X, 0, -2.55), PI / 2, noyerY); porte((X, 0, 1.75), -PI / 2, noyerY)
xm, ym = (fx0 + fx1) / 2, (fy0 + fy1) / 2
for x in (fx0 + .03, fx1 - .03, xm): boite(.06 if x != xm else .045, fy1 - fy0, .06, lamb, (x, ym, Z0 - .13), b=.010)
for y in (fy0 + .03, fy1 - .03, ym + .18): boite(fx1 - fx0, .06 if y != ym + .18 else .04, .06, lamb, (xm, y, Z0 - .13), b=.010)
boite(fx1 - fx0 + .22, .04, .18, lamb, (xm, fy0 - .016, Z0 + .03), b=.010)
for x in (fx0 - .04, fx1 + .04): boite(.09, fy1 - fy0 + .1, .05, lamb, (x, ym, Z0 + .012), b=.010)
boite(fx1 - fx0 + .26, .10, .07, lamb, (xm, fy1 + .05, Z0 + .02), b=.012)
groupe('boiseries', a, 4096)
# ---------------- escalier : marches en bois, contremarches claires, tapis tenu par des barres, rampe
a = compte(); n = 15; dh, dz = -BAS / n, .27
for i in range(1, n): boite(X - EX - .03, .035, dz + .03, marche, ((EX + X) / 2, -i * dh - .0175, EZ - (i - .5) * dz), b=.010); 
for i in range(0, n): boite(X - EX - .03, dh - .02, .018, lamb, ((EX + X) / 2, -i * dh - dh / 2 - .012, EZ - i * dz - .004), b=.003)
boite(X - EX, .045, .09, marche, ((EX + X) / 2, -.018, EZ - .015), b=.012)
bt = tissu('tapisE', brocart('#6e1a22', '#8a2a2c', '#c29a4c'), rep=(1, 1), rug=1., tr=520, fort=.004)
for i in range(1, n): boite(.72, .014, dz + .035, bt, ((EX + X) / 2, -i * dh + .006, EZ - (i - .5) * dz + .002), b=.006); boite(.72, dh - .012, .014, bt, ((EX + X) / 2, -i * dh - dh / 2, EZ - i * dz + .014), b=.006) if i < n else None; cable([((EX + X) / 2 - .42, -i * dh + .020, EZ - (i - 1) * dz - .012), ((EX + X) / 2, -i * dh + .020, EZ - (i - 1) * dz - .012), ((EX + X) / 2 + .42, -i * dh + .020, EZ - (i - 1) * dz - .012)], .007, laiton, 4, 10)
groupe('escalier', a, 4096)
a = compte(); bal = [(.0, 0), (.030, 0), (.030, .05), (.016, .065), (.022, .09), (.013, .12), (.017, .20), (.024, .30), (.018, .42), (.011, .52), (.016, .56), (.011, .60), (.022, .64), (.022, .70), (0, .70)]; fer = metal('ferbal', '#4a3a2a', .35)
for i in range(22): z = EZ - .10 - i * (EZ - Z0 - .16) / 21; tour(bal, noyerY if i % 1 == 0 else laiton, (EX - .02, .02, z), 20, ech=(1, 1.13, 1))
cable([(EX - .02, .835, EZ + .02), (EX - .02, .835, -2.4), (EX - .02, .835, Z0 + .02)], .030, noyer, 40, 20, ray=lambda v: 1); boite(.05, .035, EZ - Z0, noyer, (EX - .02, .80, (EZ + Z0) / 2), b=.010); boite(.07, .04, EZ - Z0, noyer, (EX - .02, .018, (EZ + Z0) / 2), b=.010)
boite(.11, .96, .11, noyerY, (EX - .02, .48, EZ + .03), b=.014); boite(.14, .05, .14, noyerY, (EX - .02, .97, EZ + .03), b=.012); boule(.062, laiton, (EX - .02, 1.045, EZ + .03)); boite(.14, .12, .14, noyerY, (EX - .02, .06, EZ + .03), b=.012)
cable([(X - .07, .80, EZ + .05), (X - .07, .80 - .0, EZ - .1), (X - .07, .80 - 7 * dh, EZ - 7 * dz), (X - .07, .80 - 14 * dh, EZ - 14 * dz)], .024, noyer, 60, 16)
for i in (1, 5, 9, 13): boite(.05, .02, .02, laiton, (X - .03, .77 - i * dh, EZ - i * dz - .05), b=.004)
groupe('rampe', a, 2048)
# ---------------- le grand miroir doré (la glace est posée par la scène)
a = compte(); orV = metal('orV', '#c8963e', .30); MX, MW, MH = -.70, .52, 1.72
def arc(v, e=0):
    sp = MH - MW * .95; L1 = sp - .30; 
    if v < .3: return (-MW - e, .30 - e * (1 - v / .3) + L1 * v / .3)
    if v > .7: return (MW + e, .30 - e * (1 - (1 - v) / .3) + L1 * (1 - v) / .3)
    t = (v - .3) / .4; an = PI * (1 - t); r = (MW + e) * (1 + .10 * math.exp(-((t - .5) / .10) ** 2)) * (1 + .035 * abs(math.sin(an * 5))); return (math.cos(an) * r, sp + math.sin(an) * r * 1.06)
for e, r, zz in [(.035, .036, .040), (.095, .022, .026), (-.004, .012, .050), (.135, .014, .018)]: cable([(MX + arc(i / 60, e)[0], arc(i / 60, e)[1], Z0 + zz) for i in range(61)], r, orV, 240, 14)
surf(lambda u, v: (MX + arc(u, -.01 + .16 * v)[0], arc(u, -.01 + .16 * v)[1], Z0 + .014 + .024 * math.sin(v * PI)), 160, 10, orV)
for i in range(44): v = (i + .5) / 44; x, y = arc(v, .066); boule(.0125, orV, (MX + x, y, Z0 + .050), n=14)
boite(2 * MW + .34, .09, .09, orV, (MX, .265, Z0 + .045), b=.016)
for k in range(-2, 3): cable([(MX + .05 * k, 1.99, Z0 + .03), (MX + .10 * k, 2.06 - .012 * k * k, Z0 + .05), (MX + .13 * k, 2.13 - .028 * k * k, Z0 + .03)], .017, orV, 18, 10, ray=lambda v: 1.3 - 1.1 * v)
boule(.042, orV, (MX, 1.985, Z0 + .045)); groupe('miroir', a, 2048)
# ---------------- petites choses : appliques, lanterne, cadres, console, plante, jouets
a = compte(); AP = [(-X, 1.62, -.75, PI / 2), (-X, 1.62, 2.35, PI / 2), (X, 1.62, .45, -PI / 2)]; ab = Mat('abat', '#d8b888', .9, 0, '#ff9c48', 2.2); ab.h = ab.bruit(120, 3); ab.hd = .001; ab = ab.fin()
for x, y, z, ry in AP: q = math.sin(ry); boite(.02, .22, .09, laiton, (x + q * .012, y - .06, z), b=.009); cable([(x + q * .02, y - .10, z), (x + q * .09, y - .13, z), (x + q * .12, y - .06, z), (x + q * .12, y - .02, z)], .008, laiton, 24, 12); tour([(.085, 0), (.055, .15)], ab, (x + q * .12, y - .02, z), 44); tour([(0, -.035), (.03, -.03), (.032, -.015), (.012, 0), (0, 0)], laiton, (x + q * .12, y - .01, z), 28)
lz = .9; cable([(-.2, H, lz), (-.2, H - .15, lz), (-.2, H - .32, lz)], .006, noir, 8); sus = metal('susp', '#c49648', .3)
g_ = surf(lambda u, v: (.15 * math.sin(PI * (.10 + .82 * v)) ** .8 * math.cos(u * 2 * PI), -.19 + .38 * v, .15 * math.sin(PI * (.10 + .82 * v)) ** .8 * math.sin(u * 2 * PI)), 48, 24, sus, fu=True, pos=(-.2, H - .50, lz)); bm = bmesh.new(); bm.from_mesh(g_.data); bm.faces.ensure_lookup_table(); tr = [f for i, f in enumerate(bm.faces) if 2 < i // 48 < 21 and ((i % 48) + (i // 48) * 2) % 4 in (0, 1) and (i // 48) % 3 != 2]; bmesh.ops.delete(bm, geom=tr, context='FACES'); bm.to_mesh(g_.data); bm.free(); modif(g_, 'SOLIDIFY', thickness=.004); boule(.045, emi('bulbe', '#ffc27a', 8), (-.2, H - .50, lz), n=24)
CD = [(-X + .012, 1.66, -.22, .34, .44, portrait(), laiton, PI / 2), (-X + .012, 1.78, -1.32, .56, .40, desert(), noyer, PI / 2), (-X + .012, 1.60, 1.86, .30, .38, portrait(), noyer, PI / 2), (X - .012, 1.66, -.02, .40, .52, desert(), laiton, -PI / 2), (X - .012, 1.72, -1.5, .62, .46, desert(), noyer, -PI / 2), (X - .012, 1.60, -2.35, .34, .44, portrait(), laiton, -PI / 2), (X - .012, 1.62, .95, .30, .40, portrait(), noyer, -PI / 2)]
for x, y, z, l, h, im, m, ry in CD: cadre(x, y, l, h, im, m, z, ry)
# console + téléphone + plante
cx_, cz = X - .19, .46; boite(.34, .035, .86, noyer, (cx_, .80, cz), b=.010); boite(.28, .12, .80, noyer, (cx_ + .01, .72, cz), b=.006); [boite(.20, .07, .008, laiton if 0 else noyer, (cx_ - .135, .72, cz + k * .2), (0, PI / 2, 0), b=.004) for k in (-1, 1)]; [boule(.011, laiton, (cx_ - .147, .72, cz + k * .2), n=14) for k in (-1, 1)]
for x in (-.13, .13):
    for z in (-.38, .38): cable([(cx_ + x, .68, cz + z), (cx_ + x * 1.1, .35, cz + z), (cx_ + x * .9, .0, cz + z * .97)], .018, noyerY, 16, 12, ray=lambda v: 1.3 - .6 * v)
tour([(0, 0), (.055, 0), (.075, .05), (.085, .13), (.055, .20), (.042, .24), (.052, .27), (.045, .27), (.036, .24), (0, .2)], laque('vase', '#1f6a72', .18, .05), (cx_ + .02, .818, cz + .27), 52)
for k in range(13): an, hh, rr = k * 2.4, .30 + .22 * R.random(), .07 + .10 * R.random(); b0 = (cx_ + .02, 1.06, cz + .27); cable([b0, (b0[0] + math.cos(an) * rr * .4, b0[1] + hh * .6, b0[2] + math.sin(an) * rr * .5), (b0[0] + math.cos(an) * rr * .8, b0[1] + hh, b0[2] + math.sin(an) * rr)], .003, plante, 10, 6); boule(.026, laque(f'fl{k % 3}', ['#d85a6a', '#f0e0d0', '#d89a3a'][k % 3], .7, .1), (b0[0] + math.cos(an) * rr * .8, b0[1] + hh, b0[2] + math.sin(an) * rr), ech=(1, .7, 1), n=14)
boite(.17, .05, .20, creme, (cx_ - .01, .845, cz - .12), (.0, .2, 0), b=.018, seg=5); cable([(cx_ - .01, .895, cz - .23), (cx_ - .01, .915, cz - .12), (cx_ - .01, .895, cz - .01)], .016, creme, 30, 14, ray=lambda v: 1.5 - .8 * math.sin(PI * v)); tour([(0, 0), (.045, 0), (.045, .006), (0, .008)], noir, (cx_ - .04, .870, cz - .12), 32, rot=(0, 0, .25))
# petite voiture et ballon oubliés
boule(.10, laque('ballon', '#c8402e', .4, .1), (-1.62, .10, 1.75), n=40); boite(.07, .03, .15, laque('auto', '#2a6ab0', .25, .05), (-.16, .040, 1.75), (0, .7, 0), b=.012); boite(.055, .03, .075, laque('auto2', '#2a6ab0', .25, .05), (-.163, .066, 1.745), (0, .7, 0), b=.014)
for a1, b1 in [(-.036, -.045), (.036, -.045), (-.036, .045), (.036, .045)]: c, q = math.cos(.7), math.sin(.7); boule(.017, noir, (-.16 + a1 * c + b1 * q, .018, 1.75 - a1 * q + b1 * c), n=14)
groupe('deco', a, 4096)
a = compte(); plan(2 * X, Z1 - Z0, plaf, (0, H, (Z0 + Z1) / 2), (PI / 2, 0, 0)); tour([(0, -.012), (.22, -.010), (.25, -.03), (.28, -.012), (.30, 0)], lamb, (-.2, H, lz), 64); groupe('plafond', a, 1024)
a = compte(); vm = Mat('ville', '#000000', 1, 0, '#ffffff', 1.); vm.e = vm.image(ville()); plan(7, 7, vm.fin(), (1.2, 2.2, Z0 - 5), (0, 0, 0)); groupe('ville', a, 1024, uv='plan', etats=[])
s.world.node_tree.nodes['Background'].inputs[0].default_value = (.02, .03, .08, 1); s.world.node_tree.nodes['Background'].inputs[1].default_value = .35
bas = lambda f: [lampe('POINT', (1.25, -.62, -6.3), '#ffb060', 62 * f, .07), lampe('AREA', (1.25, -1.2, -7.6), '#ffb870', 75 * f, vers=(1.25, .9, -1.2), taille=(1.0, 1.2))]
lune = lambda f: [lampe('SUN', (2.2, 4.6, -10), '#9ab8ff', 2.2 * f, .02, vers=(.5, 0, -2.2)), lampe('AREA', (xm, ym, Z0 - .3), '#7a9aff', 22 * f, vers=(.2, .7, 0), taille=(.75, 1.0))]
LUM = {'lampes': [lampe('POINT', (x + math.sin(ry) * .12, y + .06, z), '#ffae66', 20, .05) for x, y, z, ry in AP] + [lampe('POINT', (x + math.sin(ry) * .12, y + .22, z), '#ffae66', 9, .05) for x, y, z, ry in AP] + [lampe('POINT', (-.2, H - .50, lz), '#ffc890', 62, .04), lampe('AREA', (-.2, H - .74, lz), '#ffd0a0', 42, vers=(-.2, 0, lz), taille=(.25, .25)), lampe('POINT', (-.35, 1.9, -2.5), '#ffc08a', 9, .3)] + bas(.6) + lune(.5),
       'nuit': bas(1.) + lune(1.5) + [lampe('POINT', (-.9, 2.1, 2.6), '#5a78ff', 7, .5)]}
from cuisson import tout; tout('palier', LUM, {}, ['abat', 'bulbe'])
