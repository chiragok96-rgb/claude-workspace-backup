// Dhanu Yatra — the storyboard frames. One function per held moment.
import { W, H, clamp, lerp, RND, mk, lg, rg, glow, shape, inside, grain, vig, flame, txt, man, backHead, feather } from './kit.js';

// ────────── shared pieces ──────────
// Kansa's crown: a tall mukuta of three tiers with spires and a fan of points behind
export function crown(c, x, y, s, fill, line) {
  c.save(); c.translate(x, y); c.scale(s, s);
  const fan = k => { for (let i = 0; i <= 12; i++) { const a = Math.PI * (1.08 + i * .07), r0 = 70, r1 = i % 2 ? 150 : 190;
      const a2 = a + .035; if (!i) k.moveTo(Math.cos(a) * r0, -40 + Math.sin(a) * r0); k.lineTo(Math.cos(a2) * r1, -40 + Math.sin(a2) * r1); k.lineTo(Math.cos(a2 + .035) * r0, -40 + Math.sin(a2 + .035) * r0); } k.closePath(); };
  shape(c, fan, fill);
  const body = k => { k.moveTo(-82, 0); k.lineTo(-74, -60); k.lineTo(-56, -64); k.lineTo(-50, -120); k.lineTo(-30, -124); k.lineTo(-22, -190);
    k.lineTo(0, -250); k.lineTo(22, -190); k.lineTo(30, -124); k.lineTo(50, -120); k.lineTo(56, -64); k.lineTo(74, -60); k.lineTo(82, 0); k.closePath(); };
  shape(c, body, fill, line ? { stroke: line, lw: 2.5 } : {});
  if (line) { c.strokeStyle = line; c.lineWidth = 2.2; c.beginPath(); c.moveTo(-74, -60); c.lineTo(74, -60); c.moveTo(-50, -120); c.lineTo(50, -120); c.stroke();
    for (let i = -3; i <= 3; i++) { c.beginPath(); c.arc(i * 20, -30, 6, 0, 7); c.stroke(); } }
  c.restore();
}
// the durbar of Kansa at night: a cusped gold arch, the throne, the king seated in shadow
export function stamp(c, x, y) {
  c.save(); c.translate(x, y); c.scale(1, .5);
  c.fillStyle = 'rgba(176,24,18,.9)'; c.strokeStyle = 'rgba(176,24,18,.95)'; c.lineWidth = 3;
  c.beginPath(); c.roundRect(-82, -40, 164, 80, 10); c.stroke(); c.beginPath(); c.roundRect(-76, -34, 152, 68, 8); c.stroke();
  crown(c, 0, -6, .085, 'rgba(176,24,18,.95)');
  c.font = '600 30px "Odia"'; c.textAlign = 'center'; c.fillText('ଜୋରିମାନା', 0, 28); c.restore();
}
export function durbar(c, look, o = {}) {
  c.fillStyle = lg(c, 0, 0, 0, H, [[0, '#0b0403'], [.5, '#1c0a06'], [1, '#070302']]); c.fillRect(0, 0, W, H);
  const B = mk(), b = B.getContext('2d');
  // the arch — five cusps, lit gold from the torches
  const arch = k => { k.moveTo(170, 1180); k.lineTo(170, 560); for (let i = 0; i < 5; i++) { const a0 = Math.PI + i * Math.PI / 5, a1 = a0 + Math.PI / 5;
      const cx = 540 + Math.cos((a0 + a1) / 2) * 370, cy = 560 + Math.sin((a0 + a1) / 2) * 370; k.quadraticCurveTo(cx + Math.cos((a0 + a1) / 2) * 60, cy + Math.sin((a0 + a1) / 2) * 60, 540 + Math.cos(a1) * 370, 560 + Math.sin(a1) * 370); }
    k.lineTo(910, 1180); k.closePath(); };
  b.fillStyle = '#5a1712'; b.beginPath(); arch(b); b.fill();
  inside(b, arch, () => { b.fillStyle = rg(b, 540, 760, 40, 520, [[0, 'rgba(150,40,24,.9)'], [1, 'rgba(30,6,4,1)']]); b.fillRect(0, 0, W, H);
    b.strokeStyle = 'rgba(240,190,90,.16)'; b.lineWidth = 2; for (let i = 0; i < 18; i++) { b.beginPath(); b.moveTo(170 + i * 44, 200); b.lineTo(170 + i * 44, 1200); b.stroke(); } });
  b.strokeStyle = '#d9a646'; b.lineWidth = 16; b.beginPath(); arch(b); b.stroke(); b.strokeStyle = '#7a4e17'; b.lineWidth = 4; b.stroke();
  // the throne back
  shape(b, k => { k.moveTo(370, 1140); k.lineTo(370, 640); k.quadraticCurveTo(540, 520, 710, 640); k.lineTo(710, 1140); k.closePath(); }, lg(b, 370, 0, 710, 0, [[0, '#6e4313'], [.5, '#e9bd5c'], [1, '#6e4313']]));
  // the king, seated: a dark mass, the crown catching the light
  shape(b, k => { k.moveTo(410, 1140); k.bezierCurveTo(400, 960, 400, 860, 430, 800); k.quadraticCurveTo(480, 770, 500, 760); k.lineTo(500, 720);
    k.bezierCurveTo(490, 650, 590, 650, 580, 720); k.lineTo(580, 760); k.quadraticCurveTo(600, 770, 650, 800); k.bezierCurveTo(680, 860, 680, 960, 670, 1140); k.closePath(); }, '#150806');
  crown(b, 540, 680, .42, lg(b, 500, 0, 580, 0, [[0, '#8a5a1a'], [.5, '#ffd77a'], [1, '#8a5a1a']]), '#4a2c0c');
  b.fillStyle = 'rgba(255,205,110,.85)'; for (let i = 0; i < 9; i++) { b.beginPath(); b.arc(500 + i * 10, 800 + Math.sin(i / 8 * Math.PI) * 26, 3.4, 0, 7); b.fill(); }
  if (o.eyes) { b.fillStyle = `rgba(255,210,120,${o.eyes})`; for (const ex of [527, 553]) { b.beginPath(); b.ellipse(ex, 702, 7, 3, 0, 0, 7); b.fill(); } }
  // the sword across his knees
  b.strokeStyle = '#d8d2c4'; b.lineWidth = 6; b.beginPath(); b.moveTo(420, 1010); b.lineTo(690, 960); b.stroke();
  // steps
  for (let i = 0; i < 4; i++) shape(b, k => k.rect(300 - i * 40, 1140 + i * 36, 480 + i * 80, 36), i % 2 ? '#3a1a10' : '#4a2414');
  c.save(); c.filter = 'blur(5px)'; c.drawImage(B, 0, 0); c.restore();
  // the torches, either side
  for (const [tx, sd] of [[120, 3], [960, 5]]) { c.fillStyle = '#2b1a10'; c.fillRect(tx - 7, 620, 14, 500); flame(c, tx, 620, 90 * (1 + .09 * Math.sin((o.t || 0) * 13 + sd) + .05 * Math.sin((o.t || 0) * 29 + sd * 2)), sd + Math.floor((o.t || 0) * 9) % 3); }
  // the floor and its red carpet running to the throne
  c.fillStyle = lg(c, 0, 1240, 0, H, [[0, '#1d0d07'], [1, '#090403']]); c.fillRect(0, 1270, W, 650);
  shape(c, k => { k.moveTo(400, 1270); k.lineTo(680, 1270); k.lineTo(1000, H); k.lineTo(80, H); k.closePath(); }, lg(c, 0, 1270, 0, H, [[0, '#5e1610'], [1, '#2a0806']]));
  // the minister, hands joined — or turned round, looking over his shoulder
  man(c, 300, 1300, 1.0, { pose: look ? 'look' : 'namaskar', turn: o.turn, kurta: '#efe6d4', jacket: '#3d3a3e', hair: '#bdb3a6', brow: '#8a8076', glasses: true, lit: '255,200,140' });
  glow(c, 960, 620, 700, '255,150,60', .10);
  // the summons — a red scroll, and the clerk's brass seal just lifting off it
  const sx = 720, sy = 1150;
  shape(c, k => k.rect(sx - 40, sy + 40, 260, 150), lg(c, 0, sy, 0, sy + 190, [[0, '#3a2112'], [1, '#160b06']]));
  shape(c, k => { k.moveTo(sx - 60, sy + 40); k.lineTo(sx + 240, sy + 40); k.lineTo(sx + 230, sy - 10); k.lineTo(sx - 50, sy - 10); k.closePath(); }, '#e4d3b0');
  shape(c, k => { k.ellipse(sx - 56, sy + 15, 14, 28, 0, 0, 7); k.ellipse(sx + 236, sy + 15, 14, 28, 0, 0, 7); }, '#b23a22');
  if (!look) {
    if (o.imprint !== false) stamp(c, sx + 168, sy + 14);
    c.save(); c.translate(0, o.sealY || 0);
    // the seal and the clerk's arm in a red sleeve, entering from the right
    shape(c, k => { k.moveTo(W + 20, 860); k.quadraticCurveTo(980, 900, 900, 960); k.lineTo(930, 1010); k.quadraticCurveTo(1010, 960, W + 20, 960); k.closePath(); }, lg(c, 900, 0, W, 0, [[0, '#c0472c'], [1, '#5a160c']]));
    shape(c, k => { k.ellipse(890, 980, 34, 40, 0, 0, 7); }, '#a8714a');
    shape(c, k => { k.rect(866, 940, 44, 150); }, lg(c, 866, 0, 910, 0, [[0, '#7a5216'], [.5, '#f2c96a'], [1, '#7a5216']]));
    shape(c, k => { k.ellipse(888, 1090, 84, 24, 0, 0, 7); }, '#c9963c'); shape(c, k => { k.rect(804, 1066, 168, 24); }, '#a87828');
    c.restore();
    if (o.imprint !== false) glow(c, sx + 168, sy + 10, 120, '255,90,40', .35);
  } else stamp(c, sx + 168, sy + 14);
  vig(c, .65);
}

