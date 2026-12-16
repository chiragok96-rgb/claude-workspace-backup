import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import { sand, geru, jline, jdots, dotRun, curlBand, arch, rosette, saree, lamp, chita, torana, creeper, womanFar,
         SAND, GERU, CREAM, RED, MUSTARD, OLIVE, INDIGO, GOLDL } from './flat.js';
import { ribbon, morph, shape, N } from './steam.js';
import { caption } from './cap.js';

// ── the room, flat: a wall of warm plaster, a floor of geru, a jhoti line at the join
export function wallFloor(c, fy = 1210, o = {}) {
  sand(c, o.warm == null ? .18 : o.warm);
  const fg = c.createLinearGradient(0, fy, 0, H);
  fg.addColorStop(0, o.f0 || '#9c4a26'); fg.addColorStop(.42, '#83381b'); fg.addColorStop(1, o.f1 || '#5e2611');
  c.save(); c.fillStyle = fg; c.fillRect(0, fy, W, H - fy);
  c.globalAlpha = .1;                                        // floor tooth
  for (let i = 0; i < 2600; i++) { const v = hh(i * 3.7);
    c.fillStyle = v > .5 ? 'rgba(255,224,186,.5)' : 'rgba(40,14,6,.6)';
    c.fillRect(hh(i * 1.3) * W, fy + hh(i * 2.9) * (H - fy), 2.4, 2.4); }
  c.restore();
  jline(c, [[0, fy], [W, fy]], { w: 3, a: .5 });
  if (o.jhoti !== 0) {
    curlBand(c, 10, W - 10, fy + 46, .9, { a: .42 });
    dotRun(c, 16, fy + 86, W - 16, fy + 86, 30, 3.4, { a: .3 });
    // the lower register: rad_48 decorates below the caption too, so the field is never dead
    curlBand(c, 10, W - 10, 1618, .88, { a: .3 });
    dotRun(c, 16, 1656, W - 16, 1656, 30, 3.2, { a: .22 });
    for (let i = 0; i < 7; i++) chita(c, 100 + i * 147, 1792, .42, { a: .16, fade: 1 });
  }
}
// ── a chulha: three clay stones, a mouth, embers. Low, wide, drawn flat.
export function chulha(c, x, y, s = 1, lit = 1, t = 0, a = 1) {
  if (a <= .01) return;
  c.save(); c.globalAlpha *= a;
  const body = new Path2D();
  body.moveTo(x - 150 * s, y + 70 * s);
  body.quadraticCurveTo(x - 162 * s, y - 50 * s, x - 112 * s, y - 86 * s);
  body.lineTo(x + 112 * s, y - 86 * s);
  body.quadraticCurveTo(x + 162 * s, y - 50 * s, x + 150 * s, y + 70 * s);
  body.closePath();
  const g = c.createLinearGradient(x - 150 * s, 0, x + 150 * s, 0);
  g.addColorStop(0, '#54240f'); g.addColorStop(.4, '#8e4a24'); g.addColorStop(1, '#4a1e0c');
  c.fillStyle = g; c.fill(body);
  const mouth = new Path2D();                                 // the fire mouth
  mouth.moveTo(x - 56 * s, y + 70 * s);
  mouth.quadraticCurveTo(x - 60 * s, y - 16 * s, x, y - 22 * s);
  mouth.quadraticCurveTo(x + 60 * s, y - 16 * s, x + 56 * s, y + 70 * s);
  mouth.closePath();
  c.fillStyle = '#1d0a03'; c.fill(mouth);
  if (lit > .03) {
    c.save(); c.clip(mouth);
    const eg = c.createRadialGradient(x, y + 48 * s, 2, x, y + 48 * s, 108 * s);
    eg.addColorStop(0, `rgba(255,222,150,${lit})`); eg.addColorStop(.35, `rgba(255,150,46,${.85 * lit})`);
    eg.addColorStop(.72, `rgba(188,60,14,${.5 * lit})`); eg.addColorStop(1, 'rgba(90,24,6,0)');
    c.fillStyle = eg; c.fillRect(x - 110 * s, y - 50 * s, 220 * s, 180 * s);
    for (let i = 0; i < 3; i++) {                      // three tongues still alive
      const fx = x + (i - 1) * 24 * s, fh = (34 + 20 * Math.sin(t * 7 + i * 2.1)) * s * lit;
      const fp = new Path2D(); fp.moveTo(fx, y + 56 * s);
      fp.quadraticCurveTo(fx - 12 * s, y + 56 * s - fh * .6, fx, y + 56 * s - fh);
      fp.quadraticCurveTo(fx + 12 * s, y + 56 * s - fh * .6, fx, y + 56 * s); fp.closePath();
      c.fillStyle = `rgba(255,214,120,${.8 * lit})`; c.fill(fp);
    }
    c.restore();
    const hg = c.createRadialGradient(x, y + 10 * s, 4, x, y + 10 * s, 300 * s * lit);
    hg.addColorStop(0, `rgba(255,180,80,${.22 * lit})`); hg.addColorStop(1, 'rgba(200,80,20,0)');
    c.fillStyle = hg; c.fillRect(x - 320 * s, y - 300 * s, 640 * s, 480 * s);
  }
  jline(c, [[x - 112 * s, y - 86 * s], [x + 112 * s, y - 86 * s]], { w: 4 * s, a: .3 });
  c.restore();
}
// ── a brass pot, flat: one silhouette, one band of light, no modelling
export function pot(c, x, y, s = 1, a = 1, col = ['#7a5416', '#e3bb6a', '#5d3d0d']) {
  if (a <= .01) return;
  c.save(); c.globalAlpha *= a;
  const p = new Path2D();
  p.moveTo(x - 62 * s, y - 92 * s);
  p.bezierCurveTo(x - 118 * s, y - 42 * s, x - 110 * s, y + 56 * s, x - 44 * s, y + 86 * s);
  p.lineTo(x + 44 * s, y + 86 * s);
  p.bezierCurveTo(x + 110 * s, y + 56 * s, x + 118 * s, y - 42 * s, x + 62 * s, y - 92 * s);
  p.closePath();
  const g = c.createLinearGradient(x - 110 * s, 0, x + 110 * s, 0);
  g.addColorStop(0, col[0]); g.addColorStop(.42, col[1]); g.addColorStop(1, col[2]);
  c.fillStyle = g; c.fill(p);
  c.fillStyle = col[1];
  c.beginPath(); c.ellipse(x, y - 92 * s, 70 * s, 15 * s, 0, 0, 7); c.fill();
  c.save(); c.globalAlpha *= .5; c.strokeStyle = 'rgba(42,24,6,.9)'; c.lineWidth = 3 * s;
  c.stroke(p); c.beginPath(); c.ellipse(x, y - 92 * s, 70 * s, 15 * s, 0, 0, 7); c.stroke();
  c.restore();
  c.save(); c.globalAlpha *= .4; c.strokeStyle = '#f0e2c0'; c.lineWidth = 4 * s;  // the band
  c.beginPath(); c.moveTo(x - 104 * s, y - 6 * s); c.quadraticCurveTo(x, y + 14 * s, x + 104 * s, y - 6 * s);
  c.stroke(); c.restore();
  c.restore();
}
// ── a shelf on the wall
export function shelf(c, x0, x1, y, a = 1) {
  c.save(); c.globalAlpha *= a;
  c.fillStyle = '#3f2a18'; c.fillRect(x0, y, x1 - x0, 13);
  c.globalAlpha *= .4; c.fillStyle = '#1d1209'; c.fillRect(x0, y + 13, x1 - x0, 9);
  c.restore();
}

