//  L'ÉCRAN QUI EXPLOSE : l'image affichée est copiée, fissurée depuis un point d'impact, puis éclate en plus de 1000 morceaux qui volent vers la caméra.
//  const B = brise(W, { c: [x, y] }) (pixels, centre de l'écran = 0) ; B.prend() juste après W.render (copie l'image) ; B.dessine(t) après W.render : t < 0 = fissures, t ≥ 0 = secondes depuis l'éclat.
import * as Z from './zk3d.js'; const THREE = Z.THREE;
export function brise(W, { c = [0, 0], secteurs = 50, anneaux = 18, avant = .24 } = {}) {
  let s = 4242; const r = () => (s = (s * 16807) % 2147483647) / 2147483647, RM = 1420, P = [], pos = [], cen = [], al = [], bar = [];
  for (let k = 0; k <= anneaux; k++) { P.push([]); for (let i = 0; i < secteurs; i++) { const R = k ? RM * Math.pow((k + (k < anneaux ? (r() - .5) * .62 : 0)) / anneaux, 1.35) : 0, a = (i + (k % 2) * .5 + (r() - .5) * .62) / secteurs * 2 * Math.PI; P[k].push([c[0] + R * Math.cos(a), c[1] + R * Math.sin(a)]); } }
  let dedans = 0; const tri = (a, b, d) => { const g = [(a[0] + b[0] + d[0]) / 3, (a[1] + b[1] + d[1]) / 3], h = [r(), r(), r(), r()]; if (Math.abs(g[0]) < 560 && Math.abs(g[1]) < 980) dedans++; [a, b, d].forEach((p, i) => { pos.push(p[0], p[1], 0); cen.push(...g); al.push(...h); bar.push(i === 0 ? 1 : 0, i === 1 ? 1 : 0, i === 2 ? 1 : 0); }); };
  for (let k = 0; k < anneaux; k++) for (let i = 0; i < secteurs; i++) { const j = (i + 1) % secteurs, a = P[k][i], b = P[k][j], d = P[k + 1][i], e = P[k + 1][j]; if (!k) { tri(a, d, e); continue; } if (r() < .5) { tri(a, d, e); tri(a, e, b); } else { tri(a, d, b); tri(b, d, e); } }
  const G = new THREE.BufferGeometry(); for (const [n, v, d] of [['position', pos, 3], ['cen', cen, 2], ['al', al, 4], ['bar', bar, 3]]) G.setAttribute(n, new THREE.Float32BufferAttribute(v, d));
  const cv = document.createElement('canvas'), tex = new THREE.CanvasTexture(cv); tex.generateMipmaps = false; tex.minFilter = tex.magFilter = THREE.LinearFilter;
  const U = { tex: { value: tex }, t: { value: 0 }, av: { value: avant }, C: { value: new THREE.Vector2(...c) } };
  const mat = new THREE.ShaderMaterial({ uniforms: U, side: THREE.DoubleSide, transparent: false, vertexShader: `
    attribute vec2 cen; attribute vec4 al; attribute vec3 bar; uniform float t, av; uniform vec2 C; varying vec2 vU; varying vec3 vB, vN; varying float vF, vV;
    mat3 rot(vec3 a, float w){ a = normalize(a); float s = sin(w), c = cos(w), o = 1. - c; return mat3(o*a.x*a.x+c, o*a.x*a.y-a.z*s, o*a.z*a.x+a.y*s, o*a.x*a.y+a.z*s, o*a.y*a.y+c, o*a.y*a.z-a.x*s, o*a.z*a.x-a.y*s, o*a.y*a.z+a.x*s, o*a.z*a.z+c); }
    void main(){ vU = position.xy/vec2(1080., 1920.) + .5; vB = bar; vec2 d = cen - C; float L = length(d), k = clamp(1. + t/av, 0., 1.); k = 1. - pow(1. - k, 2.2);
      vF = smoothstep(L - 40., L + 60., k*1500.);                                    // fissure arrivée à ce morceau
      float w = max(0., t - L/1420.*.09), tau = .20*(1. - exp(-w*9.)) + .95*w*w + .10*w;   // éclat, ralenti, puis tout s'envole
      vec3 ax = al.xyz*2. - 1. + vec3(.01, .02, 0.); mat3 M = rot(ax, vF*(al.w - .5)*.09*(1. - step(.0001, w)) + tau*(3. + 13.*al.w)*(al.x > .5 ? 1. : -1.) + step(.0001, w)*(al.w - .5)*.09);
      vec3 p = M*vec3((position.xy - cen)*(1. - .018*vF), 0.); vN = M*vec3(0., 0., 1.); vec2 u = L > 1. ? d/L : vec2(0.);
      p.xy += cen + u*vF*3.*al.y + u*tau*(420. + 1250.*al.y)*(1.15 - .5*L/1420.) + (al.zx - .5)*tau*520.; p.y -= 1150.*w*w; p.z += tau*mix(-900., 3500., al.z*al.z*.65 + al.y*.35);
      float D = 1400., q = (D - p.z)/D; vV = smoothstep(.10, .26, q); q = max(q, .02); gl_Position = vec4(p.x/540., p.y/960., clamp(-p.z/9000., -.9, .9)*q, q); }`, fragmentShader: `
    uniform sampler2D tex; uniform float t; varying vec2 vU; varying vec3 vB, vN; varying float vF, vV;
    void main(){ if (vV < .5 || vU.x < 0. || vU.x > 1. || vU.y < 0. || vU.y > 1.) discard; vec3 c = texture2D(tex, vU).rgb; float l = dot(c, vec3(.33)), f = step(0., t); vec3 e = vB/fwidth(vB); float b = min(e.x, min(e.y, e.z)), n = abs(vN.z);
      vec3 N = vN*(gl_FrontFacing ? 1. : -1.); if (!gl_FrontFacing) c = mix(c, vec3(.10, .09, .14), .80);
      float s = pow(max(0., dot(normalize(vN), normalize(vec3(.35, .55, .76)))), 26.); c *= mix(1., .42 + .58*n, f); c += f*s*vec3(.75, .85, 1.)*.9*(1. - l*.6);
      float w = mix(1.6, 3.2, f); vec3 bo = f > .5 ? mix(vec3(1.), vec3(.05), step(.6, l)*.75) : vec3(1. - step(.5, l)); c = mix(c, bo, (1. - smoothstep(w - 1., w + 1., b))*vF); gl_FragColor = vec4(c, 1.); }` });
  const m = new THREE.Mesh(G, mat); m.frustumCulled = false; const sc = new THREE.Scene(), cam = new THREE.Camera(); sc.add(m);
  const noir = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, vertexShader: 'void main(){ gl_Position = vec4(position.xy, .99, 1.); }', fragmentShader: 'void main(){ gl_FragColor = vec4(.02, .01, .04, 1.); }' })); noir.frustumCulled = false; noir.renderOrder = -1; sc.add(noir);
  return { morceaux: dedans, pris: false, prend() { const q = W.renderer.domElement; cv.width = q.width; cv.height = q.height; cv.getContext('2d').drawImage(q, 0, 0); tex.needsUpdate = true; this.pris = true; },
    dessine(t) { const R = W.renderer, a = R.autoClear; U.t.value = t; noir.visible = t < 0; R.setRenderTarget(null); R.autoClear = false; R.clearDepth(); R.render(sc, cam); R.autoClear = a; } };
}