// ────────── 1 · 0.0–3.3 · the hook — a minister, fined in Kansa's court ──────────
export function F1(c) { durbar(c, false); }

// ────────── 2 · 3.8–5.5 · seventy lakh gold mohurs ──────────
export function coin(c, x, y, r, tilt, seed) {
  const ry = r * tilt, th = r * .09;
  shape(c, k => k.ellipse(x, y + th, r, ry, 0, 0, 7), '#6b4512');
  shape(c, k => { k.rect(x - r, y, 2 * r, th); }, lg(c, x - r, 0, x + r, 0, [[0, '#5c3a0e'], [.5, '#c79438'], [1, '#5c3a0e']]));
  shape(c, k => k.ellipse(x, y, r, ry, 0, 0, 7), lg(c, x - r, y - ry, x + r, y + ry, [[0, '#fff0b8'], [.35, '#e7b84f'], [.7, '#a8761f'], [1, '#e0b04a']]));
  c.save(); c.translate(x, y); c.scale(1, tilt);
  c.strokeStyle = 'rgba(110,70,16,.75)'; c.lineWidth = 2; c.beginPath(); c.arc(0, 0, r * .84, 0, 7); c.stroke();
  c.fillStyle = 'rgba(120,76,18,.8)'; for (let i = 0; i < 40; i++) { const a = i / 40 * Math.PI * 2; c.beginPath(); c.arc(Math.cos(a) * r * .92, Math.sin(a) * r * .92, r * .025, 0, 7); c.fill(); }
  crown(c, 0, r * .34, r / 380, 'rgba(140,90,22,.55)', 'rgba(255,240,190,.5)');
  c.restore();
}
export function F2(c) {
  c.fillStyle = rg(c, 540, 760, 60, 1100, [[0, '#2a0d0a'], [1, '#060202']]); c.fillRect(0, 0, W, H);
  // seven towers of coin — seventy lakh, counted in sevens
  const r = RND(3);
  for (let t = 0; t < 7; t++) { const x = 110 + t * 143, base = 1330 - (t % 2) * 26, n = 14 + Math.round(Math.sin(t * 1.7) * 4 + t * .6), rr = 60;
    for (let i = 0; i < n; i++) coin(c, x + (r() - .5) * 5, base - i * 13, rr, .3, t * 10 + i); }
  // falling coins, catching the light
  [[300, 660, 92, .62], [720, 600, 120, .85], [520, 900, 78, .4], [880, 860, 70, .55], [170, 930, 60, .25]].forEach(([x, y, rr, tl], i) => coin(c, x, y, rr, tl, i));
  glow(c, 720, 600, 260, '255,200,100', .22);
  // the count, in Odia numerals, inside a silver filigree ring (Cuttack tarakasi)
  c.save(); c.translate(540, 352); c.scale(1, .42);
  c.strokeStyle = 'rgba(225,228,232,.85)'; c.lineWidth = 2;
  for (let i = 0; i < 28; i++) { const a = i / 28 * Math.PI * 2; c.save(); c.rotate(a); c.beginPath(); c.moveTo(300, 0); c.bezierCurveTo(318, -14, 330, 6, 316, 12); c.bezierCurveTo(306, 16, 300, 6, 306, 2); c.stroke(); c.restore(); }
  c.restore();
  txt(c, '୭୦,୦୦,୦୦୦', 540, 380, '600 118px "Odia"', '#f0c672', { sp: '4px', blur: 24, sh: 'rgba(255,170,60,.45)' });
  txt(c, 'ସୁନା ମୋହର', 540, 452, '600 46px "Odia"', 'rgba(240,226,200,.82)', { sp: '6px' });
  vig(c, .5);
}

