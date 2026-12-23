// Dhanu Yatra — shared drawing kit (helpers, light, the human figure).
export const W = 1080, H = 1920;
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const RND = s => { s = s >>> 0 || 1; return () => ((s = (Math.imul(s, 1664525) + 1013904223) >>> 0) / 4294967296); };
export const mk = (w = W, h = H) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };

export function lg(c, x0, y0, x1, y1, st) { const g = c.createLinearGradient(x0, y0, x1, y1); st.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
export function rg(c, x, y, r0, r1, st) { const g = c.createRadialGradient(x, y, r0, x, y, r1); st.forEach(([o, col]) => g.addColorStop(o, col)); return g; }
export function glow(c, x, y, r, col, a, op = 'lighter') {
  c.save(); c.globalCompositeOperation = op;
  c.fillStyle = rg(c, x, y, 0, r, [[0, `rgba(${col},${a})`], [.35, `rgba(${col},${a * .45})`], [1, `rgba(${col},0)`]]);
  c.fillRect(x - r, y - r, 2 * r, 2 * r); c.restore();
}
export function shape(c, p, fill, o = {}) {
  c.beginPath(); p(c); if (fill) { c.fillStyle = fill; c.fill(o.rule || 'nonzero'); }
  if (o.stroke) { c.lineWidth = o.lw || 2; c.strokeStyle = o.stroke; c.lineJoin = 'round'; c.stroke(); }
}
// clip to a path and run fn inside it
export function inside(c, p, fn) { c.save(); c.beginPath(); p(c); c.clip(); fn(); c.restore(); }

let GR = null;
export function grain(c, a = .06) {
  if (!GR) { GR = mk(256, 256); const g = GR.getContext('2d'), d = g.createImageData(256, 256), r = RND(9);
    for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (r() - .5) * 255; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; }
    g.putImageData(d, 0, 0); }
  c.save(); c.globalAlpha = a; c.globalCompositeOperation = 'overlay'; c.fillStyle = c.createPattern(GR, 'repeat'); c.fillRect(0, 0, W, H); c.restore();
}
export function vig(c, a = .55, col = '0,0,0', r0 = .25) {
  c.save(); c.fillStyle = rg(c, W / 2, H * .44, H * r0, H * .82, [[0, `rgba(${col},0)`], [1, `rgba(${col},${a})`]]); c.fillRect(0, 0, W, H); c.restore();
}
// a torch / lamp flame with its light
export function flame(c, x, y, h, seed = 1, warm = '255,170,70') {
  glow(c, x, y - h * .4, h * 5.5, warm, .38);
  const r = RND(seed);
  for (let i = 0; i < 3; i++) {
    const hh = h * (1 - i * .22), ww = h * (.36 - i * .07), lean = (r() - .5) * h * .25;
    c.save(); c.globalCompositeOperation = 'lighter';
    c.fillStyle = lg(c, x, y, x, y - hh, [[0, i ? 'rgba(255,240,200,.95)' : 'rgba(255,120,30,.85)'], [.5, i ? 'rgba(255,210,120,.8)' : 'rgba(255,150,50,.7)'], [1, 'rgba(255,120,40,0)']]);
    c.beginPath(); c.moveTo(x - ww, y); c.bezierCurveTo(x - ww * 1.1, y - hh * .5, x + lean - ww * .3, y - hh * .8, x + lean, y - hh);
    c.bezierCurveTo(x + lean + ww * .3, y - hh * .8, x + ww * 1.1, y - hh * .5, x + ww, y); c.quadraticCurveTo(x, y + ww * .6, x - ww, y); c.fill(); c.restore();
  }
}
// text drawn with letter spacing and a soft shadow
export function txt(c, s, x, y, font, col, o = {}) {
  c.save(); c.font = font; c.fillStyle = col; c.textAlign = o.align || 'center'; c.textBaseline = 'alphabetic';
  c.letterSpacing = o.sp || '0px'; if (o.blur) { c.shadowColor = o.sh || 'rgba(0,0,0,.7)'; c.shadowBlur = o.blur; }
  if (o.a != null) c.globalAlpha *= o.a; c.fillText(s, x, y); c.restore();
}

