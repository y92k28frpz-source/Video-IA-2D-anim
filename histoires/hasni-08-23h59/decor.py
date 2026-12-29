# Le studio de « 23H59 » pour Blender. Hasni est assis en (0,0), il regarde vers +y : console, vitre, cabine. Derrière lui (y<0) : la pièce, le sapin, la porte.
import bpy, bmesh, math, random, os
import numpy as np
from mathutils import Vector, Matrix
sc = col = None; M = {}; G = {}; GR = []
AL = random.Random(4); ZA = .30; YV = 1.25
def noeuds(n): m = bpy.data.materials.new(n); m.use_nodes = True; M[n] = m; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']
def mat(n, c, r=.6, met=0, em=None, ef=0, bump=0, ech=40, sheen=0, var=0):
    m, T, b = noeuds(n); I = b.inputs; I['Base Color'].default_value = (*c, 1); I['Roughness'].default_value = r; I['Metallic'].default_value = met; I['Sheen Weight'].default_value = sheen
    if em: I['Emission Color'].default_value = (*em, 1); I['Emission Strength'].default_value = ef; m.cycles.emission_sampling = 'NONE'
    if bump or var:
        co = T.nodes.new('ShaderNodeTexCoord'); no = T.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = ech; no.inputs['Detail'].default_value = 6; T.links.new(co.outputs['Object'], no.inputs['Vector'])
        if bump: bu = T.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump; bu.inputs['Distance'].default_value = .004; T.links.new(no.outputs['Fac'], bu.inputs['Height']); T.links.new(bu.outputs['Normal'], I['Normal'])
        if var: ra = T.nodes.new('ShaderNodeMapRange'); ra.inputs['To Min'].default_value = max(.05, r - var); ra.inputs['To Max'].default_value = min(1, r + var); T.links.new(no.outputs['Fac'], ra.inputs['Value']); T.links.new(ra.outputs['Result'], I['Roughness'])
    return m
def force(n, v): M[n].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = v
def range_(o): GR and setattr(o, 'parent', GR[-1]); return o
class groupe:                       # with groupe('console', pos): tout ce qui est créé dedans bouge ensemble
    def __init__(s, n, p=(0, 0, 0), r=(0, 0, 0)): s.e = bpy.data.objects.new(n, None); col.objects.link(s.e); s.e.location = p; s.e.rotation_euler = r; s.e['p'] = p; s.e['r'] = r; s.n = n; G[n] = s.e
    def __enter__(s):
        if GR: s.e.parent = GR[-1]
        GR.append(s.e); return s.e
    def __exit__(s, *a): GR.pop()
def objet(n, V, F, m, lisse=False, uv=None):
    me = bpy.data.meshes.new(n); me.from_pydata(V, [], F); me.materials.append(m if not isinstance(m, str) else M[m]); o = bpy.data.objects.new(n, me); col.objects.link(o)
    if lisse: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if uv: l = me.uv_layers.new(); l.data.foreach_set('uv', [c for f in F for i in f for c in uv[i]])
    return range_(o)
def bm_objet(bm, n, m, p, rot, lisse=0): me = bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); me.materials.append(M[m] if isinstance(m, str) else m); o = bpy.data.objects.new(n, me); col.objects.link(o); o.location = p; o.rotation_euler = rot; lisse and (me.polygons.foreach_set('use_smooth', [True] * len(me.polygons)), me.set_sharp_from_angle(angle=.7)); return range_(o)
def boite(p, d, m, b=.004, rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=d, verts=bm.verts)
    if b: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(b, min(d) * .45), segments=2, affect='EDGES', profile=.7)
    return bm_objet(bm, 'b', m, p, rot, 1 if b else 0)
def cyl(p, r, h, m, rot=(0, 0, 0), r2=None, v=28): bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else r2, depth=h); return bm_objet(bm, 'c', m, p, rot, 1)
def boule(p, r, m, s=12): bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=s + 4, v_segments=s, radius=r); return bm_objet(bm, 's', m, p, (0, 0, 0), 1)
def tube(P, r, m, n=8):
    P = [Vector(p) for p in P]; V = []; F = []
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(0, i - 1)]).normalized(); a = d.cross(Vector((.13, .21, .97))).normalized(); b = d.cross(a); V += [p + (a * math.cos(k / n * 6.2832) + b * math.sin(k / n * 6.2832)) * r for k in range(n)]
    for i in range(len(P) - 1): F += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    return objet('t', V, F, m, True)
def zone(n, p, vers, t, c, w=0, t2=None):
    l = bpy.data.lights.new(n, 'AREA'); l.size = t; l.color = c; l.energy = w
    if t2: l.shape = 'RECTANGLE'; l.size_y = t2
    o = bpy.data.objects.new(n, l); col.objects.link(o); G[n] = o; vise(o, p, vers); o.visible_camera = False; o.visible_glossy = False; return range_(o)