// ────────── 3 · 5.9–12.3 · Maharaja Kansa — no one may say Krishna's name ──────────
// Kansa in Dhokra brass (the lost-wax casting of western Odisha): every surface built of wound wax thread
function threads(c, p, gap = 7, ang = 0, seed = 1) {
  inside(c, p, () => { const r = RND(seed); c.save(); c.rotate(ang);
    for (let y = -2200; y < 2200; y += gap) { c.strokeStyle = 'rgba(70,40,10,.42)'; c.lineWidth = 1.6; c.beginPath();
      for (let x = -1600; x < 1600; x += 40) c.lineTo(x, y + Math.sin(x * .012 + y * .01) * 3 + (r() - .5) * 1.2); c.stroke();
      c.strokeStyle = 'rgba(255,235,170,.20)'; c.lineWidth = 1; c.beginPath(); for (let x = -1600; x < 1600; x += 40) c.lineTo(x, y - 2 + Math.sin(x * .012 + y * .01) * 3); c.stroke(); }
    c.restore(); });
}
function spiral(c, x, y, r, turns = 3, col = 'rgba(70,40,10,.8)', lw = 3) {
  c.strokeStyle = col; c.lineWidth = lw; c.beginPath();
  for (let a = 0; a < turns * Math.PI * 2; a += .15) { const rr = r * a / (turns * Math.PI * 2); c.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } c.stroke();
}
const BRASS = (c, x0, x1) => lg(c, x0, 0, x1, 0, [[0, '#5b3a12'], [.3, '#c48d34'], [.48, '#f3cf7c'], [.66, '#b98030'], [1, '#4a2e0c']]);
export function kansaBrass(c, cx, cy, s, o = {}) {
  c.save(); c.translate(cx, cy); c.scale(s, s);
  // shoulders and chest
  const chest = k => { k.moveTo(-330, 1300); k.bezierCurveTo(-330, 480, -260, 360, -110, 330); k.lineTo(110, 330); k.bezierCurveTo(260, 360, 330, 480, 330, 1300); k.closePath(); };
  shape(c, chest, BRASS(c, -330, 330)); threads(c, chest, 8, .05, 2);
  // necklaces of thread rope
  for (let i = 0; i < 3; i++) { c.strokeStyle = i % 2 ? '#f0c86e' : '#7a4e16'; c.lineWidth = 9; c.beginPath(); c.moveTo(-170 + i * 10, 350); c.quadraticCurveTo(0, 520 + i * 46, 170 - i * 10, 350); c.stroke(); }
  for (let i = 0; i < 7; i++) spiral(c, -120 + i * 40, 470 + Math.sin(i / 6 * Math.PI) * 60, 15, 2.4, '#6a4010', 2.4);
  // neck
  const neck = k => { k.moveTo(-70, 340); k.lineTo(-64, 210); k.lineTo(64, 210); k.lineTo(70, 340); k.closePath(); };
  shape(c, neck, BRASS(c, -70, 70)); threads(c, neck, 7, 0, 3);
  // the face — broad, stern, eyes turned to the feather
  const face = k => { k.moveTo(0, -190); k.bezierCurveTo(130, -190, 150, -40, 140, 60); k.bezierCurveTo(130, 170, 70, 250, 0, 256); k.bezierCurveTo(-70, 250, -130, 170, -140, 60); k.bezierCurveTo(-150, -40, -130, -190, 0, -190); k.closePath(); };
  shape(c, face, BRASS(c, -150, 150)); threads(c, face, 6.5, -.02, 4);
  // ears and their great ring earrings
  for (const sd of [-1, 1]) { shape(c, k => k.ellipse(sd * 150, 40, 22, 52, 0, 0, 7), BRASS(c, sd * 170, sd * 130)); spiral(c, sd * 158, 120, 34, 3, '#e9c26a', 4); }
  // brows, eyes (looking to his left — toward the feather), the long nose, the moustache
  for (const sd of [-1, 1]) {
    c.strokeStyle = '#5a360c'; c.lineWidth = 11; c.lineCap = 'round'; c.beginPath(); c.moveTo(sd * 22, -40); c.quadraticCurveTo(sd * 70, -78, sd * 118, -46); c.stroke();
    shape(c, k => { k.moveTo(sd * 28, -4); k.quadraticCurveTo(sd * 70, -36, sd * 112, -6); k.quadraticCurveTo(sd * 70, 14, sd * 28, -4); k.closePath(); }, '#f6e2a8', { stroke: '#5a360c', lw: 4 });
    shape(c, k => k.arc(sd * 70 + 16 * (o.look ?? 1), -6, 11, 0, 7), '#24160a');
  }
  shape(c, k => { k.moveTo(-8, -20); k.lineTo(-30, 96); k.quadraticCurveTo(0, 112, 30, 96); k.lineTo(8, -20); k.closePath(); }, 'rgba(250,215,130,.55)', { stroke: 'rgba(90,54,12,.7)', lw: 3 });
  const mo = k => { k.moveTo(0, 124); k.bezierCurveTo(-50, 106, -120, 118, -150, 90); k.bezierCurveTo(-178, 66, -172, 30, -146, 36); k.bezierCurveTo(-160, 62, -140, 82, -110, 130);
    k.bezierCurveTo(-60, 150, -20, 142, 0, 140); k.bezierCurveTo(20, 142, 60, 150, 110, 130); k.bezierCurveTo(140, 82, 160, 62, 146, 36); k.bezierCurveTo(172, 30, 178, 66, 150, 90); k.bezierCurveTo(120, 118, 50, 106, 0, 124); k.closePath(); };
  shape(c, mo, '#4a2b08'); threads(c, mo, 5, .3, 6);
  spiral(c, -150, 54, 22, 2.2, '#c8963c', 3); spiral(c, 150, 54, 22, 2.2, '#c8963c', 3);
  c.strokeStyle = '#3a2206'; c.lineWidth = 5; c.beginPath(); c.moveTo(-40, 178); c.quadraticCurveTo(0, 168, 40, 178); c.stroke();
  // tilak
  shape(c, k => { k.moveTo(0, -60); k.lineTo(-10, -150); k.lineTo(10, -150); k.closePath(); }, '#9a1e12');
  // the crown
  c.save(); c.translate(0, -150); crown(c, 0, 0, 1.25, BRASS(c, -110, 110), '#5a360c'); c.restore();
  inside(c, k => { c.save(); k.rect(-120, -470, 240, 330); c.restore(); }, () => {});
  for (let i = -3; i <= 3; i++) spiral(c, i * 30, -186, 11, 2, '#6a4010', 2.4);
  c.restore();
}
export function F3(c) {
  c.fillStyle = rg(c, 420, 620, 80, 1200, [[0, '#2a1a10'], [.6, '#100806'], [1, '#050303']]); c.fillRect(0, 0, W, H);
  glow(c, 180, 420, 700, '255,160,70', .16);
  kansaBrass(c, 470, 640, 1.08);
  // the peacock feather, drifting in from the right — and two spears crossing in front of it: forbidden
  feather(c, 880, 1120, .95, .32, { seed: 7 });
  c.lineCap = 'round';
  for (const [x0, y0, x1, y1] of [[1120, 1330, 650, 620], [640, 1330, 1110, 640]]) {
    c.strokeStyle = '#3a2412'; c.lineWidth = 12; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke();
    const a = Math.atan2(y1 - y0, x1 - x0); c.save(); c.translate(x1, y1); c.rotate(a);
    shape(c, k => { k.moveTo(0, -16); k.lineTo(90, 0); k.lineTo(0, 16); k.closePath(); }, lg(c, 0, -16, 0, 16, [[0, '#f4f1ea'], [1, '#77746e']])); c.restore();
  }
  glow(c, 880, 750, 220, '255,220,150', .12);
  vig(c, .55);
}

