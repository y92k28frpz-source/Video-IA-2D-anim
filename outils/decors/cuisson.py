from commun import *
# python cuisson : tout(nom, {état: [lampes]}, {état: [groupes cachés]}, [matières émissives éteintes hors du 1er état]) ; options : --vue état x,y,z x,y,z fov (image d'essai) ou --cuire [groupes] ou --glb
def tout(nom, LUM, CACHE=None, ETEINT=(), fr=None, echs=None):
    CACHE = CACHE or {}; A = sys.argv; S = os.environ.get('SORTIE', REP + '/engine3d/decors') + f'/{nom}/'; os.makedirs(S, exist_ok=True); G = {g['nom']: g for g in GR}
    def etat(e):
        for k, L in LUM.items():
            for l in L: l.hide_render = k != e
        for n, g in G.items(): g['o'].hide_render = n in CACHE.get(e, [])
        for n in ETEINT:
            if n in TOUT: TOUT[n].p.inputs['Emission Strength'].default_value = TOUT[n].ei if e == list(LUM)[0] else 0
    if '--vue' in A:
        i = A.index('--vue'); e, p, q, f, so = A[i + 1:i + 6]; etat(e); c = D.cameras.new('c'); o = D.objects.new('c', c); C.scene.collection.objects.link(o); p, q = [tuple(map(float, x.split(','))) for x in (p, q)]; o.location = T(p); o.rotation_euler = (Vector(T(q)) - Vector(T(p))).to_track_quat('-Z', 'Y').to_euler(); c.sensor_fit = 'VERTICAL'; c.angle = math.radians(float(f)); c.clip_start = .02; r = C.scene; r.camera = o; r.render.resolution_x, r.render.resolution_y = 540, 960; r.cycles.samples = int(os.environ.get('VS', 20)); r.render.threads = 2; r.cycles.use_denoising = True; r.render.filepath = so; r.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True); return
    ch = [x for x in A[A.index('--cuire') + 1:] if x[0] != '-'] if '--cuire' in A else []; ns = int(os.environ.get('SPP', 32)); div = int(os.environ.get('DIV', 1)); t0 = time.time()
    import json
    for n, g in G.items():
        if ch and n not in ch or '--glb' in A: continue
        fin_ = S + (f"{n}_{(g['etats'] if g['etats'] is not None else list(LUM))[-1]}.webp" if g['etats'] != [] else f'{n}_nor.webp')
        if os.path.exists(fin_) and not ch: continue
        r = g['res'] // div; g['o'].hide_render = False; branche('col'); col = cuire(g, 'col', r, 4); branche('rug'); ru = cuire(g, 'rug', r // 2, 2); branche('met'); me = cuire(g, 'met', r // 2, 1); branche('emi'); em = cuire(g, 'emi', r, 2) if any(TOUT[m.name].e is not None for m in g['o'].data.materials) else None; branche('lum'); no = cuire(g, 'nor', r, 2, 'NORMAL'); et = g['etats'] if g['etats'] is not None else list(LUM)
        enr(lin2s(col[..., :3]), S + f'{n}_col.webp', 90); enr(np.stack([np.zeros_like(ru[..., 0]), ru[..., 0], me[..., 0]], -1), S + f'{n}_orm.webp', 84); enr(no[..., :3], S + f'{n}_nor.webp', 88)
        if em is not None: enr(lin2s(np.clip(em[..., :3], 0, 1)), S + f'{n}_emi.webp', 90)
        rl = 2048 if r >= 4096 else 1024 if r >= 1024 else r; ns_ = ns if div > 1 else max(8, ns * 1024 * 1024 // (rl * rl) * (1 if rl == 1024 else 2)); k = r // rl; red = lambda a: a[..., :3].reshape(rl, k, rl, k, 3).mean((1, 3)) if k > 1 else a[..., :3]
        for e in et:
            if os.path.exists(S + f'{n}_{e}.webp') and not ch: continue
            etat(e); g['o'].hide_render = False; L = cuire(g, 'lum', rl, ns_, 'DIFFUSE', {'DIRECT', 'INDIRECT'}); mq = L[..., 3:4]; D_ = debruite(L[..., :3], red(col), red(no) * 2 - 1); np.maximum(D_, 0, D_); enr(np.sqrt(D_ / 8), S + f'{n}_{e}.webp', 93)
            if e != et[-1]: pass
        print(n, r, len(g['o'].data.polygons), f'{time.time() - t0:.0f}s', flush=True)
    if not ch or '--glb' in A:
        bpy.ops.object.select_all(action='DESELECT')
        for g in G.values():
            o = g['o']; o.hide_render = False; o.select_set(True)
            for u in [u.name for u in o.data.uv_layers if u.name != 'cuit']: o.data.uv_layers.remove(o.data.uv_layers[u])
            o.data.materials.clear()
        bpy.ops.export_scene.gltf(filepath=S + nom + '.glb', use_selection=True, export_materials='NONE', export_tangents=False, export_yup=True, export_draco_mesh_compression_enable=False, export_apply=False)
        json.dump({n: dict(etats=g['etats'] if g['etats'] is not None else list(LUM), emi=os.path.exists(S + f'{n}_emi.webp')) for n, g in G.items()}, open(S + nom + '.json', 'w')); print('glb', os.path.getsize(S + nom + '.glb') // 1024, 'Ko')
