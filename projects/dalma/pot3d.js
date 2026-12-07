// The dalma pot in three.js: a fired-clay kudua, a golden arhar broth with a ghee sheen, and the authentic pieces
// (kancha kadali, kakharu, saru/desi alu, amba, coconut, panch phutana). Plus the three outsiders: alu, tomato, lanka.
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
const W = 1080, H = 1920;
const hh = n => { n = Math.sin(n * 127.1 + 311.7) * 43758.5453; return n - Math.floor(n); };
const fbm = (x, y, z) => { let v = 0, a = .5, f = 1; for (let i = 0; i < 4; i++) { v += a * (hh(Math.round(x * f * 3) * 1.7 + Math.round(y * f * 3) * 5.3 + Math.round(z * f * 3) * 9.1 + i) - .5); a *= .5; f *= 2.1; } return v; };
let R, S, C, ready = false; export const rig = {};
const cv = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); draw(x, w, h); return c; };
function tex(c, rep = 1) { const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); t.colorSpace = THREE.SRGBColorSpace; return t; }
function dataTex(c, rep = 1) { const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t; }

// ——— textures ———
const clayTex = () => cv(512, 512, (x, w, h) => {
  x.fillStyle = '#6b3a24'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 9000; i++) { const v = hh(i * 1.7); x.fillStyle = v > .5 ? `rgba(150,96,60,${.05 + .13 * v})` : `rgba(32,14,8,${.05 + .17 * v})`; x.beginPath(); x.arc(hh(i * 2.3) * w, hh(i * 3.1) * h, .6 + 2.6 * hh(i * 5), 0, 7); x.fill(); }
  for (let k = 0; k < 40; k++) { x.strokeStyle = `rgba(40,18,10,${.05 + .1 * hh(k)})`; x.lineWidth = 1 + 3 * hh(k + 7); const y = hh(k * 3) * h; x.beginPath(); x.moveTo(0, y); x.bezierCurveTo(w * .3, y + (hh(k) - .5) * 26, w * .7, y + (hh(k + 1) - .5) * 26, w, y); x.stroke(); }
});
const clayRough = () => cv(256, 256, (x, w, h) => { x.fillStyle = '#b8b8b8'; x.fillRect(0, 0, w, h); for (let i = 0; i < 4000; i++) { const v = hh(i * 2.1); x.fillStyle = v > .5 ? 'rgba(255,255,255,.3)' : 'rgba(90,90,90,.35)'; x.beginPath(); x.arc(hh(i * 3.3) * w, hh(i * 1.9) * h, .8 + 2.4 * hh(i), 0, 7); x.fill(); } });
// the ghee on the broth: patches of low roughness (bright, mirror-like) on a duller body
const brothRough = () => cv(512, 512, (x, w, h) => {
  x.fillStyle = '#5a5a5a'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 90; i++) { const cx = hh(i * 2.7) * w, cy = hh(i * 4.1) * h, r = 16 + 70 * hh(i * 1.3);
    const g = x.createRadialGradient(cx, cy, 0, cx, cy, r); g.addColorStop(0, 'rgba(10,10,10,.85)'); g.addColorStop(.7, 'rgba(26,26,26,.45)'); g.addColorStop(1, 'rgba(90,90,90,0)'); x.fillStyle = g; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); }
  for (let i = 0; i < 2600; i++) { x.fillStyle = hh(i) > .5 ? 'rgba(255,255,255,.12)' : 'rgba(0,0,0,.12)'; x.fillRect(hh(i * 3) * w, hh(i * 7) * h, 2, 2); }
});
const brothCol = () => cv(512, 512, (x, w, h) => {
  const g = x.createRadialGradient(w * .4, h * .36, 10, w * .5, h * .5, w * .62); g.addColorStop(0, '#e8a83a'); g.addColorStop(.55, '#d08a24'); g.addColorStop(1, '#a35e14'); x.fillStyle = g; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 220; i++) { const cx = hh(i * 5.3) * w, cy = hh(i * 2.9) * h, r = 5 + 24 * hh(i * 1.7); x.fillStyle = `rgba(${hh(i) > .6 ? '246,206,110' : '150,82,18'},${.06 + .16 * hh(i * 3)})`; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); }
  for (let i = 0; i < 1400; i++) { const cx = hh(i * 7.1) * w, cy = hh(i * 3.7) * h; x.fillStyle = hh(i * 2) > .55 ? 'rgba(90,46,8,.5)' : 'rgba(250,224,150,.3)'; x.beginPath(); x.arc(cx, cy, .5 + 1.3 * hh(i * 9), 0, 7); x.fill(); }   // dal grains
  for (let i = 0; i < 90; i++) { const cx = hh(i * 11.3) * w, cy = hh(i * 6.7) * h; x.fillStyle = 'rgba(40,20,6,.75)'; x.beginPath(); x.ellipse(cx, cy, 1.5, .9, hh(i) * 6, 0, 7); x.fill(); }   // panch phutana
});
const brothNorm = () => cv(512, 512, (x, w, h) => {
  x.fillStyle = '#8080ff'; x.fillRect(0, 0, w, h);
  for (let i = 0; i < 300; i++) { const cx = hh(i * 3.9) * w, cy = hh(i * 8.1) * h, r = 4 + 18 * hh(i * 2.3), a = hh(i * 5) * 6.283;
    const g = x.createLinearGradient(cx - Math.cos(a) * r, cy - Math.sin(a) * r, cx + Math.cos(a) * r, cy + Math.sin(a) * r);
    g.addColorStop(0, 'rgba(90,110,255,.5)'); g.addColorStop(.5, 'rgba(128,128,255,0)'); g.addColorStop(1, 'rgba(170,150,255,.5)'); x.fillStyle = g; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); }
});
const skinTex = (base, spot, n, sz) => cv(256, 256, (x, w, h) => { x.fillStyle = base; x.fillRect(0, 0, w, h); for (let i = 0; i < n; i++) { x.fillStyle = spot; x.globalAlpha = .1 + .5 * hh(i * 3.3); x.beginPath(); x.ellipse(hh(i * 1.7) * w, hh(i * 2.9) * h, sz * (.4 + hh(i) * 1.3), sz * (.4 + hh(i * 5) * 1.1), hh(i * 7) * 6, 0, 7); x.fill(); } });