// ────────── 4 · 12.7–17.4 · eleven days, the whole town becomes Mathura — woven in Sambalpuri ikat ──────────
// ikat: every edge feathers along the weft, because the threads were tie-dyed before weaving
function ikatBlock(c, x, y, w, h, col, seed, row = 6, j = 7) {
  const r = RND(seed); c.fillStyle = col;
  for (let yy = 0; yy < h; yy += row) { const a = (r() - .5) * j, b = (r() - .5) * j; c.fillRect(x + a, y + yy, w - a + b, row - .6); }
}
function ikatText(c, s, cx, cy, size, col, seed, loose = 0) {
  const T = mk(900, 260), t = T.getContext('2d'); t.font = `600 ${size}px "Odia"`; t.textAlign = 'center'; t.fillStyle = '#fff'; t.fillText(s, 450, 190);
  const d = t.getImageData(0, 0, 900, 260).data, cell = 7, r = RND(seed); c.fillStyle = col;
  for (let y = 0; y < 260; y += cell) { let run = -1;
    for (let x = 0; x <= 900; x += 3) { const on = x < 900 && d[(y * 900 + x) * 4 + 3] > 110;
      if (on && run < 0) run = x; if (!on && run >= 0) { if (r() > loose) { const a = (r() - .5) * 5; c.fillRect(cx - 450 + run + a, cy - 190 + y, x - run + (r() - .5) * 5, cell - 1); } run = -1; } } }
}
function weave(c, base) {
  c.fillStyle = base; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .13; c.fillStyle = '#000'; for (let y = 0; y < H; y += 3) c.fillRect(0, y, W, 1); c.globalAlpha = .05; c.fillStyle = '#fff'; for (let x = 0; x < W; x += 4) c.fillRect(x, 0, 1, H); c.restore();
}
// a Sambalpuri temple-spire border (the phoda kumbha)
function templeBorder(c, y, h, col, bg, flip) {
  ikatBlock(c, 0, y, W, h, bg, 31, 6, 2);
  for (let i = 0; i < 13; i++) { const x = i * 86 + 10;
    for (let k = 0; k < 7; k++) { const wk = 64 - k * 9; ikatBlock(c, x + (64 - wk) / 2, flip ? y + k * 12 : y + h - (k + 1) * 12, wk, 12, col, i * 7 + k, 6, 4); } }
}
export function F4(c) {
  weave(c, '#3a0f12');
  templeBorder(c, 150, 110, '#e9dcc0', '#1a0607', false);
  // the town from above: blocks of houses, lanes between, as ikat
  const r = RND(11);
  for (let gy = 0; gy < 9; gy++) for (let gx = 0; gx < 7; gx++) { if (r() < .2) continue;
    const x = 40 + gx * 148 + (gy % 2) * 30, y = 300 + gy * 118, w = 70 + r() * 60, h = 54 + r() * 30;
    ikatBlock(c, x, y, w, h, r() < .5 ? '#c79a4a' : '#e5d6b6', gx * 31 + gy, 6, 9);
    ikatBlock(c, x + w * .3, y + h * .3, w * .3, h * .35, '#3a0f12', gx * 7 + gy * 3, 6, 6); }
  // eleven strings of light across the streets — one for each day
  for (let i = 0; i < 11; i++) { const y0 = 330 + i * 92; c.fillStyle = '#ffd36a';
    for (let x = 0; x < W; x += 22) { const y = y0 + Math.sin(x / W * Math.PI) * 26; c.save(); c.translate(x, y); c.rotate(Math.PI / 4); c.fillRect(-4, -4, 8, 8); c.restore(); glow(c, x, y, 18, '255,200,90', .18); } }
  // the town's name unravelling, and Mathura woven in over it
  c.save(); c.fillStyle = 'rgba(26,6,7,.86)'; c.fillRect(110, 640, 860, 360); c.restore();
  ikatText(c, 'ବରଗଡ଼', 540, 720, 104, 'rgba(229,214,182,.55)', 5, .45);
  ikatText(c, 'ମଥୁରା', 540, 880, 190, '#f0c672', 6, 0);
  feather(c, 860, 1300, .8, -.6, { seed: 9 });
  templeBorder(c, 1240, 110, '#e9dcc0', '#1a0607', true);
  vig(c, .45);
}

// ────────── 5 · 17.8–21.4 · the Jira becomes the Yamuna, Amapali becomes Gopapura ──────────
export function F5(c) {
  weave(c, '#3a0f12');
  templeBorder(c, 150, 110, '#e9dcc0', '#1a0607', false);
  // the river, a broad diagonal band. Above the shuttle it is still the grey Jira; below it, indigo — the Yamuna
  const river = (y) => 200 + y * .45;
  for (let y = 270; y < 1240; y += 6) { const cx = river(y), w = 300, j = RND(y)();
    c.fillStyle = y < 720 ? '#8f8a80' : '#1e2f6e'; c.fillRect(cx - w / 2 + (j - .5) * 10, y, w + (RND(y + 9)() - .5) * 10, 5.4);
    if (y > 720 && y % 36 < 6) { c.fillStyle = 'rgba(160,190,240,.5)'; c.fillRect(cx - 60, y, 120, 3); } }
  // the shuttle crossing, its thread trailing indigo
  const sy = 720, sx = river(sy);
  c.strokeStyle = '#2a3c86'; c.lineWidth = 4; c.beginPath(); c.moveTo(sx - 200, sy + 2); c.lineTo(sx + 190, sy + 2); c.stroke();
  shape(c, k => { k.moveTo(sx + 120, sy); k.quadraticCurveTo(sx + 200, sy - 26, sx + 280, sy); k.quadraticCurveTo(sx + 200, sy + 26, sx + 120, sy); k.closePath(); }, lg(c, 0, sy - 26, 0, sy + 26, [[0, '#d7a560'], [1, '#6a4218']]));
  ikatText(c, 'ଜିରା', 416, 520, 96, '#2e2a26', 3, .25);
  ikatText(c, 'ଯମୁନା', 690, 1110, 120, '#9fb8f0', 4, 0);
  // Amapali: a village of huts and cattle in ikat — Gopapura
  const r = RND(21);
  for (let i = 0; i < 6; i++) { const x = 700 + (i % 3) * 120, y = 330 + Math.floor(i / 3) * 140;
    for (let k = 0; k < 5; k++) ikatBlock(c, x + k * 9, y + k * 10, 90 - k * 18, 10, '#c79a4a', i * 9 + k, 5, 3);
    ikatBlock(c, x + 10, y + 50, 70, 40, '#e5d6b6', i + 40, 5, 5); }
  for (let i = 0; i < 4; i++) { const x = 720 + i * 80, y = 620 + (i % 2) * 20; // a cow
    ikatBlock(c, x, y, 54, 22, '#efe3c8', i + 70, 5, 3); ikatBlock(c, x + 46, y - 12, 16, 16, '#efe3c8', i + 80, 4, 2);
    ikatBlock(c, x + 4, y + 22, 6, 16, '#efe3c8', i + 90, 4, 1); ikatBlock(c, x + 42, y + 22, 6, 16, '#efe3c8', i + 95, 4, 1); }
  ikatText(c, 'ଗୋପପୁର', 860, 820, 76, '#f0c672', 8, 0);
  templeBorder(c, 1240, 110, '#e9dcc0', '#1a0607', true);
  vig(c, .45);
}

// ────────── 6 · 21.9–28.3 · Kansa summons the officers — even the Chief Minister ──────────
export function F6(c) {
  // a limewashed wall in Bargarh at night, lit from below by a torch
  c.fillStyle = lg(c, 0, 0, 0, H, [[0, '#2a1d14'], [.55, '#a07c58'], [.7, '#c9a37a'], [.72, '#2a1a10'], [1, '#120a06']]); c.fillRect(0, 0, W, H);
  glow(c, 160, 1300, 900, '255,170,80', .22);
  // the huge shadow of Kansa on his elephant, thrown across the wall
  c.save(); c.globalAlpha = .82; c.fillStyle = '#1a0e08'; c.filter = 'blur(4px)';
  c.beginPath(); // elephant
  c.moveTo(300, 1180); c.lineTo(310, 960); c.bezierCurveTo(280, 820, 360, 700, 520, 690); c.bezierCurveTo(700, 680, 860, 720, 900, 850);
  c.bezierCurveTo(960, 880, 990, 1000, 960, 1120); c.lineTo(930, 1120); c.bezierCurveTo(950, 1020, 930, 950, 900, 930); c.lineTo(890, 1180); c.lineTo(820, 1180); c.lineTo(810, 1000);
  c.lineTo(450, 1010); c.lineTo(430, 1180); c.lineTo(360, 1180); c.lineTo(350, 1000); c.closePath(); c.fill();
  c.beginPath(); c.ellipse(860, 820, 70, 110, -.3, 0, 7); c.fill(); // ear
  // howdah and the crowned rider with his raised sword
  c.beginPath(); c.moveTo(460, 700); c.lineTo(470, 600); c.lineTo(720, 600); c.lineTo(730, 700); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(540, 600); c.bezierCurveTo(530, 480, 560, 430, 600, 420); c.bezierCurveTo(640, 430, 660, 480, 650, 600); c.fill();
  c.beginPath(); c.arc(600, 390, 40, 0, 7); c.fill();
  c.save(); c.translate(600, 360); crown(c, 0, 0, .55, '#1a0e08'); c.restore();
  c.lineWidth = 14; c.strokeStyle = '#1a0e08'; c.beginPath(); c.moveTo(640, 470); c.lineTo(740, 380); c.lineTo(900, 240); c.stroke();
  c.restore();
  // the street
  c.fillStyle = lg(c, 0, 1380, 0, H, [[0, '#2a1a10'], [1, '#0c0705']]); c.fillRect(0, 1380, W, 540);
  // the officers walking to the durbar, files under their arms — and last, in white, the Chief Minister
  const men = [[170, .50, { kurta: '#c8b48a', lower: '#3a3a40', trousers: true, short: true, file: '#c43a26' }],
               [350, .53, { kurta: '#b9c4cc', lower: '#2e2e34', trousers: true, short: true, file: '#d8c8a0' }],
               [540, .56, { kurta: '#d6c6a8', lower: '#433a30', trousers: true, short: true }],
               [790, .62, { kurta: '#f2ead8', jacket: '#3d3a3e', hair: '#bdb3a6', glasses: true }]];
  men.forEach(([x, s, o], i) => man(c, x, 1400 + i * 6, s, { pose: 'walk', step: i * 1.3 + .4, lit: '255,190,120', litFront: false, dim: i < 3 ? .55 : 0, foot: .7, ...o }));
  flame(c, 70, 1220, 80, 4);
  vig(c, .55);
}

