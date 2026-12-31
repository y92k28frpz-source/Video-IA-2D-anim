# LE CORPS DU PETIT, réaliste : estomac-cathédrale (côtes, plis humides), montagnes de bonbons (tas simulés), salle des mensonges, cœur géant, gorge et bouche.
# Repère : z = 12 … -48, sol y = 0. Cœur en (0, 5.4, -15). Gorge centrée en (200, 0, 0), bouche en (100, 0, 0).
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0]); from commun import *
s = neuf(); R = random.Random(11)
# ---- bruit rapide (numpy)
_t = np.random.RandomState(5).rand(64, 64, 64).astype(np.float32)
def nb(x, y, z):
    x, y, z = np.broadcast_arrays(x, y, z); i, j, k = np.floor(x).astype(int), np.floor(y).astype(int), np.floor(z).astype(int); f, g, h = x - i, y - j, z - k; f, g, h = [q * q * (3 - 2 * q) for q in (f, g, h)]; r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + _t[(i + a) & 63, (j + b) & 63, (k + c) & 63] * (f if a else 1 - f) * (g if b else 1 - g) * (h if c else 1 - h)
    return r
def fb(x, y, z, o=5, r=.5): 
    v, a, t = 0, 1, 0
    for i in range(o): v = v + a * nb(x * 2 ** i + i * 7.3, y * 2 ** i + i * 3.1, z * 2 ** i); t += a; a *= r
    return v / t
crete = lambda n: 1 - np.abs(2 * n - 1)
def nappe(X, Y, Z, mat, fu=False, inv=False, nom='n'):
    h, w = X.shape; P = np.stack([X, -Z, Y], -1).reshape(-1, 3); I = np.arange(h * w).reshape(h, w); W = w if fu else w - 1; a = I[:-1, :W]; b = np.roll(I, -1, 1)[:-1, :W]; c = np.roll(I, -1, 1)[1:, :W]; d = I[1:, :W]; F = np.stack([a, d, c, b] if inv else [a, b, c, d], -1).reshape(-1, 4); me = D.meshes.new(nom); me.vertices.add(len(P)); me.vertices.foreach_set('co', P.ravel().astype(np.float32)); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(0, F.size, 4, dtype=np.int32))
    jj, ii = np.meshgrid(np.arange(h - 1), np.arange(W), indexing='ij'); uv = np.stack([np.stack([ii + p, jj + q], -1) for p, q in ([(0, 0), (0, 1), (1, 1), (1, 0)] if inv else [(0, 0), (1, 0), (1, 1), (0, 1)])], 2).astype(np.float32); uv[..., 0] /= W; uv[..., 1] /= h - 1; me.uv_layers.new(name='UVMap').data.foreach_set('uv', uv.ravel()); me.update(); me.validate(); return objet(nom, me, mat)
# ---- matières
def chair(nom, a, b, c, v='#7a1430', rug=.22, e=1., hd=.03, vei=1.):
    m = Mat(nom, rug=rug); g = m.bruit(1.1 * e, 8, .6, None, .5); f = m.bruit(7 * e, 7, .62, None, .4); q = m.rampe(m.op('ADD', m.op('MULTIPLY', g, .65), m.op('MULTIPLY', f, .35)), [(.33, a), (.50, b), (.68, c)])
    w = m.n('ShaderNodeVectorMath', operation='SCALE'); nn = m.n('ShaderNodeTexNoise'); nn.inputs['Scale'].default_value = 1.6 * e; nn.inputs['Detail'].default_value = 5; m.l(m.pos(), nn.inputs['Vector']); m.l(nn.outputs[1], w.inputs[0]); w.inputs['Scale'].default_value = 1.1 / e; vp = m.pos(1, w.outputs[0])
    v1 = m.voro(.95 * e, 'DISTANCE_TO_EDGE', vp); v2 = m.voro(2.9 * e, 'DISTANCE_TO_EDGE', vp); k1 = m.rampe(v1, [(0, 1.), (.030, .75), (.075, 0.)]); k2 = m.rampe(v2, [(0, .8), (.028, .5), (.06, 0.)]); k = m.op('MAXIMUM', k1, m.op('MULTIPLY', k2, .6)); k = m.op('MULTIPLY', k, m.op('MULTIPLY', m.rampe(m.bruit(.8 * e, 3), [(.42, 0), (.62, 1)]), vei * .8)); m.c = m.mix(k, q, v); po = m.voro(16 * e, 'SMOOTH_F1'); m.h = m.op('ADD', m.op('ADD', m.op('MULTIPLY', f, 1.2), m.op('MULTIPLY', k, .55)), m.op('MULTIPLY', po, .35)); m.hd = hd / e; m.r = m.op('MULTIPLY_ADD', m.bruit(4 * e, 6, .7), .34, rug - .10); return m.fin()
