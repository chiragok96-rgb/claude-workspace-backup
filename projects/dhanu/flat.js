// ── flat.js — the idiom the finished films actually use:
// flat colour on warm paper, thin cream linework, soft shapes with no hard outline,
// and the only lit things in frame are the lamps. No modelled 3D, no rim lights.
import { W, H, clamp, lerp, hh, mk, paper } from './common.js';

export const SAND = '#e9dcbe', GERU = '#6d1f16', CREAM = '#f3ead6';
export const RED = '#9e2b22', MUSTARD = '#c8921f', OLIVE = '#5d6b33', INDIGO = '#2e3f63';
export const SKIN = '#f2d7bb', ALTA = '#c3221f', GOLDL = '#d8a53a';

// ── the deep geru ground of rad_48: maroon, a soft breath of light behind the subject
export function geru(c, o = {}) {
  const cx = o.cx == null ? 540 : o.cx, cy = o.cy == null ? 760 : o.cy;
  c.fillStyle = o.base || '#4e150f'; c.fillRect(0, 0, W, H);
  const g = c.createRadialGradient(cx, cy, 40, cx, cy, o.r || 1180);
  g.addColorStop(0, o.hot || 'rgba(167,52,32,.95)');
  g.addColorStop(.45, 'rgba(118,34,22,.6)');
  g.addColorStop(1, 'rgba(48,16,11,0)');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.save();                                              // cloth tooth, very fine
  for (let i = 0; i < 7000; i++) { const v = hh(i * 3.1);
    c.fillStyle = `rgba(${v > .5 ? '214,140,110' : '32,10,7'},${.02 + .045 * hh(i * 7.3)})`;
    c.fillRect(hh(i * 1.9) * W, hh(i * 2.7) * H, 2, 2); }
  c.restore();
}
// ── the sand/paper ground of rad_12
export function sand(c, warm = 0) {
  paper(c, 0);
  if (warm) { c.save(); c.globalAlpha = clamp(warm); c.fillStyle = '#c69a56'; 
    c.globalCompositeOperation = 'multiply'; c.fillRect(0, 0, W, H); c.restore(); }
}

// ── jhoti linework: thin cream chalk line. Everything in rad_48 is built from these.
export function jline(c, pts, o = {}) {
  c.save(); c.globalAlpha *= (o.a == null ? 1 : o.a);
  c.strokeStyle = o.col || CREAM; c.lineWidth = o.w || 5; c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
  if (o.close) c.closePath();
  c.stroke(); c.restore();
}
export function jdots(c, pts, r = 5, o = {}) {
  c.save(); c.globalAlpha *= (o.a == null ? 1 : o.a); c.fillStyle = o.col || CREAM;
  for (const p of pts) { c.beginPath(); c.arc(p[0], p[1], r, 0, 7); c.fill(); }
  c.restore();
}
// dots spaced along a straight run
export function dotRun(c, x0, y0, x1, y1, n, r = 5, o = {}) {
  const p = []; for (let i = 0; i <= n; i++) { const u = i / n; p.push([lerp(x0, x1, u), lerp(y0, y1, u)]); }
  jdots(c, p, r, o);
}
// the repeating curl band that borders every panel in rad_48
export function curlBand(c, x0, x1, y, s = 1, o = {}) {
  c.save(); c.globalAlpha *= (o.a == null ? 1 : o.a);
  c.strokeStyle = o.col || CREAM; c.lineWidth = 4.4 * s; c.lineCap = 'round'; c.lineJoin = 'round';
  const step = 62 * s;
  for (let x = x0; x < x1 - 4; x += step) {
    c.beginPath();
    c.moveTo(x, y);
    c.bezierCurveTo(x + 10 * s, y - 24 * s, x + 44 * s, y - 24 * s, x + 44 * s, y - 6 * s);
    c.bezierCurveTo(x + 44 * s, y + 10 * s, x + 24 * s, y + 10 * s, x + 24 * s, y - 2 * s);
    c.bezierCurveTo(x + 24 * s, y - 12 * s, x + 40 * s, y - 14 * s, x + step, y);
    c.stroke();
  }
  c.restore();
}
// the pointed arch that frames a subject (rad_48)
export function arch(c, x0, x1, yTop, yBot, o = {}) {
  const mx = (x0 + x1) / 2, sh = o.sh || 230;
  jline(c, [[x0, yBot], [x0, yTop + sh]], o);
  jline(c, [[x1, yBot], [x1, yTop + sh]], o);
  c.save(); c.globalAlpha *= (o.a == null ? 1 : o.a);
  c.strokeStyle = o.col || CREAM; c.lineWidth = o.w || 5; c.lineCap = 'round'; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(x0, yTop + sh);
  c.quadraticCurveTo(x0 + 24, yTop + 36, mx, yTop);
  c.quadraticCurveTo(x1 - 24, yTop + 36, x1, yTop + sh);
  c.stroke(); c.restore();
}
// the eight-petal rosette that caps the arch
export function rosette(c, x, y, r, o = {}) {
  c.save(); c.globalAlpha *= (o.a == null ? 1 : o.a);
  c.strokeStyle = o.col || CREAM; c.lineWidth = o.w || 4.6; c.lineJoin = 'round';
  for (let i = 0; i < 8; i++) { const a = i / 8 * Math.PI * 2;
    const px = x + Math.cos(a) * r * .56, py = y + Math.sin(a) * r * .56;
    c.beginPath(); c.ellipse(px, py, r * .42, r * .27, a, 0, 7); c.stroke(); }
  c.beginPath(); c.arc(x, y, r * .2, 0, 7); c.stroke(); c.restore();
}