// ────────── 7 · 28.7–31.1 · but why did this yatra begin? — the torch smoke writes the year ──────────
function smokeText(c, s, cx, cy, size) {
  const T = mk(), t = T.getContext('2d'); t.font = `600 ${size}px "Odia"`; t.textAlign = 'center'; t.fillStyle = '#fff'; t.fillText(s, cx, cy);
  const S = mk(), g = S.getContext('2d');
  g.filter = 'blur(14px)'; g.globalAlpha = .5; g.drawImage(T, 0, -18); g.filter = 'blur(3px)'; g.globalAlpha = .9; g.drawImage(T, 0, 0);
  g.globalCompositeOperation = 'source-in'; g.fillStyle = 'rgba(226,218,206,1)'; g.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .8; c.drawImage(S, 0, 0); c.restore();
}
export function F7(c) {
  c.fillStyle = lg(c, 0, 0, 0, H, [[0, '#04060f'], [.6, '#0d0a14'], [1, '#22100a']]); c.fillRect(0, 0, W, H);
  const r = RND(2); c.fillStyle = '#e9e2d0'; for (let i = 0; i < 90; i++) { c.globalAlpha = .2 + r() * .6; c.beginPath(); c.arc(r() * W, r() * 900, r() * 1.6 + .4, 0, 7); c.fill(); } c.globalAlpha = 1;
  // the smoke rising from the torch below, curling into the year
  c.save(); c.filter = 'blur(10px)';
  for (let i = 0; i < 40; i++) { const u = i / 40, x = 300 + Math.sin(u * 7) * 60 * u, y = 1260 - u * 520;
    c.fillStyle = `rgba(200,192,182,${.10 * (1 - u * .4)})`; c.beginPath(); c.arc(x, y, 30 + u * 60, 0, 7); c.fill(); }
  c.restore();
  smokeText(c, '୧୯୪୮', 540, 660, 230);
  // the durbar's crown spires below, and the torch
  c.fillStyle = '#080405'; c.fillRect(0, 1250, W, 670);
  c.save(); c.translate(760, 1260); crown(c, 0, 0, 1.2, '#0a0505'); c.restore();
  c.fillStyle = '#2b1a10'; c.fillRect(293, 1260, 14, 200); flame(c, 300, 1262, 70, 8);
  vig(c, .5);
}

// ────────── 8 · 31.5–36.3 · 1948 — free for only a few months (a hand-tinted photograph) ──────────
export function F8(c) {
  c.fillStyle = '#1c140e'; c.fillRect(0, 0, W, H);
  const px = 110, py = 270, pw = 860, ph = 900;
  // the mount
  shape(c, k => k.rect(px - 40, py - 40, pw + 80, ph + 150), '#e6dccb');
  const P = mk(pw, ph), p = P.getContext('2d');
  p.fillStyle = lg(p, 0, 0, 0, ph, [[0, '#e9dcc4'], [.55, '#c9b493'], [1, '#8a7658']]); p.fillRect(0, 0, pw, ph);
  // a row of low tiled-roof shops along the road
  for (let i = 0; i < 5; i++) { const x = -40 + i * 200, y = 520 + (i % 2) * 14;
    p.fillStyle = '#6e5a40'; p.beginPath(); p.moveTo(x - 14, y); p.lineTo(x + 40, y - 56); p.lineTo(x + 170, y - 56); p.lineTo(x + 224, y); p.closePath(); p.fill();
    p.strokeStyle = 'rgba(40,30,20,.45)'; p.lineWidth = 2; for (let k = 0; k < 12; k++) { p.beginPath(); p.moveTo(x - 6 + k * 19, y); p.lineTo(x + 40 + k * 11, y - 56); p.stroke(); }
    p.strokeStyle = 'rgba(40,30,20,.3)'; for (let k = 1; k < 4; k++) { p.beginPath(); p.moveTo(x - 14 + k * 13, y - k * 14); p.lineTo(x + 224 - k * 13, y - k * 14); p.stroke(); }
    p.fillStyle = '#b8a27e'; p.fillRect(x + 10, y, 190, 170); p.fillStyle = '#4e3e2c'; p.fillRect(x + 70, y + 60, 60, 110); }
  // the road
  p.fillStyle = lg(p, 0, 690, 0, ph, [[0, '#a58f6c'], [1, '#6e5b42']]); p.beginPath(); p.moveTo(0, 690); p.lineTo(pw, 690); p.lineTo(pw, ph); p.lineTo(0, ph); p.fill();
  // a bullock cart and its man
  p.fillStyle = '#3e3022'; p.fillRect(520, 640, 180, 30); p.beginPath(); p.arc(570, 690, 44, 0, 7); p.lineWidth = 7; p.strokeStyle = '#3e3022'; p.stroke();
  p.beginPath(); p.ellipse(760, 650, 70, 34, 0, 0, 7); p.fill(); p.fillRect(720, 660, 10, 50); p.fillRect(790, 660, 10, 50); p.beginPath(); p.ellipse(830, 632, 24, 18, 0, 0, 7); p.fill();
  man(p, 470, 720, .2, { pose: 'walk', kurta: '#d8ccb4', lower: '#d8ccb4', skin: '#5a4632', hair: '#2a2018', rim: false, litFront: true });
  man(p, 260, 760, .24, { pose: 'walk', kurta: '#e2d8c4', skin: '#5a4632', rim: false, step: 1.2 });
  // the bamboo pole and the new flag — the only colour in the picture, tinted by hand
  p.strokeStyle = '#4a3a28'; p.lineWidth = 7; p.beginPath(); p.moveTo(330, 760); p.lineTo(318, 180); p.stroke();
  const fy = 196, fh = 46; [['rgba(214,140,70,.6)', 0], ['rgba(240,232,214,.6)', 1], ['rgba(84,128,74,.6)', 2]].forEach(([col, i]) => {
    p.fillStyle = col; p.beginPath(); p.moveTo(320, fy + i * fh); p.bezierCurveTo(400, fy + i * fh - 14, 470, fy + i * fh + 18, 500, fy + i * fh + 4);
    p.lineTo(500, fy + (i + 1) * fh + 4); p.bezierCurveTo(470, fy + (i + 1) * fh + 18, 400, fy + (i + 1) * fh - 14, 320, fy + (i + 1) * fh); p.closePath(); p.fill(); });
  p.strokeStyle = 'rgba(40,52,110,.85)'; p.lineWidth = 2; p.beginPath(); p.arc(410, fy + fh * 1.5 + 4, 16, 0, 7); p.stroke();
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI; p.beginPath(); p.moveTo(410 + Math.cos(a) * 16, fy + fh * 1.5 + 4 + Math.sin(a) * 16); p.lineTo(410 - Math.cos(a) * 16, fy + fh * 1.5 + 4 - Math.sin(a) * 16); p.stroke(); }
  // emulsion: grain, silvering, scratches, a soft vignette
  const r = RND(4); for (let i = 0; i < 9000; i++) { p.fillStyle = `rgba(${r() < .5 ? '40,30,20' : '255,250,235'},${r() * .12})`; p.fillRect(r() * pw, r() * ph, 2, 2); }
  p.strokeStyle = 'rgba(255,250,235,.25)'; p.lineWidth = 1; for (let i = 0; i < 7; i++) { const x = r() * pw; p.beginPath(); p.moveTo(x, 0); p.lineTo(x + (r() - .5) * 40, ph); p.stroke(); }
  p.fillStyle = rg(p, pw / 2, ph / 2, 200, 720, [[0, 'rgba(60,40,20,0)'], [1, 'rgba(60,40,20,.55)']]); p.fillRect(0, 0, pw, ph);
  c.drawImage(P, px, py);
  txt(c, 'ବରଗଡ଼ · ୧୯୪୮', px + 40, py + ph + 80, '400 40px "Odia4"', 'rgba(60,44,30,.8)', { align: 'left', sp: '2px' });
  vig(c, .45);
}

