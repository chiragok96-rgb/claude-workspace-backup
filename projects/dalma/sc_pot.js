// The opening world, painted once in palette-knife oil (Opuscar `impasto`) and travelled by one camera:
// a swept geru floor, Mahaprabhu's dalma on the left inside a jhoti ring, our home dalma on the right.
// Nothing here changes medium — the whole first third of the film is a single painting.
import { Ref, paintRef } from '/styles/impasto/demo/engine/plate.js';
import { KNIFE, BRUSH, DAB, LINE, hex, S as SS, F } from '/styles/impasto/demo/engine/impasto.js';
export const WORLD = 3400;
const hh = n => { n = Math.sin(n * 127.1 + 311.7) * 43758.5453; return n - Math.floor(n); };
export const P = pts => c => { c.moveTo(...pts[0]); for (const p of pts.slice(1)) c.lineTo(...p); c.closePath(); };
export const E = (x, y, rx, ry, r = 0) => c => { c.ellipse(x, y, rx, ry, r, 0, 7); };
export const lin = (x0, y0, x1, y1, st) => c => { const g = c.createLinearGradient(x0, y0, x1, y1); for (const [p, col] of st) g.addColorStop(p, col); return g; };
export const rad = (x0, y0, r0, r1, st, x1, y1) => c => { const g = c.createRadialGradient(x0, y0, r0, x1 ?? x0, y1 ?? y0, r1); for (const [p, col] of st) g.addColorStop(p, col); return g; };

export const TEMPLE = { cx: 1150, cy: 1600, rx: 470, ry: 300, lip: 38, n: 24 };
export const HOME = { cx: 2500, cy: 2560, rx: 430, ry: 275, lip: 32, n: 20 };
export const RING = { cx: 1150, cy: 1620, rx: 800, ry: 548 };