// ── THE MAN. Profile facing right, feet at (0,0), about 1000 units tall. Light comes from
// the front (litFront) or the back; the lit side gets the warm colour, the far side goes to shadow.
// pose: 'namaskar' (palms joined at the chest), 'walk', 'look' (body right, head turned back over the shoulder).
export function man(c, x, y, s, o = {}) {
  if (o.flat) return manRaw(c, x, y, s, o);
  const M = mk(c.canvas.width, c.canvas.height), m = M.getContext('2d'); m.setTransform(c.getTransform());
  manRaw(m, x, y, s, o);
  m.setTransform(1, 0, 0, 1, 0, 0); m.globalCompositeOperation = 'source-atop';
  const T = c.getTransform(), top = T.f + (y - 1000 * s) * T.d, bot = T.f + y * T.d;
  m.fillStyle = lg(m, 0, top, 0, bot, [[0, 'rgba(0,0,0,0)'], [.45, 'rgba(10,5,2,.08)'], [1, `rgba(10,5,2,${o.foot ?? .55})`]]); m.fillRect(0, 0, M.width, M.height);
  if (o.dim) { m.fillStyle = `rgba(8,4,2,${o.dim})`; m.fillRect(0, 0, M.width, M.height); }
  c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(M, 0, 0); c.restore();
}
function manRaw(c, x, y, s, o = {}) {
  const lit = o.lit || '255,214,160', front = o.litFront !== false, step = o.step || 0;
  const K = o.kurta || '#ece2cf', J = o.jacket, SKN = o.skin || '#a8714a', HAIR = o.hair || '#2a211c';
  c.save(); c.translate(x, y); c.scale(o.flip ? -s : s, s);
  const side = (base, shadow) => lg(c, front ? 95 : -95, 0, front ? -95 : 95, 0, [[0, base], [.35, base], [.8, shadow], [1, shadow]]);
  const dk = (hex, f) => { f *= .82; return dk0(hex, f); }; const dk0 = (hex, f) => { const n = parseInt(hex.slice(1), 16); const r = (n >> 16) * f, g = ((n >> 8) & 255) * f, b = (n & 255) * f; return `rgb(${r | 0},${g | 0},${b | 0})`; };
  const sw = Math.sin(step) * 34;
  // feet
  shape(c, k => { k.moveTo(-50 - sw * .4, -40); k.lineTo(-8 - sw * .4, -40); k.quadraticCurveTo(2 - sw * .4, -6, -6 - sw * .4, 0); k.lineTo(-56 - sw * .4, 0); k.closePath(); }, dk(SKN.length === 7 ? SKN : '#a8714a', .55));
  shape(c, k => { k.moveTo(14 + sw * .6, -40); k.lineTo(52 + sw * .6, -40); k.quadraticCurveTo(84 + sw * .6, -10, 80 + sw * .6, 0); k.lineTo(10 + sw * .6, 0); k.closePath(); }, dk('#a8714a', .8));
  // lower garment: dhoti, or trousers
  const legs = k => { k.moveTo(-54, -470); k.bezierCurveTo(-62, -300, -60 - sw * .3, -150, -54 - sw * .4, -38); k.lineTo(-8 - sw * .4, -36);
    k.lineTo(2, -250); k.lineTo(14 + sw * .6, -36); k.lineTo(62 + sw * .6, -38); k.bezierCurveTo(62 + sw * .3, -180, 64, -330, 58, -470); k.closePath(); };
  shape(c, legs, side(o.lower || K, dk(o.lower || K, .38)));
  if (!o.trousers) { c.save(); c.strokeStyle = 'rgba(60,40,20,.22)'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(8, -440); c.quadraticCurveTo(26, -260, 22, -60); c.moveTo(28, -430); c.quadraticCurveTo(44, -250, 40, -70); c.stroke(); c.restore(); }
  // kurta / shirt
  const kurta = k => { k.moveTo(-46, -792); k.bezierCurveTo(-64, -700, -70, -540, -76, o.short ? -470 : -390);
    k.quadraticCurveTo(0, o.short ? -458 : -376, 80, o.short ? -474 : -394); k.bezierCurveTo(80, -500, 76, -660, 54, -782); k.quadraticCurveTo(8, -802, -46, -792); k.closePath(); };
  shape(c, kurta, side(K, dk(K, .36)));
  inside(c, kurta, () => { c.strokeStyle = 'rgba(70,50,30,.16)'; c.lineWidth = 2; for (let i = 0; i < 4; i++) { c.beginPath(); c.moveTo(-30 + i * 28, -770); c.quadraticCurveTo(-34 + i * 30, -600, -40 + i * 34, -390); c.stroke(); } });
  if (J) { const jk = k => { k.moveTo(-46, -790); k.bezierCurveTo(-60, -700, -64, -560, -66, -470); k.quadraticCurveTo(0, -458, 70, -474);
      k.bezierCurveTo(70, -560, 66, -680, 50, -780); k.lineTo(34, -790); k.lineTo(40, -640); k.lineTo(20, -790); k.closePath(); };
    shape(c, jk, side(J, dk(J, .34))); }
  if (o.shawl) shape(c, k => { k.moveTo(-40, -796); k.quadraticCurveTo(10, -810, 40, -790); k.bezierCurveTo(8, -700, -30, -600, -58, -520); k.lineTo(-72, -560); k.bezierCurveTo(-60, -660, -52, -740, -40, -796); k.closePath(); }, side(o.shawl, dk(o.shawl, .4)));
  // the arm
  if (o.pose === 'namaskar' || o.pose === 'look') {
    const arm = k => { k.moveTo(-26, -780); k.quadraticCurveTo(-34, -680, 6, -602); k.quadraticCurveTo(52, -630, 84, -676); k.lineTo(96, -650);
      k.quadraticCurveTo(58, -590, 14, -566); k.quadraticCurveTo(-20, -580, -46, -640); k.quadraticCurveTo(-62, -720, -26, -780); k.closePath(); };
    shape(c, arm, side(K, dk(K, .5)));
    // palms joined, fingers up and a little forward
    shape(c, k => { k.moveTo(80, -660); k.bezierCurveTo(78, -700, 92, -740, 116, -770); k.quadraticCurveTo(124, -764, 120, -750);
      k.bezierCurveTo(116, -712, 112, -680, 102, -648); k.closePath(); }, side(SKN, dk(SKN, .5)));
  } else {
    const a = -sw * .5;
    const arm = k => { k.moveTo(-28, -780); k.quadraticCurveTo(-44 + a * .3, -640, -24 + a, -480); k.lineTo(6 + a, -484); k.quadraticCurveTo(-6 + a * .3, -640, 22, -772); k.closePath(); };
    shape(c, arm, side(K, dk(K, .5)));
    shape(c, k => { k.ellipse(-10 + a, -462, 16, 26, .1, 0, 7); }, side(SKN, dk(SKN, .5)));
    if (o.file) shape(c, k => { k.rect(-6 + a, -560, 18, 120); }, o.file);
  }
  // neck
  shape(c, k => { k.moveTo(-20, -790); k.lineTo(-22, -826); k.lineTo(26, -826); k.lineTo(26, -792); k.closePath(); }, side(SKN, dk(SKN, .45)));
  // the head — turned back over the shoulder when looking around
  // the head turn: o.turn 0 → 1 swings the head round through profile (1 = looking back over the shoulder)
  const tu = o.turn ?? (o.pose === 'look' ? 1 : 0), headT = k => { if (tu > 0) { const sx = Math.cos(Math.PI * tu); k.translate(4 * tu, 0); k.scale((sx < 0 ? -1 : 1) * Math.max(.16, Math.abs(sx)), 1); } };
  c.save(); headT(c);
  const head = k => { k.moveTo(-8, -968); k.bezierCurveTo(-60, -962, -74, -900, -52, -852); k.quadraticCurveTo(-40, -828, -34, -808);
    k.lineTo(22, -808); k.lineTo(28, -818); k.quadraticCurveTo(44, -812, 47, -828); k.lineTo(50, -842); k.quadraticCurveTo(55, -847, 50, -852);
    k.quadraticCurveTo(56, -858, 54, -866); k.lineTo(58, -868); k.quadraticCurveTo(70, -874, 67, -882); k.lineTo(55, -910);
    k.quadraticCurveTo(57, -918, 52, -924); k.bezierCurveTo(56, -946, 40, -966, -8, -968); k.closePath(); };
  const hf = tu > .5 ? !front : front;
  shape(c, head, lg(c, hf ? 70 : -70, 0, hf ? -70 : 70, 0, [[0, SKN], [.5, SKN], [1, dk(SKN, .42)]]));
  // hair, ear, eye, brow, moustache
  shape(c, k => { k.moveTo(48, -936); k.bezierCurveTo(40, -968, -10, -982, -48, -956); k.bezierCurveTo(-74, -930, -70, -880, -54, -856);
    k.quadraticCurveTo(-40, -880, -30, -900); k.quadraticCurveTo(0, -930, 30, -930); k.quadraticCurveTo(42, -930, 48, -936); k.closePath(); }, HAIR);
  shape(c, k => { k.ellipse(-12, -884, 11, 19, .15, 0, 7); }, dk(SKN, .62));
  shape(c, k => { k.moveTo(32, -897); k.quadraticCurveTo(40, -903, 47, -897); k.quadraticCurveTo(40, -892, 32, -897); }, '#1a120c');
  c.strokeStyle = o.brow || HAIR; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(28, -910); c.quadraticCurveTo(42, -916, 52, -910); c.stroke();
  if (o.glasses) { c.strokeStyle = 'rgba(30,22,16,.9)'; c.lineWidth = 2.6; c.beginPath(); c.ellipse(41, -896, 13, 10, 0, 0, 7); c.moveTo(28, -898); c.lineTo(-6, -892); c.stroke(); }
  if (o.moustache) shape(c, k => { k.moveTo(40, -858); k.quadraticCurveTo(50, -864, 58, -860); k.quadraticCurveTo(52, -852, 40, -852); k.closePath(); }, HAIR);
  c.restore();
  // rim light along the lit edge (a warm hairline that keeps the figure from becoming a blob)
  if (o.rim !== false) { c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = `rgba(${lit},.55)`; c.lineWidth = 3;
    c.filter = 'blur(1.5px)'; c.beginPath(); kurta(c); c.stroke(); c.beginPath(); c.save(); headT(c); head(c); c.restore(); c.stroke(); c.restore(); }
  c.restore();
}