// ────────── 9 · 36.8–41.4 · the wound of British rule was still fresh (linocut) ──────────
export function F9(c) {
  c.fillStyle = '#efe6d2'; c.fillRect(0, 0, W, H);
  // the inked block: a home's floor, with its rice-paste jhoti cut white out of the black
  const B = mk(), b = B.getContext('2d'); b.fillStyle = '#141010'; b.fillRect(50, 210, 980, H);
  b.globalCompositeOperation = 'destination-out'; b.strokeStyle = '#000'; b.lineCap = 'round';
  // gouge marks
  const r = RND(7); b.lineWidth = 2; for (let i = 0; i < 260; i++) { const x = 60 + r() * 960, y = 220 + r() * 1120; b.globalAlpha = .5; b.beginPath(); b.moveTo(x, y); b.quadraticCurveTo(x + 14, y - 4, x + 26 + r() * 20, y + (r() - .5) * 8); b.stroke(); }
  b.globalAlpha = 1;
  // jhoti: a lotus at the centre, Lakshmi's footprints walking in, flowing borders
  b.lineWidth = 9;
  for (let i = 0; i < 8; i++) { b.save(); b.translate(540, 780); b.rotate(i * Math.PI / 4); b.beginPath(); b.moveTo(0, -40); b.bezierCurveTo(60, -110, 40, -210, 0, -250); b.bezierCurveTo(-40, -210, -60, -110, 0, -40); b.stroke(); b.restore(); }
  b.beginPath(); b.arc(540, 780, 34, 0, 7); b.stroke();
  for (let i = 0; i < 4; i++) { const x = 300 + (i % 2) * 70, y = 1250 - i * 110; b.beginPath(); b.ellipse(x, y, 24, 40, 0, 0, 7); b.stroke();
    for (let k = 0; k < 5; k++) { b.beginPath(); b.arc(x - 20 + k * 10, y - 52 - Math.abs(k - 2) * -3, 5, 0, 7); b.stroke(); } }
  for (const y of [280, 1280]) { b.beginPath(); for (let x = 100; x < 990; x += 4) b.lineTo(x, y + Math.sin(x * .05) * 14); b.stroke(); }
  b.globalCompositeOperation = 'source-over';
  c.drawImage(B, 0, 0);
  // the boot — pressed down across the jhoti, crushing it: solid black, its tread carved
  c.save(); c.translate(640, 760); c.rotate(-.35);
  const sole = k => { k.moveTo(0, -330); k.bezierCurveTo(90, -330, 128, -250, 122, -150); k.bezierCurveTo(118, -70, 84, -20, 64, 30);
    k.lineTo(-58, 30); k.bezierCurveTo(-84, -20, -122, -80, -120, -160); k.bezierCurveTo(-118, -260, -86, -330, 0, -330); k.closePath(); };
  const heel = k => { k.moveTo(-70, 90); k.lineTo(74, 90); k.bezierCurveTo(84, 180, 70, 280, 0, 290); k.bezierCurveTo(-70, 280, -84, 180, -70, 90); k.closePath(); };
  shape(c, sole, '#0c0909'); shape(c, heel, '#0c0909');
  c.fillStyle = '#efe6d2';
  inside(c, sole, () => { for (let y = -300; y < 20; y += 34) for (let x = -120; x < 130; x += 40) { c.save(); c.translate(x + (y / 34 % 2) * 20, y); c.rotate(.3); c.fillRect(-12, -5, 24, 10); c.restore(); } });
  inside(c, heel, () => { for (let y = 110; y < 290; y += 32) for (let x = -70; x < 80; x += 38) { c.fillRect(x - 11, y - 5, 22, 10); } });
  c.strokeStyle = '#efe6d2'; c.lineWidth = 3; c.beginPath(); c.moveTo(-58, 30); c.lineTo(64, 30); c.stroke();
  c.restore();
  // the wound: a crack through the floor at the heel, wet vermilion — still fresh
  c.strokeStyle = '#c3281c'; c.lineCap = 'round'; c.lineJoin = 'round';
  const crack = [[700, 1030], [742, 1100], [722, 1160], [780, 1230], [760, 1300], [820, 1380]];
  c.lineWidth = 14; c.beginPath(); crack.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.stroke();
  c.lineWidth = 6; c.beginPath(); c.moveTo(770, 1110); c.lineTo(830, 1140); c.lineTo(860, 1200); c.moveTo(800, 1230); c.lineTo(730, 1260); c.stroke();
  c.strokeStyle = 'rgba(255,200,180,.7)'; c.lineWidth = 2; c.beginPath(); crack.forEach(([x, y], i) => i ? c.lineTo(x - 3, y - 2) : c.moveTo(x - 3, y - 2)); c.stroke();
  // paper tooth
  grain(c, .1);
}