function pieces(R, POT, seed0) {   // kancha kadali, kakharu, saru, amba, nadia, panch phutana
  const { cx, cy, rx, ry, n } = POT, k0 = seed0 * 31;
  const spot = k => { const a = hh((k + k0) * 2.713) * 6.2832, r = Math.sqrt(hh((k + k0) * 5.117)) * .9; return [cx + Math.cos(a) * rx * r, cy + Math.sin(a) * ry * r, r]; };
  const sc0 = rx / 470, items = [];
  for (let k = 0; k < n; k++) { const [x, y, r] = spot(k * 1.9), kind = k % 5, s = (1.45 + .55 * hh((k + k0) * 7.3)) * (1 - .14 * r) * sc0; items.push({ x, y, s, kind, k }); }
  items.sort((a, b) => a.y - b.y);
  for (const it of items) {
    const { x, y, kind, k } = it, sc = it.s;
    R.fill(c => { c.ellipse(x + 7 * sc, y + 11 * sc, 46 * sc, 21 * sc, 0, 0, 7); }, 'rgba(84,38,4,.62)', { dir: 'edge', group: 'broth' + seed0, maxR: 16 });
    if (kind === 0) { const rr = 40 * sc, ro = (hh(k) - .5) * .5;
      R.fill(E(x, y, rr, rr * .5, ro), '#7f9444', { dir: 'edge', group: 'ban' + seed0 + k, maxR: 9 });
      R.fill(E(x, y, rr * .86, rr * .4, ro), lin(x - rr, y - rr * .4, x + rr, y + rr * .4, [[0, '#f6ecca'], [.55, '#e6d6a8'], [1, '#c0ad7e']]), { dir: 'edge', group: 'ban' + seed0 + k, maxR: 8 });
      for (let j = 0; j < 4; j++) { const a = j / 4 * 6.283 + ro; R.fill(E(x + Math.cos(a) * rr * .3, y + Math.sin(a) * rr * .15, 2.6 * sc, 2.2 * sc), '#4a3418', { type: DAB, group: 'ban' + seed0 + k, maxR: 4 }); } }
    else if (kind === 1) { const a = hh(k * 3.1) * 6.283, L = 52 * sc, c0 = Math.cos(a), s0 = Math.sin(a);
      R.fill(P([[x - c0 * L, y - s0 * L * .5], [x + s0 * L * .5 - c0 * L * .1, y - c0 * L * .25 - s0 * L * .1], [x + c0 * L, y + s0 * L * .5], [x - s0 * L * .42 + c0 * L * .1, y + c0 * L * .2 + s0 * L * .1]]),
        lin(x - L, y - L, x + L, y + L, [[0, '#f59236'], [.6, '#dd7520'], [1, '#a9500f']]), { dir: 'edge', group: 'pum' + seed0 + k, maxR: 10 }); }
    else if (kind === 2) { const a = hh(k * 4.7) * 1.2 - .6, L = 34 * sc, c0 = Math.cos(a), s0 = Math.sin(a);
      const q = (dx, dy) => [x + (dx * c0 - dy * s0), y + (dx * s0 + dy * c0) * .62];
      R.fill(P([q(-L, -L), q(L, -L * .8), q(L * .9, L), q(-L * .95, L * .85)]), lin(x - L, y - L, x + L, y + L, [[0, '#f6eed8'], [.6, '#e3d6b6'], [1, '#bfae8a']]), { dir: 'edge', group: 'yam' + seed0 + k, maxR: 9 }); }
    else if (kind === 3) { const a = hh(k * 6.1) * 1.4 - .7, L = 36 * sc, c0 = Math.cos(a), s0 = Math.sin(a);
      const q = (dx, dy) => [x + (dx * c0 - dy * s0), y + (dx * s0 + dy * c0) * .58];
      R.fill(P([q(-L, -L * .7), q(L, -L * .6), q(L * .85, L * .7), q(-L * .9, L * .6)]), lin(x - L, y - L, x + L, y + L, [[0, '#f0ab55'], [1, '#c87c2c']]), { dir: 'edge', group: 'pap' + seed0 + k, maxR: 9 }); }
    else { const a = hh(k * 8.3) * 6.283, L = 30 * sc;
      R.fill(P([[x - Math.cos(a) * L, y - Math.sin(a) * L * .5], [x + Math.cos(a) * L, y + Math.sin(a) * L * .5], [x + Math.cos(a) * L - Math.sin(a) * 7 * sc, y + Math.sin(a) * L * .5 + Math.cos(a) * 7 * sc], [x - Math.cos(a) * L - Math.sin(a) * 7 * sc, y - Math.sin(a) * L * .5 + Math.cos(a) * 7 * sc]]),
        '#fbf4e4', { dir: 'edge', group: 'coc' + seed0 + k, maxR: 6 }); }
  }
  for (let k = 0; k < 44; k++) { const [x, y] = spot(k * 1.37 + 100); R.fill(E(x, y, 4 * sc0, 2.4 * sc0, hh(k) * 3), hh(k * 3) > .5 ? '#3c2208' : '#5a3a10', { type: DAB, group: 'broth' + seed0, maxR: 4 }); }
}