paroi = chair('paroi', '#5a1526', '#a53a42', '#d9857a'); fond = chair('fond', '#54142a', '#8f2f3c', '#c26c62', rug=.12); langue = chair('langue', '#8f3440', '#c95f66', '#e79a94', '#8a2038', .25, 5., .05, .5); gencive = chair('gencive', '#8a2a38', '#c4545c', '#e2908c', '#7a1a30', .2, 5., .03, .7); gorge = chair('gorge', '#5e1420', '#b03e40', '#e08c74', '#7a1028', .16, 1.7, .035); coeurM = chair('coeurM', '#6a0c16', '#b01e26', '#d85a48', '#4a0a20', .18, 1.6, .04, .6)
os_ = Mat('os', rug=.42); g = os_.bruit(1.4, 8, .65, os_.pos((3, 3, 1.2))); os_.c = os_.mix(os_.rampe(os_.bruit(.9, 5), [(.45, 0), (.68, .75)]), os_.rampe(g, [(.3, '#a5866a'), (.5, '#dcc8a6'), (.7, '#f2e6cc')]), '#a14a44'); os_.h = os_.op('ADD', g, os_.op('MULTIPLY', os_.voro(20), .5)); os_.hd = .03; os_ = os_.fin()
def lisse(nom, c, rug=.12, e=20, k=.10, emi=None, ei=0): m = Mat(nom, c, rug, 0, emi, ei); g = m.bruit(e, 6, .6); m.c = m.mix(m.op('MULTIPLY', g, k * 2), m.c, m.mix(1, m.c, '#6a4a3a', 'MULTIPLY')); m.r = m.op('MULTIPLY_ADD', g, .2, rug - .08); m.h = g; m.hd = .0012; return m.fin()
def raye(nom, a, b, n=9, rug=.12, bi=1):
    im = Image.new('RGB', (512, 512), a); d = ImageDraw.Draw(im); L = 512 / (2 * n)
    for i in range(-2 * n, 4 * n, 2): d.polygon([(i * L, 0), ((i + 1) * L, 0), ((i + 1) * L + bi * 512, 512), (i * L + bi * 512, 512)], fill=b)
    m = Mat(nom, rug=rug); m.c = m.image(im); m.h = m.bruit(18, 4); m.hd = .002; return m.fin()
def spir(nom, a, b, c):
    im = Image.new('RGB', (768, 768), a); d = ImageDraw.Draw(im)
    for k, col in ((0, b), (2.1, c)): d.line([(384 + math.cos(t * .05 + k) * (8 + t * .92), 384 + math.sin(t * .05 + k) * (8 + t * .92)) for t in range(420)], fill=col, width=30, joint='curve')
    m = Mat(nom, rug=.10); m.c = m.image(im.filter(ImageFilter.GaussianBlur(1.2))); m.h = m.bruit(14, 4); m.hd = .003; return m.fin()
CO = ['#c4203a', '#1f8f9c', '#d99a1c', '#6a34b0', '#3a9a44', '#d8641c']; BB = [lisse(f'bb{i}', c, .10, 12, .05) for i, c in enumerate(CO)]; CEL = [raye(f'cel{i}', c, '#f4ece2', 6, .14) for i, c in enumerate(CO)]; CAN = [raye('can0', '#b81a2c', '#f6f0e8'), raye('can1', '#1f8a5a', '#f6f0e8')]; SPI = [spir('sp0', '#c8203e', '#f6eee4', '#e0a32a'), spir('sp1', '#1f93a0', '#f6eee4', '#d8407a'), spir('sp2', '#e0a02a', '#c4303a', '#f6eee4')]
ch = Mat('chips', rug=.45); g = ch.bruit(3.2, 7, .65); ch.c = ch.mix(ch.rampe(ch.voro(9), [(.02, 1), (.12, 0)]), ch.rampe(g, [(.3, '#b8741c'), (.5, '#e6b040'), (.7, '#f4d478')]), '#a85a14'); ch.h = ch.op('ADD', ch.bruit(9, 5), ch.op('MULTIPLY', ch.voro(6), -.7)); ch.hd = .03; chips = ch.fin()
bis = Mat('biscuit', rug=.7); bis.c = bis.rampe(bis.bruit(5, 8, .7), [(.3, '#9a5c26'), (.5, '#c98d48'), (.7, '#e3b478')]); bis.h = bis.bruit(24, 7, .75); bis.hd = .02; bis = bis.fin(); choc = lisse('choco', '#4a2212', .16, 7, .2); fraise = lisse('fraise', '#d8587e', .16, 7, .1); bat = lisse('baton', '#efe6d4', .5, 30, .15); sucre = Mat('sucre', '#efe4d2', .8); sucre.h = sucre.bruit(120, 6, .8); sucre.hd = .006; sucre = sucre.fin(); miel = lisse('miel', '#b8641a', .08, 16, .3); orM = Mat('or', '#d0a04a', .22, 1.); orM.r = orM.op('MULTIPLY_ADD', orM.bruit(20, 6), .22, .1); orM.h = orM.voro(9, 'DISTANCE_TO_EDGE'); orM.hd = .004; orM = orM.fin(); bla = lisse('blanc', '#efe9de', .4, 20, .06); amande = lisse('amande', '#e0bc88', .5, 30, .2)
# ---------------- la coque : gros plis d'estomac, qui se resserrent entre les côtes
a = compte(); nu, nv = 330, 520; u = np.linspace(0, 1, nu)[None, :]; v = np.linspace(0, 1, nv)[:, None]; A = -1.86 + 3.72 * u; Zz = 13 - 61 * v; ph = ((9.2 - Zz) / 3.7) % 1; cote_ = np.cos(ph * 2 * PI) * .5 + .5; px, py = np.sin(A) * 8.6, np.cos(A) * 8.6
pl_ = crete(fb(A * 2.3 + .5 * fb(px * .3, py * .3, Zz * .3), Zz * .13 + 4, A * 0 + 2., 3)) ** 3; r = 9.25 - .55 * cote_ ** 3 - .75 * pl_ * (1 - .6 * cote_ ** 2) - .55 * fb(px * .55, py * .55, Zz * .55, 5) - .16 * crete(fb(px * 1.4, py * 1.4, Zz * 1.4, 4)) ** 2; r = r * np.sqrt(np.clip(1 - (np.clip((v - .84) / .155, 0, 1)) ** 2, .0004, 1))
nappe(np.sin(A) * r, np.maximum(-.35, .9 + np.cos(A) * r * .98), Zz + 0 * A, paroi, nom='coque'); coque = groupe('coque', a, 4096, uv='plan')
a = compte(); nu, nv = 200, 520; u = np.linspace(0, 1, nu)[None, :]; Xx = -9.2 + 18.4 * u; Zz = 13 - 61 * v; bo = np.clip((np.abs(Xx) - 2.9) / 4.2, 0, 1); bo = bo * bo * (3 - 2 * bo); Yy = -.06 + bo * (1.25 + .9 * fb(Xx * .5, Zz * .5, Xx * 0 + 3, 4)) + (.16 * crete(fb(Xx * .9, Zz * .45, Xx * 0 + 9, 4)) ** 2 + .05 * fb(Xx * 3, Zz * 3, Xx * 0 + 1, 3)) * (.25 + .75 * bo); nappe(Xx + 0 * Zz, Yy, Zz + 0 * Xx, fond, nom='plancher', inv=False); planch = groupe('plancher', a, 4096, uv='plan')
COLL = [Xx[:, ::5] + 0 * Zz[::5], Yy[::5, ::5], Zz[::5] + 0 * Xx[:, ::5]]
# côtes et colonne
a = compte()
def tubeP(P, rf, m, n=60, w=16):
    return cable(P, 1, m, n, w, ray=rf)
