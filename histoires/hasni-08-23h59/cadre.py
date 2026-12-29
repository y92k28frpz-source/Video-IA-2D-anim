# Adoucit la caméra « à l'épaule » : rejoue la mise en scène sans rendu, compare la caméra réelle à une caméra plus calme, écrit build/cadre/*.json (homographies lues par fini.py)
# TMPD=dossier python cadre.py IGNORE 90 1 0-600
import re, os, json
src = open('film.py').read(); os.makedirs('build/cadre', exist_ok=True); REC = {}
i = src.index('def cam(p, v, mm'); j = src.index('\ndef neon', i)
src = src[:i] + '''def cam(p, v, mm, net=None, f=2.8, tr=0, t=0, roul=0):
    c = G['cam']; d = c.data; d.lens = mm; M = []; po, vo = Vector(p), Vector(v)
    for calme in (1, 0):
        a, w = (tr, 6.5) if not calme else (tr * .5, 2.2) if t < 73.4 else (tr * .65, 4.0); q = lambda s: a * bruit(t * w, s); p = po + Vector((q(1), q(5), q(9))) * .5; v = vo + Vector((q(2), q(6), q(3))); vise(c, p, v); c.rotation_euler.rotate_axis('Z', roul); M.append([list(r) for r in (__import__('mathutils').Matrix.Translation(c.location) @ c.rotation_euler.to_matrix().to_4x4())])
    REC[round(t * FPS)] = dict(calme=M[0], reel=M[1], mm=mm, dist=max(.3, (Vector(net or v) - p).length), capteur=[d.sensor_width, d.sensor_fit])''' + src[j:]
assert 'bpy.ops.render.render(write_still=True)' in src
src = src.replace("bpy.ops.render.render(write_still=True)", "None").replace("os.replace(f + '.tmp.png', f); print(", "(lambda *a, **k: None)(")
src = src.replace('capteur=[d.sensor_width, d.sensor_fit]', 'h=d.sensor_height')
__file__ = os.path.abspath('film.py'); exec(compile(src, 'film.py', 'exec'))
H = {}
def proj(Mx, mm, h, X):      # coordonnées image : x, y en fractions de la hauteur, centre 0, y vers le bas
    p = Matrix(Mx).inverted() @ X; return (mm / h * p.x / -p.z, -mm / h * p.y / -p.z)
for n, r in REC.items():
    A = Matrix(r['reel']); D = r['dist']; e = D * r['h'] / r['mm'] / 2; P = [A @ Vector((x * e * .56, y * e, -D)) for x, y in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    H[n] = dict(reel=[proj(r['reel'], r['mm'], r['h'], x) for x in P], calme=[proj(r['calme'], r['mm'], r['h'], x) for x in P])
json.dump(H, open(f'build/cadre/{min(H):05d}.json', 'w')); print('OK', len(H))
