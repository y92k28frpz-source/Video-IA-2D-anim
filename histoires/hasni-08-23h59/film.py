# bv/bin/python film.py SORTIE LARG ECH images…   (images : 12,13 ou 0-240 ou 0-240/12 ; « surv » en 4e argument = images de la caméra de surveillance)
import sys, os, math, json, base64, subprocess, tempfile, random, shutil
ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
import numpy as np, bpy, decor; from decor import M, G, zone, vise, force, ZA, YV, FROID, ROUGE, CHAUD, BLEU, noeuds
from mathutils import Vector, Matrix, Euler
OUT, LARG, SPP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); SURV = sys.argv[4] == 'surv'; J = json.load(open(ICI + '/plans.json')); PL = J['PL']; FPS = 24; TMP = tempfile.mkdtemp(dir=os.environ.get('TMPD')); os.makedirs(OUT, exist_ok=True)
SD = os.environ.get('SURVD', ICI + '/build/surv')
def liste(a):
    L = []
    for x in a.split(','): x, _, p = x.partition('/'); d, _, f = x.partition('-'); L += range(int(d), int(f or d) + (1 if not f else 0), int(p or 1))
    return L
IM = liste(sys.argv[5] if SURV else sys.argv[4]); fich = lambda n: f'{OUT}/{"s" if SURV else "f"}{n:05d}.png'; IM = [n for n in IM if not os.path.exists(fich(n))]
cl = lambda x: min(1., max(0., x)); lin = lambda t, a, b: cl((t - a) / (b - a)); k = lambda t, a, b: (lambda x: x * x * (3 - 2 * x))(lin(t, a, b)); mel = lambda a, b, q: a + (b - a) * q; mx = lambda a, b, q: tuple(mel(x, y, q) for x, y in zip(a, b)); hz = lambda n: (lambda x: x - math.floor(x))(math.sin(n * 127.1 + 3.7) * 43758.5453)
bruit = lambda t, s=0: .5 * math.sin(t * 1.7 + s) + .3 * math.sin(t * 3.1 + s * 2.3) + .2 * math.sin(t * 5.3 + s * 4.1)
def plan(t):
    i = max(j for j, (n, d) in enumerate(PL) if d <= t + 1e-6); f = PL[i + 1][1] if i + 1 < len(PL) else J['fin']; return PL[i][0], (t - PL[i][1]) / (f - PL[i][1]), t - PL[i][1]
