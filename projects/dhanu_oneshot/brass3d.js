// Brass, in three.js — the two places in this film where the object is REAL and must look it:
// Mahaprabhu's covered pot (scene 1) and the Pahili Bhoga thali (scene 10).
// Everything else in the film is a craft medium, where canvas IS the medium.
import * as THREE from 'three';
const W = 1080, H = 1920;
const hh = n => { n = Math.sin(n * 127.1 + 311.7) * 43758.5453; return n - Math.floor(n); };
const cv = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
const dtex = (c, rep = 1) => { const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t; };
const ctex = (c, rep = 1) => { const t = dtex(c, rep); t.colorSpace = THREE.SRGBColorSpace; return t; };

// brass that has been scoured a thousand mornings: fine circular wear, dents, a little tarnish
const brassRough = () => cv(512, 512, (x, w, h) => {
  x.fillStyle = '#4e4e4e'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 2200; i++) { const a = hh(i * 1.7) * 6.283, r = hh(i * 3.1) * w * .7;
    x.strokeStyle = hh(i) > .5 ? 'rgba(255,255,255,.07)' : 'rgba(0,0,0,.08)'; x.lineWidth = .6 + hh(i * 5) * 1.4;
    x.beginPath(); x.arc(w / 2, h / 2, r, a, a + .05 + hh(i * 7) * .25); x.stroke(); }
  for (let i = 0; i < 160; i++) { const g = x.createRadialGradient(hh(i * 2.3) * w, hh(i * 5.7) * h, 0, hh(i * 2.3) * w, hh(i * 5.7) * h, 8 + 26 * hh(i));
    g.addColorStop(0, 'rgba(160,160,160,.5)'); g.addColorStop(1, 'rgba(160,160,160,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); }
});
const brassCol = () => cv(512, 512, (x, w, h) => {
  x.fillStyle = '#b9842d'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 700; i++) { const v = hh(i * 2.9); x.fillStyle = v > .5 ? `rgba(214,168,80,${.08 + .14 * v})` : `rgba(96,60,16,${.06 + .16 * v})`;
    x.beginPath(); x.ellipse(hh(i * 1.3) * w, hh(i * 4.7) * h, 6 + 30 * hh(i * 3), 4 + 16 * hh(i * 6), hh(i) * 3, 0, 7); x.fill(); }
});
let R, S, C, ready = false; export const rig = {};
export function init() {
  if (ready) return; ready = true;
  const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H;
  R = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  R.setSize(W, H, false); R.setPixelRatio(1); R.outputColorSpace = THREE.SRGBColorSpace;
  R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.06;
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  S = new THREE.Scene(); C = new THREE.PerspectiveCamera(32, W / H, .02, 60);
  // the room the brass has to reflect: one fire-bright side, a dark laterite wall, a doorway of dawn
  const env = cv(1024, 512, (x, w, h) => {
    const g = x.createLinearGradient(0, 0, 0, h);
    g.addColorStop(0, '#120c07'); g.addColorStop(.42, '#584028'); g.addColorStop(.72, '#8d6a44'); g.addColorStop(1, '#2a1a0e');
    x.fillStyle = g; x.fillRect(0, 0, w, h);
    const f = x.createRadialGradient(w * .30, h * .66, 8, w * .30, h * .66, w * .3);      // the chulha's fire
    f.addColorStop(0, '#fff0c8'); f.addColorStop(.3, '#ffae52'); f.addColorStop(1, 'rgba(60,28,8,0)'); x.fillStyle = f; x.fillRect(0, 0, w, h);
    const l = x.createLinearGradient(0, 0, 0, h);                                          // a hanging lamp, long and bright: brass needs a band to roll
    l.addColorStop(0, 'rgba(255,238,206,0)'); l.addColorStop(.3, 'rgba(255,240,212,.95)'); l.addColorStop(.52, 'rgba(255,228,180,.5)'); l.addColorStop(.75, 'rgba(255,228,180,0)');
    x.fillStyle = l; x.fillRect(w * .60, 0, w * .13, h);
    x.fillStyle = 'rgba(255,246,222,.85)'; x.fillRect(w * .02, h * .18, w * .07, h * .3);  // a second small source behind
    x.fillStyle = 'rgba(40,22,12,.75)'; x.fillRect(0, h * .88, w, h * .12);                // the dark floor
  });
  const et = new THREE.CanvasTexture(env); et.mapping = THREE.EquirectangularReflectionMapping; et.colorSpace = THREE.SRGBColorSpace;
  S.environment = new THREE.PMREMGenerator(R).fromEquirectangular(et).texture; S.environmentIntensity = 2.5;
  const key = new THREE.DirectionalLight(0xffd6a2, 3.4); key.position.set(-2.0, 4.6, 2.4);
  key.castShadow = true; key.shadow.mapSize.set(1536, 1536);
  Object.assign(key.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3, near: .5, far: 14 }); key.shadow.bias = -.0015; S.add(key);
  rig.fire = new THREE.PointLight(0xff8c2c, 16, 11, 2); rig.fire.position.set(0, -1.45, 1.4); S.add(rig.fire);
  rig.rim = new THREE.PointLight(0xffc488, 5.5, 16, 2); rig.rim.position.set(3.2, 2.6, -2.6); S.add(rig.rim);
  S.add(new THREE.HemisphereLight(0x7a5634, 0x1a0c06, .9));

  const brass = new THREE.MeshStandardMaterial({ map: ctex(brassCol()), roughnessMap: dtex(brassRough(), 2), roughness: .22, metalness: 1, color: 0xe0b55e });
  const brassDark = brass.clone(); brassDark.color = new THREE.Color(0xb98f3c); brassDark.roughness = .38;

  // ── the pot: a wide-shouldered handi with a rolled rim
  const prof = [[0, -1.48], [.72, -1.44], [1.18, -1.2], [1.46, -.78], [1.54, -.3], [1.44, .08], [1.3, .3], [1.34, .4], [1.5, .44], [1.56, .34], [1.5, .2], [1.58, -.2], [1.68, -.78], [1.42, -1.3], [.9, -1.52]];
  rig.pot = new THREE.Mesh(new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(Math.max(.001, r), y)), 128), brass);
  rig.pot.castShadow = rig.pot.receiveShadow = true; S.add(rig.pot);
  rig.food = new THREE.Mesh(new THREE.CircleGeometry(1.33, 64), new THREE.MeshStandardMaterial({ color: 0x3a2410, roughness: .78 }));
  rig.food.rotation.x = -Math.PI / 2; rig.food.position.y = .06; rig.food.receiveShadow = true; S.add(rig.food);
  const soot = new THREE.Mesh(new THREE.LatheGeometry([[1.6, -.4], [1.71, -.8], [1.44, -1.32], [.92, -1.54]].map(([r, y]) => new THREE.Vector2(r, y)), 96),
    new THREE.MeshStandardMaterial({ color: 0x140b06, roughness: 1, metalness: .2 })); S.add(soot);

  // ── the lid: a shallow dome with a turned knob
  rig.lid = new THREE.Group();
  const dome = new THREE.Mesh(new THREE.LatheGeometry(
    [[0, .40], [.3, .375], [.68, .315], [1.04, .2], [1.3, .08], [1.42, -.02], [1.42, -.08], [1.3, .02], [1.04, .14], [.68, .255], [.3, .325], [0, .34]]
      .map(([r, y]) => new THREE.Vector2(Math.max(.001, r), y)), 128), brass);
  const knob = new THREE.Mesh(new THREE.LatheGeometry(
    [[0, .66], [.09, .652], [.14, .6], [.1, .54], [.17, .49], [.2, .44], [.12, .41], [.05, .40], [0, .40]]
      .map(([r, y]) => new THREE.Vector2(Math.max(.001, r), y)), 64), brassDark);
  dome.castShadow = knob.castShadow = true; dome.receiveShadow = true;
  rig.lid.add(dome, knob); S.add(rig.lid);

  // two pots already covered, further back in the dark: the whole kitchen is shutting down
  rig.extra = new THREE.Group();
  for (const [sx, px, pz, ry] of [[.80, -4.5, -2.6, .7], [.62, -6.6, -5.0, -.4]]) {
    const g = new THREE.Group();
    const p2 = new THREE.Mesh(rig.pot.geometry, brassDark);
    const l2 = new THREE.Mesh(rig.lid.children[0].geometry, brassDark);
    const k2 = new THREE.Mesh(rig.lid.children[1].geometry, brassDark);
    l2.position.y = .34; k2.position.y = .34;
    p2.castShadow = l2.castShadow = true; p2.receiveShadow = true;
    g.add(p2, l2, k2); g.scale.setScalar(sx); g.position.set(px, -2.5 + 1.5 * sx, pz); g.rotation.y = ry;
    rig.extra.add(g);
  }
  S.add(rig.extra);

  // ── the chulha and the floor
  const clay = new THREE.MeshStandardMaterial({ color: 0x4a2a18, roughness: .95 });
  const hearth = new THREE.Mesh(new THREE.CylinderGeometry(1.74, 2.18, 1.25, 56, 1, true), clay);
  hearth.position.y = -2.05; hearth.receiveShadow = true; S.add(hearth);
  rig.ember = new THREE.Mesh(new THREE.CircleGeometry(1.15, 40), new THREE.MeshBasicMaterial({ color: 0xff7a1e, transparent: true, opacity: .9 }));
  rig.ember.rotation.x = -Math.PI / 2; rig.ember.position.y = -2.42; S.add(rig.ember);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(26, 26), new THREE.MeshStandardMaterial({ color: 0x241309, roughness: .97 }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -2.5; floor.receiveShadow = true; S.add(floor);
}
// st: { t, lift (lid height above the rim), live (0..1 ember), cam:[x,y,z], look:[x,y,z], fov }
export function render(st = {}) {
  init();
  const { t = 0, lift = 0, live = 1, cam = [0, 1.15, 6.2], look = [0, -.05, 0], fov = 32 } = st;
  rig.lid.position.y = lift;
  rig.fire.intensity = 9 * live * (1 + .08 * Math.sin(t * 8.3) + .05 * Math.sin(t * 14.1));
  rig.ember.material.opacity = .34 * live;
  rig.ember.material.color.setRGB(1, .3 + .22 * live, .06 * live);
  C.fov = fov; C.position.set(cam[0], cam[1], cam[2]); C.lookAt(look[0], look[1], look[2]); C.updateProjectionMatrix();
  R.render(S, C);
  return R.domElement;
}
export function project(x, y, z) { const v = new THREE.Vector3(x, y, z).project(C); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H]; }