function drawPot(R, POT, seed0, warm) {
  const { cx, cy, rx, ry, lip } = POT;
  R.fill(c => { c.moveTo(cx - rx - lip, cy); c.bezierCurveTo(cx - rx - lip, cy + ry * 2.3, cx + rx + lip, cy + ry * 2.3, cx + rx + lip, cy); c.closePath(); },
    lin(0, cy, 0, cy + ry * 2.1, [[0, '#53280f'], [.34, '#2e1509'], [1, '#180b06']]), { dir: 'edge', group: 'body' + seed0, maxR: 40 });
  R.tint(c => { c.ellipse(cx - rx * .55, cy + ry * 1.2, rx * .5, ry * .8, 0, 0, 7); }, `rgba(226,122,40,${.3 * warm})`);
  R.fill(E(cx, cy, rx + lip, ry + lip * .72), lin(cx - rx, cy - ry, cx + rx, cy + ry, [[0, '#a85c2c'], [.35, '#8a4620'], [.7, '#5c2d13'], [1, '#3a1b0e']]), { dir: 'edge', group: 'rim' + seed0, maxR: 22 });
  R.fill(E(cx, cy, rx + lip * .42, ry + lip * .3), '#6d3417', { dir: 'edge', group: 'rim' + seed0, maxR: 16 });
  R.tint(c => { c.ellipse(cx - rx * .42, cy - ry * .92, rx * .55, ry * .3, -.18, 0, 7); }, `rgba(255,186,110,${.45 * warm})`);
  R.fill(E(cx, cy, rx, ry), rad(cx - rx * .34, cy - ry * .42, 20, rx * 1.5, [[0, '#f6bd4c'], [.34, '#e2a033'], [.68, '#bd7a1e'], [1, '#8e5410']], cx, cy), { dir: 'edge', group: 'broth' + seed0, maxR: 30, jit: .09 });
  for (let k = 0; k < 22; k++) { const a = hh((k + seed0 * 9) * 1.7) * 6.283, r = Math.sqrt(hh(k * 4.3)) * .95;
    R.tint(E(cx + Math.cos(a) * rx * r, cy + Math.sin(a) * ry * r, (40 + 70 * hh(k * 2)) * rx / 470, (16 + 28 * hh(k * 5)) * rx / 470, hh(k) * 3), hh(k * 9) > .5 ? 'rgba(255,208,120,.16)' : 'rgba(132,70,12,.2)'); }
  pieces(R, POT, seed0);
  for (let k = 0; k < 24; k++) { const a = hh((k + seed0 * 5) * 3.7) * 6.283, r = Math.sqrt(hh(k * 6.1)) * .86, x = cx + Math.cos(a) * rx * r, y = cy + Math.sin(a) * ry * r;
    const w = (30 + 48 * hh(k * 2.3)) * rx / 470; R.tint(E(x, y, w, w * (.42 + .26 * hh(k)), hh(k * 5) * 3), 'rgba(255,216,140,.15)'); }
  R.fill(c => { c.ellipse(cx, cy, rx + lip, ry + lip * .72, 0, .12, Math.PI - .12); c.ellipse(cx, cy, rx, ry, 0, Math.PI - .12, .12, true); c.closePath(); },
    lin(0, cy + ry * .4, 0, cy + ry + lip, [[0, '#7a3a1a'], [1, '#3e1d0e']]), { dir: 'edge', group: 'rimN' + seed0, maxR: 20 });
  R.line(c => { c.ellipse(cx, cy, rx + lip * .55, ry + lip * .4, 0, .2, Math.PI - .2); }, 'rgba(255,196,120,.5)', 9, { group: 'rimN' + seed0, maxR: 7 });
}

export function buildWorld(o = {}) {
  const R = new Ref(WORLD, WORLD, .40);
  R.fill(P([[0, 0], [WORLD, 0], [WORLD, WORLD], [0, WORLD]]), rad(700, 900, 80, 3200, [[0, '#b25c28'], [.3, '#8a4420'], [.62, '#582714'], [1, '#2a1209']]), { dir: 6, group: 'floor', maxR: 80, jit: .12 });
  for (let k = 0; k < 40; k++) { const y = 60 + k * 86; R.tint(c => { c.moveTo(-100, y); c.bezierCurveTo(700, y + 26, 1700, y - 22, WORLD + 100, y + 12); c.lineTo(WORLD + 100, y + 30); c.bezierCurveTo(1700, y - 4, 700, y + 44, -100, y + 18); c.closePath(); }, 'rgba(40,16,6,.09)'); }
  R.tint(E(2500, 2830, 1000, 650), 'rgba(18,6,2,.4)'); R.tint(E(760, 2950, 1000, 540), 'rgba(18,6,2,.45)'); R.tint(E(1700, 300, 1500, 700), 'rgba(18,6,2,.3)');
  drawPot(R, TEMPLE, 1, 1);
  drawPot(R, HOME, 2, .72);
  return { ref: R, strokes: paintRef(R, { R: o.R || [44, 22, 11, 5.5], T: o.T ?? 13, seed: o.seed ?? 5 }) };
}