// ── a saree panel: the whole figure, cropped at the knee. Flat, striped, with a border hem.
export function saree(c, x, yTop, yBot, w, o = {}) {
  const col = o.col || RED, a = o.a == null ? 1 : o.a;
  if (a <= .01) return;
  c.save(); c.globalAlpha *= a;
  const fl = (o.flare == null ? 1.06 : o.flare), wT = w, wB = w * fl;
  const p = new Path2D();
  p.moveTo(x - wT / 2, yTop); p.lineTo(x + wT / 2, yTop);
  p.lineTo(x + wB / 2, yBot); p.lineTo(x - wB / 2, yBot); p.closePath();
  c.fillStyle = col; c.fill(p);
  c.save(); c.clip(p);                                       // woven vertical stripes
  c.globalAlpha *= .3;
  for (let i = -14; i <= 14; i++) {
    c.fillStyle = i % 2 ? 'rgba(255,236,196,.3)' : 'rgba(40,12,8,.42)';
    const sx = x + i * (w / 15); c.fillRect(sx, yTop, w / 42, yBot - yTop);
  }
  c.globalAlpha = .18;                                        // light falling down the cloth
  const lg = c.createLinearGradient(x - wB / 2, 0, x + wB / 2, 0);
  lg.addColorStop(0, 'rgba(0,0,0,.8)'); lg.addColorStop(.42, 'rgba(255,220,170,.5)');
  lg.addColorStop(1, 'rgba(0,0,0,.75)');
  c.fillStyle = lg; c.fillRect(x - wB / 2, yTop, wB, yBot - yTop);
  c.restore();
  if (o.hem !== 0) {                                          // the contrast border at the hem
    c.fillStyle = o.hemCol || '#2f3b1c';
    c.fillRect(x - wB / 2, yBot - (o.hemH || 26), wB, (o.hemH || 26));
  }
  c.restore();
}

