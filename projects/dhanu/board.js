import { W, H, clamp, lerp, seg, ss, eo, eio } from './common.js';
import { caption, label } from './cap.js';
import { ribbon } from './steam.js';
import { goddess } from './fig.js';
import { jag } from './jag.js';
import { dark, glow, lamp } from './sc_temple.js';
import { initLeaf, drawBoard, drawLeaf } from './sc_leaf.js';

const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d');
export const DUR = 10; window.DUR = DUR;

const R = (s) => { let x = Math.sin(s * 127.1) * 43758.5; return x - Math.floor(x); };

// ───────────────────────────────────────────── the ground each moment is painted on
function leafGround(c, warm = 1) {
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#e6d2a2'); g.addColorStop(.42, '#d8c089');
  g.addColorStop(1, '#bfa36c');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .16; c.strokeStyle = '#7d6132'; c.lineWidth = 1;
  for (let i = 0; i < 260; i++) {                      // the leaf's own fibre
    const y = R(i) * H; c.beginPath(); c.moveTo(0, y);
    c.bezierCurveTo(W * .3, y + R(i + 9) * 6 - 3, W * .7, y + R(i + 4) * 6 - 3, W, y); c.stroke(); }
  c.restore();
  c.save(); c.globalAlpha = .10 * warm; c.fillStyle = '#5a4420';
  for (let i = 0; i < 70; i++) {                       // age spots
    c.beginPath(); c.ellipse(R(i + 2) * W, R(i + 7) * H, 2 + R(i) * 9, 1 + R(i + 3) * 4,
      R(i + 5) * 3, 0, 7); c.fill(); }
  c.restore();
}

// a stylus line, as if cut into the leaf and rubbed with soot
function cut(c, pts, w = 3, a = .8) {
  c.save(); c.globalAlpha = a; c.lineCap = 'round'; c.lineJoin = 'round';
  c.strokeStyle = '#3a2a12'; c.lineWidth = w;
  c.beginPath(); c.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) c.lineTo(pts[i][0], pts[i][1]);
  c.stroke();
  c.globalAlpha = a * .30; c.strokeStyle = '#8a6a34'; c.lineWidth = w + 3;
  c.stroke(); c.restore();
}

