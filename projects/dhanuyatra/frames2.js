// Dhanu Yatra — round 2 rebuilds: the ikat pallu (F4, F5), the held photograph (F8), the freed wrist (F9),
// Krishna's feather (F12), the festival (F14). v1 versions stay in frames_v1.js.
import { W, H, RND, mk, lg, rg, glow, shape, inside, vig, txt } from './kit.js';
import { F8 as F8v1, F6 as F6v1, crown } from './frames.js';

// ── IKAT. Everything is drawn crisp, then every 3-px weft row is shifted a little — the tie-dyed
// thread never lands exactly where it was tied, so every edge feathers sideways. Then the cloth hangs.
function ikatify(src, seed, amp = 4.2, row = 3) {
  const out = mk(src.width, src.height), o = out.getContext('2d'), r = RND(seed); let n = 0;
  for (let y = 0; y < src.height; y += row) { n = n * .55 + (r() - .5) * amp; o.drawImage(src, 0, y, src.width, row, n + (r() - .5) * amp * .7, y, src.width, row); }
  return out;
}
const CR = '#efe2c4', GD = '#e3b347', BK = '#170709', MR = '#6a1519', IND = '#1f2d6a';
function spires(g, y, h, flip) {
  g.fillStyle = BK; g.fillRect(0, y, W, h);
  for (let i = 0; i < 14; i++) { const x = i * 80 - 10;
    for (let k = 0; k < 6; k++) { const w = 60 - k * 10, yy = flip ? y + 8 + k * 12 : y + h - 8 - (k + 1) * 12; g.fillStyle = k === 5 ? GD : CR; g.fillRect(x + (60 - w) / 2, yy, w, 12); } }
  g.fillStyle = GD; for (let x = 0; x < W; x += 20) g.fillRect(x, flip ? y + h - 10 : y + 4, 10, 6);
}
function diyaMotif(g, x, y, s, lit) {
  g.fillStyle = CR; g.beginPath(); g.moveTo(x - 34 * s, y); g.quadraticCurveTo(x, y + 30 * s, x + 34 * s, y); g.closePath(); g.fill();
  g.fillRect(x - 10 * s, y + 14 * s, 20 * s, 14 * s);
  if (lit) { g.fillStyle = GD; g.beginPath(); g.moveTo(x, y - 46 * s); g.quadraticCurveTo(x + 14 * s, y - 14 * s, x, y - 4 * s); g.quadraticCurveTo(x - 14 * s, y - 14 * s, x, y - 46 * s); g.fill(); }
}
function bowMotif(g, x, y, s, str = 1) {
  g.strokeStyle = GD; g.lineWidth = 12 * s; g.lineCap = 'round'; g.beginPath(); g.moveTo(x - 200 * s, y + 30 * s); g.quadraticCurveTo(x, y - 90 * s, x + 200 * s, y + 30 * s); g.stroke();
  g.strokeStyle = CR; g.lineWidth = 3 * s; g.beginPath(); g.moveTo(x - 200 * s, y + 30 * s); g.lineTo(x - 200 * s + 400 * s * str, y + 30 * s); g.stroke();
  g.fillStyle = '#9a2a20'; g.fillRect(x - 16 * s, y - 52 * s, 32 * s, 34 * s);
}
function house(g, x, y, s, col = CR) {
  g.fillStyle = col; g.beginPath(); g.moveTo(x - 50 * s, y); g.lineTo(x, y - 42 * s); g.lineTo(x + 50 * s, y); g.closePath(); g.fill();
  g.fillRect(x - 40 * s, y, 80 * s, 50 * s); g.fillStyle = BK; g.fillRect(x - 10 * s, y + 18 * s, 20 * s, 32 * s);
}
function templeMotif(g, x, y, s) {
  g.fillStyle = GD; for (let k = 0; k < 9; k++) { const w = (110 - k * 11) * s; g.fillRect(x - w / 2, y - k * 18 * s, w, 16 * s); }
  g.beginPath(); g.arc(x, y - 172 * s, 14 * s, 0, 7); g.fill(); g.fillRect(x - 2 * s, y - 220 * s, 4 * s, 40 * s);
  g.fillStyle = '#b8321f'; g.beginPath(); g.moveTo(x + 2 * s, y - 220 * s); g.lineTo(x + 34 * s, y - 210 * s); g.lineTo(x + 2 * s, y - 198 * s); g.fill();
}
function nameLayer(s, size, col) { const T = mk(), t = T.getContext('2d'); t.font = `600 ${size}px "Odia"`; t.textAlign = 'center'; t.fillStyle = col; t.fillText(s, 540, size * 1.02); return T; }
function cow(g, x, y, s, dir = 1) {
  g.save(); g.translate(x, y); g.scale(dir * s, s); g.fillStyle = CR;
  g.fillRect(-40, -26, 76, 30); g.fillRect(30, -40, 26, 22); g.fillRect(50, -48, 6, 10); g.fillRect(36, -48, 6, 10);
  for (const lx of [-36, -22, 18, 30]) g.fillRect(lx, 2, 7, 24); g.fillRect(-48, -24, 8, 22); g.restore();
}
function mango(g, x, y, s) { g.fillStyle = '#4e7a3a'; g.beginPath(); g.ellipse(x, y - 60 * s, 54 * s, 46 * s, 0, 0, 7); g.fill(); g.fillStyle = CR; g.fillRect(x - 6 * s, y - 20 * s, 12 * s, 40 * s);
  g.fillStyle = GD; for (const [dx, dy] of [[-20, -50], [16, -66], [4, -40]]) { g.beginPath(); g.ellipse(x + dx * s, y + dy * s, 7 * s, 10 * s, .3, 0, 7); g.fill(); } }