// ── feet. Front view, soft flat skin, alta rosette, gold anklet. No outline anywhere.
export function feet(c, x, y, s = 1, o = {}) {
  const a = o.a == null ? 1 : o.a; if (a <= .01) return;
  c.save(); c.globalAlpha *= a;
  const gap = 96 * s;
  for (const side of [-1, 1]) {
    const fx = x + side * gap / 2;
    c.save(); c.translate(fx, y); c.scale(s, s);
    const f = new Path2D();                                   // the foot: wide at the toes
    f.moveTo(-52, 150); f.quadraticCurveTo(-60, 60, -46, -10);
    f.quadraticCurveTo(-40, -80, -34, -128);
    f.quadraticCurveTo(0, -140, 34, -128);
    f.quadraticCurveTo(40, -80, 46, -10);
    f.quadraticCurveTo(60, 60, 52, 150);
    f.quadraticCurveTo(0, 172, -52, 150); f.closePath();
    c.fillStyle = o.skin || SKIN; c.fill(f);
    c.save(); c.clip(f);                                      // soft modelling, no line
      const sg = c.createLinearGradient(-56, 0, 56, 0);
      sg.addColorStop(0, 'rgba(150,96,58,.34)'); sg.addColorStop(.36, 'rgba(255,230,205,0)');
      sg.addColorStop(.7, 'rgba(255,236,214,.18)'); sg.addColorStop(1, 'rgba(150,96,58,.3)');
      c.fillStyle = sg; c.fillRect(-60, -150, 120, 330);
      c.fillStyle = ALTA;                                     // alta across the toes, scalloped
      c.beginPath(); c.moveTo(-54, 96); c.lineTo(54, 96); c.lineTo(54, 180); c.lineTo(-54, 180); c.closePath(); c.fill();
      c.fillStyle = o.skin || SKIN;                           // scallops bitten out of its top edge
      for (let i = -2; i <= 2; i++) { c.beginPath(); c.arc(i * 25, 96, 13, Math.PI, 0); c.fill(); }
      c.fillStyle = 'rgba(248,228,186,.95)';                  // the nails
      for (let i = -1; i <= 2; i++) { c.beginPath(); c.ellipse(i * 24 + 6, 136, 7, 5, 0, 0, 7); c.fill(); }
    c.restore();
    c.fillStyle = ALTA;                                       // the alta rosette on the instep
    c.beginPath(); c.arc(0, 10, 15, 0, 7); c.fill();
    c.save(); c.globalCompositeOperation = 'destination-out';
    c.beginPath(); c.arc(0, 10, 6.5, 0, 7); c.fill(); c.restore();
    for (let i = 0; i < 8; i++) { const an = i / 8 * Math.PI * 2;
      c.beginPath(); c.arc(Math.cos(an) * 34, 10 + Math.sin(an) * 34, 6, 0, 7); c.fill(); }
    c.strokeStyle = o.gold || GOLDL; c.lineWidth = 10;        // the anklet: chevron + bead row
    c.lineCap = 'round'; c.lineJoin = 'round';
    c.beginPath(); c.moveTo(-44, -84); c.lineTo(0, -56); c.lineTo(44, -84); c.stroke();
    c.fillStyle = o.gold || GOLDL;
    for (let i = -4; i <= 4; i++) { const bx = i * 11;
      c.beginPath(); c.arc(bx, -46 + Math.abs(i) * 3.4, 6.2, 0, 7); c.fill(); }
    c.restore();
  }
  c.restore();
}

// ── a clay lamp. The only thing in frame allowed to glow.
export function lamp(c, x, y, s = 1, t = 0, o = {}) {
  const a = o.a == null ? 1 : o.a; if (a <= .01) return;
  const lit = o.lit == null ? 1 : o.lit;
  c.save(); c.globalAlpha *= a;
  if (lit > .02) {                                            // the halo it throws
    const g = c.createRadialGradient(x, y - 26 * s, 2, x, y - 26 * s, 230 * s * lit);
    g.addColorStop(0, `rgba(255,214,140,${.5 * lit})`); g.addColorStop(.4, `rgba(226,140,48,${.16 * lit})`);
    g.addColorStop(1, 'rgba(180,90,20,0)');
    c.fillStyle = g; c.fillRect(x - 250 * s, y - 280 * s, 500 * s, 460 * s);
  }
  const b = new Path2D();                                     // the clay body
  b.moveTo(x - 54 * s, y - 10 * s);
  b.quadraticCurveTo(x - 50 * s, y + 26 * s, x, y + 30 * s);
  b.quadraticCurveTo(x + 50 * s, y + 26 * s, x + 54 * s, y - 10 * s);
  b.quadraticCurveTo(x, y - 24 * s, x - 54 * s, y - 10 * s); b.closePath();
  const cg = c.createLinearGradient(x - 54 * s, 0, x + 54 * s, 0);
  cg.addColorStop(0, '#5d2a14'); cg.addColorStop(.42, '#a9552a'); cg.addColorStop(1, '#4a2010');
  c.fillStyle = cg; c.fill(b);
  if (lit > .02) {                                            // flame
    const fl = 1 + .16 * Math.sin(t * 9.1 + x) + .08 * Math.sin(t * 15.3 + y);
    const h = 54 * s * fl * lit;
    const f = new Path2D();
    f.moveTo(x, y - 12 * s); f.quadraticCurveTo(x - 15 * s, y - 12 * s - h * .5, x, y - 12 * s - h);
    f.quadraticCurveTo(x + 15 * s, y - 12 * s - h * .5, x, y - 12 * s); f.closePath();
    const fg = c.createLinearGradient(x, y - 12 * s, x, y - 12 * s - h);
    fg.addColorStop(0, 'rgba(255,146,30,.95)'); fg.addColorStop(.5, 'rgba(255,206,96,1)');
    fg.addColorStop(1, 'rgba(255,248,214,.9)');
    c.fillStyle = fg; c.fill(f);
  }
  c.restore();
}

