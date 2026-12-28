# bv/bin/python blender_essai.py dossier_glb sortie.png plan [larg] [ech]
import bpy, sys, math, random
from mathutils import Vector, Euler
G, OUT, PLAN = sys.argv[1:4]; LARG = int(sys.argv[4]) if len(sys.argv) > 4 else 540; SPP = int(sys.argv[5]) if len(sys.argv) > 5 else 64
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection; random.seed(4)
def noeuds(n): m = bpy.data.materials.new(n); m.use_nodes = True; return m, m.node_tree, m.node_tree.nodes['Principled BSDF']
def mat(n, c, r=.6, met=0, em=None, ef=0, bump=0, ech=40, sheen=0, var=0):
    m, T, b = noeuds(n); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = met; b.inputs['Sheen Weight'].default_value = sheen
    if em: b.inputs['Emission Color'].default_value = (*em, 1); b.inputs['Emission Strength'].default_value = ef
    if bump or var:
        co = T.nodes.new('ShaderNodeTexCoord'); no = T.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = ech; no.inputs['Detail'].default_value = 8; T.links.new(co.outputs['Object'], no.inputs['Vector'])
        if bump: bu = T.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = bump; bu.inputs['Distance'].default_value = .004; T.links.new(no.outputs['Fac'], bu.inputs['Height']); T.links.new(bu.outputs['Normal'], b.inputs['Normal'])
        if var: ra = T.nodes.new('ShaderNodeMapRange'); ra.inputs['To Min'].default_value = max(.05, r - var); ra.inputs['To Max'].default_value = min(1, r + var); T.links.new(no.outputs['Fac'], ra.inputs['Value']); T.links.new(ra.outputs['Result'], b.inputs['Roughness'])
    return m
def boite(p, d, m, b=.004, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=p, rotation=rot); o = bpy.context.object; o.scale = d; bpy.ops.object.transform_apply(location=False, rotation=False); o.data.materials.append(m)
    if b: x = o.modifiers.new('b', 'BEVEL'); x.width = b; x.segments = 2
    return o
def cyl(p, r, h, m, rot=(0, 0, 0), r2=None, v=32):
    bpy.ops.mesh.primitive_cone_add(vertices=v, radius1=r, radius2=r if r2 is None else r2, depth=h, location=p, rotation=rot); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object, 'shade_auto_smooth') else None; return o