// the cloth hangs: vertical folds sag the columns and shade them
function hang(c, src, o = {}) {
  const amp = o.amp ?? 16;
  for (let x = 0; x < W; x += 4) { const ph = x / 150 + (o.ph || 0), dy = Math.sin(ph) * amp + Math.sin(ph * 2.3) * amp * .3;
    c.drawImage(src, x, 0, 4, H, x, dy, 4, H); }
  for (let x = 0; x < W; x += 4) { const ph = x / 150 + (o.ph || 0), sl = Math.cos(ph) + Math.cos(ph * 2.3) * .7;
    c.fillStyle = sl > 0 ? `rgba(255,236,200,${sl * .07})` : `rgba(10,2,2,${-sl * .22})`; c.fillRect(x, 0, 4, H); }
  // the weave: fine weft lines, a warp glint
  c.save(); c.globalAlpha = .14; c.fillStyle = '#000'; for (let y = 0; y < H; y += 3) c.fillRect(0, y, W, 1); c.globalAlpha = .05; c.fillStyle = '#fff'; for (let x = 0; x < W; x += 3) c.fillRect(x, 0, 1, H); c.restore();
  c.fillStyle = rg(c, 640, 620, 100, 1300, [[0, 'rgba(255,220,160,.10)'], [1, 'rgba(0,0,0,.45)']]); c.fillRect(0, 0, W, H);
}

