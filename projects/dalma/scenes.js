// The media that are not a pot: jhoti rice paste, ukiyo-e sea, copperplate chart, gilded kitchen, red paper-cut door.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
const P2 = f => { const p = new Path2D(); f(p); return p; };
const ell = (p, x, y, rx, ry, r = 0) => { p.ellipse(x, y, rx, ry, r, 0, 7); };
const sm = (c, pts, closed = true) => { const n = pts.length, g = i => pts[closed ? (i + n) % n : clamp(i, 0, n - 1)];
  c.moveTo(...pts[0]); for (let i = 0; i < (closed ? n : n - 1); i++) { const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    c.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]); } if (closed) c.closePath(); };
let NZ; function noiseC() { if (NZ) return NZ; NZ = mk(256, 256); const x = NZ.getContext('2d'), d = x.createImageData(256, 256);
  for (let i = 0; i < 65536; i++) { const v = 128 + (hh(i * .31) - .5) * 150; d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v; d.data[i * 4 + 3] = 255; } x.putImageData(d, 0, 0); return NZ; }
function grainOver(c, a, op = 'overlay') { c.save(); c.globalCompositeOperation = op; c.globalAlpha = a; c.fillStyle = c.createPattern(noiseC(), 'repeat'); c.fillRect(-400, -400, W + 800, H + 800); c.restore(); }

// ——————————————————————— 1. JHOTI: rice paste on a geru floor ———————————————————————
// a chalky paste line: a soft under-smear, the body of the stroke, and the dry broken edge the finger leaves
function paste(c, path, w, a = 1) {
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  c.strokeStyle = `rgba(250,244,230,${.1 * a})`; c.lineWidth = w * 2.1; c.stroke(path);
  c.strokeStyle = `rgba(246,240,224,${.92 * a})`; c.lineWidth = w; c.stroke(path);
  c.strokeStyle = `rgba(255,252,244,${.5 * a})`; c.lineWidth = w * .42; c.stroke(path);
  c.restore();
}
function pasteFill(c, path, a = 1) { c.save(); c.fillStyle = `rgba(246,240,224,${.9 * a})`; c.fill(path); c.restore(); }
const petalRing = (cx, cy, R, n, pr, rot = 0, sq = .52) => P2(p => { for (let k = 0; k < n; k++) { const a = rot + k / n * 6.2832, x = cx + Math.cos(a) * R, y = cy + Math.sin(a) * R * sq;
  p.moveTo(x - pr * .9, y); p.quadraticCurveTo(x, y - pr * .85, x + pr * .9, y); p.quadraticCurveTo(x, y + pr * .85, x - pr * .9, y); } });