def boule(p, r, m): bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=r, location=p); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def zone(p, vers, taille, c, w, t2=None):
    l = bpy.data.lights.new('z', 'AREA'); l.size = taille; l.color = c; l.energy = w
    if t2: l.shape = 'RECTANGLE'; l.size_y = t2
    o = bpy.data.objects.new('z', l); col.objects.link(o); o.location = p; o.rotation_euler = (Vector(vers) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False; o.visible_glossy = w < 0; return o
# ---------- matières des personnages
def habille(objs, jn):
    F = {}
    for o in objs:
        m = o.data.materials[0]; n = __import__('re').sub(r'\.\d{3}$', '', m.name)
        if n in F: o.data.materials[0] = F[n]; continue
        F[n] = m; T = m.node_tree; b = T.nodes['Principled BSDF']; k = n.split('_'); hx = k[1]; lu = float(k[2][1:]); mp = int(k[3][1:]); peau = hx in ('e9b48f', 'dea27c', 'c98062', 'f0a78f') or n.startswith('visage')
        co = T.nodes.new('ShaderNodeTexCoord'); no = T.nodes.new('ShaderNodeTexNoise'); no.inputs['Detail'].default_value = 6; T.links.new(co.outputs['Object'], no.inputs['Vector']); bu = T.nodes.new('ShaderNodeBump'); T.links.new(no.outputs['Fac'], bu.inputs['Height']); T.links.new(bu.outputs['Normal'], b.inputs['Normal'])
        if peau:
            no.inputs['Scale'].default_value = 340 if not jn else 130; bu.inputs['Strength'].default_value = .38 if not jn else .75; bu.inputs['Distance'].default_value = .0012
            b.inputs['Subsurface Weight'].default_value = .35 if not jn else .15; b.inputs['Subsurface Radius'].default_value = (.022, .009, .005) if not jn else (.006, .006, .009); b.inputs['Subsurface Scale'].default_value = .6; b.inputs['Coat Weight'].default_value = .12; b.inputs['Coat Roughness'].default_value = .3; b.inputs['Roughness'].default_value = .48
            if n.startswith('visage'):
                im = [x for x in T.nodes if x.type == 'TEX_IMAGE'][0]; bw = T.nodes.new('ShaderNodeRGBToBW'); T.links.new(im.outputs['Color'], bw.inputs['Color']); r = T.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = .004; r.inputs['From Max'].default_value = .03; r.inputs['To Min'].default_value = .06; r.inputs['To Max'].default_value = .5; T.links.new(bw.outputs['Val'], r.inputs['Value']); T.links.new(r.outputs['Result'], b.inputs['Roughness'])
            elif jn: b.inputs['Base Color'].default_value = (.47, .44, .42, 1)
            else: c = b.inputs['Base Color'].default_value; b.inputs['Base Color'].default_value = (c[0] * .80, c[1] * .72, c[2] * .68, 1)
        elif mp == 256 and lu > .5: b.inputs['Roughness'].default_value = .55; b.inputs['Specular IOR Level'].default_value = .35; no.inputs['Scale'].default_value = 700; bu.inputs['Strength'].default_value = .7; bu.inputs['Distance'].default_value = .002
        elif lu > .6: b.inputs['Metallic'].default_value = 1; b.inputs['Roughness'].default_value = .22; bu.inputs['Strength'].default_value = 0
        else: no.inputs['Scale'].default_value = 420; bu.inputs['Strength'].default_value = .5; bu.inputs['Distance'].default_value = .0015; b.inputs['Roughness'].default_value = .82; b.inputs['Sheen Weight'].default_value = .25; b.inputs['Sheen Roughness'].default_value = .4
def perso(n, pos, rz, jn=False):
    a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{G}/pose{n}.glb'); N = [o for o in bpy.data.objects if o not in a]; O = [o for o in N if o.type == 'MESH']
    # tout en coordonnées monde
    for o in O:
        mw = o.matrix_world.copy(); o.parent = None; o.data.transform(mw); o.matrix_world.identity()
    for o in N:
        if o.type != 'MESH': bpy.data.objects.remove(o)
    if jn:      # corps étiré, tête de taille normale et amincie : la silhouette n'est plus humaine
        tete = {'visage'}; zc = 1.10
        def f(v, t):
            x, y, z = v
            if t: return (-.02 + (x * .86), y * .92 - .04, 2.03 + (z - zc) * 1.14)
            q = min(1, max(0, z / zc)); return (x * (.70 + .06 * q), y * .72 - .04 * q * q, z * 1.86)
        for o in O:
            zz = [v.co.z for v in o.data.vertices]; n0 = o.data.materials[0].name; t = n0.startswith('visage') or min(zz) > 1.09 and 'M1024' not in n0 and 'M512' not in n0
            for v in o.data.vertices: v.co = f(v.co, t)
            o.data.update()
    habille(O, jn); e = bpy.data.objects.new('P', None); col.objects.link(e)
    for o in O: o.parent = e; [setattr(p, 'use_smooth', True) for p in o.data.polygons]
    e.location = pos; e.rotation_euler = (0, 0, rz); return e
# ---------- le studio : la régie devant (y<0), la vitre à y=1.6, la cabine derrière
noir = mat('noir', (.012, .012, .014), .35, var=.15, ech=12); mousse = mat('mousse', (.022, .024, .030), .95, bump=.6, ech=300); bois_ = mat('bois', (.055, .026, .014), .32, bump=.25, ech=9, var=.16); metal = mat('metal', (.35, .36, .38), .28, 1, var=.12, ech=30); sol = mat('sol', (.022, .017, .015), .26, bump=.15, ech=6, var=.14); mur = mat('mur', (.05, .055, .065), .8, bump=.5, ech=20)
boite((0, 1, -.05), (7, 9, .1), sol, 0); boite((0, 1, 2.95), (7, 9, .1), mur, 0)
for x in (-2.3, 2.3): boite((x, 1, 1.45), (.1, 9, 3), mur, 0)
boite((0, 5.0, 1.45), (7, .1, 3), mur, 0)
import bmesh
def dalles(x0, x1, z0, z1, y, ry=0, ax='y'):
    bm = bmesh.new(); p = .30; i = 0
    x = x0
    while x < x1 - .05:
        z = z0; j = 0
        while z < z1 - .05:
            for k in range(5):
                a, b = k * p / 5, (k + 1) * p / 5; m = (a + b) / 2; h = .05
                P = [(x + a, 0, z), (x + a, 0, z + p), (x + m, -h, z + p), (x + m, -h, z), (x + b, 0, z), (x + b, 0, z + p)] if (i + j) % 2 else [(x, 0, z + a), (x + p, 0, z + a), (x + p, -h, z + m), (x, -h, z + m), (x, 0, z + b), (x + p, 0, z + b)]
                V = [bm.verts.new((q[0], y + q[1], q[2]) if ax == 'y' else (y + q[1] * ry, q[0], q[2])) for q in P]; bm.faces.new(V[:4]); bm.faces.new([V[3], V[2], V[5], V[4]])
            z += p + .004; j += 1
        x += p + .004; i += 1
    me = bpy.data.meshes.new('d'); bm.to_mesh(me); o = bpy.data.objects.new('d', me); me.materials.append(mousse); col.objects.link(o)
dalles(-2.25, 2.25, .0, 2.9, 4.94); dalles(-2.2, 4.9, 0, 2.9, -2.24, -1, 'x'); dalles(-2.2, 4.9, 0, 2.9, 2.24, 1, 'x')
# cloison et vitre
YV = 1.7; boite((0, YV, .42), (4.6, .16, .84), bois_, 0); boite((0, YV, 2.67), (4.6, .16, .46), mur, 0); boite((-1.98, YV, 1.6), (.62, .16, 1.7), mur, 0); boite((1.98, YV, 1.6), (.62, .16, 1.7), mur, 0)
for z in (.86, 2.42): boite((0, YV, z), (3.42, .22, .06), noir, .008)
for x in (-1.68, 1.68): boite((x, YV, 1.64), (.06, .22, 1.6), noir, .008)
vm, T, b = noeuds('vitre'); b.inputs['Base Color'].default_value = (.93, .97, 1, 1); b.inputs['Roughness'].default_value = .0; tr = T.nodes.new('ShaderNodeBsdfTransparent'); gl = T.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = .02; fr = T.nodes.new('ShaderNodeFresnel'); fr.inputs['IOR'].default_value = 1.35; mx = T.nodes.new('ShaderNodeMixShader'); T.links.new(fr.outputs[0], mx.inputs[0]); T.links.new(tr.outputs[0], mx.inputs[1]); T.links.new(gl.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], T.nodes['Material Output'].inputs['Surface'])
boite((0, YV, 1.64), (3.3, .008, 1.5), vm, 0)
# micro de la cabine
cyl((.75, 3.0, .75), .012, 1.5, metal); cyl((.75, 3.0, .015), .16, .03, noir); cyl((.75, 3.0, 1.60), .032, .20, metal)
# console
def console(y, z=.80):
    boite((0, y, z - .06), (2.7, .72, .12), bois_, .012); boite((0, y - .02, z + .02), (2.5, .60, .05), noir, .008)
    led = [mat('l%d' % i, (0, 0, 0), .4, em=c, ef=f) for i, (c, f) in enumerate([((.05, .9, .25), 5), ((1, .25, .03), 6), ((1, .02, .02), 8), ((.1, .35, 1), 7)])]
    for i in range(38):
        x = -1.18 + i * .0638
        for j in range(4): cyl((x, y + .20 - j * .055, z + .056), .011, .024, noir if j % 2 else metal, v=14)
        boite((x, y - .13, z + .046), (.004, .16, .003), mat('f', (.002, .002, .002)) if i == 0 else bpy.data.materials['f'], 0); boite((x, y - .20 + .13 * random.random(), z + .056), (.018, .034, .018), metal, .003); boite((x, y + .245, z + .05), (.008, .008, .006), led[random.choice([0, 0, 0, 1, 3])] if random.random() < .5 else led[2], 0)