// F4 · 12.7–17.4 · ଧନୁଯାତ୍ରା, eleven days, the town becomes Mathura. o.lamps 0..11, o.name 0..1 (the shuttle's pass)
export function F4(c, o = {}) {
  const lamps = o.lamps ?? 11, nm = o.name ?? .62, bw = o.bow ?? 1;
  const A = mk(), g = A.getContext('2d');
  g.fillStyle = MR; g.fillRect(0, 0, W, H);
  spires(g, 150, 110, false);
  // the woven bow and the festival's name — Dhanu Yatra
  bowMotif(g, 540, 380, 1, bw);
  g.drawImage(nameLayer('ଧନୁଯାତ୍ରା', 64, CR), 0, 400 - 64 * .3);
  // eleven lamps, one for each day of the yatra
  for (let i = 0; i < 11; i++) diyaMotif(g, 90 + i * 90, 560, .9, i < lamps);
  // the black field with the town's name: above the shuttle it is already Mathura; below it, still Bargarh
  g.fillStyle = BK; g.fillRect(60, 620, 960, 380);
  const ys = 650 + nm * 330;
  g.save(); g.beginPath(); g.rect(60, 620, 960, ys - 620); g.clip(); g.drawImage(nameLayer('ମଥୁରା', 200, GD), 0, 650 - 200 * .3); g.restore();
  g.save(); g.beginPath(); g.rect(60, ys, 960, 1000 - ys); g.clip(); g.drawImage(nameLayer('ବରଗଡ଼', 200, CR), 0, 650 - 200 * .3); g.restore();
  // the town itself: houses, and the temple at its heart
  for (let i = 0; i < 9; i++) if (i !== 4) house(g, 80 + i * 115, 1110, .9, i % 2 ? CR : GD);
  templeMotif(g, 540, 1150, .9);
  spires(g, 1210, 110, true);
  for (let y = 1400; y < H; y += 90) for (let x = 40; x < W; x += 120) { g.fillStyle = CR; g.beginPath(); g.arc(x + (y / 90 % 2) * 60, y, 7, 0, 7); g.fill(); }
  const B = ikatify(A, 5);
  hang(c, B, { amp: 14, ph: o.ph || 0 });
  // the shuttle on its pass, the cream weft thread trailing behind it
  if (nm > 0 && nm < 1) { const sx = 160 + nm * 700;
    c.strokeStyle = 'rgba(240,226,196,.9)'; c.lineWidth = 2.5; c.beginPath(); c.moveTo(40, ys); c.lineTo(sx, ys); c.stroke();
    shape(c, k => { k.moveTo(sx - 90, ys); k.quadraticCurveTo(sx, ys - 26, sx + 90, ys); k.quadraticCurveTo(sx, ys + 26, sx - 90, ys); k.closePath(); }, lg(c, 0, ys - 26, 0, ys + 26, [[0, '#e0b06a'], [1, '#6a4218']]));
    shape(c, k => k.ellipse(sx, ys, 30, 7, 0, 0, 7), '#3a2410'); }
  vig(c, .35);
}

// F5 · 17.8–21.4 · the Jira becomes the Yamuna (indigo dye running down the grey river), Amapali becomes Gopapura
export function F5(c, o = {}) {
  const dye = o.dye ?? .55, cows = o.cows ?? 1, gp = o.gopa ?? 1;
  const A = mk(), g = A.getContext('2d');
  g.fillStyle = MR; g.fillRect(0, 0, W, H);
  spires(g, 150, 110, false);
  g.fillStyle = BK; g.fillRect(40, 300, 1000, 910);
  // the river, a woven S down the left of the field: grey Jira above the dye front, indigo Yamuna below
  const rv = y => 300 + Math.sin((y - 300) / 910 * Math.PI * 1.3) * 130 + (y - 300) * .05;
  const front = 300 + dye * 910;
  for (let y = 300; y < 1210; y += 3) { const x = rv(y), w = 200;
    g.fillStyle = y > front + 36 ? '#8d8880' : y > front ? '#4a5490' : IND; g.fillRect(x - w / 2, y, w, 3); }
  for (const y of [760, 1000]) if (y < front - 30) { const x = rv(y) - 10; g.fillStyle = CR;
    g.beginPath(); g.ellipse(x, y, 36, 13, 0, 0, 7); g.fill(); g.beginPath(); g.moveTo(x + 32, y); g.lineTo(x + 56, y - 14); g.lineTo(x + 56, y + 14); g.fill(); g.fillStyle = IND; g.fillRect(x - 22, y - 3, 6, 6); }
    // the Jira's name is carried away downstream ahead of the dye; Yamuna is woven where the indigo has reached
  { g.save(); g.beginPath(); g.rect(0, front, W, H); g.clip(); g.drawImage(nameLayer('ଜିରା', 90, '#2a2622'), rv(560) - 540, 500 - 90 * .3); g.restore(); }
  { g.save(); g.beginPath(); g.rect(0, 0, W, Math.min(front, 1210)); g.clip(); g.drawImage(nameLayer('ଯମୁନା', 96, '#c8d6f6'), rv(560) - 540, 500 - 96 * .3); g.restore(); }
  // the village on the right: its name, mango trees, houses — then the cattle walk in and it is Gopapura
  g.drawImage(nameLayer('ଆମ୍ବପାଲି', 46, 'rgba(239,226,196,.85)'), 290, 330 - 46 * .3);
  for (let i = 0; i < 3; i++) mango(g, 700 + i * 115, 560, .95);
  for (let i = 0; i < 3; i++) house(g, 700 + i * 115, 650, .9, i % 2 ? GD : CR);
  g.save(); g.beginPath(); g.rect(560, 700, 480, 200); g.clip();
  for (let i = 0; i < 4; i++) cow(g, 650 + i * 100 + (1 - cows) * 460, 800 + (i % 2) * 16, .85, -1); g.restore();
  g.save(); g.beginPath(); g.rect(0, 1080 - gp * 140, W, 140); g.clip(); g.drawImage(nameLayer('ଗୋପପୁର', 80, GD), 290, 960 - 80 * .3); g.restore();
  spires(g, 1210, 110, true);
  hang(c, ikatify(A, 8), { amp: 14, ph: (o.ph || 0) + 1.4 });
  vig(c, .35);
}