// ────────── 10 · 41.8–46.1 · Bargarh saw its own story in Krishna Leela — a village stage, 1948 ──────────
export function F10(c) {
  c.fillStyle = '#070504'; c.fillRect(0, 0, W, H);
  // the petromax lamp, hanging over the stage
  c.strokeStyle = '#2a2018'; c.lineWidth = 3; c.beginPath(); c.moveTo(540, 0); c.lineTo(540, 330); c.stroke();
  glow(c, 540, 360, 900, '255,236,190', .26); glow(c, 540, 360, 90, '255,250,230', .9);
  // the bamboo stage and its painted cloth
  c.fillStyle = '#3a2a1c'; c.fillRect(130, 420, 14, 640); c.fillRect(936, 420, 14, 640); c.fillRect(120, 420, 840, 14);
  shape(c, k => k.rect(150, 440, 780, 560), lg(c, 0, 440, 0, 1000, [[0, '#8a6a4a'], [1, '#5e4630']]));
  // the backdrop is painted with their own village — low tiled roofs, the paddy, the road: their own story on the stage
  c.save(); c.globalAlpha = .55;
  for (let i = 0; i < 5; i++) { const x = 170 + i * 156, y = 800;
    c.fillStyle = '#5a3e2a'; c.beginPath(); c.moveTo(x - 8, y); c.lineTo(x + 30, y - 50); c.lineTo(x + 120, y - 50); c.lineTo(x + 158, y); c.closePath(); c.fill();
    c.fillStyle = '#c9b089'; c.fillRect(x, y, 150, 110); c.fillStyle = '#4e3626'; c.fillRect(x + 56, y + 40, 38, 70); }
  c.fillStyle = '#6e8a3e'; c.fillRect(150, 910, 780, 90); c.strokeStyle = '#4a6428'; c.lineWidth = 2;
  for (let x = 160; x < 930; x += 14) { c.beginPath(); c.moveTo(x, 1000); c.lineTo(x + 4, 930); c.stroke(); }
  c.restore();
  shape(c, k => k.rect(110, 1000, 860, 60), '#2e2016');
  // on stage: Kansa (left, crowned, the sword) and the child Krishna (right, the feather in his crown)
  man(c, 380, 1000, .38, { pose: 'walk', kurta: '#7a1c18', lower: '#2c4a2a', moustache: true, lit: '255,230,180', litFront: true, hair: '#120c08' });
  c.save(); c.translate(377, 650); crown(c, 0, 0, .40, lg(c, -40, 0, 40, 0, [[0, '#8a5a1a'], [.5, '#ffd77a'], [1, '#8a5a1a']]), '#4a2c0c'); c.restore();
  man(c, 680, 1000, .26, { pose: 'walk', flip: true, kurta: '#e9b62e', lower: '#e9b62e', skin: '#5a6aa8', hair: '#0e0a14', lit: '255,230,180', step: 2 });
  feather(c, 686, 744, .1, -.2, { seed: 3 });
  // the village, sitting on the ground in front, watching
  const r = RND(5);
  for (let row = 0; row < 4; row++) for (let i = 0; i < 6 + row; i++) {
    const x = 60 + i * (980 / (5 + row)) + (r() - .5) * 30, y = 1180 + row * 120, s = .9 + row * .28, veil = r() < .45;
    backHead(c, x, y, s, { veil: veil ? ['#4a1e1a', '#1e3442', '#4e4420', '#2e2036'][Math.floor(r() * 4)] : null, col: '#1c140e', ra: .55 - row * .1 }); }
  vig(c, .5);
}

// ────────── 11 · 46.6–50.3 · in cruel Kansa they saw British rule — the shadow on the cloth ──────────
export function F11(c) {
  c.fillStyle = '#0a0705'; c.fillRect(0, 0, W, H);
  // the painted cloth, filling the frame, lit by the lamp
  shape(c, k => k.rect(0, 160, W, 1240), lg(c, 0, 160, 0, 1400, [[0, '#a8875f'], [.5, '#c4a274'], [1, '#6e5338']]));
  glow(c, 760, 380, 900, '255,236,190', .22);
  c.save(); c.globalAlpha = .28; c.strokeStyle = '#3e5a2c'; c.lineWidth = 8; for (let i = 0; i < 5; i++) { c.beginPath(); c.moveTo(150 + i * 200, 1400); c.quadraticCurveTo(170 + i * 200, 900, 130 + i * 200, 600); c.stroke(); c.fillStyle = '#a5452a'; c.beginPath(); c.arc(130 + i * 200, 600, 40, 0, 7); c.fill(); } c.restore();
  // the shadow Kansa throws: not a king — a colonial officer, sola topi, cane, buttoned coat
  c.save(); c.fillStyle = 'rgba(24,16,10,.86)'; c.filter = 'blur(3px)';
  c.beginPath(); c.ellipse(660, 470, 120, 40, 0, 0, 7); c.fill();                       // topi brim
  c.beginPath(); c.ellipse(660, 430, 80, 70, 0, Math.PI, 0); c.fill();                    // topi crown
  c.beginPath(); c.moveTo(620, 470); c.lineTo(626, 560); c.lineTo(700, 560); c.lineTo(700, 470); c.fill();  // head
  c.beginPath(); c.moveTo(560, 600); c.bezierCurveTo(590, 570, 730, 570, 760, 600); c.lineTo(790, 1050); c.lineTo(740, 1060); c.lineTo(730, 1380); c.lineTo(680, 1380);
  c.lineTo(666, 1080); c.lineTo(650, 1380); c.lineTo(600, 1380); c.lineTo(590, 1060); c.lineTo(530, 1050); c.closePath(); c.fill();   // coat and legs
  c.lineWidth = 12; c.strokeStyle = 'rgba(24,16,10,.86)'; c.beginPath(); c.moveTo(770, 760); c.lineTo(900, 1000); c.stroke();          // cane
  c.restore();
  // the actor himself, from behind, at the left: Kansa's crown and shoulders, rim-lit by the lamp
  c.save(); c.translate(220, 1400);
  shape(c, k => { k.moveTo(-260, 0); k.bezierCurveTo(-250, -260, -160, -380, -60, -410); k.lineTo(-50, -470); k.bezierCurveTo(-60, -560, 70, -560, 70, -470); k.lineTo(80, -410);
    k.bezierCurveTo(200, -380, 290, -260, 300, 0); k.closePath(); }, '#120a06');
  crown(c, 10, -540, .8, lg(c, -70, 0, 90, 0, [[0, '#3a2408'], [.7, '#8a5a1a'], [1, '#ffd77a']]), '#2a1806');
  c.globalCompositeOperation = 'lighter'; c.strokeStyle = 'rgba(255,220,160,.5)'; c.lineWidth = 4; c.filter = 'blur(2px)';
  c.beginPath(); c.moveTo(80, -410); c.bezierCurveTo(200, -380, 290, -260, 300, 0); c.stroke();
  c.restore();
  c.fillStyle = '#0a0705'; c.fillRect(0, 1400, W, 520);
  vig(c, .5);
}

// ────────── 12 · 50.8–54.1 · in Krishna — the dream of a free India: the feather's eye becomes the chakra ──────────
export function F12(c) {
  c.fillStyle = rg(c, 540, 760, 50, 1200, [[0, '#0f3a3a'], [.5, '#071c22'], [1, '#02080a']]); c.fillRect(0, 0, W, H);
  // barbs, enormous, sweeping out from the eye
  const r = RND(12); c.lineCap = 'round';
  for (let i = 0; i < 420; i++) { const a = r() * Math.PI * 2, r0 = 330 + r() * 40, r1 = 600 + r() * 600, bend = (r() - .5) * .6;
    const x0 = 540 + Math.cos(a) * r0, y0 = 760 + Math.sin(a) * r0 * 1.15, x1 = 540 + Math.cos(a + bend) * r1, y1 = 760 + Math.sin(a + bend) * r1 * 1.15;
    const g = r(); c.strokeStyle = g < .5 ? `rgba(70,${150 + g * 120},${110 + g * 60},.35)` : `rgba(${170 + g * 50},${150 + g * 40},70,.3)`;
    c.lineWidth = .8 + r() * 1.6; c.beginPath(); c.moveTo(x0, y0); c.quadraticCurveTo(540 + Math.cos(a + bend * .3) * (r0 + r1) / 2, 760 + Math.sin(a + bend * .3) * (r0 + r1) / 2 * 1.15, x1, y1); c.stroke(); }
  // the eye: copper-saffron, then pearl white, then green, and at the heart the navy wheel of 24 spokes
  const E = (rx, ry, col) => { c.save(); c.filter = 'blur(3px)'; shape(c, k => { k.moveTo(540, 760 - ry * 1.08);
      k.bezierCurveTo(540 + rx * 1.2, 760 - ry * 1.0, 540 + rx * 1.05, 760 + ry * .7, 540, 760 + ry);
      k.bezierCurveTo(540 - rx * 1.05, 760 + ry * .7, 540 - rx * 1.2, 760 - ry * 1.0, 540, 760 - ry * 1.08); k.closePath(); }, col); c.restore(); };
  E(360, 410, rg(c, 540, 760, 280, 410, [[0, '#d2782e'], [1, 'rgba(160,80,30,.0)']]));
  E(300, 345, rg(c, 540, 700, 40, 345, [[0, '#ffb05a'], [1, '#d06a22']]));
  E(250, 288, rg(c, 540, 700, 40, 288, [[0, '#fbf7ee'], [1, '#e8e0cc']]));
  E(200, 230, rg(c, 540, 700, 30, 230, [[0, '#4fae5e'], [1, '#1f6a36']]));
  E(150, 172, rg(c, 540, 740, 10, 172, [[0, '#f7f3ea'], [1, '#e2dccd']]));
  c.save(); c.translate(540, 760); c.scale(1, 1.15); c.strokeStyle = '#1d2a78'; c.lineWidth = 6; c.beginPath(); c.arc(0, 0, 118, 0, 7); c.stroke();
  c.lineWidth = 3; for (let i = 0; i < 24; i++) { const a = i / 24 * Math.PI * 2; c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(a) * 116, Math.sin(a) * 116); c.stroke(); }
  c.fillStyle = '#1d2a78'; c.beginPath(); c.arc(0, 0, 18, 0, 7); c.fill(); c.restore();
  // fine barbs crossing in front of the eye — it is a feather, not a badge
  { const r2 = RND(41); c.lineWidth = 1; for (let i = 0; i < 160; i++) { const x = 540 + (r2() - .5) * 700, y = 400 + r2() * 760;
      c.strokeStyle = `rgba(${r2() < .5 ? '120,200,160' : '220,180,110'},.22)`; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + 40, y - 60, x + 30 + r2() * 60, y - 160); c.stroke(); } }
  // iridescent sheen over it all
  glow(c, 470, 620, 380, '170,255,230', .16);
  vig(c, .55);
}

