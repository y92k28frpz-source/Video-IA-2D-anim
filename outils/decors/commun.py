# Décors réalistes : géométrie et matières dans Blender (module bpy), lumière calculée par lancer de rayons (Cycles), puis « cuite » dans des images lues par Three.js.
# Coordonnées écrites comme dans Three.js (y vers le haut) ; T() convertit pour Blender.
import bpy, bmesh, math, os, sys, random, time, numpy as np
from mathutils import Vector, Matrix, Euler
from PIL import Image, ImageDraw, ImageFont, ImageFilter
PI = math.pi; ICI = os.path.dirname(os.path.abspath(__file__)); REP = os.path.dirname(os.path.dirname(ICI)); POL = REP + '/histoires/daronne-03-avale/police/'
T = lambda p: (p[0], -p[2], p[1]); C = bpy.context; D = bpy.data
def neuf():
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.render.threads_mode = 'FIXED'; s.render.threads = 4; s.view_settings.view_transform = 'Standard'
    s.cycles.max_bounces = 6; s.cycles.diffuse_bounces = 5; s.cycles.glossy_bounces = 2; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False; s.cycles.sample_clamp_indirect = 6; w = D.worlds.new('w'); s.world = w; w.use_nodes = True; return s
def srgb(h, a=1):
    h = h.lstrip('#'); f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4; return tuple(f(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4)) + (a,)
