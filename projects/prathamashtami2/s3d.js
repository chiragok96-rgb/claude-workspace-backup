// The brass tarazu (weighing scale) in three.js: lathe-turned brass, a warm window key light, a mud wall and floor that take real shadows,
// and two invisible cut-outs (the siblings) that throw their shadows on the wall. render(state) returns a 1080x1920 canvas.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import * as B from './body.js';
const W = 1080, H = 1920;
let R, S, C, rig = {}, ready = false;
const cv = (w, h, f) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); return c; };
const hh = n => { n = Math.sin(n * 127.1 + 311.7) * 43758.5453; return n - Math.floor(n); };
const tex = (c, rep = 1) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); t.anisotropy = 4; return t; };

function brassRough() { return new THREE.CanvasTexture(cv(256, 256, (x, w, h) => { x.fillStyle = '#5a5a5a'; x.fillRect(0, 0, w, h); for (let i = 0; i < 2500; i++) { x.fillStyle = `rgba(${hh(i) > .5 ? 255 : 0},${hh(i) > .5 ? 255 : 0},${hh(i) > .5 ? 255 : 0},${.05 + .08 * hh(i * 3)})`; x.beginPath(); x.arc(hh(i * 1.3) * w, hh(i * 2.7) * h, 1 + 6 * hh(i * 5), 0, 7); x.fill(); } })); }
function wallTex() {   // an Odia village wall: red-ochre (geru) below, limewash above, a hand-painted white rice-paste chita frieze between
  const N = 1536, Y = y => (3.1 - y) / 3.2 * N, X = x => (x + 1.6) / 3.2 * N;
  return tex(cv(N, N, (x, w, h) => {
    x.fillStyle = '#e6d6b6'; x.fillRect(0, 0, w, h);                       // limewash
    x.fillStyle = '#9c3a22'; x.fillRect(0, Y(1.28), w, h);                   // geru
    x.filter = 'blur(18px)'; for (let i = 0; i < 90; i++) { const top = hh(i * 9) > .5; x.fillStyle = top ? `rgba(${hh(i) > .5 ? '255,244,220' : '160,130,96'},${.07})` : `rgba(${hh(i) > .5 ? '200,90,60' : '70,20,10'},${.09})`; x.beginPath(); x.ellipse(hh(i * 1.3) * w, top ? hh(i * 2.1) * Y(1.28) : Y(1.28) + hh(i * 2.1) * (h - Y(1.28)), 60 + 160 * hh(i * 5), 40 + 100 * hh(i * 7), 0, 0, 7); x.fill(); } x.filter = 'none';
    for (let i = 0; i < 9000; i++) { x.fillStyle = `rgba(${hh(i) > .5 ? '255,240,215' : '50,20,10'},${.05 + .05 * hh(i * 3)})`; x.fillRect(hh(i * 1.7) * w, hh(i * 2.3) * h, 2, 2); }
    // the chita: a white band edge, a vine with leaves and lotuses, rows of dots
    const ink = 'rgba(250,244,230,.92)'; x.strokeStyle = ink; x.fillStyle = ink; x.lineCap = 'round'; x.lineJoin = 'round';
    const y0 = Y(1.28), y1 = Y(1.5); x.lineWidth = 9; x.beginPath(); x.moveTo(0, y0); x.lineTo(w, y0); x.stroke(); x.lineWidth = 5; x.beginPath(); x.moveTo(0, y1); x.lineTo(w, y1); x.stroke();
    const ym = (y0 + y1) / 2, A = (y0 - y1) * .28, per = 200; x.lineWidth = 6; x.beginPath(); for (let px = 0; px <= w; px += 6) { const py = ym + A * Math.sin(px / per * 6.283); px ? x.lineTo(px, py) : x.moveTo(px, py); } x.stroke();
    for (let k = 0; k < w / per * 2; k++) { const px = k * per / 2 + per / 4, up = k % 2 ? 1 : -1, py = ym + A * Math.sin(px / per * 6.283); x.save(); x.translate(px, py); x.rotate(up * .6); x.beginPath(); x.ellipse(0, up * 26, 12, 26, 0, 0, 7); x.lineWidth = 4; x.stroke(); x.restore(); }
    for (let k = 0; k < w / per; k++) { const px = k * per + per * .75, py = ym - A; x.save(); x.translate(px, py + A * 2 * 0); x.lineWidth = 4.5; for (let q = -2; q <= 2; q++) { x.save(); x.rotate(q * .42); x.beginPath(); x.moveTo(0, 6); x.bezierCurveTo(-14, -12, -10, -40, 0, -52); x.bezierCurveTo(10, -40, 14, -12, 0, 6); x.stroke(); x.restore(); } x.restore(); }
    for (const yy of [y0 + 26, y1 - 22]) for (let px = 12; px < w; px += 30) { x.beginPath(); x.arc(px, yy, 5, 0, 7); x.fill(); }
    // a small row of Lakshmi's feet and dots near the floor
    const yb = Y(.22); x.lineWidth = 7; x.beginPath(); x.moveTo(0, yb); x.lineTo(w, yb); x.stroke(); for (let px = 20; px < w; px += 46) { x.beginPath(); x.arc(px, yb - 26, 6, 0, 7); x.fill(); }
    x.fillStyle = '#4a1a0e'; x.fillRect(0, yb + 6, w, h);   // the dark plinth
  }), 1); }