// ═══ B2 · 2.09 · "From today, Ma Lakshmi will not cook." ═══
// Her kitchen, the morning she leaves. Everything of hers is still here; only she is gone,
// and the fire with her. No face, no figure — the room is the portrait.
export function b2(c, t) {
  const lt = t - 2.09, ap = ss(seg(lt, 0, .9));
  wallFloor(c, 1215, { warm: .2 });

  // chita on the plaster — the wall is never bare in an Odia house
  chita(c, 182, 816, 1.05, { a: ap, fade: .72 });
  chita(c, 652, 266, .76, { a: ap, fade: .6 });
  chita(c, 470, 1040, .5, { a: ap, fade: .5 });
  creeper(c, 20, 1060, 196, 1.0, { a: ap * .4 });

  // the window, high left, with the last of the night in it
  const wx = 132, wy = 286, ww = 228, wh = 268;
  c.save(); c.fillStyle = '#1b2742'; c.fillRect(wx, wy, ww, wh);
  c.fillStyle = 'rgba(236,226,198,.85)';
  for (let i = 0; i < 16; i++) c.fillRect(wx + 16 + hh(i * 3.3) * (ww - 32), wy + 14 + hh(i * 7.7) * (wh - 28), 2.6, 2.6);
  c.fillStyle = 'rgba(246,236,206,.95)';                       // the old moon, thin
  c.beginPath();
  c.arc(wx + 166, wy + 74, 27, Math.PI * .42, Math.PI * 1.58);
  c.ellipse(wx + 166, wy + 74, 12, 27, 0, Math.PI * 1.58, Math.PI * .42, true);
  c.closePath(); c.fill();
  c.restore();
  jline(c, [[wx, wy], [wx + ww, wy], [wx + ww, wy + wh], [wx, wy + wh]], { close: 1, w: 8, a: .9 });
  jline(c, [[wx + ww / 2, wy], [wx + ww / 2, wy + wh]], { w: 5, a: .75 });
  jline(c, [[wx, wy + wh / 2], [wx + ww, wy + wh / 2]], { w: 5, a: .75 });
  jline(c, [[wx - 18, wy + wh + 16], [wx + ww + 18, wy + wh + 16]], { w: 7, a: .7 });

  // the torana over the whole room — hung at Dhanu, still fresh
  torana(c, -20, 1100, 120, { a: ap, dip: 54, n: 17 });

  // the shelf of her vessels, untouched
  shelf(c, 584, 886, 596, ap);
  pot(c, 648, 538, .44, ap); pot(c, 764, 528, .54, ap); pot(c, 856, 542, .36, ap);
  dotRun(c, 588, 626, 882, 626, 10, 3.6, { a: ap * .35 });

  // the niche and its lamp — the one thing still alight
  const nx = 452, ny = 636;
  c.save(); c.fillStyle = 'rgba(58,26,12,.92)';
  c.beginPath(); c.moveTo(nx - 60, ny + 78); c.lineTo(nx - 60, ny - 22);
  c.quadraticCurveTo(nx, ny - 100, nx + 60, ny - 22); c.lineTo(nx + 60, ny + 78); c.closePath(); c.fill(); c.restore();
  c.save(); c.globalAlpha = ap * .8; c.strokeStyle = CREAM; c.lineWidth = 5; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(nx - 60, ny + 78); c.lineTo(nx - 60, ny - 22);
  c.quadraticCurveTo(nx, ny - 100, nx + 60, ny - 22); c.lineTo(nx + 60, ny + 78); c.stroke(); c.restore();
  lamp(c, nx, ny + 58, .64, t, { a: ap });

  // a ladle and a sieve on the wall, hung on pegs
  c.save(); c.globalAlpha = ap * .9; c.strokeStyle = '#4a3418'; c.lineWidth = 9; c.lineCap = 'round';
  c.beginPath(); c.moveTo(690, 760); c.lineTo(690, 902); c.stroke();
  c.fillStyle = '#7d5a22'; c.beginPath(); c.ellipse(690, 918, 34, 24, 0, 0, 7); c.fill();
  c.strokeStyle = '#6b4a1e'; c.lineWidth = 6;
  c.beginPath(); c.arc(806, 836, 58, 0, 7); c.stroke();
  c.globalAlpha *= .5; c.lineWidth = 2;
  for (let i = -3; i <= 3; i++) { c.beginPath(); c.moveTo(806 + i * 16, 782); c.lineTo(806 + i * 16, 890); c.stroke();
    c.beginPath(); c.moveTo(752, 836 + i * 16); c.lineTo(860, 836 + i * 16); c.stroke(); }
  c.restore();

  // the doorway she went out of — open, full of the morning she walked into
  const dx0 = 898, dy0 = 512;
  c.save(); c.globalAlpha = ap;
  const dg = c.createLinearGradient(dx0, dy0, dx0, 1215);
  dg.addColorStop(0, '#cbd8dd'); dg.addColorStop(.34, '#edd9a6'); dg.addColorStop(.62, '#d8a95c');
  dg.addColorStop(1, '#9a6a30');
  c.fillStyle = dg; c.fillRect(dx0, dy0, 1080 - dx0, 1215 - dy0);
  c.save(); c.beginPath(); c.rect(dx0, dy0, 1080 - dx0, 1215 - dy0); c.clip();
  c.fillStyle = 'rgba(74,52,28,.6)';                         // a tree out in the lane
  c.beginPath(); c.moveTo(1020, 900); c.lineTo(1026, 782); c.lineTo(1042, 782);
  c.lineTo(1044, 900); c.closePath(); c.fill();
  c.fillStyle = 'rgba(96,112,66,.55)';
  for (const [ox, oy, r] of [[1034, 760, 56], [994, 782, 40], [1062, 786, 38], [1016, 736, 34], [1056, 740, 30]]) {
    c.beginPath(); c.arc(ox, oy, r, 0, 7); c.fill(); }
  c.fillStyle = 'rgba(140,96,54,.4)'; c.fillRect(dx0, 1096, 1080 - dx0, 120);  // the lane
  c.restore();
  c.globalAlpha = ap * .5;                                   // light spilling onto the floor
  const sp = c.createLinearGradient(dx0, 1215, dx0 - 120, 1340);
  sp.addColorStop(0, 'rgba(255,224,160,.75)'); sp.addColorStop(1, 'rgba(255,200,120,0)');
  c.fillStyle = sp; c.beginPath(); c.moveTo(dx0, 1215); c.lineTo(1080, 1215);
  c.lineTo(1080, 1318); c.lineTo(dx0 - 150, 1318); c.closePath(); c.fill();
  c.restore();
  // the frame of the door, thick and cream
  c.save(); c.globalAlpha = ap; c.strokeStyle = CREAM; c.lineWidth = 15; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(dx0, 1215); c.lineTo(dx0, dy0); c.lineTo(1080, dy0); c.stroke(); c.restore();
  dotRun(c, dx0 + 2, dy0 + 40, 1080, dy0 + 40, 9, 4.6, { a: ap * .55 });
  torana(c, dx0 + 6, 1080, dy0 + 34, { a: ap, dip: 30, n: 6 });
  // No figure here. The empty kitchen is the portrait: her fire going out, her vessels
  // untouched, her door standing open on a morning she has already walked into.
  // She appears in B3, on the lane, where there is room to draw her properly.

  // the chulha, with her pot still standing on it, and the fire going out
  const dying = 1 - ss(seg(lt, .3, 1.8)) * .52;
  chulha(c, 300, 1128, 1, dying, t, ap);
  pot(c, 300, 1012, .52, ap, ['#4a3a24', '#8e7a52', '#36281a']);

  // a water pot on a low stand, and a broom against the wall
  pot(c, 560, 1148, .62, ap, ['#5a3a12', '#c89a42', '#3f2708']);
  c.save(); c.globalAlpha = ap * .85; c.strokeStyle = '#8a6a32'; c.lineWidth = 6; c.lineCap = 'round';
  for (let i = -6; i <= 6; i++) { c.beginPath(); c.moveTo(96 + i * 2.0, 1052);
    c.lineTo(96 + i * 6.4, 1212); c.stroke(); }
  c.strokeStyle = '#4a3418'; c.lineWidth = 12;
  c.beginPath(); c.moveTo(96, 912); c.lineTo(96, 1058); c.stroke(); c.restore();

  // THE RIBBON — the last steam off a fire that is going out. The film's first sight of it.
  ribbon(c, shape.plume(t, 300, 946), { a: ap * (.62 + .38 * dying), w: 30, t, strands: 6 });

  caption(c, [[{ s: 'From today, ' }, { s: 'Ma Lakshmi', g: 1 }, { s: ' will not cook.' }]], ss(seg(lt, .35, 1.0)));
}