# ---------------------------------------------------------------- matières par nœuds
class Mat:
    def __init__(s, nom, col='#808080', rug=.6, met=0., emi=None, ei=0., sss=0.):
        s.m = m = D.materials.new(nom); m.use_nodes = True; s.nt = m.node_tree; s.nt.nodes.clear(); s.out = s.n('ShaderNodeOutputMaterial'); s.p = s.n('ShaderNodeBsdfPrincipled'); s.l(s.p.outputs[0], s.out.inputs[0]); s.c = s.rgb(col); s.r = s.v(rug); s.me = s.v(met); s.h = None; s.hd = .002; s.e = s.rgb(emi) if emi else None; s.ei = ei; s.sss = sss; s.obj = None
    def n(s, t, **k):
        x = s.nt.nodes.new(t)
        for a, b in k.items(): setattr(x, a, b)
        return x
    def l(s, a, b): s.nt.links.new(a, b)
    def rgb(s, h):
        x = s.n('ShaderNodeRGB'); x.outputs[0].default_value = srgb(h); return x.outputs[0]
    def v(s, f):
        if not isinstance(f, (int, float)): return f
        x = s.n('ShaderNodeValue'); x.outputs[0].default_value = f; return x.outputs[0]
    def pos(s, ech=1, d=None):
        x = s.n('ShaderNodeNewGeometry').outputs['Position']; m = s.n('ShaderNodeVectorMath', operation='MULTIPLY'); s.l(x, m.inputs[0]); m.inputs[1].default_value = (ech,) * 3 if isinstance(ech, (int, float)) else ech; o = m.outputs[0]
        if d is not None: a = s.n('ShaderNodeVectorMath', operation='ADD'); s.l(o, a.inputs[0]); s.l(d, a.inputs[1]); o = a.outputs[0]
        return o
    def bruit(s, ech=5, det=6, rug=.55, vec=None, dis=0., e3=1):
        x = s.n('ShaderNodeTexNoise'); x.inputs['Scale'].default_value = ech; x.inputs['Detail'].default_value = det; x.inputs['Roughness'].default_value = rug; x.inputs['Distortion'].default_value = dis; s.l(vec or s.pos(e3), x.inputs['Vector']); return x.outputs[0]
    def voro(s, ech=5, feat='F1', vec=None, sortie='Distance', al=1.):
        x = s.n('ShaderNodeTexVoronoi', feature=feat); x.inputs['Scale'].default_value = ech; x.inputs['Randomness'].default_value = al; s.l(vec or s.pos(), x.inputs['Vector']); return x.outputs[sortie]
    def rampe(s, f, pts):
        x = s.n('ShaderNodeValToRGB'); s.l(f, x.inputs[0]); e = x.color_ramp.elements
        while len(e) < len(pts): e.new(.5)
        for a, (p, c) in zip(e, pts): a.position = p; a.color = srgb(c) if isinstance(c, str) else (c, c, c, 1)
        return x.outputs[0]
    def op(s, o, a, b=0., c=0., cl=False):
        x = s.n('ShaderNodeMath', operation=o); x.use_clamp = cl
        for i, q in enumerate((a, b, c)):
            if isinstance(q, (int, float)): x.inputs[i].default_value = q
            else: s.l(q, x.inputs[i])
        return x.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        x = s.n('ShaderNodeMix', data_type='RGBA', blend_type=mode); I = [i for i in x.inputs if i.enabled]
        for i, q in zip(I, (f, a, b)):
            if isinstance(q, str): q = srgb(q)
            if isinstance(q, (int, float, tuple)): i.default_value = q
            else: s.l(q, i)
        return [o for o in x.outputs if o.enabled][0]
    def image(s, im, uv='UVMap', rep=(1, 1), interp='Cubic'):
        x = s.n('ShaderNodeTexImage', interpolation=interp); x.image = pil(im) if isinstance(im, Image.Image) else im; u = s.n('ShaderNodeUVMap', uv_map=uv); m = s.n('ShaderNodeVectorMath', operation='MULTIPLY'); m.inputs[1].default_value = (*rep, 1); s.l(u.outputs[0], m.inputs[0]); s.l(m.outputs[0], x.inputs[0]); return x.outputs[0]
    def fin(s):
        p = s.p; s.l(s.c, p.inputs['Base Color']); s.l(s.r, p.inputs['Roughness'])
        if s.h is not None: b = s.n('ShaderNodeBump'); b.inputs['Distance'].default_value = s.hd; b.inputs['Strength'].default_value = 1; s.l(s.h, b.inputs['Height']); s.l(b.outputs[0], p.inputs['Normal'])
        if s.e is not None: s.l(s.e, p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = s.ei
        s.m['ok'] = 1; TOUT[s.m.name] = s; return s.m
TOUT = {}
def pil(im, nom=None, srg=True):
    im = im.convert('RGBA'); a = np.asarray(im)[::-1].astype(np.float32) / 255; x = D.images.new(nom or f'img{len(D.images)}', im.width, im.height, alpha=True); x.colorspace_settings.name = 'sRGB' if srg else 'Non-Color'; x.pixels.foreach_set(a.ravel()); x.pack(); return x
def police(n, t): return ImageFont.truetype(POL + n, t)
# ---------------------------------------------------------------- formes
def objet(nom, me, mat=None, lisse=True):
    o = D.objects.new(nom, me); C.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    if lisse: me.shade_smooth()
    return o
def modif(o, t, **k):
    m = o.modifiers.new(t, t)
    for a, b in k.items(): setattr(m, a, b)
    return m
def place(o, pos=(0, 0, 0), rot=(0, 0, 0), ech=1):
    e = (ech,) * 3 if isinstance(ech, (int, float)) else ech; R = Matrix.Rotation(-PI / 2, 4, 'X'); M = Matrix.LocRotScale(Vector(pos), Euler(rot, 'XYZ'), Vector(e)); o.matrix_world = R.inverted() @ M @ R @ o.matrix_world; return o
def boite(l, h, p, mat, pos=(0, 0, 0), rot=(0, 0, 0), b=.006, seg=3, uv=True):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1, calc_uvs=True); 
    for v in bm.verts: v.co = Vector((v.co.x * l, v.co.y * p, v.co.z * h))
    if b: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(b, l * .45, h * .45, p * .45), segments=seg, profile=.5, affect='EDGES')
    L = bm.loops.layers.uv.verify()
    for f in bm.faces:
        n = f.normal
        for q in f.loops:
            c = q.vert.co; q[L].uv = (c.x / l + .5, c.z / h + .5) if abs(n.y) >= max(abs(n.x), abs(n.z)) - 1e-4 else (c.y / p + .5, c.z / h + .5) if abs(n.x) > abs(n.z) else (c.x / l + .5, c.y / p + .5)
    me = D.meshes.new('b'); bm.to_mesh(me); bm.free(); me.uv_layers[0].name = 'UVMap'; o = objet('b', me, mat); modif(o, 'WEIGHTED_NORMAL', keep_sharp=False); return place(o, pos, rot)