// ── chita: the white rice-paste motif painted on an Odia wall. Fills space, costs nothing.
export function chita(c, x, y, s = 1, o = {}) {
  const a = o.a == null ? 1 : o.a; if (a <= .01) return;
  c.save(); c.globalAlpha *= a * (o.fade == null ? .82 : o.fade);
  c.strokeStyle = o.col || '#f2ecd9'; c.fillStyle = o.col || '#f2ecd9';
  c.lineWidth = 3.4 * s; c.lineCap = 'round'; c.lineJoin = 'round';
  for (let i = 0; i < 8; i++) {                      // eight petals around a seed
    const an = i / 8 * Math.PI * 2;
    c.beginPath();
    c.moveTo(x, y);
    c.quadraticCurveTo(x + Math.cos(an - .34) * 46 * s, y + Math.sin(an - .34) * 46 * s,
                       x + Math.cos(an) * 68 * s, y + Math.sin(an) * 68 * s);
    c.quadraticCurveTo(x + Math.cos(an + .34) * 46 * s, y + Math.sin(an + .34) * 46 * s, x, y);
    c.stroke();
  }
  c.beginPath(); c.arc(x, y, 7 * s, 0, 7); c.fill();
  for (let i = 0; i < 8; i++) {                      // a dot between each petal tip
    const an = (i + .5) / 8 * Math.PI * 2;
    c.beginPath(); c.arc(x + Math.cos(an) * 52 * s, y + Math.sin(an) * 52 * s, 4.4 * s, 0, 7); c.fill();
  }
  c.restore();
}
// ── torana: a swag of mango leaves hung across a doorway or a wall
export function torana(c, x0, x1, y, o = {}) {
  const a = o.a == null ? 1 : o.a; if (a <= .01) return;
  const dip = o.dip == null ? 70 : o.dip, n = o.n == null ? 15 : o.n;
  c.save(); c.globalAlpha *= a;
  c.strokeStyle = o.cord || '#6a4a24'; c.lineWidth = 4;
  c.beginPath(); c.moveTo(x0, y); c.quadraticCurveTo((x0 + x1) / 2, y + dip * 2, x1, y); c.stroke();
  for (let i = 0; i <= n; i++) {
    const u = i / n, mt = 1 - u;
    const px = mt * mt * x0 + 2 * mt * u * (x0 + x1) / 2 + u * u * x1;
    const py = mt * mt * y + 2 * mt * u * (y + dip * 2) + u * u * y;
    const tilt = (u - .5) * .9;
    c.save(); c.translate(px, py); c.rotate(tilt);
    const lg = c.createLinearGradient(0, 0, 0, 62);
    lg.addColorStop(0, o.leaf0 || '#4e6b27'); lg.addColorStop(1, o.leaf1 || '#2c431a');
    c.fillStyle = lg;
    c.beginPath(); c.moveTo(0, 0);
    c.quadraticCurveTo(-17, 30, 0, 64); c.quadraticCurveTo(17, 30, 0, 0); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(190,210,150,.45)'; c.lineWidth = 1.6;
    c.beginPath(); c.moveTo(0, 4); c.lineTo(0, 58); c.stroke();
    c.restore();
  }
  c.restore();
}
// ── a creeper of jhoti running along a line — the border that is in every one of these films
export function creeper(c, x0, x1, y, s = 1, o = {}) {
  const a = o.a == null ? 1 : o.a; if (a <= .01) return;
  c.save(); c.globalAlpha *= a;
  c.strokeStyle = o.col || CREAM; c.fillStyle = o.col || CREAM;
  c.lineWidth = 3.4 * s; c.lineCap = 'round';
  c.beginPath(); c.moveTo(x0, y);
  const step = 86 * s;
  for (let x = x0; x < x1; x += step) {
    c.quadraticCurveTo(x + step * .25, y - 26 * s, x + step * .5, y);
    c.quadraticCurveTo(x + step * .75, y + 26 * s, x + step, y);
  }
  c.stroke();
  for (let x = x0 + step * .5; x < x1; x += step) {   // a leaf on each crest
    c.beginPath(); c.ellipse(x, y - 30 * s, 9 * s, 15 * s, .5, 0, 7); c.fill();
  }
  c.restore();
}