# détails : enceintes, écran allumé, tasse, poussière en suspension
def enceinte(x, y, z, ry):
    e = bpy.data.objects.new('e', None); col.objects.link(e); O = [boite((0, 0, .17), (.21, .20, .34), noir, .012)]; O += [cyl((0, -.102, .12), .078, .012, metal, (math.pi / 2, 0, 0)), cyl((0, -.106, .12), .068, .012, mousse, (math.pi / 2, 0, 0), .05), boule((0, -.106, .12), .024, noir), cyl((0, -.102, .265), .032, .012, metal, (math.pi / 2, 0, 0)), boule((0, -.104, .265), .016, noir), boite((.07, -.102, .03), (.006, .004, .006), bpy.data.materials['l3'], 0)]
    for o in O: o.parent = e
    e.location = (x, y, z); e.rotation_euler = (0, 0, ry)
def ecran(x, y, z, ry):
    m, T, b = noeuds('ecran'); w = T.nodes.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 30; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Roughness'].default_value = .15; b.inputs['Emission Color'].default_value = (.10, .30, .75, 1); b.inputs['Emission Strength'].default_value = 1.1
    e = bpy.data.objects.new('e', None); col.objects.link(e); O = [boite((0, 0, .20), (.56, .03, .34), noir, .008), boite((0, -.017, .20), (.53, .004, .31), m, 0), cyl((0, .02, .03), .02, .08, noir)]
    on = mat('onde', (0, 0, 0), em=(.25, .75, 1), ef=5)
    for i in range(64): h = .012 + .09 * abs(math.sin(i * .9) * math.sin(i * .23 + 1)) ; O.append(boite((-.245 + i * .0078, -.021, .21), (.004, .002, h), on, 0))
    for o in O: o.parent = e
    e.location = (x, y, z); e.rotation_euler = (0, 0, ry)