def vise(o, p, vers): o.location = p; o.rotation_euler = (Vector(vers) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
def point(n, p, r, c, w=0): l = bpy.data.lights.new(n, 'POINT'); l.shadow_soft_size = r; l.color = c; l.energy = w; o = bpy.data.objects.new(n, l); col.objects.link(o); o.location = p; o.visible_camera = o.visible_glossy = False; G[n] = o; return o
def image_mat(n, f, em=1., rug=.2, vide=False):
    m, T, b = noeuds(n); i = T.nodes.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(f, check_existing=False); I = b.inputs; I['Roughness'].default_value = rug
    if em: I['Base Color'].default_value = (0, 0, 0, 1); T.links.new(i.outputs[0], I['Emission Color']); I['Emission Strength'].default_value = em; m.cycles.emission_sampling = 'FRONT'
    else: T.links.new(i.outputs[0], I['Base Color'])
    m['img'] = i.name; return m
FROID, ROUGE, CHAUD, BLEU = (.35, .58, 1), (1, .045, .02), (1, .55, .25), (.07, .26, 1)
def dalles(x0, x1, z0, z1, y, ry=1, ax='y'):
    V = []; F = []; p = .28; i = 0; x = x0
    while x < x1 - .05:
        z = z0; j = 0
        while z < z1 - .05:
            for k in range(5):
                a, b = k * p / 5, (k + 1) * p / 5; m = (a + b) / 2; h = .05; P = [(x + a, 0, z), (x + a, 0, z + p), (x + m, h, z + p), (x + m, h, z), (x + b, 0, z), (x + b, 0, z + p)] if (i + j) % 2 else [(x, 0, z + a), (x + p, 0, z + a), (x + p, h, z + m), (x, h, z + m), (x, 0, z + b), (x + p, 0, z + b)]
                n = len(V); V += [(q[0], y - q[1] * ry, q[2]) if ax == 'y' else (y - q[1] * ry, q[0], q[2]) for q in P]; F += [(n, n + 1, n + 2, n + 3), (n + 3, n + 2, n + 5, n + 4)]
            z += p + .004; j += 1
        x += p + .004; i += 1
    return objet('dalles', V, F, 'mousse')
def ecrit(f, larg, haut, fn):
    from PIL import Image, ImageDraw, ImageFont; im = Image.new('RGB', (larg, haut)); fn(im, ImageDraw.Draw(im), lambda s, g=1: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if g else ''), s)); im.save(f)