for i in range(15):
    zz = 9.2 - i * 3.7
    for sg in (-1, 1):
        P = [(sg * math.sin(q) * 7.72 * (1 - .02 * k / 10), .85 + math.cos(q) * 7.7, zz + .85 * math.sin(k / 10 * PI) + .06 * math.sin(k * 2.3 + i)) for k in range(11) for q in [.12 + 1.72 * k / 10]]; tubeP(P, lambda t: .30 * (1 + .55 * math.exp(-(t / .07) ** 2)) * (1 + .10 * math.sin(t * 21 + i)) * (1 + .5 * math.exp(-((1 - t) / .06) ** 2)), os_, 60, 14)
    for dz, k in ((0, 1), (-1.85, .8)): boule(.62 * k, os_, (0, 8.62, zz + dz), (1.25, .8, 1.15), 22)
    tubeP([(0, 8.4, zz), (0, 7.9, zz - .12), (0, 7.35, zz - .5)], lambda t: .30 * (1 - .55 * t), os_, 10, 12)
groupe('cotes', a, 4096)
# ---------------- bonbons : modèles, puis chute simulée pour de vrais tas
def papillote(i): # bonbon emballé, cellophane torsadée
    m = CEL[i % 6]
    def f(u, v):
        x = (v - .5) * 2.1; b = math.sqrt(max(0, 1 - (x / .56) ** 2)) if abs(x) < .54 else 0; e = max(0, (abs(x) - .52) / .53); an = u * 2 * PI; r = max(.40 * b ** .8, .085 + .40 * e ** 1.2) * (1 + (.05 + .25 * e) * math.sin(an * 7 + 3 * x)); return (x, r * math.cos(an + 1.6 * x), r * math.sin(an + 1.6 * x))
    return surf(f, 56, 30, m, fu=True, uvr=(1, 1))
def gomme(i): return boule(.40, BB[i % 6], ech=(1, .82, 1), n=26)
def donut(i):
    a_ = [surf(lambda u, v: ((.50 + .25 * math.cos(v * 2 * PI)) * math.cos(u * 2 * PI), .215 * math.sin(v * 2 * PI), (.50 + .25 * math.cos(v * 2 * PI)) * math.sin(u * 2 * PI)), 40, 18, bis, fu=True, fv=True), surf(lambda u, v: ((.50 + .262 * math.cos(-.35 + v * (PI + .7))) * math.cos(u * 2 * PI), .235 * math.sin(-.35 + v * (PI + .7) + .10 * math.sin(u * 2 * PI * 5) * (1 if v < .5 else -1) * (abs(v - .5) * 2) ** 3), (.50 + .262 * math.cos(-.35 + v * (PI + .7))) * math.sin(u * 2 * PI)), 48, 14, choc if i % 2 else fraise, fu=True)]
    for j in range(22): q = R.random() * 6.28; rr = .36 + .28 * R.random(); a_.append(boule(.055, BB[j % 6], (rr * math.cos(q), .235 * math.sqrt(max(.05, 1 - ((rr - .5) / .262) ** 2)) + .006, rr * math.sin(q)), (1, .33, .33), 8, (0, R.random() * 6, 0)))
    return a_