def acteurs(H, Jn): L = ([('H:' + ','.join(map(str, H)))] if H else []) + ([('J:' + ','.join(map(str, Jn)))] if Jn else []); subprocess.run(['node', ICI + '/sortir.js', TMP] + (L or ['modele']), check=True, stdout=subprocess.DEVNULL)
f32 = lambda s: np.frombuffer(base64.b64decode(s), np.float32)
# ================= personnages
def lineaire(h): return tuple((lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
class Perso:
    def __init__(s, MO, jn):
        s.jn = jn; s.k = 0; s.ms = []; s.diss = []; P = f32(MO['pos']).reshape(-1, 3); s.idx = []; V = []; FA = []; UV = []; MI = []; s.tete = []; d = 0; nv = 0
        for q in MO['mats']: s.ms.append(s.matiere(q))
        for o in MO['objs']:
            p = P[d:d + o['n']]; I = np.frombuffer(base64.b64decode(o['idx']), np.uint32).reshape(-1, 3); uv = f32(o['uv']).reshape(-1, 2) if o['uv'] else np.zeros((o['n'], 2), np.float32); rep = MO['mats'][o['mat']]['rep']; q = np.round(p * 20000).astype(np.int64); _, pr, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); F = inv[I]; ok = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0]); F = F[ok]; I = I[ok]
            s.idx.append(pr + d); V.append(p[pr]); FA.append(F + nv); UV.append((uv[I] * rep).reshape(-1, 2)); MI.append(np.full(len(F), o['mat'])); s.tete.append(np.full(len(pr), o['tete'])); nv += len(pr); d += o['n']
        s.idx = np.concatenate(s.idx); V = np.concatenate(V); FA = np.concatenate(FA); s.tete = np.concatenate(s.tete); me = s.me = bpy.data.meshes.new('perso'); me.from_pydata(V[:, [0, 2, 1]] * (1, -1, 1), [], FA.tolist()); [me.materials.append(m) for m in s.ms]; me.polygons.foreach_set('material_index', np.concatenate(MI).astype(np.int32)); me.polygons.foreach_set('use_smooth', [True] * len(FA)); l = me.uv_layers.new(); l.data.foreach_set('uv', np.concatenate(UV).astype(np.float32).ravel()); me.set_sharp_from_angle(angle=1.15); me.update(); s.o = bpy.data.objects.new('perso', me); decor.col.objects.link(s.o)
    def matiere(s, q):
        jn = s.jn; m, T, b = noeuds('p%d%d' % (jn, q['id'])); I = b.inputs; N = T.nodes.new; Lk = T.links.new; hx = q['col']; lu = q['lustre']; mp = q['larg']; peau = q['visage'] or hx in ('e9b48f', 'dea27c', 'c98062', 'f0a78f'); I['Base Color'].default_value = (*lineaire(hx), 1)
        if q['img'] or q['visage']:
            im = N('ShaderNodeTexImage'); f = f'{TMP}/m{int(jn)}{q["id"]}.png'; open(f, 'wb').write(base64.b64decode(q['img'].split(',')[1]) if q['img'] else b''); 
            if q['visage']: s.vis = f'{TMP}/visage{int(jn)}.jpg'; bpy.data.images.new('vis%d' % jn, 8, 8); s.im = im
            else: im.image = bpy.data.images.load(f)
            Lk(im.outputs[0], I['Base Color'])
        co = N('ShaderNodeUVMap') if 0 else N('ShaderNodeTexCoord'); no = N('ShaderNodeTexNoise'); no.inputs['Detail'].default_value = 5; Lk(co.outputs['UV'], no.inputs[0]); bu = N('ShaderNodeBump'); Lk(no.outputs[0], bu.inputs['Height']); Lk(bu.outputs[0], I['Normal']); B = lambda e, f_, d_: (setattr(no.inputs['Scale'], 'default_value', e), setattr(bu.inputs['Strength'], 'default_value', f_), setattr(bu.inputs['Distance'], 'default_value', d_))
        if peau:
            B(110 if q['visage'] else 60, .75 if jn else .36, .0012); I['Subsurface Weight'].default_value = .15 if jn else .35; I['Subsurface Radius'].default_value = (.006, .006, .009) if jn else (.022, .009, .005); I['Subsurface Scale'].default_value = .6; I['Coat Weight'].default_value = .12; I['Coat Roughness'].default_value = .3; I['Roughness'].default_value = .48
            if q['visage']:
                bw = N('ShaderNodeRGBToBW'); Lk(im.outputs[0], bw.inputs[0]); r = N('ShaderNodeMapRange'); [setattr(r.inputs[a], 'default_value', v) for a, v in (('From Min', .004), ('From Max', .03), ('To Min', .06), ('To Max', .5))]; Lk(bw.outputs[0], r.inputs[0]); Lk(r.outputs[0], I['Roughness'])
                if not jn: g = N('ShaderNodeMapRange'); g.inputs['From Min'].default_value = .975; g.inputs['From Max'].default_value = .995; g.inputs['To Max'].default_value = 0; Lk(bw.outputs[0], g.inputs[0]); Lk(g.outputs[0], I['Emission Strength']); I['Emission Color'].default_value = (.80, .92, 1, 1); s.yeux = g.inputs['To Max']; m.cycles.emission_sampling = 'NONE'
            elif jn: I['Base Color'].default_value = (.47, .44, .42, 1)
            else: c = lineaire(hx); I['Base Color'].default_value = (c[0] * .80, c[1] * .72, c[2] * .68, 1)
        elif mp == 256 and lu > .5: I['Roughness'].default_value = .55; I['Specular IOR Level'].default_value = .35; B(90, .6, .002)
        elif lu > .6: I['Metallic'].default_value = 1; I['Roughness'].default_value = .22; B(20, 0, .001)
        else: B(75, .5, .0015); I['Roughness'].default_value = .82; I['Sheen Weight'].default_value = .25; I['Sheen Roughness'].default_value = .4
        if jn:      # il peut se désagréger : trous de bruit au bord incandescent
            n2 = N('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 16; n2.inputs['Detail'].default_value = 4; Lk(co.outputs['Object'], n2.inputs[0]); d = N('ShaderNodeValue'); d.outputs[0].default_value = 0; s.diss.append(d.outputs[0]); lt = N('ShaderNodeMath'); lt.operation = 'LESS_THAN'; Lk(n2.outputs[0], lt.inputs[0]); Lk(d.outputs[0], lt.inputs[1]); ad = N('ShaderNodeMath'); ad.operation = 'ADD'; ad.inputs[1].default_value = .016; Lk(d.outputs[0], ad.inputs[0]); l2 = N('ShaderNodeMath'); l2.operation = 'LESS_THAN'; Lk(n2.outputs[0], l2.inputs[0]); Lk(ad.outputs[0], l2.inputs[1]); mu = N('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = 16; Lk(l2.outputs[0], mu.inputs[0]); s.diss.append(None); I['Emission Color'].default_value = (.12, .38, 1, 1); g = N('ShaderNodeMath'); g.operation = 'GREATER_THAN'; g.inputs[1].default_value = .06; Lk(d.outputs[0], g.inputs[0]); m2 = N('ShaderNodeMath'); m2.operation = 'MULTIPLY'; Lk(mu.outputs[0], m2.inputs[0]); Lk(g.outputs[0], m2.inputs[1]); Lk(m2.outputs[0], I['Emission Strength']); tr = N('ShaderNodeBsdfTransparent'); x = N('ShaderNodeMixShader'); Lk(lt.outputs[0], x.inputs[0]); Lk(b.outputs[0], x.inputs[1]); Lk(tr.outputs[0], x.inputs[2]); Lk(x.outputs[0], T.nodes['Material Output'].inputs['Surface']); m.cycles.emission_sampling = 'NONE'
        return m
    def joue(s, n, pos, rz, tete=None, ech=1.):
        D = json.load(open(f'{TMP}/{"J" if s.jn else "H"}_{n:05d}.json')); P = f32(D['pos']).reshape(-1, 3)[s.idx][:, [0, 2, 1]] * (1, -1, 1); C = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); mt = lambda a: C @ Matrix([a[i::4] for i in range(4)]); s.D = D; s.mt = mt; hc = mt(D['tete']) @ Vector((0, .10, .02))
        if s.jn:     # corps étiré et aminci, tête de taille presque normale : la silhouette n'est plus humaine
            S = np.array((.76, .78, 1.68)); h = np.array(hc); h2 = h * S - (0, 0, .025); P = np.where(s.tete[:, None], h2 + (P - h) * (.88, .94, 1.12), P * S); hc = Vector(h2)
        if ech != 1: P = P * ech; hc = hc * ech
        s.me.vertices.foreach_set('co', P.astype(np.float32).ravel()); s.me.update(); R = Matrix.Rotation(rz, 4, 'Z'); pos = Vector(pos) if tete is None else Vector(tete) - R @ hc; s.o.matrix_world = s.mw = Matrix.Translation(pos) @ R; s.hc = s.mw @ hc; s.main = lambda c, p: s.mw @ (mt(D['m' + c]) @ Vector(p)); s.mm = lambda c: s.mw @ mt(D['m' + c]); s.visage()
    def visage(s):
        open(s.vis, 'wb').write(base64.b64decode(s.D['vis'].split(',')[1]))
        v = s.im.image; f = s.vis.replace('.jpg', '_%d.jpg' % s.k); s.k += 1; os.replace(s.vis, f); s.im.image = bpy.data.images.load(f)
        if v: a = v.filepath; bpy.data.images.remove(v); os.remove(a)
# ================= outils de mise en scène
CA = {}
def montre(n, v):
    if CA.get(n) == v: return
    CA[n] = v; o = G[n]; [setattr(x, 'hide_render', not v) for x in [o] + list(o.children_recursive)]
def place(n, p=None, r=None, e=None):
    o = G[n]; p is not None and setattr(o, 'location', p); r is not None and setattr(o, 'rotation_euler', r); e is not None and setattr(o, 'scale', e if isinstance(e, tuple) else (e, e, e))
def lum(n, w, p=None, v=None, c=None, t=None):
    o = G[n]; o.data.energy = w; o.hide_render = w <= 0; p and (vise(o, p, v) if v else setattr(o, 'location', p)); c and setattr(o.data, 'color', c); t and setattr(o.data, 'size', t)
def cam(p, v, mm, net=None, f=2.8, tr=0, t=0, roul=0):
    c = G['cam']; q = lambda s: tr * bruit(t * 6.5, s); p = Vector(p) + Vector((q(1), q(5), q(9))) * .5; v = Vector(v) + Vector((q(2), q(6), q(3))); vise(c, p, v); c.rotation_euler.rotate_axis('Z', roul); d = c.data; d.lens = mm; d.dof.focus_distance = max(.05, (Vector(net or v) - p).length); d.dof.aperture_fstop = f * .55
def neon(L): [(force('neon%d' % i, 16 * v), lum('zn%d' % i, 9 * v)) for i, v in enumerate(L)]
def gui(v, s=0): [force('a%d' % i, 20 * v * (1 - s * hz(i * 7 + int(T * 14)) )) for i in range(4)]; lum('sapinL', 2.2 * v); lum('guL', .8 * v)
def ecran(f, e=1.4):
    if f.startswith(SD) and not os.path.exists(f): print('SURV MANQUE', f); f = min((SD + '/' + x for x in os.listdir(SD)), key=lambda x: abs(int(x[-9:-4]) - int(f[-9:-4])))
    if CA.get('ec') == f: pass
    else: nn = M['mecran'].node_tree.nodes['Image Texture']; v = nn.image; nn.image = bpy.data.images.load(f, check_existing=False); bpy.data.images.remove(v); CA['ec'] = f
    force('mecran', e)
