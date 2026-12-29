import * as Z from '/engine3d/zk3d.js'; import { peinture, V, mel, cl } from '/engine3d/zk3d_peint.js'; import { gare } from '/engine3d/zk3d_gare.js'; import { teke, jambesT } from '/engine3d/zk3d_teke.js'; const THREE = Z.THREE;
export async function build({ canvas }) { const W = Z.makeWorld({ canvas, exposure: 1, bloom: .30, sky: '#050409', ao: { rayon: .20, force: 1.6 } }); W.scene.fog = null; W.renderer.toneMapping = THREE.NoToneMapping; W.bloom.threshold = .86; W.fin.uniforms.grain.value = 0; const P = peinture(W, { doux: .16, trait2: .38 }), G = gare(W, P), K = teke(W, P), J = jambesT(W, P);
  return { duration: 20, render(t) { const n = Math.floor(t), O = { p: [0, 0, 0] }; const X = [
    [[-.6, 1.3, 3.0], [.6, 1.3, -4], 62, () => K.cache()],
    [[-1.2, 1.6, 2.2], [4, 1.0, -2], 66, () => K.cache()],
    [[2.3, .6, 3], [2.6, 1.4, -10], 60, () => K.cache(), { fant: { p: [2.55, 0, -6] }, lune: [2, 1.3] }],
    [[.5, .8, 1.9], [0, .55, 0], 50, () => K.pose(t, { ...O })],
    [[.15, .75, .75], [0, .80, 0], 44, () => K.pose(t, { ...O })],
    [[.12, .75, .75], [0, .74, 0], 50, () => K.pose(t, { ...O, bouche: 1 })],
    [[.7, .5, 1.9], [0, .45, 0], 50, () => K.pose(t, { ...O, court: .3, pen: 1.05, h: .45, bouche: .4 })],
    [[-1.4, .6, .3], [0, .45, -.1], 50, () => K.pose(t, { ...O, court: .8, pen: 1.05, h: .45 })],
    [[3.6, 1.65, -.8], [6.4, 1.6, -1], 40, () => K.pose(t, { p: [6.75, 0, -1], ry: -Math.PI / 2, h: 1.42, propre: 1, rire: 1, L: { p: [-.18, 1.08, .42], f: [.9, .02, .3], sol: 1 }, R: { p: [.18, 1.08, .42], f: [-.9, .02, .3], sol: 1 } })],
    [[.7, .7, 1.8], [0, .5, 0], 50, () => { K.cache(); J.pose(t, { p: [0, 0, 0], ph: .2, amp: 1 }); }],
    [[-.5, .5, 1.6], [0, .45, 0], 50, () => { K.cache(); J.pose(t, { p: [0, 0, 0], ph: 0, amp: 0 }); }] ][n]; J.cache(); if (n > 7) G.maj(t, {}); X[3](); G.maj(t, X[4] || {}); G.lumiere({ lp: n === 8 ? [5.6, 2.1, -.4] : [.6, 1.6, 1.2], lI: n < 3 ? .8 : .6 }); W.camera.far = 200; Z.cam(W, X[0], X[1], X[2], t, { handheld: 0 }); W.camera.updateProjectionMatrix(); W.focus(0, .001, .005); W.render(0); }, hud: () => '' }; }