def chip(i): k = R.random() * 9; return surf(lambda u, v: ((v ** .5 * .66 * math.cos(u * 2 * PI)) * 1.15, .30 * (v ** .5 * math.cos(u * 2 * PI)) ** 2 - .22 * (v ** .5 * math.sin(u * 2 * PI)) ** 2 + .035 * math.sin(v * 9 + u * 12 + k), v ** .5 * .56 * math.sin(u * 2 * PI) * (1 + .06 * math.sin(u * 25 + k))), 34, 12, chips, fu=True, ep=.022)
def canne(i): return cable([(0, -1.2, 0), (0, 0, 0), (0, .85, 0), (.12, 1.25, 0), (.42, 1.38, 0), (.70, 1.2, 0), (.76, .92, 0)], .12, CAN[i % 2], 60, 18)
def joint(L, nom):
    L = [L] if not isinstance(L, list) else L; T_ = []
    for o in L: T_ += [o] + list(o.children)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in T_]; C.view_layer.objects.active = L[0]; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.convert(target='MESH')
    if len(T_) > 1: bpy.ops.object.join()
    o = C.view_layer.objects.active; bpy.ops.object.transform_apply(location=False, rotation=True, scale=True); o.name = nom; return o
FAB = [papillote, gomme, papillote, chip, donut, papillote, chip, gomme, chip, papillote]
def tas(sg):
    import pickle; f = f'/tmp/claude-0/s/531601976678/scratchpad/bl/tas{sg}.pkl'; a = compte(); mod = [joint(FAB[i % len(FAB)](i), f'm{i}') for i in range(20)]; O = []; q = random.Random(3 + sg); N = 165
    for i in range(N):
        b = mod[i % 20]; o = b.copy(); C.scene.collection.objects.link(o); e = q.uniform(.42, .82) * (1.15 if i % 20 in (4, 14) else 1); o.scale = (e,) * 3; z = 5.2 - 27 * q.random() ** .85; x = sg * q.uniform(4.0, 6.3); o.location = T((x, 1.9 + .022 * i, z)); o.rotation_euler = [q.random() * 6.28 for _ in range(3)]; O.append(o)
    for b in mod: D.objects.remove(b)
    if os.path.exists(f):
        for o, M in zip(O, pickle.load(open(f, 'rb'))): o.matrix_world = Matrix(M)
    else:
        s = C.scene; t00 = time.time()
        if s.rigidbody_world is None: bpy.ops.rigidbody.world_add()
        w = s.rigidbody_world; w.substeps_per_frame = 5; w.solver_iterations = 10; w.point_cache.frame_end = 110
        def rb(o, t, sh): C.view_layer.objects.active = o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.rigidbody.object_add(type=t); o.rigid_body.collision_shape = sh; o.rigid_body.friction = .75; o.rigid_body.restitution = .05; o.rigid_body.collision_margin = .01
        pc = nappe(*COLL, None, nom='coll'); modif(pc, 'SOLIDIFY', thickness=.0) if 0 else None; rb(pc, 'PASSIVE', 'MESH'); mu = boite(.2, 9, 40, None, (sg * 7.3, 4, -8), b=0); rb(mu, 'PASSIVE', 'BOX')
        for o in O: rb(o, 'ACTIVE', 'CONVEX_HULL'); o.rigid_body.linear_damping = .2; o.rigid_body.angular_damping = .35
        for k in range(1, 111): s.frame_set(k); (k % 20 == 0) and print('chute', k, round(time.time() - t00), flush=True)
        dg = C.evaluated_depsgraph_get(); MM = [o.evaluated_get(dg).matrix_world.copy() for o in O]; bpy.ops.object.select_all(action='DESELECT')
        for o in O + [pc, mu]: o.select_set(True); C.view_layer.objects.active = o
        bpy.ops.rigidbody.objects_remove(); D.objects.remove(mu); D.objects.remove(pc); bpy.ops.rigidbody.world_remove(); s.frame_set(1)
        for o, M in zip(O, MM): o.matrix_world = M
        pickle.dump([[list(r) for r in M] for M in MM], open(f, 'wb'))
    for o in O:
        if o.location.z < -.6 or abs(o.location.x) < 1.9: D.objects.remove(o)
    # sucettes et cannes géantes plantées
    for i in range(6):
        z = 4.2 - i * 4.3 + q.uniform(-.6, .6); x = sg * q.uniform(3.9, 5.2); e = q.uniform(1., 1.5); ry = q.uniform(-.5, .5) - sg * .3; rz = -sg * q.uniform(.06, .22); rx = q.uniform(-.1, .12); j = i + (sg > 0)
        if i % 2 == (sg > 0): L = [tour([(0, 0), (.055, 0), (.055, 2.7), (0, 2.7)], bat, n=16), surf(lambda u, v: ((min(1, v * 2.2) if v < .5 else min(1, (1 - v) * 2.2)) * .74 * math.cos(u * 2 * PI), 2.95 + (min(1, v * 2.2) if v < .5 else min(1, (1 - v) * 2.2)) * .74 * math.sin(u * 2 * PI), (.5 - v) * .30 * 1), 60, 22, SPI[j % 3], fu=True)]; UVs = L[1].data.uv_layers['UVMap'].data; [setattr(d, 'uv', (.5 + .5 * L[1].data.vertices[lo.vertex_index].co.x / .74, .5 + .5 * (L[1].data.vertices[lo.vertex_index].co.z - 2.95) / .74)) for d, lo in zip(UVs, L[1].data.loops)]; o = joint(L, 'suc')
        else: o = joint(canne(j), 'can'); o.location.z += 1.2; bpy.ops.object.transform_apply(location=True); e *= 1.2
        place(o, (x, .25, z), (rx, ry, rz), e)
    return groupe('tasG' if sg < 0 else 'tasD', a, 4096, marge=.0012, etats=['ventre'])