// a seated crowd member seen from behind: head and shoulders. veil = a woman's sari over the head
export function backHead(c, x, y, s, o = {}) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const body = o.col || '#2a1c14', rim = o.rim || '255,200,140';
  shape(c, k => { k.moveTo(-70, 0); k.bezierCurveTo(-72, -60, -50, -96, -20, -104); k.lineTo(20, -104); k.bezierCurveTo(50, -96, 72, -60, 70, 0); k.closePath(); }, body);
  if (o.veil) shape(c, k => { k.moveTo(-44, -96); k.bezierCurveTo(-52, -150, -40, -196, 0, -200); k.bezierCurveTo(40, -196, 52, -150, 44, -96); k.bezierCurveTo(60, -70, 70, -30, 72, 0); k.lineTo(-72, 0); k.bezierCurveTo(-70, -30, -60, -70, -44, -96); k.closePath(); }, o.veil);
  else shape(c, k => { k.ellipse(0, -142, 34, 42, 0, 0, 7); }, o.hair || '#17100c');
  c.save(); c.globalCompositeOperation = 'lighter'; c.strokeStyle = `rgba(${rim},${o.ra || .5})`; c.lineWidth = 3; c.filter = 'blur(1.2px)';
  c.beginPath(); if (o.veil) { c.moveTo(-44, -96); c.bezierCurveTo(-52, -150, -40, -196, 0, -200); c.bezierCurveTo(40, -196, 52, -150, 44, -96); } else c.arc(0, -142, 36, Math.PI * 1.1, Math.PI * 1.9);
  c.stroke(); c.restore(); c.restore();
}