def construit(TMP):
    global sc, col
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection; L = math.pi / 2
    mat('noir', (.012, .012, .014), .35, var=.15, ech=12); mat('mousse', (.022, .024, .030), .95); mat('bois', (.060, .028, .015), .32, bump=.25, ech=9, var=.16); mat('metal', (.35, .36, .38), .28, 1, var=.12, ech=30); mat('sol', (.026, .019, .016), .24, bump=.12, ech=6, var=.14); mat('mur', (.045, .050, .060), .8, bump=.5, ech=20); mat('cuir', (.016, .013, .012), .42, bump=.5, ech=260); mat('papier', (.55, .53, .48), .8); mat('tapis', (.090, .014, .012), .95, bump=.8, ech=400); mat('tapis2', (.20, .13, .06), .95, bump=.8, ech=400); mat('laiton', (.65, .42, .14), .22, 1); mat('blanc', (.5, .5, .48), .5); mat('gravat', (.10, .10, .11), .9, bump=.8, ech=60)
    for i, (c, f) in enumerate([((.05, .9, .25), 5), ((1, .25, .03), 6), ((1, .02, .02), 8), ((.1, .35, 1), 7)]): mat('l%d' % i, (0, 0, 0), .4, em=c, ef=f)
    for i, c in enumerate([(1, .32, .06), (1, .04, .02), (.08, .25, 1), (1, .5, .15)]): mat('a%d' % i, (.02, .02, .02), .2, em=c, ef=20)
    for i in range(5): mat('neon%d' % i, (.3, .3, .3), .4, em=(.55, .75, 1), ef=0)
    mat('secours', (.2, .01, .01), .3, em=(1, .03, .015), ef=0)
    # ---- murs
    boite((0, -.6, -.05), (4.6, 9, .1), 'sol', 0); boite((0, -.6, 2.66), (4.6, 9, .1), 'mur', 0)
    for x in (-1.95, 1.95): boite((x, -.6, 1.3), (.1, 9, 2.7), 'mur', 0)
    with groupe('fond'): boite((0, 3.45, 1.3), (4, .1, 2.7), 'mur', 0); dalles(-1.88, 1.88, 0, 2.6, 3.40)
    boite((-.55, -4.25, 1.3), (2.8, .1, 2.7), 'mur', 0); boite((1.80, -4.25, 1.3), (.35, .1, 2.7), 'mur', 0); boite((1.25, -4.25, 2.3), (.9, .1, .75), 'mur', 0)
    dalles(-4.1, 3.3, .0, 2.6, -1.90, -1, 'x'); dalles(-3.0, 3.3, .0, 2.6, 1.90, 1, 'x'); dalles(-1.88, .78, .85, 2.6, -4.20, -1)
    # ---- porte (gond à droite) : ouverte sur un couloir noir
    boite((.80, -4.2, .97), (.07, .16, 1.95), 'bois'); boite((1.67, -4.2, .97), (.07, .16, 1.95), 'bois'); boite((1.235, -4.2, 1.95), (.94, .16, .07), 'bois')
    with groupe('porte', (1.63, -4.17, 0)):
        boite((-.395, 0, .96), (.78, .045, 1.88), 'bois', .008); [boite((-.395, .026, z), (.56, .012, h), 'bois', .006) for z, h in ((.50, .62), (1.38, .78))]; cyl((-.71, .06, .92), .011, .10, 'laiton', (L, 0, 0)); boite((-.66, .10, .92), (.13, .018, .018), 'laiton'); boite((-.71, .028, .90), (.05, .01, .20), 'laiton')
    boite((1.235, -4.10, 2.12), (.30, .06, .11), 'noir'); boite((1.235, -4.065, 2.12), (.26, .01, .075), 'secours', 0)
    # ---- cloison et vitre
    boite((0, YV, .36), (3.9, .14, .72), 'bois', 0); boite((0, YV, 2.47), (3.9, .14, .34), 'mur', 0); [boite((x, YV, 1.5), (.5, .14, 1.6), 'mur', 0) for x in (-1.70, 1.70)]
    for z in (.74, 2.27): boite((0, YV, z), (2.94, .20, .055), 'noir', .008)
    for x in (-1.45, 1.45): boite((x, YV, 1.5), (.055, .20, 1.55), 'noir', .008)
    vm, T, b = noeuds('vitre'); tr = T.nodes.new('ShaderNodeBsdfTransparent'); gl = T.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .02; fr = T.nodes.new('ShaderNodeFresnel'); fr.inputs['IOR'].default_value = 1.35; x = T.nodes.new('ShaderNodeMixShader'); T.links.new(fr.outputs[0], x.inputs[0]); T.links.new(tr.outputs[0], x.inputs[1]); T.links.new(gl.outputs[0], x.inputs[2]); T.links.new(x.outputs[0], T.nodes['Material Output'].inputs['Surface'])
    with groupe('vitre'): boite((0, YV, 1.5), (2.86, .008, 1.5), 'vitre', 0)
    # ---- cabine
    with groupe('micro', (.72, 2.35, 0)): cyl((0, 0, .62), .010, 1.24, 'metal'); cyl((0, 0, .012), .14, .024, 'noir'); cyl((0, 0, 1.33), .030, .17, 'metal'); cyl((0, 0, 1.43), .031, .05, 'noir', r2=.018); tube([(.10 * math.cos(a / 12 * 6.283), -.12, 1.33 + .10 * math.sin(a / 12 * 6.283)) for a in range(13)], .004, 'noir')
    # ---- console : bois, deux rangées de vu-mètres, tranches, curseurs
    with groupe('console', (0, .56, .56)):
        boite((0, .02, -.04), (2.3, .62, .07), 'bois', .012); boite((0, .02, -.32), (2.1, .40, .52), 'noir', .01); boite((0, -.02, .012), (2.2, .52, .04), 'noir', .008); boite((0, .27, .07), (2.2, .10, .14), 'noir', .01, (-.35, 0, 0)); [boite((s * 1.17, .02, .02), (.05, .66, .20), 'bois', .012) for s in (-1, 1)]
        mat('cad', (.7, .5, .2), .4, em=(1, .55, .18), ef=1.6)
        for i in range(10): boite((-.95 + i * .21, .222, .078), (.15, .008, .075), 'cad', .003, (-.35, 0, 0)); boite((-.95 + i * .21 + .02 * math.sin(i * 5), .215, .072), (.003, .003, .060), 'noir', 0, (-.35, .5 * math.sin(i * 3.3), 0))
        for i in range(40):
            x = -1.05 + i * .0538
            for j in range(4): cyl((x, .165 - j * .046, .044), .0088, .022, 'noir' if (i // 4 + j) % 3 else 'metal', v=12)
            boite((x, -.13, .033), (.004, .15, .003), 'noir', 0); boite((x, -.19 + .11 * AL.random(), .042), (.016, .030, .016), 'metal' if i % 8 else 'blanc', .003); boite((x, .200, .036), (.008, .008, .006), 'l%d' % (AL.choice([0, 0, 0, 1, 3]) if AL.random() < .6 else 2), 0)
    # ---- écran de contrôle, orienté vers Hasni
    ecrit(TMP + '/session.png', 640, 400, lambda im, d, f: (d.rectangle((0, 0, 640, 400), (7, 10, 18)), [d.rectangle((90, 20 + j * 46, 630, 58 + j * 46), (13, 20, 36)) for j in range(8)], [d.line((90 + i, 39 + j * 46 - h, 90 + i, 39 + j * 46 + h), [(40, 130, 220), (190, 60, 50), (50, 170, 110)][j % 3]) for j in range(8) for i in range(0, 540, 2) for h in [abs(math.sin(i * .11 + j) * math.sin(i * .013 * (j + 2)) * 17 * AL.random())]], [d.text((8, 32 + j * 46), t, (120, 140, 170), f(13, 0)) for j, t in enumerate(['Voix', 'Derbouka', 'Synthé', 'Basse', 'Choeur', 'Gasba', 'Réverb', 'Master'])], d.line((330, 10, 330, 390), (230, 230, 240), 2)))
    ecrit(TMP + '/noir.png', 640, 400, lambda im, d, f: None)
    with groupe('ecran', (-.52, .72, .60), (0, 0, .62)):
        boite((0, .012, .185), (.50, .028, .325), 'noir', .008); cyl((0, .03, .02), .016, .06, 'noir'); boite((0, .03, -.005), (.20, .14, .012), 'noir'); image_mat('mecran', TMP + '/noir.png', 1.4); x, y, z = .235, -.0035, .185; objet('dalle', [(-x, y, z - .147), (x, y, z - .147), (x, y, z + .147), (-x, y, z + .147)], [(0, 1, 2, 3)], 'mecran', uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    # ---- enceintes
    def enceinte(n, x, y, z, r):
        with groupe(n, (x, y, z), (0, 0, r)): boite((0, 0, .17), (.20, .20, .34), 'noir', .012); cyl((0, -.102, .12), .076, .012, 'metal', (L, 0, 0)); cyl((0, -.106, .12), .066, .012, 'mousse', (L, 0, 0), .05); boule((0, -.106, .12), .024, 'noir'); cyl((0, -.102, .265), .030, .012, 'metal', (L, 0, 0)); boule((0, -.104, .265), .015, 'noir'); boite((.07, -.102, .03), (.006, .004, .006), 'l3', 0)
    enceinte('enc1', -.98, .90, .64, .35); enceinte('enc2', .98, .90, .64, -.35)
    # ---- fauteuil à roulettes
    with groupe('fauteuil', (0, -.02, 0)):
        boite((0, 0, ZA - .035), (.40, .38, .075), 'cuir', .03); boite((0, -.225, ZA + .235), (.38, .065, .42), 'cuir', .028, (.08, 0, 0)); cyl((0, 0, .15), .022, .22, 'metal'); [boite((s * .215, .01, ZA + .115), (.035, .24, .03), 'cuir', .012) for s in (-1, 1)]; [boite((s * .215, .0, ZA + .04), (.02, .03, .14), 'metal') for s in (-1, 1)]; [(boite((.10 * math.cos(a), .10 * math.sin(a), .055), (.20, .030, .022), 'metal', .006, (0, 0, a)), boule((.19 * math.cos(a), .19 * math.sin(a), .022), .022, 'noir')) for a in [i * 1.2566 for i in range(5)]]
    # ---- petites choses posées sur la console et la table
    with groupe('tasse', (.42, .40, .60)): cyl((0, 0, .035), .028, .07, 'blanc', r2=.032); cyl((0, 0, .069), .027, .003, 'bois'); tube([(.030 + .018 * math.sin(a / 8 * 3.1416), 0, .055 - .04 * a / 8) for a in range(9)], .004, 'blanc')
    with groupe('boite', (.20, .37, .601)): cyl((0, 0, .007), .030, .014, 'laiton'); cyl((0, 0, .0145), .024, .002, 'metal')
    with groupe('table', (-.62, -2.42, 0)):   # deuxième console, celle qu'il frappe
        boite((0, 0, .35), (.50, 1.15, .66), 'noir', .012); boite((0, 0, .69), (.54, 1.2, .035), 'bois', .01); boite((0, 0, .72), (.42, 1.0, .035), 'noir', .008)
        for i in range(16): [cyl((-.15 + j * .06, -.45 + i * .06, .745), .009, .020, 'metal' if j % 2 else 'noir', v=12) for j in range(4)]; boite((.13, -.45 + i * .06, .742), (.07 * 1.6, .003, .003), 'noir', 0); boite((.10 + .07 * AL.random(), -.45 + i * .06, .750), (.028, .015, .014), 'blanc', .003); boite((-.185, -.45 + i * .06, .741), (.007, .007, .005), 'l%d' % (i % 4), 0)
        for k in range(4): boite((.252, -.40 + k * .27, .35), (.012, .24, .52), 'metal', .004); [boite((.262, -.40 + k * .27 + .05 * (q - 1.5), .52), (.006, .008, .008), 'l%d' % ((k + q) % 4), 0) for q in range(4)]
    objet('tapis', [(-1.0, -3.4, .004), (1.0, -3.4, .004), (1.0, -1.1, .004), (-1.0, -1.1, .004)], [(0, 1, 2, 3)], 'tapis'); [boite((s * .93, -2.25, .006), (.05, 2.2, .004), 'tapis2', 0) for s in (-1, 1)]; [boite((0, y, .006), (1.9, .05, .004), 'tapis2', 0) for y in (-3.33, -1.17)]
    # guitare / oud contre le mur, disques d'or, câbles
    with groupe('oud', (1.55, -.55, 0), (0, -.20, 0)): bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=18, radius=1); bmesh.ops.scale(bm, vec=(.09, .17, .24), verts=bm.verts); bm_objet(bm, 'o', 'bois', (0, 0, .30), (0, 0, 0), 1); boite((-.02, 0, .68), (.022, .035, .40), 'noir'); boite((.03, 0, .90), (.12, .03, .03), 'bois', .006, (0, .6, 0)); cyl((-.088, 0, .33), .035, .004, 'noir', (0, L, 0))
    for i, y in enumerate((-.9, -.3, .3)):
        with groupe('or%d' % i, (-1.83, y, 1.62)): boite((0, 0, 0), (.02, .40, .46), 'noir', .006); cyl((.014, 0, .03), .15, .006, 'laiton', (0, L, 0), v=48); cyl((.018, 0, .03), .05, .006, 'noir', (0, L, 0)); boite((.014, 0, -.17), (.006, .18, .05), 'laiton', .002)
    for k in range(7): x = -.9 + k * .3; tube([(x + .22 * math.sin(i * .5 + k), -.2 - .10 * i + .06 * math.sin(i * .9 + k * 2), .012) for i in range(14)], .006, 'noir', 6)
    with groupe('canape', (1.50, -2.55, 0)): boite((0, 0, .17), (.62, 1.30, .22), 'cuir', .05); boite((.26, 0, .42), (.16, 1.30, .45), 'cuir', .06); [boite((0, s * .66, .28), (.62, .14, .36), 'cuir', .05) for s in (-1, 1)]; [boite((-.03, s * .31, .31), (.50, .60, .10), 'cuir', .04) for s in (-1, 1)]
    # ---- sapin
    m = mat('aig', (.014, .050, .026), .55)
    with groupe('sapin', (1.25, -1.35, 0)):
        h = 1.62; V = []; F = []
        for i in range(9000):
            u = AL.random() ** .7; z = .22 + u * (h - .22); et = .85 + .15 * math.sin(z * 34); R = (.50 * (1 - u) + .03) * et; a = AL.random() * 6.283; r = R * (.35 + .65 * AL.random()); q = Vector((math.cos(a) * r, math.sin(a) * r, z - r * .30)); d = Vector((math.cos(a) + AL.uniform(-.7, .7), math.sin(a) + AL.uniform(-.7, .7), AL.uniform(-.5, .5))).normalized() * AL.uniform(.045, .085); s = d.cross(Vector((0, 0, 1))).normalized() * .0026; n = len(V); V += [q - s, q + s, q + d]; F.append((n, n + 1, n + 2))
        objet('aig', V, F, 'aig'); cyl((0, 0, .14), .035, .28, 'bois'); cyl((0, 0, .06), .13, .12, 'tapis', r2=.15); mat('bl', (.50, .02, .02), .12, 1); mat('bo', (.70, .42, .10), .15, 1)
        for i in range(34): u = AL.random() * .92; a = AL.random() * 6.3; R = .50 * (1 - u) + .03; boule((math.cos(a) * R, math.sin(a) * R, .20 + u * (h - .3) - R * .3), .026, 'bl' if i % 2 else 'bo')
        V = []; [V.extend([(0, .10 * math.sin(k * .6283) * (1 if k % 2 == 0 else .4), h + .05 + .10 * math.cos(k * .6283) * (1 if k % 2 == 0 else .4))]) for k in range(10)]; objet('etoile', [(-.012, 0, h + .05), (.012, 0, h + .05)] + V, [(0, 2 + k, 2 + (k + 1) % 10) for k in range(10)] + [(1, 2 + (k + 1) % 10, 2 + k) for k in range(10)], 'a3')
        with groupe('gsapin'):
            tube([((.50 * (1 - i / 160) + .05) * math.cos(i * .2875), (.50 * (1 - i / 160) + .05) * math.sin(i * .2875), .20 + i / 160 * (h - .27) - (.5 * (1 - i / 160)) * .22) for i in range(160)], .0025, 'noir', 5)
            for i in range(96): u = i / 96; a = u * 46; R = .50 * (1 - u) + .055; boule((math.cos(a) * R, math.sin(a) * R, .20 + u * (h - .27) - (.5 * (1 - u)) * .22), .0085, 'a%d' % (i % 4), 6)
        for i in range(5): boite((AL.uniform(-.35, .35), -.30 - .1 * AL.random(), .06), (.16, .13, .12), ['tapis', 'laiton', 'bl', 'cuir', 'bo'][i], .006, (0, 0, AL.random()))
    def guirlande(n, A, B, k=26, fl=.13):
        with groupe(n):
            P = [Vector(A).lerp(Vector(B), i / (k - 1)) - Vector((0, 0, fl * 4 * (i / (k - 1)) * (1 - i / (k - 1)) + .012 * math.sin(i * 2.1))) for i in range(k)]; tube(P, .0028, 'noir', 5); [boule(p - Vector((0, 0, .010)), .0092, 'a%d' % (i % 4), 6) for i, p in enumerate(P)]
    guirlande('gu1', (-1.42, YV - .11, 2.25), (0, YV - .11, 2.25)); guirlande('gu2', (0, YV - .11, 2.25), (1.42, YV - .11, 2.25)); guirlande('gu3', (-1.86, 1.1, 2.35), (-1.86, -1.4, 2.35), 36); guirlande('gu4', (-1.86, -1.4, 2.35), (-1.86, -4.1, 2.35), 36); guirlande('gu5', (1.86, 1.1, 2.35), (1.86, -1.4, 2.35), 36); guirlande('gu6', (-1.8, -4.14, 2.45), (1.8, -4.14, 2.45), 48)
    # ---- tubes du plafond, l'un après l'autre
    YN = (.35, -.75, -1.70, -2.60, -3.50)
    for i, y in enumerate(YN):
        with groupe('tube%d' % i, (0, y, 2.52)): boite((0, 0, .03), (1.3, .10, .05), 'noir'); setattr(cyl((0, 0, -.012), .014, 1.2, 'neon%d' % i, (0, L, 0)), 'visible_glossy', False); zone('zn%d' % i, (0, 0, -.05), (0, 0, -2), 1.2, (.45, .68, 1), 0, .12)
    # ---- caméra de surveillance
    with groupe('camsurv', (-1.45, 1.10, 2.42)): cyl((0, 0, 0), .035, .13, 'blanc', (L, 0, .8)); boule((.03, -.05, -.02), .012, 'l2')
    # ---- téléphone (écran « MOI ») et pincée de chemma
    def tel(im, d, f):
        [d.line((0, y, 310, y), tuple(int(a + (b - a) * y / 650) for a, b in zip((26, 34, 58), (6, 8, 16)))) for y in range(650)]; c = lambda s, y, g, k: d.text((155, y), s, k, f(g), anchor='mm'); c('23:59', 40, 22, (200, 210, 230)); c('Appel entrant', 105, 22, (150, 170, 205)); d.ellipse((85, 150, 225, 290), (70, 84, 120)); d.ellipse((130, 180, 180, 230), (190, 200, 222)); d.pieslice((108, 232, 202, 320), 180, 360, (190, 200, 222)); c('MOI', 345, 52, (255, 255, 255)); c('(ton numéro)', 392, 21, (150, 170, 205)); d.ellipse((38, 500, 118, 580), (226, 48, 52)); d.ellipse((192, 500, 272, 580), (44, 196, 96)); c('Refuser', 606, 17, (200, 205, 220)) if 0 else None
    ecrit(TMP + '/tel.png', 310, 650, tel)
    with groupe('tel'): boite((0, 0, 0), (.070, .140, .011), 'noir', .006); image_mat('mtel', TMP + '/tel.png', 2.2, .1); x, y, z = .0315, .066, .0058; objet('et', [(-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)], [(0, 1, 2, 3)], 'mtel', uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    mat('chemma', (.050, .026, .010), .8, bump=1, ech=900)
    with groupe('pincee'): boule((0, 0, 0), .0085, 'chemma', 8); [boule((AL.uniform(-.007, .007), AL.uniform(-.007, .007), AL.uniform(-.007, .007)), .004, 'chemma', 5) for _ in range(9)]
    # ---- poussière en suspension, une seule pièce
    def semis(n, k, boite_, r0, r1, m):
        V = []; F = []
        for i in range(k): p = Vector([AL.uniform(*b) for b in boite_]); r = AL.uniform(r0, r1); j = len(V); V += [p + Vector(q) * r for q in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]; F += [(j + a, j + b, j + c) for a, b, c in ((0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5))]
        with groupe(n): return objet(n, V, F, m)
    mat('pou', (.8, .8, .8), .6); semis('poussiere', 700, ((-1.7, 1.7), (-3.8, 1.1), (.3, 2.3)), .0006, .0016, 'pou')
    # ---- brume
    m, T, b = noeuds('brume'); T.nodes.remove(b); v = T.nodes.new('ShaderNodeVolumeScatter'); v.name = 'V'; v.inputs['Density'].default_value = .035; v.inputs['Anisotropy'].default_value = .35; T.links.new(v.outputs[0], T.nodes['Material Output'].inputs['Volume']); G['brume'] = boite((0, -.4, 1.3), (3.79, 7.6, 2.59), 'brume', 0)
    # ================= EFFETS
    def feu(n, c1, c2, e, ech, seuil=.5, axe='Z'):   # flamme d'énergie : émission trouée par du bruit, plus dense au bord
        m, T, b = noeuds(n); T.nodes.remove(b); N = T.nodes.new; Lk = T.links.new; co = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.name = 'MAP'; Lk(co.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = ech; no = N('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1; no.inputs['Detail'].default_value = 3; no.inputs['Distortion'].default_value = 1.2; Lk(mp.outputs[0], no.inputs[0]); r = N('ShaderNodeMapRange'); r.name = 'SEUIL'; r.inputs['From Min'].default_value = seuil; r.inputs['From Max'].default_value = seuil + .22; Lk(no.outputs[0], r.inputs[0]); lw = N('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; Lk(r.outputs[0], mu.inputs[0]); Lk(lw.outputs['Facing'], mu.inputs[1]); f = N('ShaderNodeMath'); f.name = 'FORCE'; f.operation = 'MULTIPLY'; f.inputs[1].default_value = 1; f.use_clamp = True; Lk(mu.outputs[0], f.inputs[0]); em = N('ShaderNodeEmission'); em.name = 'EM'; em.inputs[1].default_value = e; mc = N('ShaderNodeMix'); mc.data_type = 'RGBA'; mc.inputs[6].default_value = (*c1, 1); mc.inputs[7].default_value = (*c2, 1); Lk(r.outputs[0], mc.inputs[0]); Lk(mc.outputs[2], em.inputs[0]); tr = N('ShaderNodeBsdfTransparent'); x = N('ShaderNodeMixShader'); Lk(f.outputs[0], x.inputs[0]); Lk(tr.outputs[0], x.inputs[1]); Lk(em.outputs[0], x.inputs[2]); Lk(x.outputs[0], T.nodes['Material Output'].inputs['Surface']); m.cycles.emission_sampling = 'NONE'
    def tour(n, prof, m, seg=48, axe='z'):
        V = []; F = []
        for (r, z) in prof: V += [(r * math.cos(k / seg * 6.2832), r * math.sin(k / seg * 6.2832), z) if axe == 'z' else (r * math.cos(k / seg * 6.2832), z, r * math.sin(k / seg * 6.2832)) for k in range(seg)]
        for i in range(len(prof) - 1): F += [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for k in range(seg)]
        with groupe(n): return objet(n, V, F, m, True)
    feu('faura', (.015, .10, 1), (.16, .46, 1), 7, (5, 5, 1.6), .50); tour('aura', [(.30, .02), (.42, .18), (.42, .55), (.36, .95), (.27, 1.35), (.14, 1.70), (.02, 1.95)], 'faura'); feu('faura2', (.01, .07, 1), (.10, .34, 1), 5, (4, 4, 1.1), .52); tour('aura2', [(.42, .01), (.60, .15), (.58, .60), (.46, 1.1), (.30, 1.6), (.08, 2.2)], 'faura2')
    def lueur(n, c, e): m, T, b = noeuds(n); T.nodes.remove(b); em = T.nodes.new('ShaderNodeEmission'); em.name = 'EM'; em.inputs[0].default_value = (*c, 1); em.inputs[1].default_value = e; T.links.new(em.outputs[0], T.nodes['Material Output'].inputs['Surface']); m.cycles.emission_sampling = 'NONE'
    lueur('coeur', (.62, .82, 1), 30); lueur('etin', (.12, .42, 1), 40); feu('fballe', (.015, .10, 1), (.18, .5, 1), 12, (18, 18, 18), .42)
    with groupe('balle'): boule((0, 0, 0), .60, 'coeur', 20); boule((0, 0, 0), 1, 'fballe', 24)
    feu('frayon', (.012, .09, 1), (.14, .44, 1), 11, (7, 1.2, 7), .40)
    tour('rayon', [(.02, 0), (.45, .05), (.62, .35), (.62, 6)], 'coeur', 36, 'y'); tour('rayon2', [(.05, -.04), (.75, .05), (1, .40), (1.05, 6)], 'frayon', 48, 'y')
    lueur('trait', (.22, .52, 1), 34); G['eclairs'] = None
    semis('etincelles', 260, ((-.75, .75), (-.75, .75), (0, 2)), .003, .008, 'etin')
    # débris : objets séparés, trajectoires calculées
    G['debris'] = []; mts = ['noir', 'bois', 'mousse', 'metal', 'cuir', 'gravat']
    for i in range(90):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, 'co', Vector([c * s * AL.uniform(.6, 1.2) for c, s in zip(v.co, sz)])) for sz in [[AL.uniform(.02, .11) for _ in range(3)]] for v in bm.verts]; o = bm_objet(bm, 'deb', mts[i % 6], (0, 0, -5), (0, 0, 0)); G['debris'].append((o, [AL.random() for _ in range(8)]))
    mat('eclat', (.7, .85, .95), .05); M['eclat'].node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value = .55; G['eclats'] = []
    for i in range(130): r = AL.uniform(.025, .10); o = objet('ecl', [(r * math.cos(a), 0, r * math.sin(a)) for a in (0, 1.9 + AL.random(), 4 + AL.random())], [(0, 1, 2)], 'eclat'); o.location = (0, 0, -5); G['eclats'].append((o, [AL.random() for _ in range(8)]))
    G['feuilles'] = []
    for i in range(26): o = objet('f', [(-.07, -.10, .006), (.07, -.10, 0), (.07, .10, .01), (-.07, .10, .004), (0, 0, .018)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'papier'); q = [AL.random() for _ in range(8)]; o.location = (-.9 + 1.7 * q[0], -.5 - 3.2 * q[1], .008); o.rotation_euler = (0, 0, q[2] * 6); o['p'] = tuple(o.location); G['feuilles'].append((o, q))
    # boule d'explosion
    feu('fexplo', (.02, .12, 1), (.35, .65, 1), 16, (2.2, 2.2, 2.2), .40)
    with groupe('explo'): boule((0, 0, 0), 1, 'fexplo', 40); boule((0, 0, 0), .8, 'coeur', 24)
    # ================= RUINES
    with groupe('ruine'):
        for i in range(260): a = AL.random(); s = AL.uniform(.02, .16) * (1 - .5 * a); boite((AL.uniform(-1.8, 1.8), AL.uniform(-3.8, 3.4), s * .35), (s, s * AL.uniform(.4, 1.2), s * AL.uniform(.3, .9)), mts[i % 6], .003, (AL.random() * 3, AL.random() * 3, AL.random() * 6))
        for i in range(150): r = AL.uniform(.02, .10); o = objet('e', [(r * math.cos(a), r * math.sin(a), .004) for a in (0, 1.9 + AL.random(), 4 + AL.random())], [(0, 1, 2)], 'eclat'); o.location = (AL.uniform(-1.6, 1.6), AL.uniform(-2.6, 2.4), .006); o.rotation_euler = (AL.uniform(-.2, .2), AL.uniform(-.2, .2), AL.random() * 6)
        for i in range(9): boite((AL.uniform(-1.6, 1.6), AL.uniform(-2.6, 2.9), AL.uniform(.1, .5)), (AL.uniform(.5, 1.1), .03, .30), 'mousse' if i % 2 else 'bois', .004, (AL.uniform(-1, 1), AL.uniform(-.7, .7), AL.random() * 6))
        for i in range(12): x, y = AL.uniform(-1.6, 1.6), AL.uniform(-2.5, 2.5); tube([(x + .03 * math.sin(k * 1.3 + i), y + .03 * math.cos(k + i), 2.6 - k * .11) for k in range(AL.randint(4, 11))], .006, 'noir', 6)
        for i in range(14): a = -.2 + i * .52; r = 1.0 + .25 * AL.random(); boite((r * math.cos(a) * 1.0, 3.42, 1.25 + r * math.sin(a)), (.5, .16, .4), 'gravat', .02, (0, -a + AL.uniform(-.4, .4), 0))
    # ---- lumières principales (réglées plan par plan)
    zone('cle', (-1, 1, 2), (0, 0, 1), .5, FROID); zone('contre', (1, -1, 2), (0, 0, 1), .4, ROUGE); zone('fill', (0, 1, 1.6), (0, 0, 1), .9, FROID); zone('cabine', (0, 3.2, 2.45), (-.1, 1.9, 1.2), .5, FROID); zone('cabine2', (1.2, 1.7, 2.3), (-.1, 1.95, 2.0), .3, FROID); zone('urg', (1.235, -3.98, 2.10), (0, -2.2, 1.0), .28, ROUGE); zone('lune', (.4, 5.2, 3.2), (0, -1, .4), 1.0, (.45, .65, 1)); zone('lecran', (-.45, .64, .80), (0, 0, .95), .3, (.55, .75, 1)); zone('ltel', (0, 0, 0), (0, 0, 1), .06, (.6, .75, 1)); point('sapinL', (1.15, -1.75, .8), .3, CHAUD); point('guL', (0, 1.0, 2.1), .4, (1, .42, .16)); point('auraL', (0, 0, 1), .25, BLEU); point('balleL', (0, 0, 1), .10, (.12, .38, 1)); [point('rayL%d' % i, (0, i, 1), .20, (.09, .32, 1)) for i in range(4)]
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background'].inputs; b[0].default_value = (.01, .015, .03, 1); b[1].default_value = .10
    cd = bpy.data.cameras.new('cam'); c = bpy.data.objects.new('cam', cd); col.objects.link(c); sc.camera = c; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.clip_start = .02; cd.dof.use_dof = True; cd.dof.aperture_blades = 7; G['cam'] = c
    return sc