tas(-1); tas(1)
# ---------------- le plateau des invités
a = compte(); pz = -5.6; tour([(0, .30), (1.75, .30), (2.0, .37), (2.10, .46), (2.14, .50), (2.10, .52), (2.02, .47), (1.72, .37), (0, .36)], orM, (0, 0, pz), 90); tour([(0, 0), (.75, 0), (.70, .06), (.40, .12), (.26, .20), (.34, .31), (0, .31)], orM, (0, 0, pz), 60); surf(lambda u, v: (v * 1.66 * (1 + .035 * math.sin(u * 2 * PI * 28) * (v > .8)) * math.cos(u * 2 * PI), .385 + .006 * math.sin(u * 2 * PI * 28) * (v > .8), v * 1.66 * (1 + .035 * math.sin(u * 2 * PI * 28) * (v > .8)) * math.sin(u * 2 * PI)), 224, 12, bla, fu=True, pos=(0, 0, pz), ep=.008)
corne = lambda p, ry, e=1.05, rx=0: place(joint(cable([(-.42, 0, .20), (-.26, .05, .02), (0, .07, -.07), (.26, .05, .02), (.42, 0, .20)], .155, sucre, 30, 18, ray=lambda t: .22 + .85 * math.sin(PI * t) ** .7), 'co'), p, (rx, ry, 0), e)
def losange(p, ry, m, e, h): return boite(e, h, e, m, p, (0, ry, 0), .05, 4)
for i in range(11):
    an = i / 11 * 2 * PI
    if i not in (2, 3): corne((math.cos(an) * 1.30, .53, pz + math.sin(an) * 1.30), -an + PI / 2 + .1 * R.random())
for i in range(7):
    an = i / 7 * 2 * PI + .3
    if i != 1: p = (math.cos(an) * .74, .53, pz + math.sin(an) * .74); losange(p, -an + PI / 4, bis, .42, .24); losange((p[0], .56, p[2]), -an + PI / 4, miel, .39, .22); losange((p[0], .57, p[2]), -an + PI / 4, choc, .15, .24)
for i in range(5): an = i / 5 * 2 * PI + .6; p = (math.cos(an) * .40, .82, pz + math.sin(an) * .40); losange(p, -an, miel, .36, .22); boule(.075, amande, (p[0], .95, p[2]), (1.5, .5, .8), 20, (0, an, 0))
corne((0, 1.02, pz + .05), .4, 1.1); im = Image.new('RGB', (1024, 660), '#f6e7b4'); d = ImageDraw.Draw(im); [d.line([(0, y), (1024, y)], fill='#d8c088', width=3) for y in range(110, 660, 90)]
for t, y, c, p in [('INVITÉS', 185, '#a81c28', 190), ('ON TOUCHE PAS !!', 370, '#22202e', 100), ('signé : ta mère', 520, '#22202e', 84)]: d.text((512, y), t, font=police('Montserrat-800-normal.ttf', p), fill=c, anchor='mm')
mm = Mat('mot', rug=.85); mm.c = mm.image(im); boite(1.35, .87, .012, mm.fin(), (.05, 1.58, pz + .74), (-.12, 0, .05), 0); boite(.05, 1.2, .03, bat, (.05, .95, pz + .69), (-.12, 0, .05), .008); groupe('plateau', a, 2048, etats=['ventre'])
# ---------------- la salle des mensonges : enseigne en tubes de néon
a = compte(); fo = D.fonts.load(POL + 'Montserrat-800-normal.ttf')
for t, y, e in (('SALLE DES', 7.55, 1.02), ('MENSONGES', 6.45, 1.02)):
    cu = D.curves.new('t', 'FONT'); cu.body = t; cu.font = fo; cu.size = e; cu.align_x = 'CENTER'; cu.space_character = 1.12; cu.fill_mode = 'NONE'; cu.bevel_depth = .026; cu.bevel_resolution = 3; o = D.objects.new('t', cu); C.scene.collection.objects.link(o); o.rotation_euler = (PI / 2, 0, 0); o.location = T((0, y, -4.2)); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); C.view_layer.objects.active = o; bpy.ops.object.convert(target='MESH'); o = C.view_layer.objects.active; o.data.materials.clear(); o.data.materials.append(TOUT['neon'].m if 'neon' in TOUT else Mat('neon', '#ff5aa0', .2, 0, '#ff3f92', 1.).fin())
    if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
    o.data.uv_layers[0].name = 'UVMap'