// ── the peacock feather — the film's secret through-line (Krishna, whose name may not be said)
export function feather(c, x, y, s, rot, o = {}) {
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  const r = RND(o.seed || 4), L = 520;
  // barbs: fine filaments either side of the shaft, longest near the eye
  c.lineCap = 'round';
  for (let i = 0; i < 150; i++) {
    const u = i / 150, py = -u * L, len = 30 + 90 * Math.sin(Math.PI * Math.min(1, u * 1.08)) + (u > .7 ? 40 : 0);
    for (const sd of [-1, 1]) { const a = .6 + r() * .35;
      c.strokeStyle = `rgba(${u > .7 ? '120,170,90' : '150,160,90'},${a})`; c.lineWidth = 1.1;
      c.beginPath(); c.moveTo(0, py); c.quadraticCurveTo(sd * len * .5, py - len * .25, sd * len, py - len * .62 + r() * 6); c.stroke(); }
  }
  // the eye
  const ey = -L * .86;
  const rings = o.rings || [['#a86a2a', 70, 58], ['#2f9a6a', 56, 46], ['#3fb6a4', 46, 36], ['#11204e', 34, 30]];
  for (const [col, rx, ry] of rings) shape(c, k => k.ellipse(0, ey, rx * .82, ry * 1.25, 0, 0, 7), col);
  glow(c, 0, ey, 70, '120,220,200', .25);
  // the shaft
  c.strokeStyle = '#e8dcbf'; c.lineWidth = 3.2; c.beginPath(); c.moveTo(0, 60); c.quadraticCurveTo(4, -L * .5, 0, -L * .98); c.stroke();
  c.restore();
}