// F8 · 1948 · the photograph, held in an old man's hands (the hand the camera follows down into F9)
export function F8(c) { F8v1(c); }

// F9 · the wound of British rule was still fresh — linocut: freedom has come, the shackle has broken,
// but the wrist is still raw where the iron was.
export function F9(c) {
  c.fillStyle = '#efe6d2'; c.fillRect(0, 0, W, H);
  c.fillStyle = '#141010'; c.fillRect(40, 190, 1000, H);
  const r = RND(7); c.strokeStyle = '#efe6d2'; c.lineCap = 'round';
  for (let i = 0; i < 220; i++) { const x = 40 + r() * 1000, y = 190 + r() * 1300; c.globalAlpha = .35; c.lineWidth = 2; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 14, y - 4, x + 22 + r() * 16, y + (r() - .5) * 6); c.stroke(); }
  c.globalAlpha = 1;
  // rays carved behind the open hand
  c.lineWidth = 3; for (let i = 0; i < 26; i++) { const a = -Math.PI / 2 + (i - 12.5) * .085; c.beginPath(); c.moveTo(540 + Math.cos(a) * 330, 600 + Math.sin(a) * 330); c.lineTo(540 + Math.cos(a) * 560, 600 + Math.sin(a) * 560); c.stroke(); }
  // the forearm and the open hand, palm out, fingers raised
  const hand = k => {
    k.moveTo(470, 1500); k.bezierCurveTo(470, 1200, 478, 1000, 482, 880);      // forearm, left edge, up to the wrist
    k.bezierCurveTo(470, 820, 420, 780, 372, 700);                              // base of the thumb
    k.quadraticCurveTo(350, 664, 372, 650); k.quadraticCurveTo(396, 640, 418, 676); k.lineTo(448, 720); // thumb tip and back
    k.lineTo(448, 560); k.quadraticCurveTo(452, 470, 476, 468); k.quadraticCurveTo(500, 468, 500, 560);   // index
    k.lineTo(504, 520); k.quadraticCurveTo(508, 438, 532, 436); k.quadraticCurveTo(556, 438, 556, 520);   // middle
    k.lineTo(560, 540); k.quadraticCurveTo(566, 462, 588, 462); k.quadraticCurveTo(610, 466, 608, 556);   // ring
    k.lineTo(612, 600); k.quadraticCurveTo(620, 524, 640, 528); k.quadraticCurveTo(660, 534, 652, 610);   // little
    k.bezierCurveTo(646, 700, 620, 800, 604, 880);                              // palm edge to the wrist
    k.bezierCurveTo(608, 1000, 616, 1200, 620, 1500); k.closePath(); };
  shape(c, hand, '#efe6d2');
  // carving: the palm's lines, finger joints, the shadow side cut in hatching
  c.strokeStyle = '#141010'; c.lineWidth = 3.5;
  c.beginPath(); c.moveTo(452, 760); c.bezierCurveTo(500, 800, 540, 830, 560, 860); c.moveTo(470, 720); c.quadraticCurveTo(560, 716, 640, 690); c.moveTo(456, 690); c.quadraticCurveTo(540, 680, 630, 640); c.stroke();
  for (const [x, y] of [[474, 600], [474, 540], [530, 570], [530, 500], [586, 590], [586, 520], [636, 630], [636, 580]]) { c.beginPath(); c.moveTo(x - 14, y); c.quadraticCurveTo(x, y + 5, x + 14, y); c.stroke(); }
  inside(c, hand, () => { c.lineWidth = 2.2; for (let y = 470; y < 1500; y += 12) { c.beginPath(); c.moveTo(590 + Math.sin(y * .02) * 8, y); c.lineTo(660, y - 18); c.stroke(); } });
  // the wound: a raw vermilion band round the wrist, still wet
  // the wound: a raw, ragged band where the iron sat — dark at its torn edges, wet at the centre. Not a thread: it is broken skin.
  inside(c, hand, () => { const rr = RND(19), top = [], bot = [];
    for (let x = 430; x <= 660; x += 10) { top.push([x, 900 + (x - 545) * (x - 545) * -.0004 + (rr() - .5) * 14]); bot.push([x, 978 - (x - 545) * (x - 545) * .0004 + (rr() - .5) * 16]); }
    c.beginPath(); top.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); bot.reverse().forEach(([x, y]) => c.lineTo(x, y)); c.closePath();
    c.fillStyle = lg(c, 0, 895, 0, 985, [[0, '#5e0c08'], [.3, '#b8231a'], [.5, '#e0442e'], [.7, '#b8231a'], [1, '#5e0c08']]); c.fill();
    c.strokeStyle = 'rgba(255,210,190,.75)'; c.lineWidth = 2; c.beginPath(); c.moveTo(462, 930); c.quadraticCurveTo(545, 944, 628, 926); c.stroke();
    c.strokeStyle = 'rgba(150,30,20,.55)'; c.lineWidth = 2; for (let i = 0; i < 14; i++) { const x = 450 + rr() * 190, y = 990 + rr() * 40; c.beginPath(); c.moveTo(x, y); c.lineTo(x + 6, y + 10 + rr() * 10); c.stroke(); } });
  // the broken shackle, falling away in two halves, a length of chain
  const half = (cx, cy, a0, a1, rot) => { c.save(); c.translate(cx, cy); c.rotate(rot);
    c.lineCap = 'butt'; c.strokeStyle = '#7a746c'; c.lineWidth = 30; c.beginPath(); c.ellipse(0, 0, 104, 38, 0, a0, a1); c.stroke();
    c.strokeStyle = '#efe6d2'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, -2, 112, 44, 0, a0 + .1, a1 - .1); c.stroke();
    c.strokeStyle = '#2a2622'; c.lineWidth = 2; for (let a = a0 + .2; a < a1 - .1; a += .22) { c.beginPath(); c.moveTo(Math.cos(a) * 92, Math.sin(a) * 30); c.lineTo(Math.cos(a) * 114, Math.sin(a) * 46); c.stroke(); }
    c.fillStyle = '#7a746c'; for (const a of [a0, a1]) { c.beginPath(); c.arc(Math.cos(a) * 104, Math.sin(a) * 38, 18, 0, 7); c.fill(); }
    c.restore(); };
  half(380, 1080, Math.PI * .5, Math.PI * 1.5, .5); half(730, 1130, -Math.PI * .5, Math.PI * .5, -.6);
  for (let i = 0; i < 4; i++) { c.save(); c.translate(296 - i * 52, 1150 + i * 44); c.rotate(.7 + (i % 2) * 1.2);
    c.strokeStyle = '#7a746c'; c.lineWidth = 12; c.beginPath(); c.ellipse(0, 0, 28, 14, 0, 0, 7); c.stroke();
    c.strokeStyle = '#efe6d2'; c.lineWidth = 2; c.beginPath(); c.ellipse(0, -2, 28, 14, 0, Math.PI * 1.1, Math.PI * 1.9); c.stroke(); c.restore(); }
  inside(c, hand, () => { c.fillStyle = lg(c, 0, 1180, 0, 1380, [[0, 'rgba(20,16,16,0)'], [1, 'rgba(20,16,16,1)']]); c.fillRect(0, 1180, W, 740); });
  // the crack of the broken iron
  c.strokeStyle = '#efe6d2'; c.lineWidth = 3; c.beginPath(); c.moveTo(480, 1060); c.lineTo(500, 1040); c.lineTo(492, 1020); c.moveTo(640, 1080); c.lineTo(620, 1060); c.lineTo(630, 1040); c.stroke();
}