function jhotiVeg(c, kind, x, y, s, a) {   // the true dalma, drawn in rice paste
  const L = (f, w) => paste(c, P2(f), w * s, a);
  if (kind === 0) {   // kancha kadali: a round with its skin ring and four seeds
    L(p => { ell(p, x, y, 42 * s, 42 * s); }, 5.5); L(p => { ell(p, x, y, 29 * s, 29 * s); }, 4);
    for (let k = 0; k < 4; k++) { const b = k / 4 * 6.283 + .4; L(p => { ell(p, x + Math.cos(b) * 13 * s, y + Math.sin(b) * 13 * s, 4.5 * s, 4.5 * s); }, 3.4); }
  } else if (kind === 1) {   // kakharu: a pumpkin wedge, ribbed
    L(p => { p.moveTo(x - 48 * s, y + 20 * s); p.quadraticCurveTo(x, y - 48 * s, x + 48 * s, y + 20 * s); p.quadraticCurveTo(x, y + 40 * s, x - 48 * s, y + 20 * s); }, 5.5);
    for (let k = -1; k <= 1; k++) L(p => { p.moveTo(x + k * 19 * s, y + 26 * s); p.quadraticCurveTo(x + k * 22 * s, y - 6 * s, x + k * 13 * s, y - 26 * s + Math.abs(k) * 12 * s); }, 3.6);
  } else if (kind === 2) {   // saru: a cube, drawn in three faces
    L(p => { p.moveTo(x - 34 * s, y - 14 * s); p.lineTo(x, y - 34 * s); p.lineTo(x + 34 * s, y - 14 * s); p.lineTo(x + 34 * s, y + 22 * s); p.lineTo(x, y + 42 * s); p.lineTo(x - 34 * s, y + 22 * s); p.closePath(); }, 5.5);
    L(p => { p.moveTo(x - 34 * s, y - 14 * s); p.lineTo(x, y + 6 * s); p.lineTo(x + 34 * s, y - 14 * s); }, 3.6); L(p => { p.moveTo(x, y + 6 * s); p.lineTo(x, y + 42 * s); }, 3.6);
  } else if (kind === 3) {   // amba: a papaya, halved, with its seeds
    L(p => { ell(p, x, y, 30 * s, 44 * s); }, 5.5); L(p => { ell(p, x, y, 15 * s, 25 * s); }, 3.8);
    for (let k = 0; k < 5; k++) L(p => { ell(p, x + (hh(k) - .5) * 14 * s, y - 16 * s + k * 8 * s, 3.4 * s, 3.4 * s); }, 3);
  } else {   // nadia: half a coconut with its three eyes
    L(p => { p.moveTo(x - 42 * s, y - 4 * s); p.quadraticCurveTo(x, y + 52 * s, x + 42 * s, y - 4 * s); p.quadraticCurveTo(x, y - 26 * s, x - 42 * s, y - 4 * s); }, 5.5);
    for (let k = 0; k < 3; k++) L(p => { ell(p, x - 14 * s + k * 14 * s, y - 2 * s, 4.5 * s, 4.5 * s); }, 3.2);
  }
}
export function jhoti(c, t, o = {}) {
  const close = ss(seg(t, 8.5, 9.35)), grow = ss(seg(t, 6.0, 8.4)), cx = 540, cy = 880, R = 452, SQ = .78;
  // the geru floor, swept, lit from a doorway up on the left
  c.fillStyle = '#7c3a1c'; c.fillRect(-400, -400, W + 800, H + 800);
  let g = c.createRadialGradient(250, 420, 40, 540, 900, 1250); g.addColorStop(0, '#b35c28'); g.addColorStop(.42, '#8c421d'); g.addColorStop(1, '#3d1a0c'); c.fillStyle = g; c.fillRect(-400, -400, W + 800, H + 800);
  c.save(); c.globalAlpha = .1; c.strokeStyle = '#2a1008'; c.lineWidth = 7; for (let k = 0; k < 46; k++) { const y = -200 + k * 56; c.beginPath(); c.moveTo(-200, y); c.bezierCurveTo(300, y + 22, 760, y - 20, W + 200, y + 10); c.stroke(); } c.restore();   // the sweep of the broom
  grainOver(c, .1);
  // the ring: a vine of petals that closes on the word
  const seen = a1 => P2(p => { const n = 112, lim = a1 * 6.2832; for (let i = 0; i <= n; i++) { const a = -Math.PI / 2 + i / n * 6.2832; if (i / n * 6.2832 > lim) break;
    const r = R * (1 + .035 * Math.sin(a * 9)); const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r * SQ; i ? p.lineTo(x, y) : p.moveTo(x, y); } });
  const full = lerp(.82, 1, close);
  paste(c, seen(full), 12);
  paste(c, P2(p => { const n = 96, lim = full * 6.2832; for (let i = 0; i <= n; i++) { const a = -Math.PI / 2 + i / n * 6.2832; if (i / n * 6.2832 > lim) break; const r = R * .88; const x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r * SQ; i ? p.lineTo(x, y) : p.moveTo(x, y); } }), 6);
  c.save(); c.beginPath(); c.rect(cx - R - 90, cy - R, 2 * (R + 90), 2 * R); c.clip();
  const pr = petalRing(cx, cy, R * .93, 22, 30, -Math.PI / 2, SQ); c.save(); c.beginPath(); c.moveTo(cx, cy); c.arc(cx, cy, R * 2, -Math.PI / 2, -Math.PI / 2 + full * 6.2832); c.closePath(); c.clip(); paste(c, pr, 4); c.restore(); c.restore();
  // the true dalma, drawn inside
  const V = [[0, -.42, -.3, 1.0], [1, .34, -.36, .95], [2, -.46, .14, .9], [3, .44, .2, .85], [4, -.04, .4, .95], [0, .2, -.02, .8], [2, .08, -.42, .8]];
  V.forEach(([k, dx, dy, s], i) => { const a = ss(seg(t, 6.1 + i * .3, 6.7 + i * .3)) * grow; if (a <= 0) return; jhotiVeg(c, k, cx + dx * R * 1.0, cy + dy * R * SQ, s * 1.9, a); });
  // the finger that is drawing: a last bright wet stroke head
  if (full < .999 && grow > 0) { const a = -Math.PI / 2 + full * 6.2832, x = cx + Math.cos(a) * R, y = cy + Math.sin(a) * R * .54;
    c.save(); c.globalCompositeOperation = 'lighter'; const gg = c.createRadialGradient(x, y, 1, x, y, 44); gg.addColorStop(0, 'rgba(255,250,236,.5)'); gg.addColorStop(1, 'rgba(255,240,210,0)'); c.fillStyle = gg; c.fillRect(x - 50, y - 50, 100, 100); c.restore(); }
  const vg = c.createRadialGradient(540, 820, 440, 540, 1010, 1240); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(.62, 'rgba(18,6,2,.5)'); vg.addColorStop(1, 'rgba(14,4,2,.93)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}

// ——————————————————————— 2. UKIYO-E: the seven seas, and the far shore ———————————————————————
const UK = { paper: '#e9dcbe', ink: '#241b10', indigo: '#28456e', indigoD: '#152a4c', indigoL: '#5c82a8', foam: '#f6efdc', beni: '#9e3a2a', green: '#4e6a38', greenL: '#7d9455' };
function agedPaper(c, warm = 0) {   // the ground that the sea, the chart and the ship all share
  c.fillStyle = UK.paper; c.fillRect(-400, -400, W + 800, H + 800);
  const g = c.createRadialGradient(420, 560, 60, 540, 980, 1500); g.addColorStop(0, warm ? '#f6ecd2' : '#f1e6cc'); g.addColorStop(.6, '#e0d2b0'); g.addColorStop(1, '#b9a583');
  c.fillStyle = g; c.fillRect(-400, -400, W + 800, H + 800);
  for (let k = 0; k < 70; k++) { c.fillStyle = `rgba(122,94,54,${.03 + .05 * hh(k)})`; c.beginPath(); c.ellipse(hh(k * 3.1) * W, hh(k * 5.7) * H, 12 + 64 * hh(k * 2), 9 + 44 * hh(k * 7), hh(k) * 3, 0, 7); c.fill(); }
}
function washBand(c, pts, col, a, soft = 1) {   // a flat wash with a darker dried rim, the way ink settles
  const path = P2(p => { sm(p, [...pts, [W + 400, H + 400], [-400, H + 400]], true); });
  c.save(); c.globalAlpha = a; c.fillStyle = col; c.fill(path); c.restore();
  c.save(); c.globalAlpha = a * .5; c.strokeStyle = col; c.lineWidth = 7 * soft; c.beginPath(); sm(c, pts, false); c.stroke(); c.restore();
}
function brushLine(c, pts, w, col, a = 1) {   // a loaded brush: wide in the middle, dry at the ends
  c.save(); c.globalAlpha = a; c.strokeStyle = col; c.lineCap = 'round'; c.lineJoin = 'round';
  for (let k = 0; k < 3; k++) { c.lineWidth = w * (1 - k * .3); c.globalAlpha = a * (k ? .4 : 1);
    c.beginPath(); sm(c, pts.map(([x, y], i) => [x + (hh(i * 3.1 + k) - .5) * 3, y + (hh(i * 5.3 + k) - .5) * 3]), false); c.stroke(); }
  c.restore();
}
function carveLine(c, pts, w, col, closed = false) { c.save(); c.strokeStyle = col; c.lineCap = 'round'; c.lineJoin = 'round';
  for (let k = 0; k < 3; k++) { c.lineWidth = w * (1 - k * .26); c.globalAlpha = k ? .3 : 1; c.beginPath(); sm(c, pts.map(([x, y], i) => [x + (hh(i * 3.1 + k) - .5) * 2.4, y + (hh(i * 5.3 + k) - .5) * 2.4]), closed); c.stroke(); } c.restore(); }
export function sea(c, t, o = {}) {
  const rise = ss(seg(t, 14.5, 16.4)), drop = ss(seg(t, 17.4, 18.5));
  agedPaper(c);
  // a soft sky wash, and the horizon where the far shore will come up
  const hz = lerp(690, 880, drop);
  c.save(); const sg = c.createLinearGradient(0, 120, 0, hz); sg.addColorStop(0, 'rgba(120,150,178,.45)'); sg.addColorStop(1, 'rgba(206,206,190,.08)'); c.fillStyle = sg; c.fillRect(-400, -400, W + 800, hz + 400); c.restore();
  for (let k = 0; k < 4; k++) { c.save(); c.globalAlpha = .16; c.fillStyle = '#7e93a6'; c.beginPath();
    sm(c, [[-100, 230 + k * 62], [320, 198 + k * 62], [720, 238 + k * 62], [W + 100, 206 + k * 62], [W + 100, 244 + k * 62], [-100, 276 + k * 62]], true); c.fill(); c.restore(); }
  // the far shore, and the three growing wild on it
  if (drop > 0) { c.save(); c.globalAlpha = drop;
    washBand(c, [[-100, hz + 8], [240, hz - 34], [600, hz - 10], [W + 100, hz - 40]], UK.green, .8);
    plants(c, t, hz, drop); c.restore(); }
  // the sea: seven washes, each a little bigger and a little darker as they come forward
  c.save(); c.beginPath(); c.rect(-400, hz - 10, W + 800, H); c.clip();
  washBand(c, [[-100, hz], [W + 100, hz - 4]], UK.indigoL, .5);
  for (let k = 0; k < 7; k++) { const y = hz + 56 + k * 148 * (1 + k * .08), amp = 16 + k * 13, pts = [];
    for (let i = 0; i <= 14; i++) { const x = -140 + i * (W + 280) / 14; pts.push([x, y + Math.sin(i * .82 + k * 1.6 + t * .42) * amp]); }
    washBand(c, pts, k % 2 ? UK.indigo : UK.indigoD, .34 + k * .06);
    brushLine(c, pts.map(([x, y2]) => [x, y2 - 5]), 5 - k * .3, UK.foam, .5 - k * .04); }
  c.restore();
  // three swells rolling in, each bigger than the one behind it, each throwing foam off its crest
  const wa = (1 - drop * .92) * rise;
  if (wa > .02) {
    const SW = [[lerp(1500, 1120, rise), 170, .9, 2.1, .55], [lerp(1680, 1330, rise), 240, 1.25, 4.2, .78], [lerp(1880, 1570, rise), 320, 1.7, 0.6, 1.0]];
    SW.forEach(([by, amp, sc, ph, op], n) => {
      const crest = []; for (let i = 0; i <= 30; i++) { const u = i / 30, x = -260 + u * 1620;
        const hump = Math.sin(Math.PI * Math.pow(u, .72)) * amp * (1 + .22 * Math.sin(u * 5.3 + ph));
        crest.push([x, by - hump + 18 * Math.sin(u * 9 + ph + t * .5)]); }
      c.save(); c.globalAlpha = wa * op;
      washBand(c, crest, n === 2 ? UK.indigoD : UK.indigo, .55 + n * .16);
      c.save(); c.beginPath(); sm(c, [...crest, [W + 400, H + 400], [-400, H + 400]], true); c.clip();
      const wg = c.createLinearGradient(0, by - amp, 0, by + 360); wg.addColorStop(0, 'rgba(110,146,182,.55)'); wg.addColorStop(.45, 'rgba(40,69,110,.12)'); wg.addColorStop(1, 'rgba(10,22,44,.6)');
      c.fillStyle = wg; c.fillRect(-400, by - amp - 60, W + 800, 900); c.restore();
      brushLine(c, crest, 7 * sc, UK.foam, .8);
      // foam: short dry dashes along the crest, thickest where it is steepest
      for (let k = 0; k < 20; k++) { const u = .06 + .88 * hh(k * 2.3 + n * 7), i = Math.round(u * 30), [x, y] = crest[Math.min(30, i)];
        const L = (16 + 42 * hh(k * 5.1 + n)) * sc, aa = -.5 + (hh(k * 3.7) - .5) * 1.1;
        c.globalAlpha = wa * op * (.3 + .55 * hh(k * 9 + n)); c.strokeStyle = UK.foam; c.lineWidth = (3 + 5 * hh(k * 1.7)) * sc; c.lineCap = 'round';
        c.beginPath(); c.moveTo(x - Math.cos(aa) * L, y - Math.sin(aa) * L + 4); c.lineTo(x + Math.cos(aa) * L, y + Math.sin(aa) * L - 2); c.stroke(); }
      if (n === 2) for (let k = 0; k < 14; k++) { const u = .12 + .7 * hh(k * 4.1), i = Math.round(u * 30), [x, y] = crest[Math.min(30, i)];
        c.globalAlpha = wa * (.25 + .4 * hh(k * 3)); c.fillStyle = UK.foam; c.beginPath(); c.arc(x + (hh(k * 7) - .5) * 70, y - 16 - 56 * hh(k * 5), 3 + 5 * hh(k), 0, 7); c.fill(); }
      c.restore();
    });
  }
  // gulls, small and high
  c.save(); c.globalAlpha = .5; c.strokeStyle = UK.ink; c.lineWidth = 3; c.lineCap = 'round';
  for (let k = 0; k < 4; k++) { const x = 180 + k * 190 + (t * 9) % 60, y = 330 + k * 48 + 14 * Math.sin(t + k), f = 11 * Math.sin(t * 2.4 + k);
    c.beginPath(); c.moveTo(x - 20, y - f); c.quadraticCurveTo(x - 9, y - 9, x, y); c.quadraticCurveTo(x + 9, y - 9, x + 20, y - f); c.stroke(); } c.restore();
  grainOver(c, .14, 'multiply');
  const vg = c.createLinearGradient(0, 1150, 0, H); vg.addColorStop(0, 'rgba(12,20,38,0)'); vg.addColorStop(.45, 'rgba(12,20,38,.62)'); vg.addColorStop(1, 'rgba(8,14,30,.9)'); c.fillStyle = vg; c.fillRect(0, 1150, W, H - 1150);
}
function plants(c, t, hz, a) {   // chilli bush, tomato vine, potato plant — the three, at home where they were born
  const sway = Math.sin(t * 1.3) * .05;
  const stalk = (x, h2) => { const pts = [[x, hz + 10], [x + Math.sin(sway) * h2 * .2, hz + 10 - h2 * .55], [x + Math.sin(sway) * h2 * .34, hz + 10 - h2]];
    brushLine(c, pts, 7, UK.green, .9); return pts[2]; };
  const leaf = (x, y, r, s) => { c.save(); c.globalAlpha = .85; c.fillStyle = UK.greenL; c.beginPath(); c.ellipse(x, y, 26 * s, 11 * s, r, 0, 7); c.fill(); c.restore(); };
  let top = stalk(250, 165);
  for (let k = 0; k < 5; k++) { const a2 = -1.1 + k * .5; leaf(top[0] + Math.cos(a2) * 34, top[1] + Math.sin(a2) * 24 + 14, a2 * .5, 1); }
  for (const [dx, dy] of [[-22, 34], [16, 50]]) { c.save(); c.fillStyle = UK.beni; c.beginPath();
    sm(c, [[top[0] + dx, top[1] + dy], [top[0] + dx + 10, top[1] + dy + 28], [top[0] + dx + 3, top[1] + dy + 62], [top[0] + dx - 9, top[1] + dy + 32]], true); c.fill(); c.restore(); }
  top = stalk(545, 145);
  for (const [dx, dy, r] of [[-28, 36, 23], [24, 54, 18], [4, 14, 13]]) { c.save(); c.fillStyle = UK.beni; c.beginPath(); c.arc(top[0] + dx, top[1] + dy, r, 0, 7); c.fill();
    c.globalAlpha = .5; c.fillStyle = '#e8a080'; c.beginPath(); c.arc(top[0] + dx - r * .3, top[1] + dy - r * .3, r * .32, 0, 7); c.fill(); c.restore(); }
  for (let k = 0; k < 4; k++) { const a2 = -2.4 + k * .6; leaf(top[0] + Math.cos(a2) * 40, top[1] + Math.sin(a2) * 26, a2 * .4, 1); }
  top = stalk(838, 132);
  for (let k = 0; k < 5; k++) { const a2 = -2.5 + k * .62; leaf(top[0] + Math.cos(a2) * 36, top[1] + Math.sin(a2) * 26, a2 * .4, 1.05); }
  c.save(); c.fillStyle = '#b98b52'; c.beginPath(); c.ellipse(876, hz + 36, 34, 23, .3, 0, 7); c.fill(); c.globalAlpha = .6; c.strokeStyle = UK.ink; c.lineWidth = 2.4; c.stroke(); c.restore();
}

// ——————————————————————— 3. COPPERPLATE: the chart and the caravel ———————————————————————
function hatch(c, path, ang, gap, w, col, a = 1, jit = .5) {
  c.save(); c.clip(path); c.strokeStyle = col; c.globalAlpha = a; c.lineWidth = w; c.lineCap = 'round';
  const co = Math.cos(ang), si = Math.sin(ang), L = 2600;
  for (let k = -70; k < 140; k++) { const d = k * gap; c.beginPath();
    for (let i = 0; i <= 18; i++) { const u = i / 18, x = 540 + co * (-L / 2 + u * L) - si * d, y = 960 + si * (-L / 2 + u * L) + co * d;
      const n = (hh(k * 3.1 + i * 1.7) - .5) * jit * gap; i ? c.lineTo(x + n, y + n) : c.moveTo(x + n, y + n); } c.stroke(); }
  c.restore();
}
export function chart(c, t, o = {}) {
  const sail = ss(seg(t, 19.6, 22.6)), pen = ss(seg(t, 19.3, 19.9));
  agedPaper(c, 1);
  // the sea: dense burin hatching, darkest at the bottom so the caption sits clean
  const SEA = P2(p => { p.rect(-400, 300, W + 800, 1000); });
  hatch(c, SEA, .18, 11, 1.9, '#2b2114', .62); hatch(c, SEA, -.22, 14, 1.7, '#241b10', .45);
  const dk = P2(p => { p.rect(-400, 1060, W + 800, 240); }); hatch(c, dk, .5, 5.5, 2.1, '#140f0a', .7); hatch(c, dk, -.5, 6, 2, '#140f0a', .66); hatch(c, dk, 1.4, 7, 1.8, '#140f0a', .5);
  const dg = c.createLinearGradient(0, 960, 0, H); dg.addColorStop(0, 'rgba(20,14,8,0)'); dg.addColorStop(.38, 'rgba(20,14,8,.45)'); dg.addColorStop(.62, 'rgba(16,11,6,.88)'); dg.addColorStop(1, 'rgba(12,8,5,.96)'); c.fillStyle = dg; c.fillRect(0, 960, W, H - 960);
  { const ff = c.createLinearGradient(0, 1240, 0, 1400); ff.addColorStop(0, 'rgba(18,12,7,0)'); ff.addColorStop(1, 'rgba(14,9,5,.9)'); c.fillStyle = ff; c.fillRect(0, 1240, W, 180); c.fillStyle = 'rgba(13,8,4,.92)'; c.fillRect(0, 1400, W, H - 1400); }
  // the two coasts: the Americas on the left, India on the right
  const amer = [[-240, 180], [120, 300], [238, 470], [150, 650], [236, 830], [120, 1010], [-80, 1150], [-360, 1080]];
  const ind = [[W + 240, 300], [880, 380], [760, 540], [828, 700], [960, 830], [W + 220, 900]];
  for (const [pts, nm] of [[amer, 'a'], [ind, 'i']]) { c.save(); c.beginPath(); sm(c, [...pts, [nm === 'a' ? -400 : W + 400, 1400], [nm === 'a' ? -400 : W + 400, 200]], true); c.fillStyle = '#e4d6b4'; c.fill();
    const land = P2(p => { sm(p, [...pts, [nm === 'a' ? -400 : W + 400, 1400], [nm === 'a' ? -400 : W + 400, 200]], true); });
    hatch(c, land, 1.2, 13, 1.1, '#3a2c1a', .3); carveLine(c, pts, 3.4, '#241b10'); c.restore();
    for (let k = 0; k < 7; k++) { const q = pts[Math.min(pts.length - 1, Math.round(k * pts.length / 7))]; carveLine(c, [[q[0], q[1]], [q[0] + (nm === 'a' ? 26 : -26), q[1] + 10]], 1.6, 'rgba(40,30,18,.5)'); } }
  // the rhumb lines and the rose
  c.save(); c.globalAlpha = .3; c.strokeStyle = '#4a3a20'; c.lineWidth = 1.2; for (let k = 0; k < 16; k++) { const a = k / 16 * 6.2832; c.beginPath(); c.moveTo(540 + Math.cos(a) * 2200, 1080 + Math.sin(a) * 2200); c.lineTo(540 - Math.cos(a) * 2200, 1080 - Math.sin(a) * 2200); c.stroke(); } c.restore();
  c.save(); c.translate(540, 1080); for (let k = 0; k < 8; k++) { const a = k / 8 * 6.2832, L = k % 2 ? 54 : 96; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a - .1) * L * .3, Math.sin(a - .1) * L * .3); c.lineTo(Math.cos(a) * L, Math.sin(a) * L); c.lineTo(Math.cos(a + .1) * L * .3, Math.sin(a + .1) * L * .3); c.closePath(); c.fillStyle = k % 2 ? 'rgba(40,30,18,.6)' : 'rgba(176,140,66,.85)'; c.fill(); }
  c.strokeStyle = 'rgba(40,30,18,.6)'; c.lineWidth = 1.6; c.beginPath(); c.arc(0, 0, 104, 0, 7); c.stroke(); c.restore();
  // the route, drawn by the ship's wake
  const route = [[180, 700], [320, 660], [460, 700], [600, 760], [700, 730], [790, 690]];
  const n = Math.max(2, Math.round(2 + sail * 58)); const rp = [];
  for (let i = 0; i < n; i++) { const u = i / 57, k = u * (route.length - 1), j = Math.min(route.length - 2, Math.floor(k)), f = k - j;
    rp.push([lerp(route[j][0], route[j + 1][0], f), lerp(route[j][1], route[j + 1][1], f) + Math.sin(u * 9) * 10]); }
  if (sail > 0) { c.save(); c.setLineDash([9, 11]); c.strokeStyle = 'rgba(32,24,12,.85)'; c.lineWidth = 2.6; c.beginPath(); sm(c, rp, false); c.stroke(); c.restore(); }
  const head = rp[rp.length - 1] || route[0];
  caravel(c, head[0], head[1], 1.45, t, pen);
  grainOver(c, .16, 'multiply');
  const vg = c.createRadialGradient(540, 900, 500, 540, 1000, 1280); vg.addColorStop(0, 'rgba(30,20,8,0)'); vg.addColorStop(1, 'rgba(26,18,8,.5)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
function caravel(c, x, y, s, t, a = 1) {
  if (a <= 0) return; c.save(); c.globalAlpha = a; c.translate(x, y); c.scale(s, s); c.rotate(Math.sin(t * 1.1) * .04);
  const ink = '#1c1510', dark = '#3a2c1a';
  const seam = (pts, w, col, cl = false) => { c.save(); c.strokeStyle = col; c.lineWidth = w; c.lineCap = 'round'; c.lineJoin = 'round'; c.beginPath(); sm(c, pts, cl); c.stroke(); c.restore(); };
  // rigging first, behind the sails
  c.save(); c.strokeStyle = 'rgba(28,21,16,.8)'; c.lineWidth = 1.3;
  for (const [mx, mh] of [[-30, -176], [14, -214], [54, -146]]) { c.beginPath(); c.moveTo(mx, mh); c.lineTo(mx - 52, -22); c.moveTo(mx, mh); c.lineTo(mx + 52, -22); c.stroke(); }
  c.beginPath(); c.moveTo(14, -214); c.lineTo(-96, -40); c.moveTo(14, -214); c.lineTo(96, -38); c.stroke(); c.restore();
  // hull: a caravel's low waist, high stern castle, a bowsprit
  const hull = [[-104, -14], [-96, -40], [-58, -50], [10, -50], [62, -44], [86, -62], [98, -30], [94, 6], [58, 28], [-20, 32], [-76, 20], [-100, 2]];
  c.beginPath(); sm(c, hull, true); c.fillStyle = '#d9c8a4'; c.fill();
  c.save(); c.beginPath(); sm(c, hull, true); c.clip();
  for (let k = -8; k < 14; k++) { seam([[-120, -52 + k * 9], [0, -48 + k * 9], [120, -54 + k * 9]], 1.5, 'rgba(44,33,20,.45)'); }
  c.fillStyle = 'rgba(30,22,14,.5)'; c.fillRect(-120, 2, 240, 40);
  for (let k = 0; k < 5; k++) { c.fillStyle = ink; c.beginPath(); c.arc(-62 + k * 34, -12, 5.5, 0, 7); c.fill(); }   // gun ports
  c.restore();
  seam(hull, 3.4, ink, true);
  seam([[-100, -36], [-130, -52], [-168, -62]], 4, ink);   // bowsprit
  // three masts with square sails, the Order of Christ cross on each
  for (const [mx, mh, sw, sh] of [[-30, -176, 42, 86], [14, -214, 54, 104], [54, -146, 34, 70]]) {
    seam([[mx, -44], [mx, mh]], 4, ink);
    seam([[mx - sw - 10, mh + 24], [mx + sw + 10, mh + 22]], 3.2, ink);
    const sl = [[mx - sw, mh + 26], [mx, mh + 20], [mx + sw, mh + 26], [mx + sw * .9, mh + 26 + sh], [mx, mh + 34 + sh], [mx - sw * .92, mh + 28 + sh]];
    c.beginPath(); sm(c, sl, true); c.fillStyle = '#f4ebd6'; c.fill();
    c.save(); c.beginPath(); sm(c, sl, true); c.clip();
    for (let k = 0; k < 7; k++) seam([[mx - sw * 1.2, mh + 34 + k * sh / 6], [mx + sw * 1.2, mh + 30 + k * sh / 6]], 1, 'rgba(60,45,28,.3)');
    c.fillStyle = '#8c2018'; c.fillRect(mx - sw * .62, mh + 26 + sh * .4, sw * 1.24, sh * .14); c.fillRect(mx - sw * .13, mh + 26 + sh * .14, sw * .26, sh * .62);
    c.restore(); seam(sl, 2.6, ink, true);
    c.fillStyle = '#8c2018'; c.beginPath(); c.moveTo(mx, mh); c.lineTo(mx + 30, mh + 9); c.lineTo(mx, mh + 18); c.closePath(); c.fill();   // pennant
  }
  c.restore();
}

// ——————————————————————— 4. GILDED ILLUMINATION: the Srimandir kitchen ———————————————————————
function gold(c, path, o = {}) {
  const { x0 = 0, y0 = 0, x1 = 0, y1 = 300 } = o;
  c.save(); c.translate(2, 4); c.fillStyle = 'rgba(40,20,4,.55)'; c.fill(path); c.restore();
  const g = c.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, '#fff0b8'); g.addColorStop(.3, '#efc668'); g.addColorStop(.58, '#b98226'); g.addColorStop(.8, '#e8bd62'); g.addColorStop(1, '#8a5c16');
  c.save(); c.fillStyle = g; c.fill(path); c.restore();
  c.save(); c.clip(path); c.globalAlpha = .18; c.fillStyle = c.createPattern(noiseC(), 'repeat'); c.fillRect(-400, -400, W + 800, H + 800); c.restore();
  c.save(); c.strokeStyle = 'rgba(70,40,8,.7)'; c.lineWidth = 2.2; c.stroke(path); c.restore();
}
export function gilded(c, t, o = {}) {
  const fire = ss(seg(t, 23.4, 24.6));
  c.fillStyle = '#17132c'; c.fillRect(-400, -400, W + 800, H + 800);
  const g = c.createRadialGradient(540, 1150, 40, 540, 1050, 1200); g.addColorStop(0, '#5a2550'); g.addColorStop(.42, '#241a44'); g.addColorStop(1, '#0e0a20'); c.fillStyle = g; c.fillRect(-400, -400, W + 800, H + 800);
  c.save(); c.strokeStyle = 'rgba(206,164,70,.75)'; c.lineWidth = 5; c.strokeRect(74, 150, W - 148, 1200); c.lineWidth = 2; c.strokeRect(96, 172, W - 192, 1156); c.restore();
  for (let k = 0; k < 40; k++) { const u = k / 40; gold(c, P2(p => { ell(p, 74 + u * (W - 148), 150, 10, 10); }), { y0: 140, y1: 162 }); gold(c, P2(p => { ell(p, 74 + u * (W - 148), 1350, 10, 10); }), { y0: 1340, y1: 1362 }); }
  for (let k = 3; k >= 0; k--) { const s = 1 - k * .17, cx = 540, w = 420 * s, h2 = 560 * s, y = 980 - k * 54;
    gold(c, P2(p => { p.moveTo(cx - w, y); p.lineTo(cx - w, y - h2 * .5); p.arc(cx, y - h2 * .5, w, Math.PI, 0); p.lineTo(cx + w, y); p.lineTo(cx + w - 26 * s, y); p.lineTo(cx + w - 26 * s, y - h2 * .5); p.arc(cx, y - h2 * .5, w - 26 * s, 0, Math.PI, true); p.lineTo(cx - w + 26 * s, y); p.closePath(); }), { y0: y - h2, y1: y }); }
  const px = 540, py = 1130;
  for (let k = 6; k >= 0; k--) { const s = 1 - k * .1, y = py - k * 74, w = 150 * s;
    gold(c, P2(p => { p.moveTo(px - w, y); p.bezierCurveTo(px - w * 1.12, y - 44 * s, px - w * .72, y - 76 * s, px, y - 76 * s); p.bezierCurveTo(px + w * .72, y - 76 * s, px + w * 1.12, y - 44 * s, px + w, y); p.closePath(); }), { y0: y - 80 * s, y1: y });
    gold(c, P2(p => { ell(p, px, y - 76 * s, w * .74, 12 * s); }), { y0: y - 90 * s, y1: y - 64 * s }); }
  c.save(); c.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 14; k++) { const u = (t * 1.4 + k * .37) % 1, x = px + (hh(k * 3.1) - .5) * 230, h2 = (70 + 150 * hh(k * 5.7)) * (1 - u * .35) * (.5 + .5 * fire);
    const gg = c.createLinearGradient(x, py + 30, x, py + 30 - h2); gg.addColorStop(0, `rgba(255,120,30,${.5 * (1 - u)})`); gg.addColorStop(.55, `rgba(255,190,70,${.4 * (1 - u)})`); gg.addColorStop(1, 'rgba(255,230,150,0)');
    c.fillStyle = gg; c.beginPath(); c.moveTo(x - 30, py + 34); c.quadraticCurveTo(x + 12 * Math.sin(t * 5 + k), py + 34 - h2 * .6, x, py + 34 - h2); c.quadraticCurveTo(x - 14 * Math.sin(t * 4 + k), py + 34 - h2 * .5, x + 30, py + 34); c.closePath(); c.fill(); }
  const fg = c.createRadialGradient(px, py + 20, 20, px, py + 20, 560); fg.addColorStop(0, `rgba(255,170,70,${.3 * fire})`); fg.addColorStop(1, 'rgba(255,140,50,0)'); c.fillStyle = fg; c.fillRect(0, 500, W, 1100); c.restore();
  gold(c, P2(p => { p.rect(px - 250, py + 28, 500, 34); }), { y0: py + 28, y1: py + 62 });
  c.save(); c.globalAlpha = .2; for (let k = 0; k < 12; k++) { const u = ((t * .06 + hh(k * 2.7)) % 1), y = 980 - u * 900, x = px + (hh(k * 5.1) - .5) * 520 + Math.sin(u * 4 + k) * 60;
    c.fillStyle = 'rgba(224,206,166,.4)'; c.beginPath(); c.ellipse(x, y, 60 + 150 * u, 24 + 60 * u, Math.sin(k) * .4, 0, 7); c.fill(); } c.restore();
  grainOver(c, .1);
  const vg = c.createLinearGradient(0, 1220, 0, H); vg.addColorStop(0, 'rgba(8,6,20,0)'); vg.addColorStop(.5, 'rgba(8,6,20,.85)'); vg.addColorStop(1, 'rgba(6,4,16,.96)'); c.fillStyle = vg; c.fillRect(0, 1220, W, H - 1220);
}