fer = lisse('fer', '#26242c', .45, 12, .3); boite(6.7, .09, .09, fer, (0, 8.42, -4.3), b=.01); boite(6.7, .09, .09, fer, (0, 6.22, -4.3), b=.01)
for x in (-3.3, 3.3): boite(.09, 2.3, .09, fer, (x, 7.32, -4.3), b=.01)
for x in (-2.4, 2.4): cable([(x, 8.42, -4.3), (x * 1.03, 9.0, -4.35)], .03, fer, 6)
groupe('enseigne', a, 1024, etats=['salle'])
# ---------------- le cœur : muscle, coronaires, graisse ; il est cuit à part pour pouvoir battre
a = compte(); hz = (0, 5.4, -15); nu, nv = 240, 170; u = np.linspace(0, 1, nu, endpoint=False)[None, :] * 2 * PI; v = np.linspace(.003, .997, nv)[:, None] * PI
def forme(u, v):
    x, y, z = np.cos(u) * np.sin(v), -np.cos(v), np.sin(u) * np.sin(v); y = y + 0 * x; b = np.abs(x); y = y * 1.10 + .50 * b * np.maximum(0, 1.05 - b) ** .55 * np.where(y > 0, 1, .55) - np.where(y > 0, .26 * np.exp(-((b / .24) ** 2)) * y, 0); k = np.where(y < 0, 1 - .46 * np.clip(-y / 1.1, 0, 1.2) ** 1.3, 1); x, z = x * k + np.where(y < 0, .16 * y * y, 0), z * k; y = np.where(y < 0, y * 1.2, y); fi = crete(fb(x * 2 + y * 2.4, y * 1.2 - x * 2.2, z * 2, 4)) ** 2; q = 3.05 * (1 + .055 * fb(x * 2, y * 2, z * 2, 4) + .022 * fi + .018 * crete(fb((x + y) * 7, (y - x) * 2.2, z * 6, 3))); return x * 1.12 * q, y * q, z * .84 * q
Xh, Yh, Zh = forme(u, v); nappe(Xh + hz[0], Yh + hz[1], Zh + hz[2], coeurM, fu=True, inv=True, nom='coeur')
def sur(x, y, r=.0):
    k = np.argmin((Xh - x) ** 2 + (Yh - y) ** 2 + np.where(Zh < 0, 99, 0)); p = np.array([Xh.flat[k], Yh.flat[k], Zh.flat[k]]); q = p / np.linalg.norm(p); return tuple(p + q * r + np.array(hz))
arte = chair('artere', '#8a1420', '#c42a30', '#e0685a', '#5a0a18', .14, 3., .03, .4); vein = chair('veine', '#2a2456', '#4a4088', '#7a6ab0', '#1c1440', .14, 3., .03, .4); grai = chair('graisse', '#b8863a', '#e0b45e', '#f2d692', '#a03a2a', .2, 4., .05, .3)
for m, r, L in [(arte, .15, [(-.2, 2.6), (.05, 1.6), (.35, .6), (.45, -.5), (.62, -1.6), (.75, -2.7)]), (arte, .085, [(.35, .6), (1.1, .1), (1.6, -.7), (1.8, -1.4)]), (arte, .08, [(.45, -.5), (-.2, -1.1), (-.5, -2.0), (-.3, -2.8)]), (arte, .13, [(-.2, 2.5), (-1.2, 2.0), (-2.1, 1.0), (-2.4, -.1), (-1.9, -1.2)]), (arte, .07, [(-2.1, 1.0), (-1.3, .4), (-.9, -.4), (-1.0, -1.3)]), (vein, .12, [(.05, 2.4), (.55, 1.5), (.75, .5), (.85, -.6), (.98, -1.7), (1.0, -2.6)]), (vein, .075, [(.75, .5), (1.6, .7), (2.3, .4), (2.7, -.2)]), (vein, .07, [(.85, -.6), (.1, -.3), (-.6, .3), (-1.2, 1.2)])]: P = [sur(x, y, r * .35) for x, y in L]; tubeP(P, lambda t, r=r: r * (1.1 - .75 * t) * (1 + .10 * math.sin(t * 40)), m, 60, 12)
for k in range(34): t = k / 33; x, y = (-.05 + .5 * t + .25 * math.sin(k * 2.2), 2.3 - 3.2 * t) if k < 20 else (-1.0 - 1.4 * (k - 20) / 14 + .2 * math.sin(k * 3), 2.2 - 1.6 * (k - 20) / 14); boule(.17 + .10 * R.random(), grai, sur(x, y, .01), (1.2, 1, .45), 16)
groupe('coeur', a, 4096, etats=['coeur'])
a = compte()
for m, r, P in [(arte, .66, [(-.5, 7.4, -15.2), (-.7, 9.0, -15.4), (-2.4, 9.9, -15.8), (-5.0, 9.0, -16), (-8.4, 6.6, -16.4)]), (vein, .58, [(1.1, 7.5, -15.2), (1.5, 9.1, -15.6), (3.6, 9.7, -16), (6.2, 8.5, -16.2), (9.0, 6.0, -16.4)]), (arte, .36, [(2.4, 6.4, -14.8), (4.4, 7.2, -14.4), (6.4, 6.0, -14.6), (9.0, 6.4, -15)]), (vein, .34, [(-2.6, 5.8, -14.8), (-4.5, 5.0, -14.2), (-6.4, 5.4, -14.4), (-9.0, 4.2, -14.8)]), (arte, .30, [(-.6, 2.4, -14.9), (-1.6, 1.2, -14.4), (-3.4, .6, -13.6), (-5.8, .9, -12.4), (-8.6, 1.8, -11)]), (vein, .30, [(.9, 2.4, -14.9), (1.8, 1.1, -14.5), (3.8, .6, -13.8), (6.0, .9, -12.8), (8.6, 1.8, -11.6)])]: tubeP(P, lambda t, r=r: r * (1.12 - .1 * t + .06 * math.sin(t * 34)), m, 90, 26)
def vsol(x0, z0, a_, r, n, q):
    P = [(x0, -.5, z0)]
    for i in range(n): a_ += q.uniform(-.35, .35); P.append((P[-1][0] + math.sin(a_) * 1.1, .02, P[-1][2] + math.cos(a_) * 1.1))
    P = [(x, (y if y < 0 else .03) + max(0, (abs(x) - 2.9) / 4.2) ** 1.5 * 1.7, z) for x, y, z in P]; tubeP(P, lambda t: r * (1 - .7 * t), arte if q.random() < .6 else vein, n * 7, 10)
