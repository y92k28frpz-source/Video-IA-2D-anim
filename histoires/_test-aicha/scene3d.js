import * as Z from '/engine3d/zk3d.js'; import { peinture, V, mel, cl } from '/engine3d/zk3d_peint.js'; import { oued, grenouille, eclats } from '/engine3d/zk3d_oued2.js'; import { aicha } from '/engine3d/zk3d_aicha3.js'; const THREE = Z.THREE;
export async function build({ canvas }) { const W = Z.makeWorld({ canvas, exposure: 1, bloom: .30, sky: '#050409', ao: { rayon: .20, force: 1.6 } }); W.scene.fog = null; W.renderer.toneMapping = THREE.NoToneMapping; W.bloom.threshold = .86; W.fin.uniforms.grain.value = 0; const P = peinture(W, { doux: .16, trait2: .38, reel: 1 }), G = oued(W, P), K = aicha(W, P), F = grenouille(W, P), X_ = eclats(W);
  return { duration: 20, render(t) { const n = Math.floor(t); K.cache(); F.cache(); X_.zero(); const X = [
    [[-.6, 1.5, 4.6], [.3, 1.1, -3], 58, () => K.pose(t, { p: [.3, -.02, -.4], ry: 3.0 }), {}],
    [[1.2, .5, 2.2], [-1.2, .1, 0], 50, () => {}, {}],
    [[.4, 1.4, -3.5], [0, 1.1, 2], 58, () => K.pose(t, { p: [0, 0, 1], ry: 3.14 }), { dir: [.4, .7, -.6] }],
    [[.12, .16, .82], [0, .05, .5], 34, () => F.pose(t, { p: [0, 0, .5], ry: .3 }), { dir: [.4, .7, .6] }],
    [[0, 1.3, 1.4], [0, .3, -5], 58, () => {}, { yeux: Array(12).fill(1), ronds: [[0, -1.6, .8, 1]] }],
    [[.8, .8, 1.2], [0, .6, -1.8], 56, () => { K.pose(t, { p: [0, -.05, -1.8], horreur: 1, court: .3, pen: .5, bouche: .8 }); X_.pose(0, [.1, -.05, -1.6], .22, 1); }, { dir: [.4, .7, .6], ronds: [[0, -1.6, .3, 1]] }],
    [[0, 3.2, 1.5], [0, .3, -2], 62, () => {}, { ronds: [[0, -1.6, 1.2, 1]] }],
    ][n]; X[3](); G.maj(t, X[4]); G.lumiere({ lp: [.6, 1.9, 1.4], lI: .7, dir: X[4].dir, bz: 6 }); W.camera.far = 200; Z.cam(W, X[0], X[1], X[2], t, { handheld: 0 }); W.camera.updateProjectionMatrix(); W.focus(0, .001, .005); W.render(0); }, hud: () => '' }; }