// ——————————————————————— 5. RED PAPER-CUT: the door that never opened ———————————————————————
function cut(c, path, col = '#c0211c', o = {}) {
  c.save(); c.shadowColor = 'rgba(30,2,2,.6)'; c.shadowBlur = o.blur ?? 16; c.shadowOffsetY = o.dy ?? 7; c.fillStyle = col; c.fill(path, 'evenodd'); c.restore();
  c.save(); c.clip(path, 'evenodd'); c.globalCompositeOperation = 'multiply'; c.globalAlpha = .16; c.fillStyle = c.createPattern(noiseC(), 'repeat'); c.fillRect(-400, -400, W + 800, H + 800);
  c.globalCompositeOperation = 'source-over'; c.globalAlpha = .1; const g = c.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#fff'); g.addColorStop(1, '#000'); c.fillStyle = g; c.fillRect(-400, -400, W + 800, H + 800); c.restore();
}
export function door(c, t, o = {}) {
  c.fillStyle = '#1c0a08'; c.fillRect(-400, -400, W + 800, H + 800);
  const g = c.createRadialGradient(540, 760, 60, 540, 900, 1100); g.addColorStop(0, '#5e1410'); g.addColorStop(.5, '#2e0b09'); g.addColorStop(1, '#140505'); c.fillStyle = g; c.fillRect(-400, -400, W + 800, H + 800);
  const DX = 300, DY = 300, DW = 480, DH = 880;
  cut(c, P2(p => { p.rect(-200, -200, W + 400, 1560); p.moveTo(DX, DY + DW / 2); p.arc(DX + DW / 2, DY + DW / 2, DW / 2, Math.PI, 0); p.lineTo(DX + DW, DY + DH); p.lineTo(DX, DY + DH); p.closePath();
    for (let r = 0; r < 6; r++) for (let k = 0; k < 6; k++) { const x = 70 + k * 190 + (r % 2) * 95, y = 190 + r * 215; if (x > DX - 110 && x < DX + DW + 110 && y > DY - 110 && y < DY + DH + 60) continue;
      for (let j = 0; j < 8; j++) { const a = j / 8 * 6.2832; p.moveTo(x, y); p.ellipse(x + Math.cos(a) * 26, y + Math.sin(a) * 26, 18, 9, a, 0, 7); } p.ellipse(x, y, 11, 11, 0, 0, 7); } }), '#b81d18');
  const dark = '#5e0e0b';
  for (const sx of [-1, 1]) cut(c, P2(p => { const x0 = sx < 0 ? DX + 8 : DX + DW / 2 + 4, w = DW / 2 - 12;
    p.moveTo(x0, DY + DW / 2); if (sx < 0) p.arc(DX + DW / 2, DY + DW / 2, DW / 2 - 8, Math.PI, -Math.PI / 2); else p.arc(DX + DW / 2, DY + DW / 2, DW / 2 - 8, -Math.PI / 2, 0);
    p.lineTo(x0 + w, DY + DH - 10); p.lineTo(x0, DY + DH - 10); p.closePath(); }), dark, { blur: 24, dy: 10 });
  c.save(); c.globalAlpha = .55; c.strokeStyle = '#2a0605'; c.lineWidth = 5; for (let k = 0; k < 7; k++) { const x = DX + 26 + k * (DW - 52) / 6; c.beginPath(); c.moveTo(x, DY + 60); c.lineTo(x, DY + DH - 16); c.stroke(); } c.restore();
  for (let r = 0; r < 6; r++) for (let k = 0; k < 5; k++) { const x = DX + 54 + k * (DW - 108) / 4, y = DY + 180 + r * 118;
    cut(c, P2(p => { ell(p, x, y, 17, 17); }), '#8f1511', { blur: 6, dy: 3 }); cut(c, P2(p => { ell(p, x - 4, y - 4, 7, 7); }), '#d8584a', { blur: 2, dy: 1 }); }
  cut(c, P2(p => { p.rect(DX + DW / 2 - 16, DY + 420, 32, 180); }), '#7d110e', { blur: 8, dy: 4 });
  cut(c, P2(p => { ell(p, DX + DW / 2, DY + 512, 54, 54); ell(p, DX + DW / 2, DY + 512, 30, 30); }), '#a01713', { blur: 10, dy: 5 });
  c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createLinearGradient(0, DY + DH + 26, 0, DY + DH - 16); lg.addColorStop(0, 'rgba(255,170,70,0)'); lg.addColorStop(1, `rgba(255,186,96,${.5 + .12 * Math.sin(t * 7)})`);
  c.fillStyle = lg; c.fillRect(DX, DY + DH - 16, DW, 46); c.restore();
  cut(c, P2(p => { p.moveTo(DX - 80, DY + DH + 16); p.lineTo(DX + DW + 80, DY + DH + 16); p.lineTo(DX + DW + 150, DY + DH + 96); p.lineTo(DX - 150, DY + DH + 96); p.closePath(); }), '#8f1511', { blur: 18, dy: 8 });
  const vg = c.createLinearGradient(0, 1180, 0, H); vg.addColorStop(0, 'rgba(12,3,2,0)'); vg.addColorStop(.45, 'rgba(12,3,2,.88)'); vg.addColorStop(1, 'rgba(8,2,2,.97)'); c.fillStyle = vg; c.fillRect(0, 1180, W, H - 1180);
  grainOver(c, .12);
}