def eclairs(L, r=.004, vf=None):
    o = G['eclairs']; V = []; F = []; pc = G['cam'].location; ax = vf - pc if vf else None; CA['drop'] = 0
    def gene(P):      # éclair collé à la caméra ou devant le visage : on ne le montre pas
        for i in range(len(P) - 1):
            for e in (0, .25, .5, .75):
                d = P[i].lerp(P[i + 1], e) - pc; s_ = d.dot(ax) / ax.length_squared
                if s_ > .02 and d.length < .80 or .02 < s_ < 1.05 and (d - ax * s_).length < s_ * .27: return True
        return False
    for a, b, am, q in L:
        a, b = Vector(a), Vector(b); g = random.Random(q); n = 9; P = [a.lerp(b, i / n) + Vector([g.uniform(-am, am) for _ in range(3)]) * math.sin(i / n * 3.14159 if am else 0) for i in range(n + 1)]
        if ax and gene(P): CA['drop'] += 1; continue
        d = (b - a).normalized(); x = d.cross(Vector((.3, .2, .9))).normalized(); y = d.cross(x); j = len(V)
        for i, p in enumerate(P): w = r * (1.15 - i / n); V += [p + x * w, p - x * w * .5 + y * w * .87, p - x * w * .5 - y * w * .87]
        F += [(j + i * 3 + c, j + i * 3 + (c + 1) % 3, j + i * 3 + 3 + (c + 1) % 3, j + i * 3 + 3 + c) for i in range(n) for c in range(3)]
    if o is None: me = bpy.data.meshes.new('ec'); o = G['eclairs'] = bpy.data.objects.new('ec', me); decor.col.objects.link(o); me.materials.append(M['trait'])
    o.data.clear_geometry(); o.data.from_pydata(V, [], F); o.hide_render = not L
def nd(m, n): return M[m].node_tree.nodes[n]
def feu(m, t, v, force_=1.): nd(m, 'MAP').inputs['Location'].default_value = (.3 * math.sin(t * 3), .3 * math.cos(t * 2.3), -t * v); nd(m, 'FORCE').inputs[1].default_value = force_
def vole(L, t, o, vit, g=2.2, sp=(1, 1, 1), seuil=0):   # explosion balistique depuis o
    for i, (ob, q) in enumerate(L):
        if t < 0: ob.location = (0, 0, -5); continue
        v = Vector(((q[0] - .5) * 2 * sp[0], (q[1] - .5) * 2 * sp[1], (q[2] - .3) * 1.4 * sp[2])).normalized() * vit * (.35 + q[3]); p = Vector(o) + Vector(((q[4] - .5) * .8, (q[5] - .5) * .3, (q[6] - .5) * .8)) + v * t + Vector((0, 0, -g * t * t / 2)); p.z = max(.02, p.z); ob.location = p; ob.rotation_euler = (q[4] * 20 * t + q[1] * 6, q[5] * 18 * t + q[2] * 6, q[6] * 16 * t)
def flotte(t, g, c=(0, -2.5)):      # les objets se soulèvent et tournent autour de lui
    for i, (ob, q) in enumerate(G['debris']):
        if q[7] > .62: ob.location = (0, 0, -5); continue
        a = q[0] * 6.283 + t * (.5 + q[1]) * (.4 + g); r = .75 + 1.1 * q[2]; ob.location = (max(-1.8, min(1.8, c[0] + r * math.cos(a))), max(-4.1, c[1] + r * math.sin(a)), .03 + g * (.15 + 1.7 * q[3]) + .06 * math.sin(t * 2 + i)); ob.rotation_euler = (q[4] * 6 + t * q[1] * 3 * g, q[5] * 6 + t * q[2] * 3 * g, q[6] * 6)
    for i, (ob, q) in enumerate(G['feuilles']): a = q[0] * 6.283 + t * (1.3 + q[1]) * g; r = .55 + 1.0 * q[2]; p = Vector(ob['p']); z = Vector((c[0] + r * math.cos(a), c[1] + r * math.sin(a), .3 + 1.7 * q[3] + .15 * math.sin(t * 3 + i))); ob.location = p.lerp(z, cl(g * 1.3 - q[4] * .3)); ob.rotation_euler = (t * 5 * q[5] * g, t * 4 * q[6] * g, q[2] * 6 + t * 3 * g)
HP = lambda t: ((0, 0, ZA), math.pi) if t < 38.2 else ((0, mel(-.12, -.62, k(t, 39.2, 40.6)), 0), math.pi) if t < 40.3 else ((.62, -1.55, 0), math.pi) if t < 42.8 else ((0, -2.5, 0), 0) if t < 45.6 else ((0, -2.5, 0), math.pi * k(t, 45.75, 46.5)) if t < 47.4 else ((0, -2.5, 0), math.pi)
YJ = lambda t: (lambda e: -.45 - .26 * (math.floor(e) + k(e - math.floor(e), 0, .55)))(min(4, max(0, (t - 47.4) / .95)))   # quatre pas, un par lampe éteinte
def JP(t, P):      # (pos, rz, tête visée, taille) ou None
    if P == 'A1': return (.35, 2.55, 0), .1, None
    if P in ('B2', 'B4'): return ((-.10, mel(1.95, 1.62, k(t, 17.0, 18.0)), 0), .0, None) if t < 22.42 else None
    if P == 'B5': return ((0, 0, 0), math.pi + .15, (.20, -.24, mel(1.22, 1.06, k(t, 23.4, 25.0)))) if t < 25.36 else None
    if P == 'D1': return (-.60, mel(-.7, -1.30, k(t, 43, 45.6)), 0), 0, None
    if P in ('D3', 'D4', 'D5', 'D7', 'D8', 'D9'): return (0, YJ(t), 0), 0, None
    if P == 'F2': return (0, -1.49 + .36 * k(t, 71.45, 72.0), 0), 0, None
    if P in ('F4', 'F5'): q = lin(t, 75.4, 77.6); return (0, -1.13 + .9 * q * q, .12 * k(t, 75.4, 76.2)), 0, None
def surv(t):      # ce que montre la caméra de surveillance
    if t < 34.9: return ((0, 0, 0), math.pi, (0, -.20, 1.10))
    if t < 36.35: return ((-.05, -.62, 0), math.pi + .80, None)
    if t < 37.05: return ((0, 0, 0), math.pi + .85, (-.50, .02, 1.60))
    return ((0, 0, 0), math.pi + .85, mx((-.90, .60, 2.16), (-1.00, .72, 2.20), lin(t, 37.05, 38.2)))