// F12 · in Krishna — the dream of a free India. The feather stands in a child's golden mukuta; its eye holds the colours and the wheel.
export function F12(c) {
  c.fillStyle = rg(c, 540, 640, 50, 1200, [[0, '#0f3a3a'], [.5, '#071c22'], [1, '#02080a']]); c.fillRect(0, 0, W, H);
  const r = RND(12); c.lineCap = 'round';
  // barbs either side of the shaft, sweeping up and out
  for (let i = 0; i < 260; i++) { const y = 1180 - i * 3.6, sd = i % 2 ? 1 : -1, len = 120 + Math.sin(Math.min(1, i / 200) * Math.PI) * 260 + r() * 40, g = r();
    c.strokeStyle = g < .55 ? `rgba(70,${150 + g * 140},${110 + g * 70},.42)` : `rgba(${180 + g * 50},${150 + g * 40},70,.36)`; c.lineWidth = 1 + r() * 1.4;
    c.beginPath(); c.moveTo(540, y); c.quadraticCurveTo(540 + sd * len * .5, y - len * .2, 540 + sd * len, y - len * .55); c.stroke(); }
  // the eye: copper-saffron, pearl white, green, and the navy wheel at its heart
  const E = (rx, ry, col, cy = 600) => { c.save(); c.filter = 'blur(2.5px)'; shape(c, k => { k.moveTo(540, cy - ry * 1.08);
      k.bezierCurveTo(540 + rx * 1.2, cy - ry, 540 + rx * 1.05, cy + ry * .7, 540, cy + ry); k.bezierCurveTo(540 - rx * 1.05, cy + ry * .7, 540 - rx * 1.2, cy - ry, 540, cy - ry * 1.08); k.closePath(); }, col); c.restore(); };
  // a real feather's eye: copper-bronze (saffron in this light), a thin pale-gold band, emerald, a sliver of turquoise, the navy heart
  E(270, 300, rg(c, 500, 520, 60, 300, [[0, '#e0904a'], [1, '#9a4c18']]));
  E(214, 242, 'rgba(232,214,160,.9)');
  E(196, 222, rg(c, 540, 560, 30, 222, [[0, '#3fa060'], [1, '#14603a']]));
  E(136, 156, '#2a8a8a');
  E(120, 140, rg(c, 540, 600, 10, 140, [[0, '#1c2c78'], [1, '#0a1240']]));
  // the wheel, only as fine gold hairlines in the dark heart — the feather's own structure
  c.save(); c.translate(540, 610); c.strokeStyle = 'rgba(255,224,150,.8)'; c.lineWidth = 1.4; c.beginPath(); c.arc(0, 0, 70, 0, 7); c.stroke();
  for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; c.beginPath(); c.moveTo(Math.cos(a) * 9, Math.sin(a) * 9); c.lineTo(Math.cos(a) * 68, Math.sin(a) * 68); c.stroke(); } c.restore();
  // barbs crossing in front of the eye
  { const r2 = RND(41); for (let i = 0; i < 120; i++) { const x = 300 + r2() * 480, y = 320 + r2() * 560; c.strokeStyle = `rgba(${r2() < .5 ? '140,210,170' : '230,190,110'},.22)`; c.lineWidth = 1;
    c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 30, y - 40, x + 24 + r2() * 40, y - 120); c.stroke(); } }
  glow(c, 470, 470, 340, '170,255,230', .14);
  // the shaft, down into the crown
  c.strokeStyle = 'rgba(239,228,198,.75)'; c.lineWidth = 3.5; c.beginPath(); c.moveTo(540, 1270); c.quadraticCurveTo(552, 800, 540, 280); c.stroke();
  // the child Krishna's mukuta, seen close from behind: dark curls, the gold band, the feather tucked in it
  shape(c, k => { k.moveTo(120, H); k.bezierCurveTo(140, 1330, 300, 1240, 540, 1236); k.bezierCurveTo(780, 1240, 940, 1330, 960, H); k.closePath(); }, '#0c0a12');
  for (let i = 0; i < 18; i++) { const x = 190 + i * 40; c.fillStyle = '#16121e'; c.beginPath(); c.arc(x, 1268 + Math.abs(i - 8.5) * 5, 22, 0, 7); c.fill(); }
  shape(c, k => { k.moveTo(250, 1320); k.bezierCurveTo(360, 1220, 720, 1220, 830, 1320); k.lineTo(820, 1350); k.bezierCurveTo(710, 1260, 370, 1260, 260, 1350); k.closePath(); },
    lg(c, 250, 0, 830, 0, [[0, '#6a4410'], [.5, '#ffd77a'], [1, '#6a4410']]));
  c.fillStyle = '#b8321f'; for (let i = 0; i < 9; i++) { const u = i / 8, x = 290 + u * 500, y = 1306 - Math.sin(u * Math.PI) * 52; c.beginPath(); c.arc(x, y, 7, 0, 7); c.fill(); }
  c.save(); c.translate(560, 1190); c.rotate(-.42);
  shape(c, k => k.rect(-330, -12, 660, 24), lg(c, 0, -12, 0, 12, [[0, '#f0cf86'], [1, '#8a5a22']]));
  for (const x of [-290, 230, 290]) shape(c, k => k.rect(x, -13, 12, 26), '#d4a030');
  c.fillStyle = '#3a2010'; for (let i = 0; i < 6; i++) { c.beginPath(); c.arc(-120 + i * 40, 0, 4.5, 0, 7); c.fill(); }
  c.strokeStyle = '#b8321f'; c.lineWidth = 3; c.beginPath(); c.moveTo(300, 12); c.quadraticCurveTo(310, 60, 296, 100); c.moveTo(306, 12); c.quadraticCurveTo(322, 56, 318, 96); c.stroke();
  c.restore();
  vig(c, .5);
}