// —— the jhoti ring: rice paste on the floor, laid down stroke by stroke as a finger goes round ——
export function buildRing() {
  const { cx, cy, rx, ry } = RING, R = new Ref(WORLD, WORLD, .40);
  const pt = (a, k = 1) => [cx + Math.cos(a) * rx * k, cy + Math.sin(a) * ry * k];
  const band = (k, w) => { const pts = []; for (let i = 0; i <= 160; i++) { const a = -Math.PI / 2 + i / 160 * 6.2832; pts.push(pt(a, k * (1 + .022 * Math.sin(a * 9)))); }
    R.line(c => { c.moveTo(...pts[0]); for (const q of pts.slice(1)) c.lineTo(...q); }, '#f6f0e0', w, { dir: 'edge', group: 'ring', maxR: 7, hgt: 1.25 }); };
  band(1, 26); band(.88, 13);
  for (let k = 0; k < 22; k++) { const a = -Math.PI / 2 + k / 22 * 6.2832, [x, y] = pt(a, .94), nx = Math.cos(a), ny = Math.sin(a) * .7;
    R.fill(c => { c.moveTo(x - 58 * ny, y + 58 * nx); c.quadraticCurveTo(x + 66 * nx, y + 66 * ny, x + 58 * ny, y - 58 * nx); c.quadraticCurveTo(x - 30 * nx, y - 30 * ny, x - 58 * ny, y + 58 * nx); c.closePath(); }, '#f2ecda', { dir: 'edge', group: 'petal' + k, maxR: 11, hgt: 1.2 }); }
  const st = paintRef(R, { R: [26, 13, 6.5], T: 11, seed: 3 });
  const a0 = -Math.PI / 2, d = st.a;
  for (let i = 0; i < st.n; i++) { const x = d[i * F + SS.x], y = d[i * F + SS.y];
    let u = (Math.atan2((y - cy) / ry, (x - cx) / rx) - a0) / 6.2832; u = (u % 1 + 1) % 1; d[i * F + SS.app] = u; }
  return { ref: R, strokes: st };
}