def surf(f, nu, nv, mat, fu=False, fv=False, pos=(0, 0, 0), rot=(0, 0, 0), ech=1, ep=0, uvr=(1, 1)):
    # f(u, v) -> (x, y, z) façon Three.js
    P = [T(f(i / nu, j / nv)) for j in range(nv + (0 if fv else 1)) for i in range(nu + (0 if fu else 1))]; W = nu if fu else nu + 1; H = nv if fv else nv + 1; F = []; U = []
    for j in range(nv):
        for i in range(nu): F.append((j * W + i, j * W + (i + 1) % W, ((j + 1) % H) * W + (i + 1) % W, ((j + 1) % H) * W + i)); U += [(i / nu, j / nv), ((i + 1) / nu, j / nv), ((i + 1) / nu, (j + 1) / nv), (i / nu, (j + 1) / nv)]
    me = D.meshes.new('s'); me.from_pydata(P, [], F); u = me.uv_layers.new(name='UVMap'); u.data.foreach_set('uv', [c * uvr[k % 2] for q in U for k, c in enumerate(q)]); me.update(); o = objet('s', me, mat)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    if ep: modif(o, 'SOLIDIFY', thickness=ep, offset=0)
    me.shade_smooth(); return place(o, pos, rot, ech)
def tour(prof, mat, pos=(0, 0, 0), n=64, rot=(0, 0, 0), ech=1):
    k = len(prof) - 1
    def f(u, v): i = min(k - 1, int(v * k)); a = v * k - i; r = prof[i][0] * (1 - a) + prof[i + 1][0] * a; y = prof[i][1] * (1 - a) + prof[i + 1][1] * a; return (r * math.cos(u * 2 * PI), y, r * math.sin(u * 2 * PI))
    o = surf(f, n, k, mat, fu=True, pos=pos, rot=rot, ech=ech); modif(o, 'EDGE_SPLIT', split_angle=math.radians(42)); return o
def boule(r, mat, pos=(0, 0, 0), ech=1, n=40, rot=(0, 0, 0)): return surf(lambda u, v: (r * math.cos(u * 2 * PI) * math.sin(v * PI), -r * math.cos(v * PI), r * math.sin(u * 2 * PI) * math.sin(v * PI)), n, n // 2, mat, fu=True, pos=pos, ech=ech, rot=rot)
def cable(pts, r, mat, n=60, m=14, ferme=False, ray=None):
    P = [Vector(p) for p in pts]; k = len(P) - 1
    def cr(t): i = min(k - 1, int(t * k)); a = t * k - i; p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(k, i + 2)]; return .5 * ((2 * p1) + (p2 - p0) * a + (2 * p0 - 5 * p1 + 4 * p2 - p3) * a * a + (3 * p1 - p0 - 3 * p2 + p3) * a ** 3)
    Q = [cr(i / n) for i in range(n + 1)]; Tg = [(Q[min(n, i + 1)] - Q[max(0, i - 1)]).normalized() for i in range(n + 1)]; N = [Tg[0].orthogonal().normalized()]
    for i in range(n): N.append((N[-1] - Tg[i + 1] * N[-1].dot(Tg[i + 1])).normalized())
    def f(u, v): i = round(v * n); B = Tg[i].cross(N[i]); a = u * 2 * PI; R = r * (ray(v) if ray else 1); return tuple(Q[i] + (N[i] * math.cos(a) + B * math.sin(a)) * R)
    o = surf(f, m, n, mat, fu=True)
    for v in (0, 1): boule(r * (ray(v) if ray else 1) * .995, mat, tuple(Q[v * n]), n=12).parent = o
    return o
def coussin(l, h, p, mat, pos, rot=(0, 0, 0), g=.5):
    def f(s): return lambda u, v: ((u - .5) * l * (1 - .10 * (4 * (v - .5) ** 2)), (v - .5) * h * (1 - .10 * (4 * (u - .5) ** 2)), s * p * .5 * (max(0, (1 - (2 * u - 1) ** 4) * (1 - (2 * v - 1) ** 4))) ** g + .006 * math.sin(u * 17 + v * 9) * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2))
    a = surf(f(1), 36, 36, mat, pos=pos, rot=rot); b = surf(f(-1), 36, 36, mat, pos=pos, rot=rot); return [a, b]