def image(n):
    global T
    t = T = n / FPS; P, u, tt = plan(t); random.seed(n); ob = lambda n_, v: montre(n_, v); fin = P == 'G3'
    pH, rH = HP(t); jp = surv(t) if SURV else JP(t, P); vH = not fin and P not in ('B2', 'B4', 'B6', 'F6', 'G1')
    hero.o.hide_render = not vH; jnoun.o.hide_render = jp is None
    if vH: hero.joue(n, pH, rH)
    if jp: jnoun.joue(n, *jp)
    # --- état normal
    for x in ('fauteuil', 'console', 'table', 'vitre', 'sapin', 'gsapin', 'micro', 'fond', 'tasse', 'boite', 'canape', 'oud', 'ecran', 'enc1', 'enc2', 'poussiere') + tuple('tube%d' % i for i in range(5)): ob(x, not fin)
    for x in ('tel', 'pincee', 'aura', 'aura2', 'balle', 'rayon', 'rayon2', 'etincelles', 'explo', 'ruine'): ob(x, False)
    [ob('gu%d' % i, not fin) for i in range(1, 7)]; [lum(x, 0) for x in ('cle', 'contre', 'fill', 'cabine', 'cabine2', 'urg', 'lune', 'lecran', 'ltel', 'auraL', 'balleL', 'rayL0', 'rayL1', 'rayL2', 'rayL3')]; eclairs([]); force('secours', 0); force('cad', 1.6); jnoun.diss[0] and [setattr(d, 'default_value', 0) for d in jnoun.diss if d]; hero.yeux.default_value = 0
    for o_, q in G['debris'] + G['eclats']: o_.location = (0, 0, -5)
    for o_, q in G['feuilles']: o_.location = o_['p']; o_.rotation_euler = (0, 0, q[2] * 6)
    place('porte', r=(0, 0, -1.15 if t < 41 else 0)); place('fauteuil', (0, -.02, 0) if t < 38.2 else (.05, -.10, 0), (0, 0, 0)); [place(x, tuple(G[x]['p']), tuple(G[x]['r'])) for x in ('console', 'table', 'ecran', 'enc1', 'enc2', 'tasse', 'boite', 'sapin', 'micro', 'canape')]; place('gsapin', (0, 0, 0), (0, 0, 0), 1); place('poussiere', (.05 * math.sin(t * .3), .05 * math.sin(t * .23), .03 * math.sin(t * .4))); nd('brume', 'V').inputs['Density'].default_value = .035; sc.view_settings.exposure = 1.35
    sess = TMP + '/session.png'; noire = TMP + '/noir.png'; ob('camsurv', not fin)
    # téléphone : posé sur la console, puis dans la main
    sonne = 7.0 <= t < 8.4 or 26.7 <= t < 27.5
    if t < 38.2 and not fin:
        ob('tel', True); j = .0022 * math.sin(t * 190) if sonne else 0
        if vH and hero.D['tel']: G['tel'].matrix_world = hero.mm('R') @ Matrix.Translation((0, .055, .034))
        else: G['tel'].matrix_world = Matrix.Translation((-.21 + j, .39, .612)) @ Matrix.Rotation(-.18 + j * 6, 4, 'Z')
        force('mtel', 2.2 if sonne or 7 < t < 13.4 or 26.7 < t < 30 else 0); (sonne or 8 < t < 10.6) and lum('ltel', .35 if t < 8.4 or t > 26 else .22, tuple(G['tel'].matrix_world @ Vector((0, 0, .03))), tuple(hero.hc) if vH else (0, 0, 1))
    if vH and hero.D['boule']: ob('pincee', True); place('pincee', hero.main('R', (-.012, .082, .034)).lerp(hero.mw @ (hero.mt(hero.D['tete']) @ Vector((.012, .0685, .1520))), k(t, 5.65, 5.85)))
    # ---------- lumières de base du studio
    def base(q=1): neon([.30 * q, .12 * q, .05 * q, .02 * q, .06 * q]); gui(q); lum('cle', 7 * q, (-1.1, .95, 1.75), (0, 0, .95), FROID, .5); lum('contre', 6 * q, (1.3, -.8, 1.9), (0, 0, .95), ROUGE, .4); lum('cabine', 6 * q, (0, 3.2, 2.45), (-.1, 1.9, 1.2)); ecran(sess, 1.2 * q); lum('lecran', .5 * q)
    def rouge(q=1): neon([0] * 5); gui(0); force('secours', 14 * q); lum('urg', 7 * q); ecran(noire, 0)
    if SURV:
        base(.9); neon([0, 0, .1, 0, 0]); [ob('tube%d' % i, False) for i in (0, 1)]; force('cad', .25); lum('fill', 34 if t < 37.05 else 3.2, (-1.2, .9, 2.4), (0, -.2, .9)); ob('camsurv', False); cam((-1.30, 1.02, 2.28), (.02, -.12, 1.0) if t < 34.9 else (-.15, -.25, 1.32) if t < 37.05 else (-.62, .06, 2.04), 33 if t < 34.9 else 27, None, 16); return
    # ========== scène 1
    if P == 'A1': base(); lum('cabine2', .5, (1.2, 2.2, 2.4), (.35, 2.6, 1.9)); lum('cabine', 16); lum('fill', 40, (-1.4, -2.6, 2.45), (0, -1.2, .3), FROID); lum('cle', 14, (-1.3, .5, 1.9), (0, 0, .95)); cam(mx((.62, -3.75, 1.42), (.30, -2.35, 1.22), k(u, -.15, 1.15)), mx((-.10, .4, 1.05), (0, .3, 1.0), u), 27, (0, 0, .95), 4, .010, t)
    elif P == 'A2': base(); cam(mx((-.16, .98, .97), (-.08, .80, 1.0), k(u, 0, 1)), mx((0, 0, .90), (.0, 0, .955), k(tt, 1.4, 2.4)), mel(36, 41, u), (0, .10, .97), 3, .006, t)
    elif P == 'A3': base(); cam(mx((-.08, .02, .90), (-.13, .12, .83), u), (-.20, .40, .615), 46, (-.21, .39, .612), 2.4, .004, t)
    elif P == 'A4': base(); cam(mx((.14, .92, .90), (.10, .82, .93), u), (-.03, .02, .97), 37, (0, .10, .98), 3, .008, t)
    elif P == 'A5': base(.85); cam(mx((-.92, .52, 1.02), (-.70, .44, 1.02), k(u, 0, 1)), (.02, .02, 1.0), 40, (-.05, .06, .99), 2.4, .006, t)
    # ========== scène 2
    elif P == 'B1': base(.75); cam(mx((0, .92, .93), (0, .66, .94), k(u, 0, 1)), (0, 0, 1.01), 40, (0, .11, 1), 2.6, .004, t)
    elif P in ('B2', 'B4'):
        base(.55); q = lin(t, 15.9, 19.0) if P == 'B2' else 1; e = q * q * (3 - 2 * q); fl = 1 if P == 'B2' else (0 if hz(int(t * 18)) < .45 and t > 22.0 else 1) * (1 if t < 22.42 else .5); lum('cabine', 5 * fl, (-.1, 3.2, 2.45), (-.1, 1.9, 1.4)); lum('cabine2', mel(.25, 1.5, e) * fl, (.9, 1.6, 2.15), (-.1, 1.75, 2.05)); lum('contre', 3, (-1.2, 1.55, 1.2), (-.1, 1.75, 1.9), ROUGE); lum('cle', 0)
        JZ = jnoun.hc.z if jp else 2.2; toc = sum(math.exp(-(t - x) * 16) * (t > x) for x in (17.95, 18.35, 18.75)); hero.o.hide_render = True; ob('fauteuil', False); ob('tel', False); cam(mx((.10, -.45, 1.12), (-.02, .55, 1.80), e), mx((-.05, 1.8, 1.25), (-.10, 1.75, JZ), e), mel(30, 48, e), (-.1, 1.75, JZ), 3, .004 + .05 * toc, t)
    elif P == 'B3': base(.65); cam(mx((-.14, .74, .95), (-.10, .64, .96), u), (0, 0, 1.01), 38, (0, .11, 1), 2.6, .006, t)
    elif P == 'B5': base(.55); lum('contre', 4.5, (1.1, -.55, 1.5), (.2, -.2, 1.05), ROUGE); lum('cabine2', 1.0, (.2, -1.0, 2.0), (.2, -.24, 1.1)); cam(mx((-.10, .95, 1.0), (-.04, .74, 1.01), k(u, 0, .85)), (.075, 0, 1.03), 37, (0, .11, 1), 5, .004 + .02 * k(t, 25.4, 25.5), t)
    elif P == 'B6': base(.7); lum('fill', 14, (-1.4, -1.6, 2.45), (.6, -2.8, .3), FROID); lum('contre', 9, (1.6, -2.7, 2.2), (1.2, -4, 1), ROUGE); cam((.05, .05, 1.06), mx((.55, -2.4, .98), (.75, -2.4, 1.0), k(u, 0, .6)), 26, (.6, -2.5, 1), 5, .016, t)
    # ========== scène 3
    elif P == 'C1': base(.65); cam(mx((.42, .88, .92), (.28, .74, .95), k(u, 0, 1)), (-.02, .02, 1.0), 38, (0, .1, 1), 2.6, .008, t)
    elif P == 'C2': f = .15 + .85 * (hz(int(t * 16)) > .5); base(.35 + .3 * f); gui(f, .8); ecran(noire if t < 31.35 else sess if hz(int(t * 20)) > .5 and t < 31.7 else f'{SD}/s00768.png', 1.6 if t > 31.35 else 0); lum('lecran', 1.0 if t > 31.35 else 0); lum('cle', 6); lum('fill', 5 * f, (-1.2, -.6, 2.3), (-.3, .6, .7), FROID); cam(mx((-.40, -.62, 1.20), (-.36, -.44, 1.14), u), (-.42, .66, .82), 33, (-.50, .70, .80), 2.6, .008, t)
    elif P in ('C3', 'C5'):
        base(.25); m = int(n // 3 * 3); ecran(f'{SD}/s{m:05d}.png', 1.7); e = k(u, 0, 1) if P == 'C3' else mel(.55, 1.15, k(u, 0, .9)); hero.o.hide_render = True; ob('fauteuil', False); ob('tel', False); g = G['ecran'].matrix_world; cam(mx(tuple(g @ Vector((.10, -.80, .30))), tuple(g @ Vector((.02, -.50, .20))), e), tuple(g @ Vector((0, 0, .185))), 50, None, 4, .006 + .012 * (t > 37.05), t)
    elif P == 'C4': base(.6); lum('contre', 5, (1.4, -2.4, 2.0), (.3, -1, 1), ROUGE); cam((.10, .82, .97), (0, 0, 1.0), 34, (0, .1, 1), 4, .018, t)
    elif P == 'C6': f = .4 + .6 * (hz(int(t * 15)) > .4); base(.7 * f); lum('cle', 11 * f, (-1.0, .9, 1.9), tuple(hero.hc), FROID); lum('contre', 7, (1.2, -1.6, 1.8), tuple(hero.hc), ROUGE); ecran(f'{SD}/s00915.png', 1.2); cam(mx((-.12, 1.02, .92), (-.05, .92, .98), u), mx((0, 0, .98), (0, -.5, 1.0), u), 27, tuple(hero.hc), 3.5, .024, t)
    elif P == 'C7':
        nuit = t > 42.3; f = 1 if hz(int(t * 15)) > .35 else .3; base(.6 * f); lum('fill', 14 * f, (-1.4, -1.6, 2.45), (0, -1.8, .3), FROID); neon([.2 * f, .5 * f, .4 * f, .3 * f, .35 * f]); ecran(noire, 0); r = k(t, 40.5, 41.6); place('fauteuil', (mel(.05, -.78, r), mel(-.10, -1.0, r), 0), (0, 0, 2.6 * r)); c = lin(t, 41.72, 41.90) ** 2; place('porte', r=(0, 0, -1.15 * (1 - c))); lum('contre', 5 * f, (1.3, -2.8, 2.2), (1.2, -4, 1), ROUGE)
        if nuit: rouge(k(t, 42.55, 42.75))
        ch = math.exp(-(t - 41.90) * 7) if t > 41.9 else 0; cam(mx((-.42, .95, 1.22), (-.30, .80, 1.18), u), mx((-.10, -1.6, .55), (.45, -3.2, .80), k(t, 41.0, 41.7)), 25, (.3, -2.6, .8), 5, .010 + .09 * ch, t)
    # ========== scène 4
    elif P == 'D1': rouge(1.2); lum('cabine2', mel(.6, 5, u), (-.9, -.5, 2.45), (-.60, -1.2, 1.8)); cam(mx((.20, -3.62, 1.08), (.14, -3.46, 1.10), u), tuple(hero.hc + Vector((-.05, 0, .04))), 36, (0, -2.6, 1.1), 3.2, .008, t)
    elif P == 'D2': rouge(.9); lum('contre', 3.0, (.9, -1.7, 1.5), (0, -2.5, 1.1), ROUGE); lum('cle', 1.4, (-.7, -1.5, 1.9), (0, -2.5, 1.1), FROID); cam((.05, mel(-1.50, -1.58, u), 1.08), tuple(hero.hc), 36, (0, -2.4, 1.1), 3, .012, t)
    elif P in ('D3', 'D4', 'D5', 'D7', 'D8', 'D9'):
        rouge(.8); L = [0] * 5; cr = [48.35, 49.30, 50.25, 51.20]; al = .55 if t > 47.4 else 0
        for i in range(4): L[i] = al * (t < cr[i]) * (1 if hz(int(t * 20) + i * 9) > .12 else .3) * (1 if t < cr[i] - .10 else 1.8)
        neon(L if t < 51.3 else [0] * 5); jy = YJ(t); jz = jnoun.hc.z
        if P == 'D3': lum('cle', .5, (-1.3, -1.7, 2.3), (0, jy, 1.7), FROID); cam(mx((.62, -3.38, 1.22), (.56, -3.20, 1.20), u), (.02, -1.4, 1.22), 26, (0, jy, 1.7), 4, .014, t)
        if P == 'D4': lum('contre', 4, (.9, -1.9, 1.5), (0, jy, jz), ROUGE); lum('cle', 4, (-.9, -1.6, 2.5), (0, jy, jz), FROID); cam((.12, jy - 1.05, 1.62), (0, jy, jz - .08), 34, (0, jy - .1, jz), 3.4, .014, t)
        if P == 'D5': lum('contre', 4.2, (.8, -2.3, 1.7), (0, jy, jz), ROUGE); lum('cle', 5, (-.9, -1.5, 2.55), (0, jy, jz), FROID); lum('fill', .8, (0, -2.6, 2.4), (0, jy, jz), FROID); cam(mx((.04, jy - .92, jz - .10), (jnoun.hc.x, jy - .72, jz - .02), k(u, 0, 1)), tuple(jnoun.hc), 40, (0, jy - .11, jz), 3, .005, t)
        if P in ('D7', 'D8'): lum('contre', 6.5, (1.0, -1.8, 1.7), (0, -2.5, 1.1), ROUGE, .4); lum('cle', 5.5, (-1.0, -1.7, 1.9), (0, -2.5, 1.1), FROID, .4)
        if P == 'D7':
            h = t - 56.15; ch = math.exp(-h * 6) if h > 0 else 0; place('table', r=(0, .02 * ch * math.sin(h * 70), 0), p=(-.62, -2.42, .02 * ch)); cam(mx((.50, -1.42, .98), (.36, -1.50, 1.0), u), (-.12, -2.48, .98), 32, (0, -2.4, 1.1), 4, .012 + .07 * ch, t)
            if h > 0: vole(G['debris'][:26], h * .8, (-.55, -2.25, .78), 1.0, 5, (1, 1, 1)); [setattr(o_, 'scale', (.35, .35, .35)) for o_, _ in G['debris'][:26]]
        if P == 'D8': jnoun.o.hide_render = True; cam(mx((-.08, -1.50, 1.06), (.02, -1.72, 1.10), k(u, 0, 1)), tuple(hero.hc), mel(33, 38, u), (0, -2.39, 1.1), 3, .020, t, .05 * math.sin(t * 1.7))
        if P == 'D9': lum('fill', 7, (1.6, -2.2, 2.3), (0, -2.0, 1.3), FROID); lum('cle', 11, (-1.2, -2.0, 2.4), (0, -2.0, 1.4), FROID); lum('contre', 6, (1.2, -3.2, 1.9), (0, -2.2, 1.2), ROUGE); cam(mx((1.72, -2.35, 1.22), (1.62, -2.32, 1.22), u), (-.1, -2.0, 1.20), 22, (0, -2.5, 1.1), 5, .003, t); ob('canape', False); ob('sapin', False)
    elif P == 'D6': rouge(.7); lum('contre', 6, (.9, -1.8, 1.4), (0, -2.5, 1.1), ROUGE); lum('cle', 3, (-.9, -1.7, 2.0), (0, -2.5, 1.1), FROID); cam(mx((.06, -1.62, 1.04), (.03, -1.74, 1.06), u), tuple(hero.hc), 37, (0, -2.39, 1.1), 3, .008, t)
    # ========== scène 5 et 6 : le pouvoir
    elif P[0] in 'EF' or P == 'G1':
        rouge(.6 if t < 66 else .35); g = k(t, 63.3, 65.6); gr = k(t, 65.0, 66.6); pul = .85 + .15 * math.sin(t * 38) + .12 * math.sin(t * 61); hero.yeux.default_value = 9 * k(t, 63.6, 64.6); flotte(t, gr); hv = gr * .5
        lum('contre', 5 * (1 - .5 * g), (1.0, -1.8, 1.7), (0, -2.5, 1.1), ROUGE); lum('cle', 4 + 7 * gr, (-1.0, -1.7, 1.9), (0, -2.5, 1.1), FROID); lum('auraL', 14 * gr * pul, (0, -2.35, .25)); nd('brume', 'V').inputs['Density'].default_value = .035 - .015 * gr
        if gr > 0: ob('aura', True); ob('aura2', True); place('aura', (0, -2.5, 0), (0, 0, t * 1.2), (1.05 + .05 * math.sin(t * 23), 1.05 + .05 * math.sin(t * 19), .85 + .20 * gr)); place('aura2', (0, -2.5, 0), (0, 0, -t * .8), (1, 1, .9 + .2 * gr)); feu('faura', t, 3.6, .46 * gr); feu('faura2', t, 2.6, .24 * gr); ob('etincelles', True); place('etincelles', (0, -2.5, -.6 + (t * .9) % .8), (0, 0, t * .7))
        # le studio se soulève
        sh = lambda s, a: a * gr * bruit(t * 9, s); place('table', (-1.28, -2.42, .10 * gr + sh(1, .012)), (sh(2, .03), .05 * gr, sh(3, .02))); place('console', (0, .56, .56 + .12 * gr + sh(4, .01)), (sh(5, .03), sh(6, .02), 0)); place('tasse', (.42, .40, .60 + .6 * gr), (2 * gr, t * 2 * gr, 0)); place('gsapin', (.25 * gr * math.sin(t * 2), .2 * gr, .55 * gr), (.3 * gr, .2 * gr, t * 1.6 * gr), 1 + .55 * gr); place('canape', (1.50, -2.55, .08 * gr), (0, .05 * gr, 0)); gui(1.2 * gr, .7)
        # tubes qui explosent, l'un après l'autre
        nn = [0] * 5
        for i, x in enumerate((67.2, 66.8, 66.2, 65.7, 65.4)): nn[i] = 2.5 * k(t, x - .12, x - .03) * (t < x) if t > 64 else 0
        if t >= 65: neon(nn)
        for i, x in enumerate((67.2, 66.8, 66.2, 65.7, 65.4)):
            if 0 < t - x < .9: vole(G['eclats'][i * 24:i * 24 + 24], t - x, (0, decor.Vector((0, 0, 0)).y + (.35, -.75, -1.70, -2.60, -3.50)[i], 2.45), 1.6, 6, (1, 1, .3))
        A = [((.18 * math.cos(q), -2.5 + .16 * math.sin(q), .1 + .9 * hz(n * 3 + i)), (.75 * math.cos(q + .5), -2.5 + .75 * math.sin(q + .5), .05 + 1.7 * hz(n * 5 + i)), .10, n // 2 * 31 + i) for i in range(int(6 * gr)) for q in [6.283 * hz(n // 2 * 7 + i)]]
        # boule entre les mains, puis rayon
        c = k(t, 68.9, 72.8); ml = (hero.main('L', (0, .06, .05)) + hero.main('R', (0, .06, .05))) / 2 if vH else Vector((0, -2.02, .95)); tir = t - 73.5; r = (.022 + .105 * c) * (1 + .06 * math.sin(t * 47)) * (1 + 1.2 * k(tir, 0, .15))
        if c > 0 and vH: ob('balle', True); place('balle', ml, (t * 3, t * 5, t * 2), r); feu('fballe', t, 6, 1); lum('balleL', (4 + 34 * c) * pul, tuple(ml)); A += [(tuple(ml), tuple(ml + Vector((hz(n + i * 9) - .5, hz(n * 2 + i * 5) - .5, hz(n * 3 + i * 7) - .5)).normalized() * r * (2.2 + 2.4 * hz(i + n))), .03, n * 17 + i) for i in range(int(3 + 8 * c))]
        if tir > 0:
            o = Vector((0, mel(ml.y, -2.0, .5), .98)); lg = min(1, tir / .30) if t < 75.3 else 1.; R = .26 * k(tir, 0, .2) * (1 + .08 * math.sin(t * 53)) * (1 + .8 * k(t, 75.5, 77.2)); ob('rayon', True); ob('rayon2', True); f = lg * (.18 if t < 75.35 and lg < .2 else 1); av = .55 * lg if t < 75.3 else 1.; place('rayon', o, (0, t * 4, 0), (R * .62, av, R * .62)); place('rayon2', o, (0, -t * 7, 0), (R * 1.35, av, R * 1.35)); feu('frayon', t, 0, .8); nd('frayon', 'MAP').inputs['Location'].default_value = (0, -t * 9, 0); [lum('rayL%d' % i, 4.5 * lg * pul, (0, o.y + .4 + i * 1.15 * av, .98)) for i in range(4)]; lum('auraL', 22, (0, -2.35, .25)); A += [((0, o.y + 5 * av * hz(n + i), .98), (.9 * math.cos(q), o.y + 5 * av * hz(n + i) + .3, .98 + .9 * math.sin(q)), .12, n * 13 + i) for i in range(9) for q in [6.283 * hz(n * 3 + i)]]
        sc.view_settings.exposure = {'F4': mel(1.2, .25, k(tir, 0, .2)), 'F5': .30, 'F6': .05}.get(P, 1.35)
        if P == 'E1': lum('cle', 5.5, (-.8, -1.6, 1.9), (0, -2.5, 1.1), FROID); cam(mx((.0, -1.40, 1.06), (0, -1.76, 1.14), k(u, 0, .9)), tuple(hero.hc + Vector((0, 0, .02 * u))), mel(38, 50, u), (0, -2.385, 1.12), 3, .006 * (1 - u) + .012 * g, t)
        elif P == 'E2': a = mel(.45, 2.25, k(u, -.1, 1.0)); r_ = 1.38; e = k(t, 67.3, 68.2); p = (r_ * math.cos(a), -2.5 + r_ * math.sin(a), .66); q = (-.10, -1.72, 1.02); cam(mx(p, q, e), mx((0, -2.5, .92), tuple(hero.hc), e), mel(24, 40, e), (0, -2.4, 1.05), 4, .030, t, .10 * math.sin(t * 1.3))
        elif P == 'F1': cam(mx((-1.05, -1.25, .66), (-.80, -1.45, .74), k(u, 0, 1)), mx((-.10, -2.45, .84), (-.14, -2.42, .86), u), 30, tuple(ml), 4, .022, t); jnoun.o.hide_render = True
        elif P == 'F2': lum('contre', 4, (.8, -2.3, 1.7), (0, -1.3, 2.0), ROUGE); lum('cle', 3, (-.9, -1.6, 2.5), (0, -1.3, 2.0), FROID); lum('balleL', 30 * pul, (.1, -2.05, 1.1)); hero.o.hide_render = True; [ob(x, False) for x in ('aura', 'aura2', 'balle', 'etincelles')]; A = A[:0]; y = jp[0][1]; cam(mx((.06, -2.42, 1.70), (.03, -2.32, 1.80), u), (0, y, jnoun.hc.z - .05), 38, (0, y - .1, jnoun.hc.z), 4, .016, t)
        elif P == 'F3': cam(tuple(hero.hc + Vector(mx((-.10, .85, -.02), (-.06, .72, .0), u))), tuple(hero.hc + Vector((0, 0, .02))), 48, (0, -2.385, 1.12), 4, .022, t); jnoun.o.hide_render = True
        elif P == 'F4': cam(mx((1.42, -3.55, 1.02), (1.30, -3.35, 1.08), u), (-.05, -1.45, 1.12), 21, (0, -1.6, 1.1), 6, .05, t, .06); ob('canape', False)
        elif P == 'F5':
            q = lin(t, 75.7, 77.5); [setattr(d, 'default_value', .06 + .62 * q ** 1.2 if q > 0 else 0) for d in jnoun.diss if d]; hero.o.hide_render = True; ob('aura', False); ob('aura2', False); y = jp[0][1]; lum('cle', 6, (-.9, -1.9, 2.4), (0, y, 2.0), BLEU); vole(G['debris'][30:], lin(t, 75.7, 78) * 1.4, (0, y, 1.6), 1.6, -1.0, (1, 1, 1)); [setattr(o_, 'scale', (.3, .3, .3)) for o_, _ in G['debris'][30:]]; cam(mx((.42, -2.35, 1.42), (.30, -2.05, 1.50), u), (0, y, 1.72), 31, (0, y, 1.95), 5, .055, t, .08 * math.sin(t * 5))
        elif P == 'F6':
            h = t - 77.72; ob('vitre', h < 0); [ob(x, False) for x in ('aura', 'aura2')]; av = mel(.55, 1.3, lin(t, 77.6, 77.8)); place('rayon', (0, -2.0, 1.15), (0, t * 4, 0), (.24, av, .24)); place('rayon2', (0, -2.0, 1.15), (0, -t * 7, 0), (.52, av, .52)); [lum('rayL%d' % i, 5 * pul, (0, -1.4 + i * 1.3 * av, 1.15)) for i in range(4)]
            if h > 0: s_ = h * .55 if h < 1.2 else .66 + (h - 1.2) * 1.2; vole(G['eclats'], s_, (0, YV + .05, 1.4), 2.8, 2.5, (1.2, 1.2, .8)); vole(G['debris'], s_, (0, .7, .8), 2.0, 2.5, (1.2, .9, 1)); [setattr(o_, 'scale', (.8, .8, .8)) for o_, _ in G['debris']]; q = k(h, 0, 1.6); place('console', (0, .56 + .25 * q, .56 + .75 * q), (-1.3 * q, .35 * q, .2 * q)); place('ecran', (-.52 - .4 * q, .72 + .7 * q, .60 + .9 * q), (2 * q, 1.5 * q, .62)); place('enc1', (-.98 - .3 * q, .9 + .6 * q, .64 + .5 * q), (q, q, .35)); place('enc2', (.98 + .3 * q, .9 + .5 * q, .64 + .7 * q), (q * 1.4, -q, -.35)); place('micro', (.72, 2.35 + .5 * q, .2 * q), (-1.2 * q, .5 * q, 0))
            cam(mx((1.35, 3.05, 1.45), (1.15, 2.95, 1.30), u), (-.15, .3, 1.15), 22, (0, 1.2, 1.2), 7, .05, t, -.08)
        elif P == 'G1':
            h = tt; q = 1 - (1 - lin(h, 0, 1.75)) ** 2; ob('vitre', False); [ob(x, False) for x in ('aura', 'aura2', 'rayon', 'rayon2', 'balle')]; ob('explo', True); R = .15 + 2.6 * q ** 1.6; place('explo', (0, .9, 1.15), (t, t * .7, t * 1.3), R); feu('fexplo', t, 1.5, 1); [lum('rayL%d' % i, 16 * (.3 + q), (0, .9 - R - .15, .6 + i * .4)) for i in range(4)]; vole(G['debris'], h * 1.0, (0, .6, 1.0), 2.6, 1.5, (1, 1.6, .8)); vole(G['eclats'], h * 1.0, (0, .9, 1.4), 3.0, 1.5, (1, 1.6, .8)); [setattr(o_, 'scale', (1, 1, 1)) for o_, _ in G['debris']]; w = k(h, .15, 1.2); place('sapin', (1.25, -1.35 - 1.3 * w, .5 * w), (1.5 * w, .4 * w, 0)); ob('sapin', h < 1.0); place('console', (-.2, .56 - .9 * w, .56 + .8 * w), (2.2 * w, .4 * w, .3 * w)); ob('console', h < 1.3); place('table', (-1.28, -2.42 - .5 * w, .3 * w), (.8 * w, 0, 0)); ob('gu1', False); ob('gu2', False); A = [((0, .9 - R, 1.15), (3.4 * (hz(n + i) - .5), -2.6, 2.4 * hz(n * 3 + i)), .25, n * 13 + i) for i in range(12)]; cam((.12, -4.02, 1.05), (0, .6, 1.12), 21, (0, -1.5, 1.1), 8, .07 + .06 * q, t, .05); sc.view_settings.exposure = mel(.9, .2, k(h, .2, .7)) + 5.6 * k(h, 1.15, 1.8)
        eclairs(A, .0022, hero.hc if vH and not hero.o.hide_render else jnoun.hc if jp else None)
    elif P == 'G3':     # le studio détruit
        ob('ruine', True); neon([0] * 5); gui(0); ecran(noire, 0); nd('brume', 'V').inputs['Density'].default_value = .13; ob('fond', False); force('cad', .12 * (hz(int(t * 9)) > .6)); lum('lune', 150 * k(tt, .15, 1.6), (.35, 3.75, 2.35), (0, -.4, .2), (.40, .62, 1), .9); lum('contre', 10 * k(tt, .15, 1.6), (-1.6, 1.0, 2.4), (.2, -1.6, .2), FROID); lum('fill', 9 * k(tt, .15, 1.6), (-1.2, -3.6, 2.4), (0, 0, .3), FROID); ob('console', True); place('console', (-.35, .35, .30), (.35, .42, .5)); ob('fauteuil', True); place('fauteuil', (.85, -.9, .28), (1.45, .2, .7)); ob('tube1', True); place('tube1', (.4, -.75, 1.75), (.2, 1.0, .3)); ob('camsurv', False); sc.view_settings.exposure = 1.35 - 6 * k(tt, 3.25, 3.75); cam(mx((-.22, -3.75, .92), (-.14, -3.30, .90), u), (.05, .6, .86), 25, (0, -.6, .6), 5, .004, t)
    pc = G['cam'].location
    vf = hero.hc if vH else jnoun.hc if jp else None; ax = vf - pc if vf else None
    for o_, q in G['debris'] + G['feuilles'] + G['eclats']:
        d = o_.location - pc; s_ = cl(d.dot(ax) / ax.length_squared) if ax else 0
        if d.length < .62 or ax and s_ < .97 and (d - ax * s_).length < .10 + .16 * s_: o_.location = (0, 0, -5)
    for i in range(5): i != 1 and not fin and place('tube%d' % i, tuple(G['tube%d' % i]['p']))
def rendu():
    global sc, hero, jnoun
    sc = decor.construit(TMP); acteurs([], []); MO = json.load(open(TMP + '/modele.json')); hero = Perso(MO, False); jnoun = Perso(MO, True); r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.samples = SPP; c.use_adaptive_sampling = True; c.adaptive_threshold = .05; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_prefilter = 'FAST'; c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 8; c.volume_bounces = 0; c.sample_clamp_indirect = 3; c.sample_clamp_direct = 12; c.caustics_reflective = c.caustics_refractive = False; c.use_light_tree = True; r.use_persistent_data = True; r.use_motion_blur = False
    r.resolution_x = LARG; r.resolution_y = LARG * 10 // 16 if SURV else LARG * 16 // 9; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.compression = 20; v = sc.view_settings; v.view_transform = 'AgX'; v.look = 'AgX - Medium High Contrast'; import time
    PAQ = 24
    for d in range(0, len(IM), PAQ):
        L = [n for n in IM[d:d + PAQ]]; Hs = []; Js = []
        for n in L:
            P = plan(n / FPS)[0]
            if P in ('G2', 'T'): continue
            if P not in ('B2', 'B4', 'B6', 'F6', 'G1', 'G3') or SURV: Hs.append(n)
            if (surv(n / FPS) if SURV else JP(n / FPS, P)): Js.append(n)
        if Hs or Js: acteurs(Hs, Js)
        for n in L:
            if plan(n / FPS)[0] in ('G2', 'T'): continue
            a = time.time(); image(n); c.seed = n
            if os.environ.get('SEULS') and not CA.get('drop'): continue
            f = fich(n); r.filepath = f + '.tmp.png'; bpy.ops.render.render(write_still=True)
            if SURV: grain(f + '.tmp.png', n)
            os.replace(f + '.tmp.png', f); print('IMG', n, plan(n / FPS)[0], round(time.time() - a, 1), flush=True)
        [os.remove(f'{TMP}/{q}_{n:05d}.json') for q, X in (('H', Hs), ('J', Js)) for n in X]
    shutil.rmtree(TMP)
def grain(f, n):      # aspect vidéo-surveillance
    from PIL import Image, ImageDraw, ImageFont; im = np.asarray(Image.open(f).convert('L')).astype(float); g = np.random.default_rng(n); im = np.clip((im - 12) * 1.35, 0, 255); im += g.normal(0, 13, im.shape); im[::3] *= .80
    for _ in range(2 if n < 850 else 6): y = g.integers(0, im.shape[0] - 14); im[y:y + g.integers(2, 12)] = np.roll(im[y:y + 12], g.integers(-26, 26), 1)[:min(12, im.shape[0] - y)][:im[y:y + 1].shape[0]] if 0 else im[y:y + 1]
    y = int(n * 9 % im.shape[0]); im[y:y + 18] += 26; o = Image.fromarray(np.stack([im * .74, im * .98, im * .86], -1).clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(o); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', o.width // 28); s = 41 + int((n - 768) / 24); d.text((14, 10), 'CAM 02  STUDIO', (235, 245, 240), F); d.text((14, o.height - 34), '31-12  23:59:%02d' % min(59, s), (235, 245, 240), F); n // 12 % 2 and d.ellipse((o.width - 82, 16, o.width - 66, 32), (235, 60, 50)); d.text((o.width - 60, 10), 'REC', (235, 245, 240), F); o.save(f)
if IM: rendu()