// ── a woman at distance, drawn from behind, in a saree with the pallu over her head.
// She is a silhouette: there is no face in this drawing at all, by design.
// Proportions that matter — shoulders must read CLEARLY wider than the head, with a short
// slope between, or the whole thing collapses into a bullet.
//   head+pallu half-width .068h · shoulder .115h · waist .092h · hip .112h · hem .130h
//   crown at -h · neck -.875h · shoulder -.805h · waist -.52h · hip -.40h · feet 0
export function womanFar(c, x, y, h, o = {}) {
  const a = o.a == null ? 1 : o.a; if (a <= .01) return;
  const col = o.col || ['#6d1812', '#b23a2c', '#5e1310'];
  // the measurements that make it read as a person and not a skittle:
  //   head+pallu is a DOME, not a point; shoulders are ~1.45x the head's half-width;
  //   the waist pulls in; the hem is only a little wider than the hip.
  const HW = h * .079, SW = h * .115, WW = h * .093, PW = h * .112, HM = h * .128;
  const yHead = y - h * .905, yNeck = y - h * .845, ySh = y - h * .800;
  c.save(); c.globalAlpha *= a;
  if (o.shadow !== 0) { c.fillStyle = 'rgba(58,32,16,.26)';
    c.beginPath(); c.ellipse(x, y + h * .016, HM * 1.4, HM * .26, 0, 0, 7); c.fill(); }
  let g;
  if (o.flatSil) { g = o.sil || 'rgba(74,34,20,.9)'; }
  else { g = c.createLinearGradient(x - HM, 0, x + HM, 0);
    g.addColorStop(0, col[0]); g.addColorStop(.44, col[1]); g.addColorStop(1, col[2]); }
  c.fillStyle = g;
  // 1 · the body, shoulder down to hem. Three fills, never one path — one path kept pinching.
  const b = new Path2D();
  b.moveTo(x - SW, ySh);
  b.quadraticCurveTo(x - WW * .97, y - h * .58, x - PW, y - h * .40);
  b.lineTo(x - HM, y); b.lineTo(x + HM, y); b.lineTo(x + PW, y - h * .40);
  b.quadraticCurveTo(x + WW * .97, y - h * .58, x + SW, ySh);
  b.quadraticCurveTo(x, ySh - h * .028, x - SW, ySh);           // shoulders, gently rounded
  b.closePath(); c.fill(b);
  // 2 · the pallu falling from her head across both shoulders
  const d = new Path2D();
  d.moveTo(x - HW * .92, yNeck); d.lineTo(x - SW * 1.04, ySh + h * .012);
  d.lineTo(x + SW * 1.04, ySh + h * .012); d.lineTo(x + HW * .92, yNeck);
  d.closePath(); c.fill(d);
  // 3 · the head under the pallu — a dome
  const hd = new Path2D(); hd.ellipse(x, yHead, HW, h * .077, 0, 0, 7); c.fill(hd);
  if (!o.flatSil) {
    c.save(); c.globalAlpha *= .2;                               // the weave, inside the body only
    c.clip(b);
    for (let i = -9; i <= 9; i++) { c.fillStyle = i % 2 ? 'rgba(255,228,190,.5)' : 'rgba(36,10,6,.6)';
      c.fillRect(x + i * (HM / 9), y - h, HM / 24, h); }
    c.restore();
  }
  if (!o.flatSil) c.fillStyle = o.hem || '#2f3b1c';
  if (!o.flatSil) c.fillRect(x - HM, y - h * .032, HM * 2, h * .032);
  if (o.flatSil) { if (o.pot) { c.fillStyle = g;
      c.beginPath(); c.ellipse(x + PW * 1.08, y - h * .46, h * .05, h * .042, .22, 0, 7); c.fill(); }
    c.restore(); return; }
  c.save(); c.globalAlpha *= .5; c.strokeStyle = 'rgba(38,12,8,.9)';
  c.lineWidth = Math.max(1, h * .0068); c.lineCap = 'round';
  c.beginPath();                                                 // the hanging edge of the pallu
  c.moveTo(x - SW * .98, ySh + h * .012);
  c.quadraticCurveTo(x - SW * 1.1, y - h * .56, x - PW * .93, y - h * .16); c.stroke();
  c.beginPath();                                                 // its fold over her crown
  c.moveTo(x - HW * .9, yHead - h * .018);
  c.quadraticCurveTo(x, yHead - h * .062, x + HW * .9, yHead - h * .018); c.stroke();
  c.restore();
  if (o.pot) { c.fillStyle = o.potCol || '#6b4a1e';
    c.beginPath(); c.ellipse(x + PW * 1.08, y - h * .46, h * .05, h * .042, .22, 0, 7); c.fill(); }
  c.restore();
}