// F14 · a festival of freedom — from inside the crowd: raised hands, abir in the air, the stage, the sky breaking open
export function F14(c) {
  c.fillStyle = lg(c, 0, 0, 0, H, [[0, '#050713'], [.5, '#120c1a'], [1, '#1a0c06']]); c.fillRect(0, 0, W, H);
  const burst = (x, y, R, col, n, seed) => { const r = RND(seed); c.save(); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + r() * .05, l = R * (.75 + r() * .25);
      c.strokeStyle = `rgba(${col},${.45 + r() * .4})`; c.lineWidth = 2; c.beginPath(); c.moveTo(x + Math.cos(a) * l * .2, y + Math.sin(a) * l * .2);
      c.quadraticCurveTo(x + Math.cos(a) * l * .7, y + Math.sin(a) * l * .7, x + Math.cos(a) * l, y + Math.sin(a) * l + l * .18); c.stroke(); }
    c.restore(); glow(c, x, y, R * 1.1, col, .22); };
  burst(270, 430, 220, '255,160,60', 64, 1); burst(790, 380, 250, '250,245,235', 72, 2); burst(540, 640, 170, '90,200,110', 56, 3);
  // rooftops of the town and strings of bulbs
  c.fillStyle = '#07050a'; c.beginPath(); c.moveTo(0, 930); for (let x = 0; x <= W; x += 60) c.lineTo(x, 900 + (x / 60 % 3) * 22); c.lineTo(W, 1000); c.lineTo(0, 1000); c.fill();
  c.fillStyle = '#ffd98a'; for (let s = 0; s < 3; s++) for (let x = 0; x < W; x += 16) c.fillRect(x, 930 + s * 26 + Math.sin(x / W * Math.PI) * 40, 3, 3);
  // the great open-air stage, lit — the crown lying on its floor
  glow(c, 540, 1040, 420, '255,210,140', .34);
  shape(c, k => { k.moveTo(300, 1010); k.lineTo(780, 1010); k.lineTo(820, 1070); k.lineTo(260, 1070); k.closePath(); }, '#e2b86c');
  c.save(); c.translate(600, 1006); c.rotate(1.3); crown(c, 0, 0, .16, '#8a5a1a'); c.restore();
  // abir thrown into the air — saffron and green clouds over the crowd
  c.save(); c.filter = 'blur(26px)'; c.globalCompositeOperation = 'lighter';
  for (const [x, y, rr, col] of [[220, 1110, 170, '230,120,40,.42'], [850, 1090, 190, '60,170,90,.38'], [540, 1160, 140, '240,230,210,.22']]) { c.fillStyle = `rgba(${col})`; c.beginPath(); c.arc(x, y, rr, 0, 7); c.fill(); }
  c.restore();
  // the crowd from within: heads and raised arms, rim-lit by the stage
  const r = RND(30);
  for (let row = 0; row < 3; row++) for (let i = 0; i < 8 - row; i++) {
    const x = 40 + i * (1000 / (7 - row)) + (r() - .5) * 50, y = 1210 + row * 110, s = 1 + row * .45;
    c.save(); c.translate(x, y); c.scale(s, s); c.fillStyle = '#0d0806';
    c.beginPath(); c.ellipse(0, -60, 30, 36, 0, 0, 7); c.fill();
    c.beginPath(); c.moveTo(-70, 60); c.quadraticCurveTo(-64, -10, -26, -22); c.lineTo(26, -22); c.quadraticCurveTo(64, -10, 70, 60); c.fill();
    if (r() < .6) { const sd = r() < .5 ? -1 : 1; c.lineWidth = 16; c.lineCap = 'round'; c.strokeStyle = '#0d0806'; c.beginPath(); c.moveTo(sd * 34, -14); c.quadraticCurveTo(sd * 60, -90, sd * 50 + (r() - .5) * 30, -170); c.stroke();
      c.beginPath(); c.arc(sd * 50, -176, 12, 0, 7); c.fill(); }
    c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(255,200,130,.45)'; c.lineWidth = 2.5; c.beginPath(); c.arc(0, -60, 31, Math.PI * 1.15, Math.PI * 1.85); c.stroke();
    c.restore(); }
  vig(c, .4);
}