q_ = random.Random(8); [vsol((k - 5.5) * .55, -13.2 + abs(k - 5.5) * .12, (k - 5.5) * .17, q_.uniform(.09, .2), q_.randint(7, 13), q_) for k in range(12)]; groupe('arteres', a, 4096, etats=['coeur'])
# ---------------- la gorge : anneaux de cartilage, longue de 66 m, motif de 6 m
a = compte(); nu, nv = 160, 1100; u = np.linspace(0, 1, nu, endpoint=False)[None, :] * 2 * PI; Zz = np.linspace(6, -60, nv)[:, None]; w = Zz * 2 * PI / 6; an = (.5 + .5 * np.sin(Zz * 2 * PI / 1.5 + .35 * np.sin(u * 2))) ** 2.4; cx_, cy_ = np.cos(u), np.sin(u); per = lambda f, o: fb(cx_ * f + 5, cy_ * f + np.cos(w) * f * .95 + 9, np.sin(w) * f * .95 + 3, o); r = 2.62 - .60 * an - .30 * np.clip(crete(per(1.1, 2)), 0, 1) ** 2 * (1 - .5 * an) - .13 * per(2.6, 4) - .03 * per(9, 3); nappe(200 + cx_ * r, cy_ * r, Zz + 0 * u, gorge, fu=True, nom='gorge'); groupe('gorge', a, 4096, uv='plan', etats=['gorge'])
# ---------------- la bouche, vue du dedans (on regarde vers +z)
def arc(sg, nom):
    a = compte(); bx = 100
    for i in range(-5, 6):
        an = i * .235; k = abs(i); l = [.60, .56, .52, .58, .64, .68][k]; h = [.92, .84, .88, .74, .66, .60][k] * (.70 if i == (-1 if sg > 0 else 2) else 1); mo = k > 3
        def f(u, v, l=l, h=h, mo=mo, i=i): c, s_ = math.cos(u * 2 * PI), math.sin(u * 2 * PI); e = 1 / 3.4; X_, Z_ = math.copysign(abs(c) ** (2 * e), c), math.copysign(abs(s_) ** (2 * e), s_); y = v; bu = (.70 + .30 * math.sin(PI * .5 * min(1, v * 1.6 + .1))); top = max(0, 1 - max(0, (v - .82) / .18) ** 2.2); q = top ** .6; ep = (.46 if mo else .30 * (1 - .55 * v)); return (X_ * l * .5 * bu * (q if v > .82 else 1), h * (v + (.05 * math.sin(X_ * 4 + i) * math.cos(Z_ * 3) if mo and v > .8 else 0)), Z_ * ep * .55 * bu * (q if v > .82 else 1))
        place(joint(surf(f, 44, 26, TOUT['email'].m if 'email' in TOUT else (lambda m: (setattr(m, 'c', m.mix(m.op('MULTIPLY', m.bruit(3, 6), .55), '#efe4cc', '#d2b98a')), setattr(m, 'h', m.bruit(7, 5)), setattr(m, 'hd', .012), m.fin())[3])(Mat('email', rug=.10)), fu=True), 'd'), (bx + math.sin(an) * 2.42, sg * 1.28, math.cos(an) * 1.75 + 1.1), (PI if sg > 0 else 0, 0, 0)).matrix_world; o = C.view_layer.objects.active; p_ = o.matrix_world.copy(); T0 = Matrix.Translation(p_.translation); o.matrix_world = T0 @ Matrix.Rotation(an, 4, 'Z') @ T0.inverted() @ p_
    P = [(bx + math.sin(q) * 2.46, sg * 1.36, math.cos(q) * 1.78 + 1.1) for q in [-1.5 + 3 * i / 16 for i in range(17)]]; cable(P, .27, gencive, 130, 22, ray=lambda t: 1 + .10 * math.cos((t * 3 - 1.5) / .235 * 2 * PI))
    nu, nv = 150, 150; u = np.linspace(-1, 1, nu)[None, :]; v = np.linspace(0, 1, nv)[:, None]; b = np.sqrt(np.maximum(0, 1 - u * u)); Zz = 3.0 - 7.8 * v; pli = crete(fb(u * 0 + Zz * 1.7 + .6 * np.abs(u), u * 1.2, u * 0 + 2 + sg, 3)) ** 2; nappe(bx + u * 2.85 * (1 - .14 * v), sg * (1.30 + b * (.95 + .35 * np.sin(v * PI)) - .16 * pli * b - .10 * fb(u * 5, Zz * 2, u * 0, 4)), Zz + 0 * u, gencive, inv=sg < 0, nom='pal')
    if sg < 0:
        nu, nv = 200, 160; u = np.linspace(0, 1, nu, endpoint=False)[None, :] * 2 * PI; v = np.linspace(.01, .99, nv)[:, None] * PI; x, y, z = np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v) + 0 * u; pap = fb(x * 22, z * 30, x * 0 + 1, 2); Y = y * .52 + np.where(y > 0, -.17 * np.exp(-((x / .20) ** 2)) + .085 * pap * y ** .5 if False else 0, 0); Y = y * .52 - np.where(y > 0, .17 * np.exp(-((x / .20) ** 2)) * y - .10 * pap * np.sqrt(np.maximum(y, 0)), 0) + .22 * np.sin((z + 1) * 1.5); nappe(bx + x * 1.60 * (1 - .12 * np.clip(z, 0, 1)), Y - 1.42, z * 2.75 - .75, langue, fu=True, inv=True, nom='lang')
    else: cable([(bx, 2.5, -2.4), (bx, 1.9, -2.4), (bx + .02, 1.4, -2.38), (bx, 1.0, -2.4)], .2, gencive, 30, 20, ray=lambda t: 1 - .35 * math.sin(PI * min(1, t * 1.5)) + .35 * math.exp(-((t - .8) / .18) ** 2))
    return groupe(nom, a, 2048, etats=['bouche'])