def poussiere(c, n=160, d=(1.1, .9, .8)):
    m = mat('pou', (.8, .8, .8), .6)
    for i in range(n): bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=random.uniform(.0007, .0018), location=[c[k] + random.uniform(-d[k], d[k]) for k in range(3)]); bpy.context.object.data.materials.append(m)
# sapin et guirlandes
def sapin(p, h=1.7):
    ai = mat('aig', (.012, .040, .022), .6); bm = bmesh.new()
    for i in range(5200):
        u = random.random() ** .7; z = .25 + u * (h - .25); R = .52 * (1 - u) + .03; a = random.random() * 6.283; r = R * (.35 + .65 * random.random()); q = Vector((math.cos(a) * r, math.sin(a) * r, z - r * .28)); d = Vector((math.cos(a) + random.uniform(-.7, .7), math.sin(a) + random.uniform(-.7, .7), random.uniform(-.5, .5))).normalized() * random.uniform(.05, .09); s = d.cross(Vector((0, 0, 1))).normalized() * .003; v = [bm.verts.new(q - s), bm.verts.new(q + s), bm.verts.new(q + d)]; bm.faces.new(v)
    me = bpy.data.meshes.new('s'); bm.to_mesh(me); o = bpy.data.objects.new('s', me); me.materials.append(ai); o.location = p; col.objects.link(o)
    am = [mat('a%d' % i, (0, 0, 0), em=c, ef=26) for i, c in enumerate([(1, .32, .06), (1, .04, .02), (.08, .25, 1), (1, .5, .15)])]
    for i in range(90): u = i / 90; a = u * 44; R = (.52 * (1 - u) + .04) * 1.0; boule((p[0] + math.cos(a) * R, p[1] + math.sin(a) * R, p[2] + .25 + u * (h - .3) - R * .25), .0085, am[i % 4])
    for i in range(26): u = random.random() * .9; a = random.random() * 6.3; R = (.52 * (1 - u) + .03); boule((p[0] + math.cos(a) * R, p[1] + math.sin(a) * R, p[2] + .22 + u * (h - .3) - R * .3), .028, bpy.data.materials.get('bl') or mat('bl', (.45, .02, .02), .12, 1))
    return am
def guirlande(A, B, n=26, fl=.16):
    am = [bpy.data.materials['a%d' % i] for i in range(4)]
    for i in range(n): u = i / (n - 1); p = Vector(A).lerp(Vector(B), u); p.z -= fl * 4 * u * (1 - u) * 1 + .015 * math.sin(i * 2.1); boule(p, .009, am[i % 4])