// ——— pieces of the dalma ———
function bananaRound(mat, skin) {   // kancha kadali: a pale disc with a thin green-dark rim and a seeded core
  const g = new THREE.Group();
  const d = new THREE.Mesh(new THREE.CylinderGeometry(.5, .49, .26, 28), mat); g.add(d);
  const r = new THREE.Mesh(new THREE.CylinderGeometry(.505, .495, .265, 28, 1, true), skin); g.add(r);
  for (let k = 0; k < 6; k++) { const s = new THREE.Mesh(new THREE.SphereGeometry(.035, 8, 6), new THREE.MeshStandardMaterial({ color: 0x4a3418, roughness: .8 })); const a = k / 6 * 6.283; s.position.set(Math.cos(a) * .17, .13, Math.sin(a) * .17); s.scale.set(1, .5, 1); g.add(s); }
  return g;
}
function wedge(w, h2, d, mat) { const g = new THREE.BufferGeometry(); const v = new Float32Array([-w, 0, -d, w, 0, -d, 0, h2, 0, w, 0, -d, w, 0, d, 0, h2, 0, w, 0, d, -w, 0, d, 0, h2, 0, -w, 0, d, -w, 0, -d, 0, h2, 0, -w, 0, -d, w, 0, -d, w, 0, d, -w, 0, -d, w, 0, d, -w, 0, d]); g.setAttribute('position', new THREE.BufferAttribute(v, 3)); g.computeVertexNormals(); return new THREE.Mesh(g, mat); }
function lumpy(r, seg, amp, mat, seed) {   // a potato: a sphere pushed about by noise, with a few shallow eyes
  const g = new THREE.SphereGeometry(r, seg, Math.round(seg * .7)); const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), L = Math.hypot(x, y, z);
    const k = 1 + amp * fbm(x * 1.7 + seed, y * 1.7, z * 1.7) + .5 * amp * fbm(x * 4.3 + seed, y * 4.3, z * 4.3);
    p.setXYZ(i, x * k, y * k * .86, z * k); }
  g.computeVertexNormals(); return new THREE.Mesh(g, mat);
}
function chilli(mat, stemM) {   // a lanka: tapered, curved, with a shoulder and a stem
  const pts = []; for (let i = 0; i <= 26; i++) { const u = i / 26; pts.push(new THREE.Vector2(.001 + .19 * Math.pow(Math.sin(Math.PI * Math.pow(u, .62)), .8) * (1 - .22 * u), u * 1.5)); }
  const geo = new THREE.LatheGeometry(pts, 24); const p = geo.attributes.position;
  for (let i = 0; i < p.count; i++) { const y = p.getY(i); p.setX(i, p.getX(i) + .34 * Math.pow(y / 1.5, 2.1)); p.setZ(i, p.getZ(i) + .06 * Math.sin(y * 2.2)); }
  geo.computeVertexNormals(); const g = new THREE.Group(); g.add(new THREE.Mesh(geo, mat));
  const st = new THREE.Mesh(new THREE.CylinderGeometry(.035, .055, .36, 10), stemM); st.position.set(.33, 1.6, 0); st.rotation.z = -.42; g.add(st);
  const cap = new THREE.Mesh(new THREE.ConeGeometry(.12, .1, 10), stemM); cap.position.set(.3, 1.47, 0); cap.rotation.z = -.3; g.add(cap);
  g.position.y = -.75; const w = new THREE.Group(); w.add(g); return w;
}
function tomato(mat, stemM) {
  const g = new THREE.Group(); const b = new THREE.Mesh(new THREE.SphereGeometry(.5, 40, 28), mat); b.scale.set(1, .84, 1);
  const p = b.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = Math.atan2(z, x); const k = 1 + .028 * Math.cos(a * 5) * (1 - Math.abs(y) / .5); p.setXYZ(i, x * k, y, z * k); } b.geometry.computeVertexNormals(); g.add(b);
  for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283; const s = new THREE.Mesh(new THREE.BoxGeometry(.3, .022, .09), stemM); s.position.set(Math.cos(a) * .15, .415, Math.sin(a) * .15); s.rotation.set(.3 * Math.sin(a), -a, .22); g.add(s); }
  const st = new THREE.Mesh(new THREE.CylinderGeometry(.035, .05, .13, 8), stemM); st.position.y = .46; g.add(st);
  return g;
}