def lampe(typ, pos, col, w, r=.05, vers=None, taille=None, angle=None):
    l = D.lights.new('l', typ); l.color = srgb(col)[:3]; l.energy = w
    if typ == 'AREA': l.shape = 'RECTANGLE'; l.size, l.size_y = taille
    elif typ == 'SPOT': l.shadow_soft_size = r; l.spot_size = angle; l.spot_blend = .8
    elif typ == 'SUN': l.angle = r
    else: l.shadow_soft_size = r
    o = D.objects.new('L', l); C.scene.collection.objects.link(o); o.location = T(pos)
    if vers: o.rotation_euler = (Vector(T(vers)) - Vector(T(pos))).to_track_quat('-Z', 'Y').to_euler()
    return o
# ---------------------------------------------------------------- groupes + cuisson
GR = []
def compte(): return set(D.objects)
def groupe(nom, avant, res=2048, marge=.0035, lum=1., uv='smart', etats=None):
    L = [o for o in D.objects if o not in avant and o.type == 'MESH' and 'gr' not in o]; dg = C.evaluated_depsgraph_get(); bpy.ops.object.select_all(action='DESELECT')
    for o in L: o.select_set(True)
    C.view_layer.objects.active = L[0]; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.convert(target='MESH')
    if len(L) > 1: bpy.ops.object.join()
    o = C.view_layer.objects.active; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.name = nom; o['gr'] = 1; u = o.data.uv_layers.new(name='cuit'); o.data.uv_layers.active = u; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    if uv == 'smart': bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=marge, area_weight=0, correct_aspect=True, scale_to_bounds=False)
    else: o.data.uv_layers['cuit'].active = True
    bpy.ops.object.mode_set(mode='OBJECT')
    if uv != 'smart':
        a = np.empty(len(o.data.loops) * 2, np.float32); o.data.uv_layers['UVMap'].data.foreach_get('uv', a); a = a.reshape(-1, 2); a = (a - a.min(0)) / (a.max(0) - a.min(0)); a = .004 + .992 * a; o.data.uv_layers['cuit'].data.foreach_set('uv', a.ravel())
    GR.append(dict(nom=nom, o=o, res=res, lum=lum, etats=etats)); return o
def branche(typ):
    for s in TOUT.values():
        nt = s.nt; ex = s.__dict__.setdefault('em', None) or s.n('ShaderNodeEmission'); s.em = ex; p = s.p
        for l in list(p.inputs['Metallic'].links): nt.links.remove(l)
        if typ == 'lum': s.l(p.outputs[0], s.out.inputs[0]); p.inputs['Metallic'].default_value = 0
        else:
            q = {'col': s.c, 'rug': s.r, 'met': s.me, 'emi': s.e}[typ]
            for l in list(ex.inputs[0].links): nt.links.remove(l)
            if q is None: ex.inputs[0].default_value = (0, 0, 0, 1)
            else: s.l(q, ex.inputs[0])
            s.l(ex.outputs[0], s.out.inputs[0])
def cuire(g, typ, res, spp, passe='EMIT', filtre=None):
    o = g['o']; im = D.images.new('cuit', res, res, alpha=True, float_buffer=True); im.colorspace_settings.name = 'Non-Color'; N = []
    for m in {x.name: x for x in o.data.materials}.values(): x = m.node_tree.nodes.new('ShaderNodeTexImage'); x.image = im; m.node_tree.nodes.active = x; N.append((m, x))
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); C.view_layer.objects.active = o; o.data.uv_layers.active = o.data.uv_layers['cuit']; C.scene.cycles.samples = spp; k = dict(type=passe, margin=max(6, res // 200), use_clear=True)
    if filtre: k['pass_filter'] = filtre
    bpy.ops.object.bake(**k); a = np.empty(res * res * 4, np.float32); im.pixels.foreach_get(a); D.images.remove(im)
    for m, x in N: m.node_tree.nodes.remove(x)
    return a.reshape(res, res, 4)[::-1].copy()
def debruite(L, col, nor):
    import oidn_ as od; return od.filtre(L, col, nor)
def enr(a, f, q=90): Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(f, quality=q, subsampling=0) if f.endswith('jpg') else Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(f, quality=q, method=4)
lin2s = lambda x: np.where(x <= .0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 1e-8), 1 / 2.4) - .055)