// ────────── 13 · 54.5–60.4 · on the last day Krishna slays Kansa — the bow breaks, the crown falls ──────────
export function F13(c) {
  c.fillStyle = lg(c, 0, 0, 0, H, [[0, '#120a08'], [1, '#050302']]); c.fillRect(0, 0, W, H);
  // a shaft of light from above-left — he is the light, never a face
  c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = lg(c, 160, 160, 700, 1300, [[0, 'rgba(255,236,190,.38)'], [1, 'rgba(255,236,190,0)']]);
  c.beginPath(); c.moveTo(60, 160); c.lineTo(360, 160); c.lineTo(1040, 1340); c.lineTo(520, 1340); c.closePath(); c.fill(); c.restore();
  // the throne, empty now
  shape(c, k => { k.moveTo(360, 1090); k.lineTo(360, 560); k.quadraticCurveTo(540, 420, 720, 560); k.lineTo(720, 1090); k.closePath(); }, lg(c, 360, 0, 720, 0, [[0, '#3a240c'], [.5, '#9a6c28'], [1, '#3a240c']]));
  shape(c, k => { k.moveTo(400, 1090); k.lineTo(400, 600); k.quadraticCurveTo(540, 500, 680, 600); k.lineTo(680, 1090); k.closePath(); }, '#2a0c08');
  // the throne steps
  for (let i = 0; i < 5; i++) shape(c, k => k.rect(160 - i * 60, 1080 + i * 52, 760 + i * 120, 52), lg(c, 0, 0, W, 0, [[0, '#2a1a0c'], [.5, i % 2 ? '#6e4a1c' : '#8a5e24'], [1, '#2a1a0c']]));
  // Kansa's great bow, snapped in two — the dhanu of the Dhanu Yatra
  c.lineCap = 'round';
  const half = (sd, rot) => { c.save(); c.translate(540 + sd * 40, 760); c.rotate(rot);
    c.strokeStyle = lg(c, 0, -20, 0, 20, [[0, '#f3cf7c'], [1, '#6a4010']]); c.lineWidth = 30; c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(sd * 150, -150, sd * 300, -110, sd * 400, -10); c.stroke();
    c.strokeStyle = '#7a1c14'; c.lineWidth = 34; c.beginPath(); c.moveTo(sd * 8, -6); c.lineTo(sd * 60, -46); c.stroke();
    c.strokeStyle = '#e9e2d0'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(sd * 400, -10); c.bezierCurveTo(sd * 330, 90, sd * 180, 10, sd * 130, 120); c.stroke(); // the string, recoiling
    c.restore(); };
  half(-1, -.18); half(1, .22);
  c.fillStyle = '#f3cf7c'; const r = RND(13); for (let i = 0; i < 22; i++) { c.save(); c.translate(540 + (r() - .5) * 160, 740 + (r() - .5) * 120); c.rotate(r() * 6); c.fillRect(-12, -2, 24, 4); c.restore(); }
  glow(c, 540, 760, 200, '255,220,150', .35);
  // the crown, falling, tumbling down the steps
  c.save(); c.translate(720, 1010); c.rotate(.9); crown(c, 0, 0, .75, lg(c, -100, 0, 100, 0, [[0, '#5b3a12'], [.5, '#f3cf7c'], [1, '#4a2e0c']]), '#5a360c'); c.restore();
  feather(c, 260, 640, .7, .5, { seed: 2 });
  vig(c, .55);
}

// ────────── 14 · 60.7–62.1 · not a play — a festival of freedom ──────────
export function F14(c) {
  c.fillStyle = lg(c, 0, 0, 0, H, [[0, '#050713'], [.4, '#0c0a18'], [1, '#160a06']]); c.fillRect(0, 0, W, H);
  // fireworks — saffron, white, green, spent and falling
  const burst = (x, y, R, col, n, seed) => { const r = RND(seed); c.save(); c.globalCompositeOperation = 'lighter';
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2 + r() * .05, l = R * (.75 + r() * .25);
      c.strokeStyle = `rgba(${col},${.5 + r() * .4})`; c.lineWidth = 2; c.beginPath(); c.moveTo(x + Math.cos(a) * l * .2, y + Math.sin(a) * l * .2);
      c.quadraticCurveTo(x + Math.cos(a) * l * .7, y + Math.sin(a) * l * .7, x + Math.cos(a) * l, y + Math.sin(a) * l + l * .18); c.stroke();
      c.fillStyle = `rgba(${col},.9)`; c.beginPath(); c.arc(x + Math.cos(a) * l, y + Math.sin(a) * l + l * .18, 3, 0, 7); c.fill(); }
    c.restore(); glow(c, x, y, R, col, .2); };
  burst(280, 470, 230, '255,160,60', 64, 1); burst(760, 400, 260, '250,245,235', 72, 2); burst(560, 700, 190, '90,200,110', 56, 3);
  // the town from above: the open-air stage, lit, in a sea of thousands
  const r = RND(14);
  for (let i = 0; i < 5200; i++) { const a = r() * Math.PI * 2, d = 150 + Math.pow(r(), .7) * 700, x = 540 + Math.cos(a) * d * 1.1, y = 1150 + Math.sin(a) * d * .42;
    if (y < 930 || y > 1400) continue; c.fillStyle = `rgba(${200 + r() * 55},${130 + r() * 70},${60 + r() * 40},${.25 + r() * .5})`; c.fillRect(x, y, 2.4, 2.4); }
  shape(c, k => { k.moveTo(430, 1110); k.lineTo(650, 1110); k.lineTo(690, 1190); k.lineTo(390, 1190); k.closePath(); }, '#e9c27a');
  glow(c, 540, 1150, 260, '255,220,150', .35);
  // strings of bulbs radiating from the stage
  c.fillStyle = '#ffd98a'; for (let s = 0; s < 10; s++) { const a = s / 10 * Math.PI * 2; for (let k = 1; k < 40; k++) { const d = 120 + k * 18; c.fillRect(540 + Math.cos(a) * d * 1.1, 1150 + Math.sin(a) * d * .42 - Math.sin(k / 40 * Math.PI) * 8, 2.6, 2.6); } }
  vig(c, .45);
}

// ────────── 15 · 62.5–67.7 · so — before you say "Jay Jagannath" in Bargarh, look around (→ loops to frame 1) ──────────
export function F15(c) { durbar(c, true); }