function floorTex() { return tex(cv(1024, 1024, (x, w, h) => { x.fillStyle = '#6e4428'; x.fillRect(0, 0, w, h);
  x.filter = 'blur(16px)'; for (let i = 0; i < 200; i++) { x.fillStyle = hh(i) > .5 ? `rgba(160,100,60,${.1})` : `rgba(30,16,8,${.12})`; x.beginPath(); x.ellipse(hh(i * 1.3) * w, hh(i * 2.1) * h, 40 + 120 * hh(i * 5), 30 + 60 * hh(i * 7), 0, 0, 7); x.fill(); }
  x.filter = 'none'; for (let i = 0; i < 12000; i++) { x.fillStyle = `rgba(${hh(i) > .5 ? '220,170,120' : '20,10,4'},${.08})`; x.fillRect(hh(i * 1.7) * w, hh(i * 2.3) * h, 1.6, 1.6); }
  x.save(); if (0) {
  for (const r of [150, 210]) { x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke(); } x.setLineDash([2, 18]); x.beginPath(); x.arc(0, 0, 270, 0, 7); x.stroke(); x.setLineDash([]);
  } x.restore(); }), 1); }
function jhotiTex() { const c = cv(1024, 1024, (x, w, h) => { x.strokeStyle = 'rgba(250,244,230,.9)'; x.lineWidth = 9; x.lineCap = 'round'; x.translate(w / 2, h / 2);
  for (const r of [200, 280]) { x.beginPath(); x.arc(0, 0, r, 0, 7); x.stroke(); } x.setLineDash([2, 22]); x.beginPath(); x.arc(0, 0, 360, 0, 7); x.stroke(); x.setLineDash([]);
  for (let k = 0; k < 16; k++) { x.save(); x.rotate(k / 16 * 6.283); x.translate(0, -320); x.beginPath(); x.moveTo(0, 0); x.bezierCurveTo(-40, -40, -26, -112, 0, -140); x.bezierCurveTo(26, -112, 40, -40, 0, 0); x.stroke(); x.restore(); } }); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; }
function silkTex() { return tex(cv(512, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#f2b43a'); g.addColorStop(1, '#d4901c'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.fillStyle = 'rgba(255,236,170,.35)'; for (let i = 0; i < 300; i++) { x.beginPath(); x.arc(hh(i) * w, hh(i * 3) * h, 2, 0, 7); x.fill(); }
  for (const y of [0, h - 46]) { x.fillStyle = '#a8201a'; x.fillRect(0, y, w, 46); x.fillStyle = '#f2cc6a'; for (let k = 0; k < w; k += 22) { x.beginPath(); x.moveTo(k, y + 23); x.lineTo(k + 11, y + 8); x.lineTo(k + 22, y + 23); x.lineTo(k + 11, y + 38); x.fill(); } x.fillRect(0, y + (y ? 0 : 42), w, 4); } })); }