# brume légère
def brume(d): 
    o = boite((0, 1, 1.45), (4.5, 7.9, 2.88), None or mat('br', (0, 0, 0)), 0); m = o.data.materials[0]; T = m.node_tree; T.nodes.remove(T.nodes['Principled BSDF']); v = T.nodes.new('ShaderNodeVolumeScatter'); v.inputs['Density'].default_value = d; v.inputs['Anisotropy'].default_value = .35; T.links.new(v.outputs[0], T.nodes['Material Output'].inputs['Volume'])
W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.01, .015, .03, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .10
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); col.objects.link(cam); sc.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36
def camera(p, v, mm, net, f=1.8): cam.location = p; cam.rotation_euler = (Vector(v) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); cd.lens = mm; cd.dof.use_dof = True; cd.dof.focus_distance = (Vector(net) - Vector(p)).length; cd.dof.aperture_fstop = f
FROID, ROUGE, CHAUD = (.35, .58, 1), (1, .045, .02), (1, .55, .25)
sapin((-1.55, 1.15, 0)); guirlande((-1.65, YV - .13, 2.44), (0, YV - .13, 2.44)); guirlande((0, YV - .13, 2.44), (1.65, YV - .13, 2.44))
if PLAN == 'cabine':     # Hasni de face, au premier plan ; derrière la vitre, quelque chose le regarde
    perso(1, (.24, .10, 0), .12); perso(2, (-.42, 3.05, 0), .10, True); console(.95); enceinte(-.92, 1.18, .84, .25); enceinte(1.05, 1.18, .84, -.25); ecran(-.38, 1.22, .82, .10) if 0 else None; poussiere((0, -.6, 1.5))
    zone((-1.7, -.9, 1.75), (.3, .1, 1.2), .5, FROID, 16); zone((1.9, .5, 2.2), (.3, .1, 1.2), .4, ROUGE, 9); zone((-.1, 4.7, 2.75), (-.42, 3.2, 1.2), .5, FROID, 40); zone((-1.7, 2.6, 2.6), (-.42, 3.35, 2.1), .3, FROID, 9)
    camera((-.14, -1.80, 1.44), (-.02, .6, 1.42), 36, (.25, .0, 1.3), 4.0); brume(.035)
elif PLAN == 'visage':   # le jnoun de près
    perso(2, (0, 0, 0), 0, True); zone((1.1, -.9, 1.7), (0, 0, 2.2), .35, ROUGE, 9); zone((-1.3, .5, 2.7), (0, 0, 2.2), .4, FROID, 22); zone((0, -1.4, 3.0), (0, 0, 2.2), .8, FROID, 1.6)
    camera((-.02, -1.42, 2.12), (-.12, 0, 2.17), 50, (-.1, -.20, 2.2), 2.4); brume(.03)
elif PLAN == 'derriere': # juste derrière lui
    perso(1, (.10, -.10, 0), .05); perso(2, (-.08, .50, -.42), .0, True); console(1.2); enceinte(-.95, 1.35, .84, .25); enceinte(.95, 1.35, .84, -.25); poussiere((0, -.7, 1.5)); zone((-1.4, -1.0, 2.1), (.1, 0, 1.2), .4, FROID, 11); zone((1.7, .0, 2.5), (0, .4, 1.7), .3, ROUGE, 12)
    camera((.0, -1.75, 1.40), (.0, .1, 1.42), 40, (.08, -.25, 1.3), 2.6); brume(.03)
import os; RAP = os.environ.get('RAP')
if RAP: [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name == 'br']
sc.render.engine = 'CYCLES'; c = sc.cycles; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.volume_bounces = 0; c.sample_clamp_indirect = 3; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = True
if RAP: c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transparent_max_bounces = 6; c.denoising_prefilter = 'FAST'; c.adaptive_threshold = .06
sc.render.resolution_x = LARG; sc.render.resolution_y = LARG * 16 // 9; sc.render.filepath = OUT; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .95
import time; t = time.time(); bpy.ops.render.render(write_still=True); print('1re', round(time.time() - t, 1)); t = time.time(); sc.render.use_persistent_data = True; __import__('os').environ.get('MES') and [bpy.ops.render.render(write_still=False) for _ in range(2)]; print('RENDU', PLAN, round(time.time() - t, 1), 's')