const VR = 360, VC = 180;
function vegRef(draw) { const R = new Ref(VR, VR, .62); draw(R); return { ref: R, strokes: paintRef(R, { R: [26, 13, 6.5, 3.2], T: 11, seed: 9 }) }; }
export const buildAlu = () => vegRef(R => {
  const pts = []; for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283, r = 112 * (1 + .1 * Math.sin(a * 3 + .7) + .055 * Math.sin(a * 5.3 - 1.2)); pts.push([VC + Math.cos(a) * r, VC + Math.sin(a) * r * .8]); }
  R.fill(c => { c.moveTo(...pts[0]); for (const p of pts.slice(1)) c.lineTo(...p); c.closePath(); },
    rad(VC - 44, VC - 40, 10, 180, [[0, '#dfb27c'], [.45, '#c3914f'], [.8, '#9a6835'], [1, '#6f4722']]), { dir: 'edge', group: 'alu', maxR: 20 });
  for (let k = 0; k < 7; k++) { const a = hh(k * 3.3) * 6.283, r = 70 * hh(k * 5.1); R.fill(E(VC + Math.cos(a) * r, VC + Math.sin(a) * r * .8, 7 + 4 * hh(k), 5 + 3 * hh(k * 2), hh(k) * 3), 'rgba(86,54,24,.85)', { type: DAB, group: 'alu', maxR: 5 }); }
  for (let k = 0; k < 40; k++) { const a = hh(k * 7.7) * 6.283, r = 100 * Math.sqrt(hh(k * 2.9)); R.fill(E(VC + Math.cos(a) * r, VC + Math.sin(a) * r * .8, 3.4, 2.6), hh(k) > .5 ? 'rgba(160,112,60,.5)' : 'rgba(104,70,34,.5)', { type: DAB, group: 'alu', maxR: 4 }); }
  R.fill(E(VC - 42, VC - 44, 40, 22, -.4), 'rgba(248,214,160,.45)', { group: 'alu', maxR: 9, hgt: 1.3 });
});
export const buildTom = () => vegRef(R => {
  R.fill(E(VC, VC + 6, 116, 100), rad(VC - 48, VC - 44, 8, 190, [[0, '#f05a3a'], [.3, '#d4261c'], [.72, '#a3150f'], [1, '#600b08']]), { dir: 'edge', group: 'tom', maxR: 22 });
  for (let k = 0; k < 5; k++) { const a = -1.9 + k * .42; R.tint(E(VC + Math.cos(a) * 62, VC + 6 + Math.sin(a) * 54, 44, 13, a + 1.57), 'rgba(90,8,6,.16)'); }
  R.fill(E(VC - 44, VC - 42, 36, 24, -.5), 'rgba(255,214,190,.75)', { group: 'tom', maxR: 8, hgt: 1.5 });
  for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283 - .3; R.fill(P([[VC, VC - 92], [VC + Math.cos(a) * 62, VC - 92 + Math.sin(a) * 30 - 10], [VC + Math.cos(a + .5) * 40, VC - 92 + Math.sin(a + .5) * 20 + 6]]), k % 2 ? '#4c7a22' : '#5f8f2c', { dir: 'edge', group: 'cal', maxR: 7 }); }
  R.fill(E(VC, VC - 96, 15, 11), '#3f6418', { group: 'cal', maxR: 5 });
});
export const buildLanka = () => vegRef(R => {
  const body = c => { c.moveTo(VC - 20, VC - 126); c.bezierCurveTo(VC + 34, VC - 92, VC + 52, VC - 10, VC + 34, VC + 70); c.bezierCurveTo(VC + 26, VC + 110, VC + 10, VC + 128, VC + 2, VC + 128);
    c.bezierCurveTo(VC - 8, VC + 126, VC - 12, VC + 104, VC - 8, VC + 70); c.bezierCurveTo(VC - 4, VC - 4, VC - 32, VC - 74, VC - 56, VC - 108); c.closePath(); };
  R.fill(body, lin(VC - 60, VC - 120, VC + 60, VC + 120, [[0, '#4e9c2e'], [.35, '#2f7a22'], [.75, '#1d5418'], [1, '#12380f']]), { dir: 'edge', group: 'lan', maxR: 16 });
  R.line(c => { c.moveTo(VC - 30, VC - 102); c.bezierCurveTo(VC + 14, VC - 60, VC + 24, VC + 20, VC + 6, VC + 104); }, 'rgba(190,238,150,.6)', 11, { group: 'lan', maxR: 7, hgt: 1.4 });
  R.fill(P([[VC - 26, VC - 124], [VC + 6, VC - 136], [VC + 2, VC - 160], [VC - 30, VC - 150]]), '#4a6a22', { dir: 'edge', group: 'stem', maxR: 7 });
  R.fill(E(VC - 24, VC - 120, 30, 15, -.35), '#567a26', { dir: 'edge', group: 'stem', maxR: 7 });
});
export function steam(out, t, POT, a = 1) {
  const sc = POT.rx / 470;
  for (let k = 0; k < 10; k++) {
    const u = ((t * .1 + hh(k * 2.3)) % 1), x = POT.cx + (hh(k * 5.7) - .5) * 560 * sc + Math.sin(u * 4.4 + k) * 54 * u * sc, y = POT.cy - 190 * sc - u * 820 * sc;
    const al = a * Math.sin(Math.PI * u) ** 1.6 * .05; if (al <= .006) continue;
    out.push({ x, y, ang: -1.45 + Math.sin(u * 3.4 + k) * .34, len: (190 + 240 * u) * sc, wid: (60 + 170 * u) * sc, c: hex('#ffeccc'), c2: hex('#f6dcb4'), type: BRUSH, alpha: al, seed: k * 13, hgt: 0 });
  }
}