function weaveTex() { return tex(cv(256, 256, (x, w, h) => { x.fillStyle = '#9a6c34'; x.fillRect(0, 0, w, h); for (let r = 0; r < 16; r++) for (let k = 0; k < 16; k++) { const o = (r + k) % 2; x.fillStyle = o ? '#c4914c' : '#7a5024'; x.fillRect(k * 16 + 1, r * 16 + 1, 14, 14); x.fillStyle = 'rgba(255,230,170,.25)'; x.fillRect(k * 16 + 2, r * 16 + 2, o ? 12 : 3, o ? 3 : 12); } }), 2); }
function leafTex() { return tex(cv(512, 256, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#b8b840'); g.addColorStop(.5, '#8a9c2c'); g.addColorStop(1, '#5c7418'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  x.strokeStyle = 'rgba(230,230,150,.55)'; x.lineWidth = 4; x.beginPath(); x.moveTo(0, h / 2); x.lineTo(w, h / 2); x.stroke(); x.lineWidth = 2; for (let k = -12; k <= 12; k++) { x.beginPath(); x.moveTo(w / 2 + k * 20, h / 2); x.lineTo(w / 2 + k * 20 + 40, 6); x.moveTo(w / 2 + k * 20, h / 2); x.lineTo(w / 2 + k * 20 + 40, h - 6); x.stroke(); } })); }
// a silhouette cut-out (alpha) that only casts a shadow
function cutout(draw, w = 512, h = 1024) { const c = cv(w, h, (x) => { x.fillStyle = '#fff'; draw(x, w, h); }); const t = new THREE.CanvasTexture(c);
  const geo = new THREE.PlaneGeometry(1, h / w); const m = new THREE.MeshBasicMaterial({ map: t, alphaTest: .5, transparent: false, colorWrite: false, depthWrite: false, side: THREE.DoubleSide });
  const mesh = new THREE.Mesh(geo, m); mesh.userData.cv = c; mesh.userData.tex = t; mesh.castShadow = true; mesh.customDepthMaterial = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: .5, side: THREE.DoubleSide }); return mesh; }
// two children in profile, facing the scale (+x for the elder on the left, flipped for the younger); drawn as plain silhouettes for their shadows
export function elderSil(x, w, h) { x.save(); x.translate(w * .5, h); const s = w / 300;
  x.scale(s, s); x.beginPath(); x.moveTo(-40, 0); x.lineTo(-38, -230); x.quadraticCurveTo(-50, -300, -46, -380); x.quadraticCurveTo(-48, -440, -30, -470); x.lineTo(-18, -478);
  x.quadraticCurveTo(-30, -520, -14, -556); x.quadraticCurveTo(14, -590, 46, -566); x.quadraticCurveTo(62, -548, 58, -526); x.lineTo(70, -506); x.lineTo(60, -500); x.quadraticCurveTo(62, -486, 50, -480); x.lineTo(40, -472); x.quadraticCurveTo(52, -456, 54, -430);
  x.lineTo(96, -330); x.lineTo(104, -318); x.lineTo(80, -312); x.lineTo(50, -380); x.quadraticCurveTo(50, -300, 56, -230); x.lineTo(48, 0); x.closePath(); x.fill(); x.restore(); }
export function youngerSil(x, w, h) { x.save(); x.translate(w * .5, h); const s = w / 300;
  x.scale(s, s); x.beginPath(); x.moveTo(-60, 0); x.quadraticCurveTo(-66, -110, -30, -170); x.lineTo(-30, -240); x.quadraticCurveTo(-36, -280, -22, -300); x.lineTo(-12, -306);
  x.quadraticCurveTo(-26, -346, -8, -372); x.quadraticCurveTo(18, -398, 44, -380); x.quadraticCurveTo(58, -364, 54, -344); x.lineTo(64, -328); x.lineTo(54, -322); x.quadraticCurveTo(56, -310, 46, -304); x.lineTo(38, -298); x.quadraticCurveTo(48, -284, 50, -262);
  x.lineTo(80, -200); x.lineTo(70, -194); x.lineTo(44, -236); x.lineTo(42, -170); x.quadraticCurveTo(74, -110, 70, 0); x.closePath(); x.fill();
  x.beginPath(); x.moveTo(-14, -350); x.quadraticCurveTo(-40, -330, -42, -290); x.quadraticCurveTo(-46, -250, -40, -220); x.lineTo(-30, -222); x.quadraticCurveTo(-34, -260, -28, -300); x.quadraticCurveTo(-22, -330, -8, -340); x.fill();   // the braid
  for (let k = 0; k < 5; k++) { x.beginPath(); x.arc(-40 + k * .5, -232 - k * 16, 8, 0, 7); x.fill(); } x.restore(); }

function lathe(points, seg = 64) { return new THREE.LatheGeometry(points.map(([r, y]) => new THREE.Vector2(r, y)), seg); }
export function init() {
  if (ready) return; ready = true;
  const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H;
  R = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.setPixelRatio(1);
  R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.25; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.shadowMap.autoUpdate = true;
  S = new THREE.Scene(); C = new THREE.PerspectiveCamera(30, W / H, .05, 50); C.position.set(0, .62, 3.35); C.lookAt(0, .56, 0);
  // warm environment for the brass to reflect: a dark room with one bright window and a floor glow
  const env = cv(1024, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#2a1a10'); g.addColorStop(.6, '#3a2414'); g.addColorStop(1, '#5a3418'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    x.fillStyle = '#fff4d8'; x.fillRect(w * .55, h * .2, w * .2, h * .3); x.fillStyle = '#ffe0a0'; x.fillRect(w * .05, h * .28, w * .16, h * .2); x.fillStyle = 'rgba(255,210,140,.7)'; x.fillRect(w * .3, h * .35, w * .1, h * .1); x.fillStyle = 'rgba(255,180,100,.35)'; x.fillRect(0, h * .78, w, h * .1); });
  const et = new THREE.CanvasTexture(env); et.mapping = THREE.EquirectangularReflectionMapping; et.colorSpace = THREE.SRGBColorSpace;
  const pm = new THREE.PMREMGenerator(R); S.environment = pm.fromEquirectangular(et).texture; S.environmentIntensity = 1.0;
  // the window light (key), a low warm fill, a rim from behind
  const key = new THREE.DirectionalLight(0xffe6c4, 3.4); key.position.set(-1.5, 1.25, 4.2); key.target.position.set(0, .7, 0); key.castShadow = true; key.shadow.mapSize.set(1024, 1024);
  Object.assign(key.shadow.camera, { left: -2.4, right: 2.4, top: 2.4, bottom: -1.2, near: .3, far: 12 });  key.shadow.bias = -.0006; S.add(key, key.target); rig.key = key;
  rig.hemi = new THREE.HemisphereLight(0x9a6a44, 0x1a0c06, .5); S.add(rig.hemi); rig.fill = new THREE.PointLight(0xffc890, 1.2, 8, 2); rig.fill.position.set(.4, .9, 2.6); S.add(rig.fill); const rim = new THREE.PointLight(0xffb060, 3, 4, 2); rim.position.set(.9, 1.3, -.4); S.add(rim); rig.rim = rim;
  // wall and floor
  const wallT = wallTex(); const wall = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 3.2), new THREE.MeshStandardMaterial({ map: wallT, roughness: .95, metalness: 0 })); wall.position.set(0, 1.5, -.7); rig.bg = [wall]; wall.receiveShadow = true; S.add(wall);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(6, 5), new THREE.MeshStandardMaterial({ map: floorTex(), roughness: .9, metalness: 0 })); floor.rotation.x = -Math.PI / 2; floor.position.set(0, 0, 1.2); floor.receiveShadow = true; S.add(floor); rig.bg.push(floor);
  const jh = new THREE.Mesh(new THREE.PlaneGeometry(1.1, 1.1), new THREE.MeshStandardMaterial({ map: jhotiTex(), transparent: true, roughness: .9 })); jh.rotation.x = -Math.PI / 2; jh.position.set(0, .002, .05); jh.receiveShadow = true;
  const band = new THREE.Mesh(new THREE.PlaneGeometry(6, .22), new THREE.MeshStandardMaterial({ color: 0x9a5a34, roughness: .9 })); band.position.set(0, .11, -.695);   // limewash band at the base of the wall
  // brass
  const brass = new THREE.MeshPhysicalMaterial({ color: 0xe8b860, metalness: 1, roughness: .26, roughnessMap: brassRough(), clearcoat: .25, clearcoatRoughness: .4 }); rig.brass = brass;
  const g = new THREE.Group(); S.add(g); rig.g = g;
  const base = new THREE.Mesh(lathe([[0, 0], [.2, 0], [.21, .015], [.17, .03], [.12, .05], [.06, .07], [.045, .1], [0, .1]]), brass);
  const post = new THREE.Mesh(lathe([[0, .1], [.03, .1], [.026, .2], [.042, .26], [.026, .32], [.022, .6], [.04, .64], [.022, .68], [.02, .86], [.034, .89], [0, .9]], 48), brass);
  const fin = new THREE.Mesh(lathe([[0, .96], [.03, .97], [.045, 1.0], [.03, 1.04], [.008, 1.09], [0, 1.1]], 32), brass); // a lotus-bud finial
  [base, post, fin].forEach(m => { m.castShadow = m.receiveShadow = true; g.add(m); });
  const beam = new THREE.Group(); beam.position.set(0, .925, 0); g.add(beam); rig.beam = beam;
  const bar = new THREE.Mesh(new THREE.CylinderGeometry(.01, .01, .86, 24), brass); bar.rotation.z = Math.PI / 2; bar.castShadow = true; beam.add(bar);
  const hub = new THREE.Mesh(new THREE.SphereGeometry(.03, 24, 16), brass); hub.castShadow = true; beam.add(hub);
  const needle = new THREE.Mesh(new THREE.ConeGeometry(.009, .12, 12), brass); needle.position.y = .07; beam.add(needle);
  for (const sx of [-1, 1]) { const k = new THREE.Mesh(new THREE.SphereGeometry(.02, 16, 12), brass); k.position.x = sx * .43; k.castShadow = true; beam.add(k);
    const e = new THREE.Mesh(new THREE.ConeGeometry(.016, .05, 12), brass); e.position.set(sx * .455, 0, 0); e.rotation.z = -sx * Math.PI / 2; beam.add(e); }
  // pans: shallow bowls on three cords, hanging straight down from the beam ends
  rig.pans = [];
  for (const sx of [-1, 1]) { const pan = new THREE.Group(); S.add(pan);
    const bowl = new THREE.Mesh(lathe([[0, 0], [.06, .002], [.12, .014], [.155, .034], [.165, .048], [.16, .053], [.15, .042], [.11, .02], [.05, .01], [0, .008]], 64), brass); bowl.castShadow = bowl.receiveShadow = true; pan.add(bowl);
    const cords = []; for (let k = 0; k < 3; k++) { const c = new THREE.Mesh(new THREE.CylinderGeometry(.0025, .0025, 1, 6), new THREE.MeshStandardMaterial({ color: 0x7a5a30, roughness: .6, metalness: .4 })); c.castShadow = true; S.add(c); cords.push(c); }
    const load = new THREE.Group(); pan.add(load);
    rig.pans.push({ pan, cords, sx, load }); }
  // the gifts (in the elder's pan, the left one)
  const silk = new THREE.MeshStandardMaterial({ map: silkTex(), roughness: .45, metalness: .05 });
  const dress = new THREE.Group(); for (let k = 0; k < 3; k++) { const b = new THREE.Mesh(new RoundedBoxGeometry(.17 - k * .008, .022, .11 - k * .005, 3, .009), silk); b.position.y = .03 + k * .022; b.castShadow = b.receiveShadow = true; dress.add(b); }
  const thread = new THREE.Mesh(new THREE.BoxGeometry(.009, .075, .12), new THREE.MeshStandardMaterial({ color: 0xa8201a, roughness: .5 })); thread.position.y = .055; dress.add(thread); rig.dress = dress;
  const basket = new THREE.Group(); const bk = new THREE.Mesh(lathe([[0, 0], [.07, 0], [.11, .04], [.12, .08], [.118, .085], [.105, .05], [.06, .012], [0, .01]], 48), new THREE.MeshStandardMaterial({ map: weaveTex(), roughness: .8, side: THREE.DoubleSide })); bk.castShadow = true; basket.add(bk);
  const fruitCols = [0xe8a020, 0xc84a1c, 0x7a9a30, 0xd8b030, 0xb02a1a]; for (let k = 0; k < 7; k++) { const f = new THREE.Mesh(new THREE.SphereGeometry(.03 + .008 * hh(k), 20, 14), new THREE.MeshStandardMaterial({ color: fruitCols[k % 5], roughness: .45 })); const a = k / 7 * 6.28; f.position.set(Math.cos(a) * .06 * (k ? 1 : 0), .085 + .02 * hh(k * 3), Math.sin(a) * .06 * (k ? 1 : 0)); f.castShadow = true; basket.add(f); }
  const coco = new THREE.Mesh(new THREE.SphereGeometry(.045, 20, 14), new THREE.MeshStandardMaterial({ color: 0x6a4424, roughness: .9 })); coco.position.set(0, .13, 0); coco.scale.set(1, 1.15, 1); coco.castShadow = true; basket.add(coco); basket.scale.setScalar(.72); rig.basket = basket;
  const leafM = new THREE.MeshStandardMaterial({ map: leafTex(), roughness: .55 });
  const enduri = new THREE.Group(); for (let k = 0; k < 3; k++) { const p = new THREE.Mesh(new THREE.SphereGeometry(.05, 32, 16), leafM); p.scale.set(1, .38, .52); p.position.set((k - 1) * .045, .02 + (k === 1 ? .022 : 0), (k % 2) * .025); p.rotation.y = (k - 1) * .4; p.castShadow = true; enduri.add(p); } rig.enduri = enduri;
  const redSilk = new THREE.MeshStandardMaterial({ map: (() => { const t = silkTex(); return t; })(), color: 0xff6a5a, roughness: .5 });
  const sari = new THREE.Group(); for (let k = 0; k < 3; k++) { const b = new THREE.Mesh(new RoundedBoxGeometry(.15, .02, .1, 3, .008), new THREE.MeshStandardMaterial({ color: k % 2 ? 0xb01e18 : 0xc8281e, roughness: .5 })); b.position.y = .025 + k * .02; b.castShadow = true; sari.add(b); }
  const gb = new THREE.Mesh(new THREE.BoxGeometry(.152, .006, .02), new THREE.MeshStandardMaterial({ color: 0xe8b040, metalness: .6, roughness: .35 })); gb.position.set(0, .07, .045); sari.add(gb); rig.sari = sari;
  const books = new THREE.Group(); const bc = [0x5a2a18, 0x2a4a30]; for (let k = 0; k < 2; k++) { const b = new THREE.Mesh(new THREE.BoxGeometry(.12, .022, .085), [0, 1, 2, 3, 4, 5].map(f => new THREE.MeshStandardMaterial({ color: f === 2 || f === 3 ? bc[k] : 0xe8dcc0, roughness: .7 }))); b.position.y = .02 + k * .023; b.rotation.y = k * .2; b.castShadow = true; books.add(b); }
  const slate = new THREE.Mesh(new THREE.BoxGeometry(.09, .12, .008), new THREE.MeshStandardMaterial({ color: 0x24221e, roughness: .9 })); slate.position.set(.03, .09, -.02); slate.rotation.x = -.35; slate.castShadow = true; books.add(slate); rig.books = books;
  const kite = new THREE.Mesh(new THREE.ConeGeometry(.07, .001, 4), new THREE.MeshStandardMaterial({ color: 0xc8281e, roughness: .6, side: THREE.DoubleSide })); kite.scale.set(1, 1, 1.5); kite.rotation.set(-1.2, .4, 0); rig.kite = new THREE.Group(); kite.position.y = .05; rig.kite.add(kite);
  rig.dress2 = rig.dress.clone(); rig.dress2.scale.setScalar(.7); rig.end2 = new THREE.Group(); for (let k = 0; k < 2; k++) { const p = new THREE.Mesh(new THREE.SphereGeometry(.045, 24, 12), leafM); p.scale.set(1, .38, .52); p.position.set((k - .5) * .07, .02, 0); p.rotation.y = (k - .5) * .5; p.castShadow = true; rig.end2.add(p); }
  rig.wts = [0, 1, 2].map(k => { const m = new THREE.Mesh(lathe([[0, 0], [.03, 0], [.032, .007], [.028, .03], [.018, .042], [.021, .049], [.012, .056], [0, .056]], 32), brass); m.castShadow = true; return m; });
  rig.lamps = [0, 1].map(k => { const g = new THREE.Group(); const fl = new THREE.Mesh(new THREE.SphereGeometry(.014, 12, 8), new THREE.MeshBasicMaterial({ color: 0xfff2c8 })); fl.scale.set(1, 2.4, 1); fl.position.y = .05; g.add(fl); const pl = new THREE.PointLight(0xffb060, 0, 3, 1.8); pl.position.y = .08; g.add(pl); g.userData.pl = pl; g.userData.fl = fl; return g; });
  // the weight stamped ୧ (first)
  const wt = new THREE.Mesh(lathe([[0, 0], [.036, 0], [.038, .008], [.033, .036], [.022, .05], [.025, .058], [.014, .066], [0, .066]], 32), brass); wt.castShadow = true; rig.weight = wt;
  const win = cutout((x, w, h) => { x.fillRect(0, 0, w, h); x.clearRect(w * .3, h * .3, w * .4, h * .4); x.fillRect(w * .3, h * .495, w * .4, h * .01); for (let k = 1; k < 7; k++) x.fillRect(w * .3 + k * w * .4 / 7 - 4, h * .3, 8, h * .4); }, 1024, 1024);
  win.scale.set(7.5, 7.5, 7.5); win.position.set(-1.05, 1.05, 3.0); win.lookAt(-1.5 * 10, 1.25 * 10, 4.2 * 10); S.add(win); rig.win = win;
  // the siblings: cut-outs behind the camera's left and right that only throw shadows on the wall
  const fig = (fn, wu = 1400, hu = 1100) => cutout((x, w, h) => { x.save(); x.translate(w / 2, h - 4); x.scale(w / wu, w / wu); fn(x); x.restore(); }, 700, Math.round(700 * hu / wu));
  const el = fig(x => B.person(x, 'boy', { bow: -.06, legs: [[.03, 0], [-.03, 0]], arms: [[.06, .1], [-.05, .1]] })); S.add(el); rig.elder = el;
  const yo = fig(x => B.person(x, 'girl', { bow: -.28, legs: [[.03, 0], [-.03, 0]], arms: [[.4, 1.0], [.3, 1.1]] })); yo.scale.x = -1; S.add(yo); rig.younger = yo;
  const aai = fig(x => B.person(x, 'aai', { lean: .14, bow: .36, legs: [[.02, 0], [-.02, 0]], arms: [[1.0, .28], [.1, .2]] }));
  const wom = fig(x => B.person(x, 'woman', { bow: -.1, legs: [[.02, 0], [-.02, 0]], arms: [[.35, .9], [.1, .2]] })); wom.scale.x = -1; S.add(wom); rig.woman = wom; S.add(aai); rig.aai = aai;
  const man = fig(x => { B.person(x, 'man', B.walk(.5, .1, .2)); B.pole(x, { x: 30, y: -880 }); }); S.add(man); rig.man = man;
  rig.diya = new THREE.SpotLight(0xffb060, 0, 9, .9, .6, 1.5); rig.diya.castShadow = true; rig.diya.shadow.mapSize.set(2048, 2048); rig.diya.shadow.bias = -.0008; rig.diya.target.position.set(0, 1.0, -.7); S.add(rig.diya.target); S.add(rig.diya);
  const flameM = new THREE.MeshBasicMaterial({ color: 0xfff0c0 }); rig.flame = new THREE.Mesh(new THREE.SphereGeometry(.012, 12, 8), flameM); rig.flame.scale.set(1, 2.2, 1); S.add(rig.flame);
  rig.lampBowl = new THREE.Mesh(lathe([[0, 0], [.03, 0], [.045, .015], [.05, .03], [.04, .028], [.02, .012], [0, .01]], 24), new THREE.MeshStandardMaterial({ color: 0x8a4a22, roughness: .8 })); S.add(rig.lampBowl);
}
// state: tilt (radians, + tips the left pan down), gifts {weight, dress, basket, enduri} as 0..1 (dropping in), cam {x,y,z, tx,ty}, shadows {elder, younger}
export function render(st = {}) {
  init();
  const { tilt = 0, gifts = {}, cam = {}, sib = {}, keyI = 1, t = 0 } = st;
  rig.beam.rotation.z = tilt;
  const L = .43;
  for (const P of rig.pans) { const ex = P.sx * L * Math.cos(tilt), ey = .925 + P.sx * L * Math.sin(tilt) * 1;
    const px = ex, py = ey - .42; P.pan.position.set(px, py, 0);
    P.cords.forEach((c, k) => { const a = k / 3 * 6.283 + .5, rx = px + Math.cos(a) * .158, rz = Math.sin(a) * .158, ry = py + .05; const dx = ex - rx, dy = ey - ry, dz = 0 - rz, len = Math.hypot(dx, dy, dz);
      c.position.set((ex + rx) / 2, (ey + ry) / 2, rz / 2); c.scale.set(1, len, 1); c.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(dx, dy, dz).normalize()); }); }
  // the gifts sit in the left pan; each falls in from above as its value goes 0→1
  const lp = rig.pans[0].load, rp = rig.pans[1].load; lp.clear(); rp.clear();
  const putIn = (pan, obj, v, y0, x = 0, z = 0) => { if (!(v > 0)) return; const e = 1 - Math.pow(1 - Math.min(1, v), 3); obj.position.set(x, y0 + (1 - e) * 1.3, z); pan.add(obj); };
  const put = (obj, v, y0, x, z) => putIn(lp, obj, v, y0, x, z);
  const R2 = st.right || {}, L2 = st.left || {};
  putIn(rp, rig.sari, R2.sari, 0, -.03, .02); putIn(rp, rig.books, R2.books, .062, .02, -.02); 
  putIn(lp, rig.dress2, L2.dress, -.006, -.03, .03); putIn(lp, rig.end2, L2.enduri, .06, -.03, .03); [0, 1, 2].forEach(k => putIn(lp, rig.wts[k], (L2.w || [])[k], .012, .06 - k * .0, -.07 + k * .055));
  const la = st.lamps || 0; [rig.sari, rig.books, rig.dress2, rig.end2, ...rig.wts].forEach(o => o.visible = la < .55); rig.lamps.forEach((g, k) => { g.userData.pl.intensity = 3.5 * la; g.userData.fl.visible = la > .02; g.userData.fl.scale.set(1.6 * la, 3.6 * la, 1.6 * la); if (la > 0) (k ? rp : lp).add(g); });
  put(rig.weight, gifts.weight ?? 0, .012, .085, -.05); put(rig.dress, gifts.dress ?? 0, -.012, -.02, .02); put(rig.basket, gifts.basket ?? 0, .062, -.05, -.02); put(rig.enduri, gifts.enduri ?? 0, .115, .045, .035);
  const place = (m, p, sc) => { m.visible = !!p; if (p) { m.position.set(p[0], p[1], p[2]); const k = p[3] ?? 1; m.scale.set((m === rig.younger || m === rig.woman ? -1 : 1) * k, k, k); } };
  const fh = 1100 / 1400 * 1.0;   // cut-out plane height for scale 1 (width 1 unit = 1400 body units → a 1000-unit adult is .71 high)
  place(rig.elder, 'elder' in sib ? sib.elder : [-1.55, .95, 2.2, 2.4]); place(rig.younger, 'younger' in sib ? sib.younger : [-.55, .95, 2.2, 2.4]); place(rig.aai, sib.aai); place(rig.man, sib.man); place(rig.woman, sib.woman); 
  const dy = st.diya; rig.diya.intensity = dy ? dy.i : 0; rig.flame.visible = rig.lampBowl.visible = !!dy; if (st.only === 'fg') { rig.flame.visible = rig.lampBowl.visible = false; } if (dy) { rig.diya.position.set(dy.x, dy.y + .06, dy.z); rig.flame.position.set(dy.x, dy.y + .05, dy.z); rig.lampBowl.position.set(dy.x, dy.y, dy.z); }
  if (st.reach !== undefined && st.reach !== rig.lastReach) { rig.lastReach = st.reach; const cv2 = rig.younger.userData.cv, x = cv2.getContext('2d'), r = st.reach; x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, cv2.width, cv2.height); x.fillStyle = '#fff';
    x.save(); x.translate(cv2.width / 2, cv2.height - 4); x.scale(cv2.width / 1400, cv2.width / 1400); B.person(x, 'girl', { bow: -.28 - .25 * r, legs: [[.03, 0], [-.03, 0]], arms: [[.4 + 2.3 * r, 1.0 - .95 * r], [.3, 1.1]] }); x.restore(); rig.younger.userData.tex.needsUpdate = true; }
  const cs = !st.noScaleShadow; rig.g.traverse(o => { if (o.isMesh) o.castShadow = cs; }); rig.pans.forEach(P => { P.pan.traverse(o => { if (o.isMesh) o.castShadow = cs; }); P.cords.forEach(c => c.castShadow = cs); });
  const fg = st.only === 'fg'; for (const m of rig.bg || []) m.visible = !fg; if (fg) for (const k of ['elder', 'younger', 'aai', 'man', 'woman']) rig[k].visible = false; rig.diyaVis = !fg;
  rig.win.visible = (st.win ?? 1) > 0; rig.g.visible = st.scale ?? true; rig.pans.forEach(P => { P.pan.visible = st.scale ?? true; P.cords.forEach(c => c.visible = st.scale ?? true); });
  rig.key.intensity = 3.4 * keyI; const amb = st.amb ?? 1; rig.hemi.intensity = .5 * amb; rig.fill.intensity = 1.2 * amb; rig.rim.intensity = 3 * amb; S.environmentIntensity = .25 + .75 * amb;
  C.position.set(cam.x ?? 0, cam.y ?? .8, cam.z ?? 4.0); C.lookAt(cam.tx ?? 0, cam.ty ?? .42, 0); C.fov = cam.fov ?? 32; C.updateProjectionMatrix();
  R.render(S, C); return R.domElement;
}
export function project(x, y, z) { const v = new THREE.Vector3(x, y, z).project(C); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H]; }
export function panPos(k) { const p = rig.pans[k].pan.position; return [p.x, p.y, p.z];
}