arc(1, 'haut'); arc(-1, 'bas')
s.world.node_tree.nodes['Background'].inputs[0].default_value = (.03, .015, .03, 1); s.world.node_tree.nodes['Background'].inputs[1].default_value = .6; L = lampe
LUM = {'ventre': [L('AREA', (-3, 8.0, 5), '#ffdcb4', 950, vers=(0, 0, -4), taille=(2.5, 2.5)), L('POINT', (-6.2, 1.6, -4), '#ff8a4a', 260, .5), L('POINT', (6.2, 1.6, -9), '#ff4a92', 280, .5), L('POINT', (0, 6.5, -15), '#ffa860', 700, .8), L('POINT', (-5, 3, -24), '#c060ff', 420, .8), L('POINT', (4, 5.5, -34), '#ff8a50', 900, 1), L('POINT', (5.6, 3.6, 3), '#60d0e6', 170, .5)],
       'salle': [L('AREA', (0, 7, -3.9), '#ff4a9a', 420, vers=(0, 0, 1), taille=(6, 1.6)), L('AREA', (0, 7, -4.6), '#ff4a9a', 330, vers=(0, 3, -14), taille=(6, 1.6)), L('POINT', (-4.5, 3.2, -8), '#3ab8ff', 380, .8), L('POINT', (4.8, 3.5, -12), '#3a7aff', 420, .8), L('POINT', (0, 4.5, -20), '#48d8ff', 560, 1), L('POINT', (0, 5, -33), '#7a50ff', 520, 1), L('AREA', (-3, 7.6, 6), '#a8c8ff', 260, vers=(0, 0, 0), taille=(2, 2))],
       'coeur': [L('POINT', (0, 5.6, -10.8), '#ff4a30', 900, 1.6), L('POINT', (0, 6, -20), '#ff3a28', 1300, 1.5), L('AREA', (-3, 8.0, 3), '#ffb890', 520, vers=(0, 3, -10), taille=(2.5, 2.5)), L('POINT', (-6.3, 2, -6), '#ff6a30', 160, .5), L('POINT', (6.3, 2.4, -4), '#8a4aff', 200, .5), L('POINT', (0, 4, -34), '#ff5030', 520, 1)],
       'gorge': [o for z in (3, -9, -21, -33, -45, -57) for o in (L('POINT', (200.8, 1.0, z), '#ffc89a', 210, .5), L('POINT', (199.2, -.8, z - 6), '#ff8a80', 170, .5))], 'bouche': [L('AREA', (100, .4, 5.2), '#ffdcb8', 420, vers=(100, 0, 0), taille=(3.5, 2.6)), L('POINT', (100, .4, -3.2), '#ff7a66', 60, .4)]}
from cuisson import tout; tout('corps', LUM, {k: [n for n, e in [('tasG', 'ventre'), ('tasD', 'ventre'), ('plateau', 'ventre'), ('enseigne', 'salle'), ('coeur', 'coeur'), ('arteres', 'coeur')] if e != k] for k in ('ventre', 'salle', 'coeur', 'gorge', 'bouche')})