function brush(c, pts, w, a, col = '26,18,8') {        // a loaded brush, wet in the middle
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  for (let k = 3; k >= 0; k--) {
    c.globalAlpha = a * (k === 0 ? 1 : .16);
    c.strokeStyle = `rgba(${col},1)`; c.lineWidth = w * (1 + k * .55);
    c.beginPath(); c.moveTo(pts[0][0], pts[0][1]);
    for (let i = 1; i < pts.length - 1; i++) {
      const m = [(pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2];
      c.quadraticCurveTo(pts[i][0], pts[i][1], m[0], m[1]); }
    c.stroke(); }
  c.restore();
}

function emberGlow(c, x, y, r, a, col = '255,150,48') {
  const g = c.createRadialGradient(x, y, 1, x, y, r);
  g.addColorStop(0, `rgba(255,236,190,${a})`); g.addColorStop(.22, `rgba(${col},${a * .85})`);
  g.addColorStop(1, `rgba(${col},0)`);
  c.save(); c.globalCompositeOperation = 'lighter';
  c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.restore();
}

function flameShape(c, x, y, s, t, a = 1, seed = 0) {
  const f = .86 + Math.sin(t * 6.2 + seed) * .1 + Math.sin(t * 13.3 + seed * 2) * .04;
  c.save(); c.globalAlpha = a;
  emberGlow(c, x, y - 18 * s, 150 * s, .5 * a, '255,160,60');
  const g = c.createRadialGradient(x, y - 10 * s, 1, x, y - 16 * s, 34 * s * f);
  g.addColorStop(0, '#fffdf4'); g.addColorStop(.26, '#ffeaad');
  g.addColorStop(.62, 'rgba(255,164,48,.88)'); g.addColorStop(1, 'rgba(240,110,24,0)');
  c.fillStyle = g; c.beginPath();
  c.moveTo(x, y + 6 * s);
  c.bezierCurveTo(x - 20 * s, y - 6 * s, x - 15 * s * f, y - 34 * s, x, y - 52 * s * f);
  c.bezierCurveTo(x + 15 * s * f, y - 34 * s, x + 20 * s, y - 6 * s, x, y + 6 * s);
  c.fill(); c.restore();
}


// The Jagannath temple is a rekha deul: a tall curvilinear tower that leans IN as it rises,
// banded in horizontal bhumis, capped by the ribbed amalaka, the kalasa and the chakra, with
// the jagamohana roof stepped in front of it. A triangle reads as a party hat.
function deul(c, x, base, h, t, col = 'rgba(58,40,30,.9)', flag = 1) {
  const u = (v) => base - h * v;                      // v = 0 at the ground, 1 at the neck
  const wid = (v) => (h * .30) * Math.pow(1 - v, .62) + h * .055;
  c.save(); c.fillStyle = col;
  c.beginPath();
  c.moveTo(x - wid(0), u(0));
  for (let i = 1; i <= 40; i++) { const v = i / 40; c.lineTo(x - wid(v), u(v)); }
  for (let i = 40; i >= 0; i--) { const v = i / 40; c.lineTo(x + wid(v), u(v)); }
  c.closePath(); c.fill();
  c.save(); c.clip();                                  // the bhumi bands, inside the tower
  c.strokeStyle = 'rgba(0,0,0,.22)'; c.lineWidth = Math.max(2, h * .008);
  for (let k = 1; k < 9; k++) { const v = k / 9;
    c.beginPath(); c.moveTo(x - h, u(v)); c.lineTo(x + h, u(v)); c.stroke(); }
  c.strokeStyle = 'rgba(255,230,190,.10)'; c.lineWidth = Math.max(1.5, h * .006);
  for (let k = -3; k <= 3; k++) {                      // the rekha ribs running up it
    c.beginPath();
    for (let i = 0; i <= 40; i++) { const v = i / 40;
      const px = x + k * wid(v) * .3, py = u(v);
      i ? c.lineTo(px, py) : c.moveTo(px, py); } c.stroke(); }
  c.restore();
  const nv = 1, nw = wid(1);
  c.beginPath(); c.ellipse(x, u(nv), nw * 1.9, h * .040, 0, 0, 7); c.fill();   // amalaka
  c.save(); c.globalAlpha = .4; c.strokeStyle = '#000'; c.lineWidth = Math.max(1.5, h * .005);
  for (let k = -4; k <= 4; k++) {
    c.beginPath(); c.moveTo(x + k * nw * .42, u(nv) - h * .036);
    c.lineTo(x + k * nw * .42, u(nv) + h * .036); c.stroke(); } c.restore();
  c.beginPath();                                       // kalasa
  c.moveTo(x - nw * .7, u(nv) - h * .036);
  c.bezierCurveTo(x - nw * .5, u(nv) - h * .092, x + nw * .5, u(nv) - h * .092,
                  x + nw * .7, u(nv) - h * .036);
  c.closePath(); c.fill();
  // the jagamohana, stepped, in front and lower
  const jw = h * .40, jh = h * .40;
  for (let k = 0; k < 5; k++) {
    const w2 = jw * (1 - k * .16), yy = base - jh * (k / 5) - jh * .2;
    c.fillRect(x - w2, yy, w2 * 2, jh * .22); }
  c.fillRect(x - jw, base - jh * .22, jw * 2, jh * .22);
  c.restore();
  const cy = base - h - h * .055;
  c.fillStyle = '#e8c477';                             // the chakra
  c.beginPath(); c.arc(x, cy, h * .030, 0, 7); c.fill();
  c.strokeStyle = '#e8c477'; c.lineWidth = Math.max(1.5, h * .006);
  for (let k = 0; k < 8; k++) { const A = k / 8 * Math.PI * 2;
    c.beginPath(); c.moveTo(x + Math.cos(A) * h * .030, cy + Math.sin(A) * h * .030);
    c.lineTo(x + Math.cos(A) * h * .048, cy + Math.sin(A) * h * .048); c.stroke(); }
  if (flag) { c.save(); c.globalAlpha = .92; c.fillStyle = '#c4201a';
    c.strokeStyle = '#d8c69e'; c.lineWidth = Math.max(2, h * .006);
    c.beginPath(); c.moveTo(x, cy - h * .030); c.lineTo(x, cy - h * .105); c.stroke();
    c.beginPath(); c.moveTo(x, cy - h * .105);
    c.quadraticCurveTo(x + h * .10 + Math.sin(t * 1.7) * h * .016, cy - h * .094,
                       x + h * .17, cy - h * .078);
    c.lineTo(x, cy - h * .052); c.closePath(); c.fill(); c.restore(); }
}

// ═══════════════════════════════════════════════════════════ M2 · the panjika
// Built on Panchuka's own palm-leaf engine, not an imitation of it: real leaves with fibre,
// mottling, burnt ends and cord holes, lying on the red silk bastani they are kept in. Every
// mark is INCISED - a soot groove with a pale lip under it, the way a stylus cuts a leaf.
// Nothing is drawn below y 1300, so the caption band stays empty.
const SOOT = '#2a1b10', LIP = 'rgba(255,240,205,.55)';
function incise(c, path, w = 2.4, a = 1) {
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.globalAlpha = a;
  c.strokeStyle = LIP; c.lineWidth = w * .9;
  c.translate(.9, 1.1); c.beginPath(); path(c); c.stroke(); c.translate(-.9, -1.1);
  c.strokeStyle = SOOT; c.lineWidth = w; c.beginPath(); path(c); c.stroke(); c.restore();
}
function inciseText(c, txt, x, y, font, a = 1) {
  c.save(); c.globalAlpha = a; c.font = font; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.fillStyle = LIP; c.fillText(txt, x + 1, y + 1.4);
  c.fillStyle = SOOT; c.fillText(txt, x, y); c.restore();
}
// a line of script, incised: real stroke shapes, not one zigzag repeated
function script(c, x0, x1, y, seed, a = .9) {
  let x = x0;
  for (let k = 0; x < x1 - 34; k++) {
    const sd = seed * 131 + k, h = 13 + R(sd) * 7, w = 19 + R(sd + 1) * 13;
    const kind = Math.floor(R(sd + 6) * 4);
    incise(c, (p) => {
      if (kind === 0) {                                  // a bowl under the head-line
        p.moveTo(x, y - h); p.bezierCurveTo(x - 3, y, x + w + 3, y, x + w, y - h);
      } else if (kind === 1) {                           // a closed loop with a stem
        p.moveTo(x + w * .5, y - h);
        p.bezierCurveTo(x - 4, y - h * .6, x + 2, y + 3, x + w * .5, y);
        p.bezierCurveTo(x + w - 2, y + 3, x + w + 4, y - h * .6, x + w * .5, y - h);
        p.moveTo(x + w, y - h); p.lineTo(x + w, y + h * .35);
      } else if (kind === 2) {                           // a bowl with a leg
        p.moveTo(x, y - h); p.bezierCurveTo(x - 3, y, x + w * .7, y, x + w * .62, y - h * .5);
        p.moveTo(x + w * .62, y - h * .5); p.lineTo(x + w, y + h * .4);
      } else {                                           // two small bowls joined
        p.moveTo(x, y - h); p.bezierCurveTo(x - 2, y - 1, x + w * .42, y - 1, x + w * .44, y - h);
        p.bezierCurveTo(x + w * .46, y - 1, x + w + 2, y - 1, x + w, y - h);
      }
    }, 2.4, a);
    incise(c, (p) => { p.moveTo(x - 2, y - h - 1); p.lineTo(x + w + 2, y - h - 1); }, 2.2, a);
    if (R(sd + 3) > .8) incise(c, (p) => {               // an occasional vowel sign below
      p.moveTo(x + w * .5, y + 3); p.bezierCurveTo(x + w * .3, y + 9, x + w * .7, y + 11,
        x + w * .5, y + h * .55); }, 1.9, a * .85);
    x += w + 8 + R(sd + 4) * 6;
    if (R(sd + 5) > .88) x += 13;
  }
}

// Dhanu is a bow with the arrow on the string; Makara is the sea-creature with a crocodile
// head and a coiled fish tail. Drawn, not spelled: the sun visibly leaves one and enters the
// other, which is the whole event of the day.
function bowMark(c, x, y, s, a) {
  incise(c, (p) => {                                   // the bow, strung
    p.moveTo(x + 26 * s, y - 56 * s);
    p.bezierCurveTo(x - 30 * s, y - 30 * s, x - 30 * s, y + 30 * s, x + 26 * s, y + 56 * s);
  }, 3.4 * s, a);
  incise(c, (p) => { p.moveTo(x + 26 * s, y - 56 * s); p.lineTo(x + 26 * s, y + 56 * s); }, 2 * s, a * .8);
  incise(c, (p) => {                                   // the arrow across it
    p.moveTo(x + 4 * s, y); p.lineTo(x + 78 * s, y);
    p.moveTo(x + 78 * s, y); p.lineTo(x + 62 * s, y - 11 * s);
    p.moveTo(x + 78 * s, y); p.lineTo(x + 62 * s, y + 11 * s);
    p.moveTo(x + 10 * s, y); p.lineTo(x - 2 * s, y - 9 * s);
    p.moveTo(x + 10 * s, y); p.lineTo(x - 2 * s, y + 9 * s);
  }, 2.8 * s, a);
}
function makaraMark(c, x, y, s, a) {
  // The first attempt was a tangle of thin strokes and read as a snail. A makara reads from
  // its SILHOUETTE: one long body curving down into a raised forked tail, a blunt snout with
  // the jaw open, one eye. Fewer marks, bigger, and the body carries weight.
  const body = (p) => {
    p.moveTo(x - 118 * s, y - 34 * s);                 // top of the snout
    p.bezierCurveTo(x - 62 * s, y - 56 * s, x + 10 * s, y - 52 * s, x + 54 * s, y - 20 * s);
    p.bezierCurveTo(x + 92 * s, y + 8 * s, x + 96 * s, y + 44 * s, x + 74 * s, y + 70 * s);
    p.bezierCurveTo(x + 58 * s, y + 46 * s, x + 30 * s, y + 36 * s, x + 2 * s, y + 38 * s);
    p.bezierCurveTo(x - 46 * s, y + 42 * s, x - 86 * s, y + 20 * s, x - 96 * s, y - 6 * s);
    p.lineTo(x - 118 * s, y - 34 * s);
  };
  c.save(); c.globalAlpha = a * .17; c.fillStyle = SOOT;   // the body has weight, not outline
  c.beginPath(); body(c); c.fill(); c.restore();
  incise(c, body, 3.6 * s, a);
  incise(c, (p) => {                                    // the jaw, open under the snout
    p.moveTo(x - 112 * s, y - 20 * s);
    p.bezierCurveTo(x - 86 * s, y - 2 * s, x - 56 * s, y + 2 * s, x - 34 * s, y - 4 * s);
  }, 3 * s, a);
  incise(c, (p) => {                                    // four teeth along it
    for (let k = 0; k < 4; k++) {
      p.moveTo(x - 100 * s + k * 20 * s, y - 14 * s + k * 3 * s);
      p.lineTo(x - 94 * s + k * 20 * s, y - 2 * s + k * 3 * s); }
  }, 2.1 * s, a * .9);
  c.save(); c.globalAlpha = a; c.fillStyle = SOOT;       // the eye, solid so it holds
  c.beginPath(); c.arc(x - 52 * s, y - 28 * s, 6.5 * s, 0, 7); c.fill(); c.restore();
  incise(c, (p) => { p.arc(x - 52 * s, y - 28 * s, 13 * s, 0, 7); }, 2.4 * s, a * .8);
  incise(c, (p) => {                                    // the tail, forked and raised
    p.moveTo(x + 74 * s, y + 70 * s);
    p.bezierCurveTo(x + 104 * s, y + 52 * s, x + 126 * s, y + 20 * s, x + 122 * s, y - 14 * s);
    p.moveTo(x + 74 * s, y + 70 * s);
    p.bezierCurveTo(x + 110 * s, y + 80 * s, x + 136 * s, y + 74 * s, x + 148 * s, y + 52 * s);
  }, 4 * s, a);
}

function m2(c, t) {
  drawBoard(c, 1);                                    // the red silk the bundle is kept in
  const u = ss(seg(t, 0, 1));
  const LX = 90, LW = 900, LH = 206, LY = 300;
  for (let i = 0; i < 5; i++) {                       // five leaves, fanned slightly
    const ly = LY + i * 222;
    drawLeaf(c, LX + (i % 2 ? 10 : -6), ly, LW, LH, 11 + i * 3, (i - 2) * .006);
  }
  // the cord through both cord-holes, running the whole bundle
  for (const hx of [LX + 70, LX + LW - 70]) {
    incise(c, (p) => { p.moveTo(hx, LY - 20); p.lineTo(hx, LY + 1010); }, 5, .5);
    c.save(); c.strokeStyle = '#c2a371'; c.lineWidth = 7; c.lineCap = 'round';
    c.beginPath(); c.moveTo(hx, LY + 1000);                 // the cord runs on and is tied off
    c.bezierCurveTo(hx + 26, 1460, hx - 70, 1640, hx + (hx < 540 ? 40 : -40), 1930);
    c.stroke();
    c.strokeStyle = 'rgba(70,40,14,.3)'; c.lineWidth = 2; c.setLineDash([4, 5]); c.stroke();
    c.restore(); }
  // the script: four ruled lines per leaf
  for (let i = 0; i < 5; i++) {
    const ly = LY + i * 222 + (i % 2 ? 10 : -6);
    for (let r = 0; r < 4; r++) {
      let a0 = LX + 104, a1 = LX + LW - 104;
      if (i === 1) a0 = LX + 330;                      // the bow's leaf, kept clear on the left
      if (i === 3) a1 = LX + LW - 430;                 // the makara's leaf, clear on the right
      script(c, a0, a1, ly + 48 + r * 42, i * 7 + r);
    }
  }
  // the middle leaf is the one that matters: the sun crossing out of Dhanu into Makar.
  // The crossing is the whole subject of the day, so it is the only gold on the page.
  const my = LY + 2 * 222 - 6, cy = my + LH / 2;
  const sx = lerp(LX + 250, LX + LW - 250, u);
  c.save(); c.globalCompositeOperation = 'lighter';
  const gl = c.createRadialGradient(sx, cy, 2, sx, cy, 210);
  gl.addColorStop(0, 'rgba(255,214,120,.5)'); gl.addColorStop(1, 'rgba(255,214,120,0)');
  c.fillStyle = gl; c.fillRect(sx - 220, cy - 220, 440, 440); c.restore();
  const gd = c.createRadialGradient(sx - 14, cy - 14, 1, sx, cy, 46);
  gd.addColorStop(0, '#fff3c0'); gd.addColorStop(.5, '#e9b949'); gd.addColorStop(1, '#9a6a14');
  c.fillStyle = gd; c.beginPath(); c.arc(sx, cy, 46, 0, 7); c.fill();
  c.save(); c.beginPath(); c.arc(sx, cy, 46, 0, 7); c.clip();
  c.strokeStyle = 'rgba(120,80,14,.3)'; c.lineWidth = 1.6;
  for (let k = 0; k < 9; k++) {                              // beaten, not cast
    c.beginPath(); c.arc(sx - 10 + R(k) * 20, cy - 10 + R(k + 4) * 20, 10 + k * 5,
      R(k + 7) * 6, R(k + 7) * 6 + 2.2); c.stroke(); }
  c.fillStyle = 'rgba(255,248,214,.45)';
  c.beginPath(); c.ellipse(sx - 15, cy - 17, 17, 11, -.5, 0, 7); c.fill(); c.restore();
  incise(c, (p) => { p.arc(sx, cy, 46, 0, 7); }, 2.6, .8);
  for (let k = 0; k < 12; k++) { const A = k / 12 * 7;        // its rays, incised not drawn
    incise(c, (p) => { p.moveTo(sx + Math.cos(A) * 54, cy + Math.sin(A) * 54);
      p.lineTo(sx + Math.cos(A) * (72 + R(k) * 12), cy + Math.sin(A) * (72 + R(k) * 12)); }, 2, .7); }
  // the sign it leaves and the sign it enters, each large on its own leaf, so the crossing
  // is something you watch rather than something you read
  bowMark(c, LX + 214, LY + 222 + LH / 2 - 6, 1.05, .92 - u * .34);
  makaraMark(c, LX + LW - 262, LY + 3 * 222 + LH / 2 + 2, .98, .5 + u * .46);
  caption(c, ['Today the sun changes house.'], 'leaf', 1);
}

// ═══════════════════════════════════════════════════════════ M3 · the hearth gone cold
// Same leaf, new mark-making: brush instead of stylus. The ruled line of M2 becomes the
// floor this hearth stands on, so the ground never changes - only what is drawn on it.
function m3(c, t) {
  leafGround(c, .6);
  c.save(); c.globalAlpha = .55; c.fillStyle = '#efe2c0'; c.fillRect(0, 0, W, H); c.restore();
  const u = ss(seg(t, 0, 1));
  brush(c, [[0, 1340], [300, 1336], [700, 1344], [W, 1338]], 6, .62);   // M2's line, kept
  // the chulha, built up in masses the way a brush builds it - a body, then its mouth,
  // then the dry edge. It sits on the line, not above it.
  c.save(); c.globalAlpha = .9;
  const bod = c.createLinearGradient(260, 0, 700, 0);
  bod.addColorStop(0, '#2a2016'); bod.addColorStop(.42, '#5a4a36'); bod.addColorStop(1, '#241b12');
  c.fillStyle = bod; c.beginPath();
  c.moveTo(252, 1338); c.lineTo(276, 1108);
  c.bezierCurveTo(360, 1056, 590, 1056, 676, 1108);
  c.lineTo(700, 1338); c.closePath(); c.fill(); c.restore();
  brush(c, [[252, 1338], [276, 1108], [380, 1062], [500, 1052], [620, 1070], [676, 1108], [700, 1338]], 9, .85);
  const mg = c.createLinearGradient(0, 1180, 0, 1338);          // its mouth, open to the ash
  mg.addColorStop(0, '#0d0a06'); mg.addColorStop(.62, '#1c140c'); mg.addColorStop(1, '#2e2114');
  c.fillStyle = mg; c.beginPath();
  c.moveTo(344, 1338); c.lineTo(356, 1218);
  c.quadraticCurveTo(476, 1178, 598, 1218); c.lineTo(610, 1338); c.closePath(); c.fill();
  c.save(); c.globalAlpha = .5; c.fillStyle = '#efe6cc';        // the rim of the pot ring
  c.beginPath(); c.ellipse(476, 1058, 118, 24, 0, 0, 7); c.fill(); c.restore();
  brush(c, [[358, 1058], [476, 1040], [594, 1058]], 6, .6);
  // the pot, overturned beside it, because nothing is cooking
  c.save(); c.globalAlpha = .85; c.fillStyle = '#4a3c2a';
  c.beginPath(); c.ellipse(840, 1282, 92, 74, .22, Math.PI, 0); c.fill(); c.restore();
  brush(c, [[752, 1292], [800, 1212], [888, 1210], [930, 1286]], 7, .7);
  brush(c, Array.from({ length: 26 }, (_, i) => { const v = i / 25;
    return [476 + Math.sin(v * 4.2 + 1.1) * 150 * v, 1250 - v * 1010]; }),
    3.5, .3 * (1 - u * .3), '86,76,60');
  caption(c, ['The fire has gone out.'], 'paper', 1);
}

// ═══════════════════════════════════════════════════════════ M4 · the coal is carried
// We never left the coal: it brightens until its light is the whole frame, and the frame
// it fills is a dark kitchen. No cut - an exposure change.
function m4(c, t) {
  const g = c.createRadialGradient(540, 1180, 20, 540, 1180, 1200);
  g.addColorStop(0, '#3c1d09'); g.addColorStop(.45, '#1b0e05'); g.addColorStop(1, '#090402');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  const u = ss(seg(t, 0, 1));
  // a hand, carrying the coal on a shard of pot
  c.save();
  const hg4 = c.createLinearGradient(380, 1240, 620, 1480);
  hg4.addColorStop(0, '#c98d55'); hg4.addColorStop(.42, '#8a5730'); hg4.addColorStop(1, '#2e1c0d');
  c.fillStyle = hg4;
  c.beginPath(); c.moveTo(262, 1560);                   // the forearm
  c.bezierCurveTo(320, 1400, 420, 1310, 512, 1270);
  c.bezierCurveTo(560, 1250, 614, 1270, 622, 1310);     // the heel of the hand
  c.bezierCurveTo(628, 1352, 586, 1382, 540, 1392);
  c.bezierCurveTo(470, 1410, 404, 1470, 388, 1560); c.closePath(); c.fill();
  for (let k = 0; k < 4; k++) {                         // four fingers curled over the shard
    const fx = 544 + k * 25, fy = 1282 + k * 17;
    const fgd = c.createLinearGradient(fx - 26, fy - 14, fx + 26, fy + 14);
    fgd.addColorStop(0, '#d89a60'); fgd.addColorStop(1, '#6b4225');
    c.fillStyle = fgd;
    c.beginPath(); c.ellipse(fx, fy, 31, 14, -.46 + k * .05, 0, 7); c.fill();
    c.strokeStyle = 'rgba(40,22,10,.45)'; c.lineWidth = 2;
    c.beginPath(); c.ellipse(fx, fy, 31, 14, -.46 + k * .05, 0, 7); c.stroke(); }
  c.fillStyle = '#e0a36a';                              // the thumb, over the top
  c.beginPath(); c.ellipse(500, 1330, 40, 17, .5, 0, 7); c.fill();
  c.fillStyle = '#3d2a16';                             // the shard
  c.beginPath(); c.ellipse(596, 1236, 78, 22, -.12, 0, 7); c.fill();
  c.restore();
  emberGlow(c, 596, 1222, 260, .95, '255,122,30');
  c.fillStyle = '#ff7a1e'; c.beginPath(); c.ellipse(596, 1222, 34, 15, -.12, 0, 7); c.fill();
  c.fillStyle = '#ffd089'; c.beginPath(); c.ellipse(592, 1219, 19, 8, -.12, 0, 7); c.fill();
  for (let i = 0; i < 26; i++) {                       // sparks going up off it
    const v = (t * .5 + R(i)) % 1;
    const sx = 596 + Math.sin(v * 7 + i) * 60 * v, sy = 1216 - v * 820;
    c.globalAlpha = (1 - v) * .8;
    c.fillStyle = i % 3 ? '#ffb košice'.slice(0, 7) : '#ffd79a';
    c.fillStyle = i % 3 ? '#ffb055' : '#ffd79a';
    c.beginPath(); c.arc(sx, sy, 1.6 + R(i + 3) * 2.6, 0, 7); c.fill(); }
  c.globalAlpha = 1;
  // the second hearth it is going to, just lit at the edge of the light
  c.save(); c.globalAlpha = .55 + .45 * u;
  const h2 = c.createLinearGradient(740, 0, 1060, 0);
  h2.addColorStop(0, '#1d1206'); h2.addColorStop(.45, '#422a14'); h2.addColorStop(1, '#170d05');
  c.fillStyle = h2;
  c.beginPath(); c.moveTo(748, 1560); c.lineTo(768, 1318);
  c.quadraticCurveTo(900, 1272, 1032, 1318); c.lineTo(1052, 1560); c.closePath(); c.fill();
  c.fillStyle = '#090501';
  c.beginPath(); c.moveTo(828, 1560); c.lineTo(840, 1414);
  c.quadraticCurveTo(900, 1388, 960, 1414); c.lineTo(972, 1560); c.closePath(); c.fill();
  c.restore();
  emberGlow(c, 900, 1400, 180 * u, .5 * u, '255,140,40');
  caption(c, ['So it is carried.'], 'night', 1);
}

// ═══════════════════════════════════════════════════════════ M5 · a plate fills
// The flame that caught in M4 is now under this pot. Its light is the only light.
function m5(c, t) {
  const g = c.createRadialGradient(470, 1240, 20, 470, 1240, 1150);
  g.addColorStop(0, '#30190a'); g.addColorStop(.42, '#170c05'); g.addColorStop(1, '#070301');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  const u = ss(seg(t, 0, 1));
  // the hearth, lit now
  c.fillStyle = '#3f2411';
  c.beginPath(); c.moveTo(228, 1560); c.lineTo(250, 1310);
  c.quadraticCurveTo(430, 1264, 612, 1310); c.lineTo(634, 1560); c.closePath(); c.fill();
  flameShape(c, 400, 1420, 2.4, t, 1, 1); flameShape(c, 470, 1432, 1.7, t, .9, 4);
  // the pot on it
  const pg = c.createLinearGradient(300, 0, 560, 0);
  pg.addColorStop(0, '#241a0c'); pg.addColorStop(.4, '#6f5a30'); pg.addColorStop(1, '#201708');
  c.fillStyle = pg; c.beginPath();
  c.moveTo(360, 1288); c.bezierCurveTo(286, 1222, 300, 1104, 430, 1092);
  c.bezierCurveTo(560, 1104, 574, 1222, 500, 1288); c.closePath(); c.fill();
  c.fillStyle = '#87713f'; c.beginPath(); c.ellipse(430, 1090, 76, 19, 0, 0, 7); c.fill();
  c.fillStyle = '#efe0b4'; c.beginPath(); c.ellipse(430, 1086, 62, 14, 0, 0, 7); c.fill();
  ribbon(c, Array.from({ length: 44 }, (_, i) => { const v = i / 43;
    return [430 + Math.sin(v * 4.4 + t * .9) * 70 * v, 1070 - v * 700]; }),
    { a: .4, w: 26, t, strands: 9, taper: .5, swell: 2, col: '255,238,206' });
  // the plate being filled, and the hand holding the ladle over it
  c.fillStyle = '#23200f'; c.beginPath(); c.ellipse(790, 1444, 162, 44, 0, 0, 7); c.fill();
  c.fillStyle = '#7f6c33'; c.beginPath(); c.ellipse(790, 1432, 154, 40, 0, 0, 7); c.fill();
  c.save(); c.beginPath(); c.ellipse(790, 1432, 154, 40, 0, 0, 7); c.clip();
  c.fillStyle = '#e8cd7e';
  c.beginPath(); c.ellipse(790, 1428 - 18 * u, 112 * (.4 + .6 * u), 34 * (.4 + .6 * u), 0, 0, 7); c.fill();
  c.restore();
  c.fillStyle = '#ead07e';                              // the pour
  c.save(); c.globalAlpha = .9;
  c.beginPath(); c.moveTo(780, 1240); c.lineTo(800, 1240);
  c.lineTo(806, 1416); c.lineTo(774, 1416); c.closePath(); c.fill(); c.restore();
  c.fillStyle = '#6b4526';                              // the ladle, and the hand on it
  c.save(); c.translate(820, 1198); c.rotate(.42);
  c.fillRect(-14, -8, 220, 16);
  c.beginPath(); c.ellipse(-26, 10, 52, 30, 0, 0, 7); c.fill(); c.restore();
  emberGlow(c, 440, 1400, 460, .34, '255,138,42');
  caption(c, ['A son’s plate is filled.'], 'night', 1);
}

// ═══════════════════════════════════════════════════════════ M6 · sheltered
// The same flame, close. A hand around it against the wind. Nothing else in the frame.
function m6(c, t) {
  c.fillStyle = '#0a0603'; c.fillRect(0, 0, W, H);
  emberGlow(c, 540, 1060, 760, .5, '255,132,38');
  // the diya
  c.save();
  const bg = c.createLinearGradient(400, 0, 680, 0);
  bg.addColorStop(0, '#452d0e'); bg.addColorStop(.38, '#c08a3a');
  bg.addColorStop(.66, '#7d5520'); bg.addColorStop(1, '#2e1d08');
  c.fillStyle = bg;
  c.beginPath(); c.ellipse(540, 1200, 160, 78, 0, 0, Math.PI); c.fill();
  c.fillStyle = '#d3a04a'; c.beginPath(); c.ellipse(540, 1200, 160, 40, 0, 0, 7); c.fill();
  c.fillStyle = '#2a1806'; c.beginPath(); c.ellipse(540, 1200, 128, 28, 0, 0, 7); c.fill();
  c.fillStyle = '#9d7a36'; c.beginPath(); c.ellipse(424, 1186, 36, 13, -.26, 0, 7); c.fill();
  c.restore();
  flameShape(c, 424, 1160, 3.4, t, 1, 2);
  // the hand curved round it, lit from inside, dark on the outside
  c.save();
  const hg = c.createLinearGradient(640, 1000, 880, 1180);
  hg.addColorStop(0, '#d79a62'); hg.addColorStop(.42, '#8d5a30'); hg.addColorStop(1, '#2d1a0c');
  c.fillStyle = hg;
  c.beginPath(); c.moveTo(900, 1500);
  c.bezierCurveTo(760, 1400, 650, 1250, 648, 1090);
  c.bezierCurveTo(646, 1000, 700, 950, 760, 972);
  c.bezierCurveTo(812, 992, 830, 1060, 818, 1120);
  c.bezierCurveTo(846, 1070, 902, 1062, 930, 1100);
  c.bezierCurveTo(980, 1170, 1000, 1360, 1010, 1500);
  c.closePath(); c.fill();
  c.strokeStyle = 'rgba(255,190,120,.5)'; c.lineWidth = 5;   // rim light from the flame
  c.beginPath(); c.moveTo(648, 1090);
  c.bezierCurveTo(646, 1000, 700, 950, 760, 972); c.stroke();
  c.restore();
  caption(c, ['Keep it from the wind.'], 'night', 1);
}

// ═══════════════════════════════════════════════════════════ M7 · the flame pales
// Watercolour. The flame does not end: it loses its heat and becomes the first light of
// the sky, and the same shape is the sun on the horizon. Carried out by the temple finial.
function m7(c, t) {
  const sky = c.createLinearGradient(0, 0, 0, H);
  sky.addColorStop(0, '#2b3a63'); sky.addColorStop(.3, '#6a6d8c');
  sky.addColorStop(.56, '#c99a7e'); sky.addColorStop(.74, '#efc389');
  sky.addColorStop(1, '#f5dcb0');
  c.fillStyle = sky; c.fillRect(0, 0, W, H);
  c.save();                                               // wet-in-wet blooms
  for (let i = 0; i < 46; i++) {
    const x = R(i) * W, y = 200 + R(i + 3) * 1200, r = 90 + R(i + 7) * 260;
    const g = c.createRadialGradient(x, y, 1, x, y, r);
    const col = i % 3 === 0 ? '226,150,104' : i % 3 === 1 ? '120,128,166' : '244,214,166';
    g.addColorStop(0, `rgba(${col},${.05 + R(i + 11) * .09})`);
    g.addColorStop(1, `rgba(${col},0)`);
    c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
  c.restore();
  const u = ss(seg(t, 0, 1));
  // the sun, which is the flame with its heat gone
  const sy = 1180 - u * 70;
  emberGlow(c, 540, sy, 420, .5, '255,186,110');
  c.fillStyle = 'rgba(248,204,142,.95)';
  c.beginPath(); c.arc(540, sy, 96, 0, 7); c.fill();
  // the horizon, one loaded wash
  c.save(); c.globalAlpha = .55; c.fillStyle = '#9a7b5a';
  c.fillRect(0, 1286, W, 60); c.restore();
  c.save(); c.globalAlpha = .4; c.fillStyle = '#6f553c'; c.fillRect(0, 1330, W, H); c.restore();
  // the temple. Its kalasa stands exactly where the flame's tip was, so the eye does not
  // move when the fire becomes the tower.
  c.save(); c.fillStyle = 'rgba(58,40,30,.88)'; c.fillRect(190, 1250, 700, 86); c.restore();
  deul(c, 540, 1300, 760, t, 'rgba(56,38,28,.9)', 1);
  // crows, carrying the eye up to the finial
  c.save(); c.strokeStyle = 'rgba(40,30,26,.6)'; c.lineWidth = 3; c.lineCap = 'round';
  for (let i = 0; i < 7; i++) { const bx = 180 + i * 130, by = 360 + R(i) * 180;
    c.beginPath(); c.moveTo(bx - 14, by);
    c.quadraticCurveTo(bx - 6, by - 9, bx, by - 2);
    c.quadraticCurveTo(bx + 6, by - 9, bx + 14, by); c.stroke(); }
  c.restore();
  caption(c, ['By first light it is ready.'], 'screen', 1);
}

// ═══════════════════════════════════════════════════════════ M8 · Pahili Bhoga, in gold
// The sun becomes beaten gold on a black ground, and the gold unwinds into three ribbons:
// khechudi, pitha, muan - the three things of the first offering.
function m8(c, t) {
  c.fillStyle = '#080502'; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .5;                            // leaf is never flat
  for (let i = 0; i < 300; i++) {
    c.fillStyle = `rgba(${180 + R(i) * 60 | 0},${130 + R(i + 1) * 60 | 0},60,.05)`;
    c.fillRect(R(i + 2) * W, R(i + 5) * H, 2 + R(i) * 70, 2 + R(i + 3) * 70); }
  c.restore();
  const u = ss(seg(t, 0, 1));
  const gg = c.createLinearGradient(300, 500, 780, 980);
  gg.addColorStop(0, '#7a5312'); gg.addColorStop(.26, '#f6e3a6');
  gg.addColorStop(.52, '#d2a53f'); gg.addColorStop(.78, '#f3dd9c'); gg.addColorStop(1, '#6d4a10');
  emberGlow(c, 540, 740, 520, .3, '226,170,70');
  c.fillStyle = gg; c.beginPath(); c.arc(540, 740, 230, 0, 7); c.fill();
  c.save(); c.globalAlpha = .3; c.strokeStyle = '#2a1c06'; c.lineWidth = 2;
  for (let i = 0; i < 26; i++) {                           // the hammer marks
    c.beginPath(); c.arc(540, 740, 24 + i * 8, R(i) * 6, R(i) * 6 + 1.6); c.stroke(); }
  c.restore();
  // three ribbons unwinding from its lower edge and braiding back together
  const names = ['khechudi', 'pitha', 'muan'];
  for (let k = 0; k < 3; k++) {
    const P = []; for (let i = 0; i < 60; i++) { const v = i / 59;
      const fan = Math.sin(v * Math.PI * .8) * 300;
      P.push([540 + (k - 1) * fan + Math.sin(v * 4 + t + k * 2) * 12, 1230 + v * 400]); }
    c.save(); c.strokeStyle = gg; c.lineWidth = 16 - k * 3; c.globalAlpha = .9; c.lineCap = 'round';
    c.beginPath(); c.moveTo(P[0][0], P[0][1]);
    for (let i = 1; i < P.length; i++) c.lineTo(P[i][0], P[i][1]);
    c.stroke(); c.restore();
    const e = P[P.length - 1];
    label(c, names[k], e[0], e[1] + 46, 34, '#efd48c', 'rgba(0,0,0,.95)', .9, 400);
  }
  // the words go on the dark, not on the gold - gold on gold cannot be read
  c.save();
  c.font = 'italic 600 104px "CormorantG"'; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.shadowColor = 'rgba(0,0,0,.9)'; c.shadowBlur = 26;
  c.fillStyle = '#f3dd9c'; c.fillText('Pahili Bhoga', 540, 1120);
  c.shadowBlur = 0; c.fillText('Pahili Bhoga', 540, 1120);
  c.restore();
  c.save(); c.strokeStyle = 'rgba(226,170,70,.5)'; c.lineWidth = 2;
  c.beginPath(); c.moveTo(250, 1188); c.lineTo(830, 1188); c.stroke(); c.restore();
  caption(c, ['The first offering of the month.'], 'night', 1);
}

// ═══════════════════════════════════════════════════════════ M9 · she comes back
// Sunrise on the lane, Lakshmi returning, and the camera carries straight back in through
// the same door to the same plate. The last frame IS the first frame.
function m9(c, t) {
  // Killed the wide lane: beige blocks, a caption lying on the floor, and the four rings I
  // had used as jhoti, which read as a car badge. This is the threshold itself, close.
  // A house says Lakshmi is back by being lit and by having its doorstep drawn. The diya on
  // the step is the diya M1 opened on, so the film closes where it started.
  const u = ss(seg(t, 0, 1));
  c.fillStyle = '#120b06'; c.fillRect(0, 0, W, H);
  // the wall, with its own grain
  const wall = c.createLinearGradient(0, 300, 0, 1300);
  wall.addColorStop(0, '#2a1a0d'); wall.addColorStop(.6, '#482d16'); wall.addColorStop(1, '#5a3a1d');
  c.fillStyle = wall; c.fillRect(0, 0, W, 1300);
  c.save(); c.globalAlpha = .1;
  for (let i = 0; i < 900; i++) {
    c.fillStyle = R(i) > .5 ? '#000' : '#c79a62';
    c.fillRect(R(i + 1) * W, R(i + 2) * 1300, 1 + R(i) * 5, 1 + R(i + 3) * 3); }
  c.restore();
  // the doorway, open, with first light behind it
  const DX = 300, DW = 480, DY = 190, DH = 1110;
  const inner = c.createLinearGradient(DX, DY, DX, DY + DH);
  inner.addColorStop(0, '#f7e3b4'); inner.addColorStop(.42, '#f0c47e');
  inner.addColorStop(1, '#d0923f');
  c.fillStyle = inner; c.fillRect(DX, DY, DW, DH);
  c.save(); c.beginPath(); c.rect(DX, DY, DW, DH); c.clip();
  c.fillStyle = 'rgba(120,78,36,.26)'; c.fillRect(DX, DY + DH * .58, DW, DH);  // the lane beyond
  const sun = c.createRadialGradient(540, DY + DH * .56, 10, 540, DY + DH * .56, 420);
  sun.addColorStop(0, 'rgba(255,244,210,.85)'); sun.addColorStop(1, 'rgba(255,214,140,0)');
  c.fillStyle = sun; c.fillRect(DX, DY, DW, DH);
  c.restore();
  // the frame of the door, carved
  c.save(); c.strokeStyle = '#c8a877'; c.lineWidth = 30; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(DX - 15, DY + DH); c.lineTo(DX - 15, DY - 15);
  c.lineTo(DX + DW + 15, DY - 15); c.lineTo(DX + DW + 15, DY + DH); c.stroke();
  c.strokeStyle = 'rgba(60,36,14,.55)'; c.lineWidth = 3;
  c.beginPath(); c.moveTo(DX - 2, DY + DH); c.lineTo(DX - 2, DY - 2);
  c.lineTo(DX + DW + 2, DY - 2); c.lineTo(DX + DW + 2, DY + DH); c.stroke();
  c.restore();
  // its light falling onto the step and the floor in front
  c.save(); c.globalCompositeOperation = 'lighter';
  const pour = c.createLinearGradient(0, DY + DH, 0, 1760);
  pour.addColorStop(0, 'rgba(255,214,146,.42)'); pour.addColorStop(1, 'rgba(255,214,146,0)');
  c.fillStyle = pour;
  c.beginPath(); c.moveTo(DX, 1300); c.lineTo(DX + DW, 1300);
  c.lineTo(DX + DW + 200, 1760); c.lineTo(DX - 200, 1760); c.closePath(); c.fill();
  c.restore();
  // the step
  const stp = c.createLinearGradient(0, 1300, 0, 1420);
  stp.addColorStop(0, '#8a6232'); stp.addColorStop(1, '#4e3016');
  c.fillStyle = stp; c.fillRect(0, 1300, W, 120);
  c.fillStyle = '#2b1a0a'; c.fillRect(0, 1414, W, 10);
  // the jhoti, drawn freehand in rice paste on the step. Petals round a centre - the lotus
  // that is drawn for her, never a row of rings.
  c.save(); c.strokeStyle = 'rgba(255,250,240,.9)'; c.lineWidth = 3.2; c.lineCap = 'round';
  const jy = 1360;
  for (const jx of [540, 190, 890]) {
    const sc = jx === 540 ? 1 : .6;
    for (let k = 0; k < 12; k++) { const A = k / 12 * Math.PI * 2;
      c.beginPath(); c.moveTo(jx + Math.cos(A) * 10 * sc, jy + Math.sin(A) * 4 * sc);
      c.quadraticCurveTo(jx + Math.cos(A + .26) * 48 * sc, jy + Math.sin(A + .26) * 20 * sc,
                         jx + Math.cos(A) * 76 * sc, jy + Math.sin(A) * 30 * sc);
      c.quadraticCurveTo(jx + Math.cos(A - .26) * 48 * sc, jy + Math.sin(A - .26) * 20 * sc,
                         jx + Math.cos(A) * 10 * sc, jy + Math.sin(A) * 4 * sc); c.stroke(); }
    c.beginPath(); c.ellipse(jx, jy, 11 * sc, 5 * sc, 0, 0, 7); c.stroke();
  }
  c.restore();
  // the diya on the step - the same one the film opened on
  c.save();
  const bg = c.createLinearGradient(430, 0, 650, 0);
  bg.addColorStop(0, '#4a3010'); bg.addColorStop(.38, '#c08a3a');
  bg.addColorStop(.66, '#7d5520'); bg.addColorStop(1, '#2e1d08');
  c.fillStyle = bg; c.beginPath(); c.ellipse(540, 1272, 92, 42, 0, 0, Math.PI); c.fill();
  c.fillStyle = '#d3a04a'; c.beginPath(); c.ellipse(540, 1272, 92, 22, 0, 0, 7); c.fill();
  c.fillStyle = '#2a1806'; c.beginPath(); c.ellipse(540, 1272, 72, 15, 0, 0, 7); c.fill();
  c.fillStyle = '#9d7a36'; c.beginPath(); c.ellipse(475, 1264, 22, 8, -.26, 0, 7); c.fill();
  c.restore();
  flameShape(c, 475, 1246, 2.1, t, 1, 2);
  emberGlow(c, 475, 1230, 360, .34, '255,160,60');
  caption(c, ['Ma Lakshmi comes home.'], 'night', 1);
}

const SCENES = { 2: m2, 3: m3, 4: m4, 5: m5, 6: m6, 7: m7, 8: m8, 9: m9 };
(async () => {
  await document.fonts.load('italic 500 46px "CormorantG"');
  await document.fonts.load('600 46px "OdiaSans"');
  initLeaf();
  window.render = (t) => {
    const k = Math.round(t); ctx.clearRect(0, 0, W, H);
    (SCENES[k] || m2)(ctx, (t - k) + .5);
  };
  window.READY = true;
})();