// F6 v3 · the summons — and the Chief Minister is told by his car: the white Ambassador with the red beacon
export function F6(c) {
  F6v1(c);
  // the official car at the kerb, its red beacon turning
  c.save(); c.translate(860, 1400);
  shape(c, k => { k.moveTo(-40, 0); k.lineTo(-40, -70); k.quadraticCurveTo(-30, -96, 0, -100); k.lineTo(40, -150); k.quadraticCurveTo(120, -170, 200, -150);
    k.lineTo(250, -100); k.lineTo(300, -96); k.lineTo(320, 0); k.closePath(); }, lg(c, 0, -170, 0, 0, [[0, '#f4eee2'], [1, '#8a8478']]));
  shape(c, k => { k.moveTo(60, -140); k.quadraticCurveTo(120, -158, 186, -142); k.lineTo(222, -104); k.lineTo(52, -104); k.closePath(); }, '#2a2a30');
  for (const wx of [20, 240]) { shape(c, k => k.arc(wx, 0, 34, 0, 7), '#141010'); shape(c, k => k.arc(wx, 0, 14, 0, 7), '#8a8478'); }
  shape(c, k => k.rect(108, -178, 26, 16), '#d02818'); glow(c, 121, -172, 160, '255,40,20', .55);
  c.restore();
}