// ——————————————————————— 6. ANANDA BAZAR: lamplight, leaf plates, the same dalma ———————————————————————
export function bazar(c, t, o = {}) {
  const old = ss(seg(t, 42.3, 45.2));   // the courtyard slides back into our grandparents' time
  const warm = (a, b, k) => `rgb(${Math.round(lerp(a[0], b[0], k))},${Math.round(lerp(a[1], b[1], k))},${Math.round(lerp(a[2], b[2], k))})`;
  c.fillStyle = warm([22, 11, 6], [30, 22, 13], old); c.fillRect(-400, -400, W + 800, H + 800);
  const g = c.createRadialGradient(540, 900, 40, 540, 980, 1180);
  g.addColorStop(0, warm([126, 66, 24], [116, 90, 48], old)); g.addColorStop(.5, warm([56, 27, 11], [62, 48, 26], old)); g.addColorStop(1, warm([14, 6, 3], [20, 15, 8], old));
  c.fillStyle = g; c.fillRect(-400, -400, W + 800, H + 800);
  // the courtyard behind, held out of focus: lamp bokeh, and the warm shapes of people eating in rows
  for (let k = 0; k < 22; k++) { const x = hh(k * 3.1) * (W + 200) - 100, y = 170 + hh(k * 5.7) * 420, r = 20 + 46 * hh(k * 2.3);
    c.save(); c.globalCompositeOperation = 'lighter'; const lg = c.createRadialGradient(x, y, 1, x, y, r * 2.6);
    lg.addColorStop(0, `rgba(255,196,110,${(.3 - .14 * old) * (.4 + .6 * hh(k * 7))})`); lg.addColorStop(1, 'rgba(255,150,60,0)');
    c.fillStyle = lg; c.fillRect(x - r * 3, y - r * 3, r * 6, r * 6); c.restore(); }
  for (let k = 0; k < 14; k++) { const x = -60 + k * 92 + (hh(k * 2.9) - .5) * 60, s = .6 + .5 * hh(k * 4.3), y = 560 + (hh(k * 1.7) - .5) * 90;
    c.save(); c.globalAlpha = .82; c.fillStyle = warm([24, 11, 5], [32, 24, 13], old);
    c.beginPath(); c.ellipse(x, y - 86 * s, 30 * s, 34 * s, 0, 0, 7); c.fill();
    c.beginPath(); c.moveTo(x - 62 * s, y + 90 * s); c.quadraticCurveTo(x - 54 * s, y - 40 * s, x, y - 52 * s); c.quadraticCurveTo(x + 54 * s, y - 40 * s, x + 62 * s, y + 90 * s); c.closePath(); c.fill();
    c.globalAlpha = .4; c.strokeStyle = `rgba(255,180,100,${.5 - .25 * old})`; c.lineWidth = 4 * s; c.lineCap = 'round';
    c.beginPath(); c.arc(x, y - 86 * s, 31 * s, Math.PI * 1.08, Math.PI * 1.8); c.stroke(); c.restore(); }
  c.save(); c.globalAlpha = .5; c.fillStyle = warm([30, 14, 6], [38, 28, 15], old); c.fillRect(-400, 560, W + 800, 180); c.restore();
  // the banana leaf, and the dalma served on it
  const lx = 520, ly = 1120;
  c.save(); c.translate(lx, ly); c.rotate(-.04);
  c.fillStyle = 'rgba(10,4,2,.5)'; c.beginPath(); c.ellipse(16, 28, 470, 210, 0, 0, 7); c.fill();
  const lg2 = c.createLinearGradient(-460, -200, 460, 200);
  lg2.addColorStop(0, warm([74, 104, 44], [92, 92, 54], old)); lg2.addColorStop(.5, warm([54, 82, 32], [72, 74, 42], old)); lg2.addColorStop(1, warm([32, 52, 20], [48, 48, 28], old));
  c.fillStyle = lg2; c.beginPath(); c.ellipse(0, 0, 462, 202, 0, 0, 7); c.fill();
  c.save(); c.globalAlpha = .35; c.strokeStyle = warm([24, 44, 16], [40, 40, 24], old); c.lineWidth = 3;
  for (let k = -9; k <= 9; k++) { c.beginPath(); c.moveTo(k * 46, -Math.sqrt(Math.max(0, 1 - (k * 46 / 462) ** 2)) * 200); c.lineTo(k * 46 + 24, Math.sqrt(Math.max(0, 1 - (k * 46 / 462) ** 2)) * 200); c.stroke(); }
  c.restore();
  c.strokeStyle = warm([108, 140, 66], [120, 118, 76], old); c.lineWidth = 5; c.beginPath(); c.moveTo(-460, 4); c.lineTo(460, -4); c.stroke();
  // rice, and the dalma poured beside it
  c.fillStyle = warm([246, 240, 222], [226, 216, 190], old); c.beginPath(); c.ellipse(-150, 10, 180, 108, -.1, 0, 7); c.fill();
  for (let k = 0; k < 40; k++) { const a = hh(k * 2.3) * 6.283, r = Math.sqrt(hh(k * 5.1));
    c.fillStyle = `rgba(${old > .5 ? '200,192,170' : '226,218,196'},.8)`; c.save(); c.translate(-150 + Math.cos(a) * 170 * r, 10 + Math.sin(a) * 96 * r); c.rotate(hh(k) * 3); c.fillRect(-7, -2.4, 14, 4.8); c.restore(); }
  const dg = c.createRadialGradient(150, -14, 6, 170, 10, 190);
  dg.addColorStop(0, warm([248, 194, 82], [218, 192, 126], old)); dg.addColorStop(.62, warm([204, 134, 34], [188, 162, 100], old)); dg.addColorStop(1, warm([134, 76, 16], [134, 112, 66], old));
  c.fillStyle = dg; c.beginPath(); c.ellipse(170, 10, 196, 112, .06, 0, 7); c.fill();
  for (let k = 0; k < 13; k++) { const a = hh(k * 3.7) * 6.283, r = Math.sqrt(hh(k * 6.1)) * .8;
    c.fillStyle = [warm([242, 236, 212], [220, 212, 186], old), warm([228, 136, 44], [198, 158, 94], old), warm([128, 150, 68], [132, 136, 88], old), warm([238, 222, 180], [216, 206, 172], old)][k % 4];
    c.save(); c.translate(170 + Math.cos(a) * 170 * r, 10 + Math.sin(a) * 92 * r); c.rotate(hh(k * 9) * 3);
    c.beginPath(); c.ellipse(0, 0, 24, 13, 0, 0, 7); c.fill(); c.restore(); }
  c.save(); c.globalAlpha = .3; c.fillStyle = '#ffd98a'; c.beginPath(); c.ellipse(118, -44, 64, 24, -.2, 0, 7); c.fill(); c.restore();
  c.restore();
  // the steam off the plate
  c.save(); c.globalAlpha = .15; for (let k = 0; k < 10; k++) { const u = ((t * .12 + hh(k * 2.3)) % 1), x = lx + 120 + (hh(k * 5.7) - .5) * 360, y = ly - 150 - u * 640;
    c.fillStyle = '#f8e8c8'; c.beginPath(); c.ellipse(x, y, 40 + 120 * u, 16 + 52 * u, Math.sin(k) * .4, 0, 7); c.fill(); } c.restore();
  // the hand that takes the first mouthful
  const reach = ss(seg(t, 38.9, 40.9)) * (1 - ss(seg(t, 44.8, 45.6)));
  if (reach > 0) { c.save(); c.globalAlpha = reach;
    const hx = lerp(1020, 700, reach), hy = lerp(1720, 1180, reach), sk = 1.5;
    c.fillStyle = 'rgba(10,4,2,.45)'; c.beginPath(); c.ellipse(hx + 70, hy + 70, 150, 54, -.3, 0, 7); c.fill();
    c.fillStyle = warm([116, 64, 34], [128, 102, 60], old);
    c.beginPath(); c.moveTo(hx + 150 * sk, 1960); c.bezierCurveTo(hx + 112 * sk, 1700, hx + 76 * sk, 1440, hx + 58 * sk, hy + 130);
    c.bezierCurveTo(hx + 12 * sk, hy + 76, hx - 16 * sk, hy + 8, hx + 8 * sk, hy - 30);
    c.bezierCurveTo(hx + 32 * sk, hy - 62, hx + 72 * sk, hy - 54, hx + 86 * sk, hy - 14);
    c.bezierCurveTo(hx + 104 * sk, hy + 30, hx + 164 * sk, hy + 130, hx + 212 * sk, hy + 240);
    c.bezierCurveTo(hx + 262 * sk, 1560, hx + 310 * sk, 1780, hx + 330 * sk, 1960); c.closePath(); c.fill();
    for (let k = 0; k < 3; k++) { c.fillStyle = warm([126, 72, 40], [138, 112, 68], old);
      c.beginPath(); c.ellipse(hx + (16 + k * 26) * sk, hy - 24 + k * 10, 14 * sk, 22 * sk, -.45 + k * .24, 0, 7); c.fill(); }
    c.save(); c.globalAlpha = reach * .45; c.strokeStyle = `rgba(255,200,126,${.55 - .28 * old})`; c.lineWidth = 5;
    c.beginPath(); c.moveTo(hx + 12 * sk, hy - 18); c.bezierCurveTo(hx + 44 * sk, hy - 50, hx + 78 * sk, hy - 34, hx + 90 * sk, hy + 6); c.stroke(); c.restore();
    c.fillStyle = warm([246, 198, 98], [212, 188, 130], old); c.beginPath(); c.ellipse(hx + 46 * sk, hy - 50, 32, 19, -.3, 0, 7); c.fill();
    c.restore(); }
  grainOver(c, .1 + .14 * old, 'multiply');
  if (old > 0) { c.save(); c.globalAlpha = old * .55; c.globalCompositeOperation = 'color'; c.fillStyle = '#9a7a46'; c.fillRect(0, 0, W, H); c.restore();
    c.save(); c.globalAlpha = old * .18; c.fillStyle = '#d8c090'; c.fillRect(0, 0, W, H); c.restore(); }
  const vg = c.createRadialGradient(540, 940, 440, 540, 1040, 1260); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(8,3,1,${.85 + .07 * old})`); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
