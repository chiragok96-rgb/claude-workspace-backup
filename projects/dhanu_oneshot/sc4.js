// ── 4. ତା'ହେଲେ ରାନ୍ଧିବେ କିଏ? — the Rosaghara, cold.  (11.51 – 13.80)
// The temple's kitchen cooks in earthen pots stacked one on another over the fire. Here the
// whole stack is up and not one of them is on a flame: the question is the picture.
// Ink on paper, one vermilion. THE ARC IS THE RIM OF THE TOPMOST POT.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk } from './common.js';
import * as K from './arc.js';

let PAPER = null; export function initSc4(img) { PAPER = img; }
function wash(c, build, o = {}) {
  const { a = .5, blur = 18, col = '26,24,26' } = o;
  c.save(); c.filter = `blur(${blur}px)`; c.globalAlpha = a; c.fillStyle = `rgba(${col},1)`;
  build(c); c.fill(); c.filter = 'none'; c.restore();
}
function brush(c, pts, w, a, col = '28,26,28', wob = 1) {
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  for (let i = 1; i < pts.length; i++) {
    const p = i / pts.length, e = Math.min(1, Math.min(p, 1 - p) / .22);
    c.globalAlpha = a * (.45 + .55 * e); c.strokeStyle = `rgba(${col},1)`;
    c.lineWidth = Math.max(.6, w * (.3 + .7 * e) * (1 + .16 * Math.sin(i * 1.7) * wob));
    c.beginPath(); c.moveTo(pts[i - 1][0], pts[i - 1][1]); c.lineTo(pts[i][0], pts[i][1]); c.stroke();
  }
  c.restore();
}
// one kudua: belly, shoulder, short neck, a rim that reads from across the room
function pot(c, x, y, s, a, k) {
  const bw = 96 * s, bh = 86 * s, nw = 40 * s;
  const body = cc => { cc.beginPath();
    cc.moveTo(x - nw, y - bh * .88);
    cc.bezierCurveTo(x - bw, y - bh * .46, cc && x - bw * 1.04, y + bh * .30, x - bw * .52, y + bh * .80);
    cc.bezierCurveTo(x - bw * .22, y + bh, x + bw * .22, y + bh, x + bw * .52, y + bh * .80);
    cc.bezierCurveTo(x + bw * 1.04, y + bh * .30, x + bw, y - bh * .46, x + nw, y - bh * .88);
    cc.closePath(); };
  wash(c, body, { a: .22 * a, blur: 14, col: '58,48,42' });
  c.save(); c.globalAlpha = a; c.strokeStyle = 'rgba(26,22,22,.92)'; c.lineWidth = 4.4 * s;
  c.lineJoin = 'round'; body(c); c.stroke();
  c.globalAlpha = a * .9; c.lineWidth = 3.6 * s;                      // the rim
  c.beginPath(); c.ellipse(x, y - bh * .9, nw * 1.26, 12 * s, 0, 0, 7); c.stroke();
  c.globalAlpha = a * .45; c.lineWidth = 2.4 * s;                     // the throwing rings
  for (let r = 0; r < 3; r++) { c.beginPath();
    c.ellipse(x, y - bh * .3 + r * 22 * s, bw * (.92 - r * .06), 9 * s, 0, .2, Math.PI - .2); c.stroke(); }
  c.globalAlpha = a * .18; c.fillStyle = '#1a1614';                   // the mouth, dark and empty
  c.beginPath(); c.ellipse(x, y - bh * .9, nw * 1.1, 9 * s, 0, 0, 7); c.fill();
  c.restore();
}
export function sc4(c, t, a) {
  const up = ss(seg(t, 11.45, 13.10));
  c.fillStyle = '#eae5d9'; c.fillRect(0, 0, W, H);
  if (PAPER) { c.save(); c.globalAlpha = .4; c.drawImage(PAPER, 0, 0, W, H); c.restore(); }
  // the soot of the kitchen wall behind it
  wash(c, cc => { cc.beginPath(); cc.moveTo(-60, -40); cc.lineTo(1140, -40); cc.lineTo(1140, 760);
    cc.bezierCurveTo(760, 830, 340, 780, -60, 850); cc.closePath(); }, { a: .30, blur: 52, col: '48,46,52' });
  // ── THE STACK. five courses, cold, the smallest on top.
  const ROW = [[1, 452, 1.52], [2, 672, 1.0], [3, 840, 1.04], [4, 1012, 1.06], [5, 1192, 1.08]];
  let n = 0;
  for (const [cnt, y, s] of ROW) {
    for (let i = 0; i < cnt; i++) {
      const x = 540 + (i - (cnt - 1) / 2) * 196 * s;
      const vis = clamp(up * 6 - (4 - n) * .8);
      if (vis > .02) pot(c, x, y, s, Math.min(1, vis), n * 7 + i);
    }
    n++;
  }
  // the oven mouths under the lowest course — all of them dark
  for (let i = 0; i < 4; i++) { const x = 540 + (i - 1.5) * 246;
    wash(c, cc => { cc.beginPath(); cc.moveTo(x - 96, 1292); cc.bezierCurveTo(x - 92, 1216, x - 54, 1186, x, 1186);
      cc.bezierCurveTo(x + 54, 1186, x + 92, 1216, x + 96, 1292); cc.closePath(); }, { a: .82 * up, blur: 7, col: '16,14,17' }); }
  brush(c, [[-40, 1294], [320, 1288], [760, 1292], [1120, 1286]], 16, .5 * up, '40,36,34', .5);
  // cold ash drifting out of them
  for (let i = 0; i < 44; i++) { const u = hh(i * 3.3);
    c.save(); c.globalAlpha = (.09 + .12 * hh(i * 7)) * up; c.fillStyle = '#8d8a86';
    c.beginPath(); c.ellipse(140 + u * 800, 1240 + hh(i * 5.1) * 56, 3 + 9 * hh(i), 2 + 4 * hh(i * 2.7), 0, 0, 7); c.fill(); c.restore(); }
  // the ladle, hung up and still, because no hand is on it
  const bx = 160;
  brush(c, [[-40, 318], [300, 308], [760, 312], [1120, 302]], 22, .5, '40,36,34', .6);
  brush(c, [[bx, 316], [bx + 6, 520], [bx + 9, 690]], 13, .78 * up, '24,22,24', .4);
  c.save(); c.globalAlpha = .88 * up; c.strokeStyle = 'rgba(24,20,20,.95)'; c.lineWidth = 5; c.lineJoin = 'round';
  c.beginPath(); c.ellipse(bx + 9, 724, 64, 24, .04, 0, 7); c.stroke();
  c.beginPath(); c.moveTo(bx - 53, 724); c.bezierCurveTo(bx - 44, 782, bx + 62, 782, bx + 73, 724); c.stroke();
  c.restore();
  // ── THE ARC is the rim of the topmost pot — the pot draws it itself, no extra line.
  // the one vermilion: the mark the cook puts on the first pot of the day. It is still on it.
  c.save(); c.globalAlpha = .92 * ss(seg(t, 12.2, 13.2));
  const vg = c.createRadialGradient(540, 392, 2, 540, 392, 26);
  vg.addColorStop(0, '#c23320'); vg.addColorStop(.6, '#a5250f'); vg.addColorStop(1, 'rgba(165,37,15,0)');
  c.fillStyle = vg; c.beginPath(); c.ellipse(540, 392, 26, 23, 0, 0, 7); c.fill(); c.restore();
  for (let i = 0; i < 26; i++) { const u = hh(i * 2.9); c.save(); c.globalAlpha = .05 + .09 * hh(i * 5);
    c.fillStyle = '#2a2830'; c.beginPath(); c.arc(120 + u * 860, 420 + hh(i * 3.7) * 760, 1.4 + 5 * hh(i * 1.3), 0, 7); c.fill(); c.restore(); }
  if (PAPER) { c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = .26; c.drawImage(PAPER, 0, 0, W, H); c.restore(); }
}