export function init() {
  if (ready) return; ready = true;
  const canvas = document.createElement('canvas'); canvas.width = W; canvas.height = H;
  R = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.setPixelRatio(1);
  R.outputColorSpace = THREE.SRGBColorSpace; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.15; R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  S = new THREE.Scene(); C = new THREE.PerspectiveCamera(34, W / H, .02, 60);
  // a dark kitchen with one fire-bright side: what the broth and the clay reflect
  const env = cv(1024, 512, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h); g.addColorStop(0, '#120a06'); g.addColorStop(.55, '#2a1810'); g.addColorStop(1, '#4a2a16'); x.fillStyle = g; x.fillRect(0, 0, w, h);
    const f = x.createRadialGradient(w * .26, h * .42, 10, w * .26, h * .42, w * .3); f.addColorStop(0, '#ffd088'); f.addColorStop(.4, '#c06a20'); f.addColorStop(1, 'rgba(60,30,10,0)'); x.fillStyle = f; x.fillRect(0, 0, w, h);
    x.fillStyle = 'rgba(255,226,170,.5)'; x.fillRect(w * .72, h * .1, w * .13, h * .26); x.fillStyle = 'rgba(255,170,90,.22)'; x.fillRect(0, h * .86, w, h * .14); });
  const et = new THREE.CanvasTexture(env); et.mapping = THREE.EquirectangularReflectionMapping; et.colorSpace = THREE.SRGBColorSpace;
  S.environment = new THREE.PMREMGenerator(R).fromEquirectangular(et).texture; S.environmentIntensity = 1.0;
  const key = new THREE.DirectionalLight(0xffd9a8, 3.2); key.position.set(-2.2, 4.4, 2.6); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
  Object.assign(key.shadow.camera, { left: -2.6, right: 2.6, top: 2.6, bottom: -2.6, near: .5, far: 14 }); key.shadow.bias = -.0012; S.add(key); rig.key = key;
  rig.fire = new THREE.PointLight(0xff9a40, 7, 9, 2); rig.fire.position.set(-1.9, .55, 1.5); S.add(rig.fire);
  rig.rim = new THREE.PointLight(0xffc070, 4, 8, 2); rig.rim.position.set(1.7, 1.5, -1.6); S.add(rig.rim);
  S.add(new THREE.HemisphereLight(0x6a4a30, 0x180c06, .55));

  // the pot: a fired kudua, its belly out of frame; only the rim and the broth matter
  const clay = new THREE.MeshStandardMaterial({ map: tex(clayTex()), roughnessMap: dataTex(clayRough()), roughness: .92, metalness: 0, color: 0xb0977f });
  const prof = [[0, -1.9], [1.05, -1.72], [1.5, -1.2], [1.68, -.6], [1.62, -.14], [1.5, .04], [1.56, .12], [1.72, .1], [1.78, -.02], [1.74, -.5], [1.9, -1.2], [1.76, -1.9]];
  const pot = new THREE.Mesh(new THREE.LatheGeometry(prof.map(([r, y]) => new THREE.Vector2(Math.max(.001, r), y)), 96), clay);
  pot.castShadow = pot.receiveShadow = true; S.add(pot); rig.pot = pot;
  const soot = new THREE.Mesh(new THREE.LatheGeometry([[1.79, -.6], [1.93, -1.2], [1.8, -1.95]].map(([r, y]) => new THREE.Vector2(r, y)), 64), new THREE.MeshStandardMaterial({ color: 0x1a0f09, roughness: 1 })); S.add(soot);

  // the broth: a displaced disc, golden, with ghee patches that catch the fire
  const bg = new THREE.CircleGeometry(1.52, 180); const bp = bg.attributes.position;
  for (let i = 0; i < bp.count; i++) { const x = bp.getX(i), y = bp.getY(i); bp.setZ(i, .022 * fbm(x * 2.2, y * 2.2, 0) + .012 * fbm(x * 6, y * 6, 3)); }
  bg.computeVertexNormals();
  const broth = new THREE.Mesh(bg, new THREE.MeshPhysicalMaterial({ map: tex(brothCol(), 2), roughnessMap: dataTex(brothRough(), 2), normalMap: dataTex(brothNorm(), 3), normalScale: new THREE.Vector2(.7, .7), roughness: .62, metalness: 0, clearcoat: .9, clearcoatRoughness: .22, sheen: .3, sheenColor: 0xffc070 }));
  broth.rotation.x = -Math.PI / 2; broth.position.y = -.06; broth.receiveShadow = true; S.add(broth); rig.broth = broth; rig.bgeo = bg;

  // the pieces: raw banana, pumpkin, yam, papaya, coconut, a curry leaf or two
  const M = {
    ban: new THREE.MeshStandardMaterial({ map: tex(skinTex('#efe3bc', '#d8c48c', 140, 9)), roughness: .62 }),
    banSkin: new THREE.MeshStandardMaterial({ color: 0x8aa04a, roughness: .55 }),
    pum: new THREE.MeshStandardMaterial({ map: tex(skinTex('#e8832a', '#c25e14', 110, 11)), roughness: .48 }),
    yam: new THREE.MeshStandardMaterial({ map: tex(skinTex('#f0e4c8', '#d6c198', 120, 8)), roughness: .68 }),
    pap: new THREE.MeshStandardMaterial({ map: tex(skinTex('#e8b060', '#cf8c38', 100, 10)), roughness: .55 }),
    coco: new THREE.MeshStandardMaterial({ color: 0xf6efdd, roughness: .5 }),
    leaf: new THREE.MeshStandardMaterial({ color: 0x2f5a22, roughness: .5, side: THREE.DoubleSide }),
  };
  rig.pieces = new THREE.Group(); S.add(rig.pieces);
  const put = (m, x, z, s, ry, sink) => { m.position.set(x, -.06 - sink, z); m.rotation.y = ry; m.scale.setScalar(s); m.castShadow = true; m.receiveShadow = true; rig.pieces.add(m); return m; };
  const P = [[-.62, -.46, .46, .3], [.35, -.72, .4, .9], [.78, .36, .44, 2.1], [-.3, .64, .42, 1.4], [-.98, .3, .36, .5], [.1, .05, .44, 1.1], [-1.05, -.62, .4, 2.4], [1.02, -.5, .42, .2], [.42, 1.0, .38, 1.8], [-.5, 1.08, .4, 3.1]];
  P.forEach(([x, z, s, ry], k) => { const m = bananaRound(M.ban, M.banSkin); put(m, x, z, s * .62, ry, .028 + .012 * hh(k)); m.rotation.x = (hh(k * 3) - .5) * .5; m.rotation.z = (hh(k * 5) - .5) * .5; });
  for (let k = 0; k < 11; k++) { const a = .7 + k * 1.21, r = .25 + 1.05 * hh(k * 3.1); const m = wedge(.3, .3, .24, M.pum); put(m, Math.cos(a) * r, Math.sin(a) * r, .44 + .16 * hh(k), hh(k) * 6, .045); m.rotation.x = (hh(k * 7) - .5) * .9; }
  for (let k = 0; k < 13; k++) { const a = .2 + k * 1.03, r = .2 + 1.15 * hh(k * 5.7); const m = new THREE.Mesh(new RoundedBoxGeometry(.3, .26, .3, 3, .06), M.yam); put(m, Math.cos(a) * r, Math.sin(a) * r, .42 + .18 * hh(k * 2), hh(k * 3) * 6, .038); m.rotation.x = (hh(k) - .5) * .6; m.rotation.z = (hh(k * 9) - .5) * .6; }
  for (let k = 0; k < 8; k++) { const a = 1.9 + k * 1.5, r = .3 + .95 * hh(k * 4.3); const m = new THREE.Mesh(new RoundedBoxGeometry(.3, .2, .22, 3, .05), M.pap); put(m, Math.cos(a) * r, Math.sin(a) * r, .45, hh(k * 6) * 6, .034); }
  for (let k = 0; k < 18; k++) { const a = hh(k * 2.7) * 6.283, r = .25 + 1.15 * hh(k * 3.9); const m = new THREE.Mesh(new THREE.BoxGeometry(.19, .035, .085), M.coco); put(m, Math.cos(a) * r, Math.sin(a) * r, .5, hh(k * 5) * 6, .003); m.rotation.z = (hh(k) - .5) * .5; }
  for (let k = 0; k < 3; k++) { const a = hh(k * 8.1) * 6.283, r = .5 + .8 * hh(k * 1.7); const m = new THREE.Mesh(new THREE.SphereGeometry(.1, 10, 7), M.leaf); m.scale.set(1.9, .06, .8); put(m, Math.cos(a) * r, Math.sin(a) * r, .55, hh(k * 4) * 6, -.002); }

  // the three outsiders
  rig.alu = lumpy(.44, 44, .13, new THREE.MeshStandardMaterial({ map: tex(skinTex('#c99a62', '#9a6a36', 170, 7)), roughness: .86 }), 11);
  for (let k = 0; k < 5; k++) { const e = new THREE.Mesh(new THREE.SphereGeometry(.055, 10, 8), new THREE.MeshStandardMaterial({ color: 0x6a4420, roughness: .9 })); const a = hh(k * 3.3) * 6.283, b = (hh(k * 5.1) - .5) * 1.8; e.position.set(Math.cos(a) * Math.cos(b) * .4, Math.sin(b) * .33, Math.sin(a) * Math.cos(b) * .4); e.scale.set(1, .5, 1); e.lookAt(0, 0, 0); rig.alu.add(e); }
  rig.tom = tomato(new THREE.MeshPhysicalMaterial({ color: 0xcf1f16, roughness: .17, clearcoat: 1, clearcoatRoughness: .07, sheen: .4, sheenColor: 0xff7a5a }), new THREE.MeshStandardMaterial({ color: 0x4e7a24, roughness: .66 }));
  rig.lanka = chilli(new THREE.MeshPhysicalMaterial({ color: 0x2f7a22, roughness: .2, clearcoat: 1, clearcoatRoughness: .1 }), new THREE.MeshStandardMaterial({ color: 0x4a6a22, roughness: .7 }));
  for (const m of [rig.alu, rig.tom, rig.lanka]) { m.traverse(o => { if (o.isMesh) o.castShadow = true; }); S.add(m); }
  rig.three = [rig.alu, rig.tom, rig.lanka];
}
const simmer = t => { const p = rig.bgeo.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i); p.setZ(i, .022 * fbm(x * 2.2, y * 2.2, 0) + .012 * fbm(x * 6, y * 6, 3) + .016 * Math.sin(x * 5.1 + t * 2.3) * Math.cos(y * 4.4 - t * 1.9) + .01 * Math.sin((x + y) * 8 + t * 3.4)); } p.needsUpdate = true; rig.bgeo.computeVertexNormals(); };
// st: { t, cam {x,y,z,tx,ty,tz,fov}, three: [[x,y,z,rot,vis], ...], potA }
export function render(st = {}) {
  init(); const { t = 0, cam = {}, three = [] } = st;
  simmer(t);
  rig.three.forEach((m, k) => { const d = three[k]; m.visible = !!d; if (!d) return; m.position.set(d[0], d[1], d[2]); m.rotation.set(d[3] || 0, d[4] || 0, d[5] || 0); m.scale.setScalar(d[6] ?? 1); });
  rig.fire.intensity = 7 * (1 + .07 * Math.sin(t * 9.1) + .05 * Math.sin(t * 15.7));
  C.position.set(cam.x ?? 0, cam.y ?? 3.1, cam.z ?? 1.5); C.lookAt(cam.tx ?? 0, cam.ty ?? 0, cam.tz ?? 0); C.fov = cam.fov ?? 34; C.updateProjectionMatrix();
  R.render(S, C); return R.domElement;
}
export function project(x, y, z) { const v = new THREE.Vector3(x, y, z).project(C); return [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H]; }