// captions: Cormorant Garamond 600 50px, one gold italic accent, on a soft wash at the bottom
export function capLine(c, ln, y) {
  const parts = ln.split('*');
  const fnt = j => j % 2 ? 'italic 600 56px "CormorantG"' : '600 50px "CormorantG"';
  c.letterSpacing = '0.4px';
  const ws = parts.map((p, j) => { c.font = fnt(j); return c.measureText(p).width; });
  let x = W / 2 - ws.reduce((m, n) => m + n, 0) / 2; c.textAlign = 'left';
  parts.forEach((p, j) => { if (!p) return;
    c.font = fnt(j); c.fillStyle = j % 2 ? '#f0c672' : '#f6ecdc';
    c.shadowColor = 'rgba(8,3,2,.80)'; c.shadowBlur = 12; c.shadowOffsetY = 1.5; c.fillText(p, x, y);
    c.shadowBlur = 2; c.shadowOffsetY = 0; c.fillText(p, x, y); x += ws[j]; });
}
export function caption(c, lines) {
  c.save();
  c.fillStyle = lg(c, 0, 1300, 0, 1920, [[0, 'rgba(14,8,4,0)'], [.42, 'rgba(14,8,4,.36)'], [1, 'rgba(14,8,4,.58)']]); c.fillRect(0, 1300, W, 620);
  const ys = lines.map((ln, i) => lines.length === 1 ? 1470 : (i ? 1470 : 1408));
  c.save(); c.filter = 'blur(26px)'; c.fillStyle = 'rgba(10,6,3,.5)';   // a soft dark breath behind each line: legible on light picture, invisible on dark
  lines.forEach((ln, i) => { let w = 0; ln.split('*').forEach((p, j) => { c.font = j % 2 ? 'italic 600 56px "CormorantG"' : '600 50px "CormorantG"'; w += c.measureText(p).width; });
    c.beginPath(); c.ellipse(W / 2, ys[i] - 16, w / 2 + 60, 40, 0, 0, 7); c.fill(); });
  c.restore();
  lines.forEach((ln, i) => capLine(c, ln, ys[i]));
  c.restore();
}
