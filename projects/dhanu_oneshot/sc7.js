// ── 7. ଆଉ ମା' ତ ମା' — the food is made before he is even hungry.  (22.80 – 26.95)
// Charcoal on a dark sheet. The house, an hour before dawn: the boy asleep, the brass plate
// already covered and waiting beside him, and she is the only one awake, at the fire.
// THE ARC IS THE QUILT OVER HIS SLEEPING BACK — it came in as the doorway we walked through.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';

let GR;
function ground() {
  if (GR) return GR;
  GR = mk(1080, 1920); const c = GR.getContext('2d');
  const g = c.createLinearGradient(0, 0, 300, 1920);
  g.addColorStop(0, '#191512'); g.addColorStop(.55, '#120f0d'); g.addColorStop(1, '#0a0908');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  for (let i = 0; i < 9000; i++) {                                  // the tooth of the paper, in charcoal
    const x = hh(i * 1.7) * 1080, y = hh(i * 2.9) * 1920, v = hh(i * 4.3);
    c.fillStyle = `rgba(${v > .62 ? '208,196,176' : '20,16,13'},${.015 + .05 * v})`;
    c.fillRect(x, y, 1.8, 1.8);
  }
  return GR;
}
// charcoal: short strokes laid side by side along a direction, pressure falling off at the ends
function hatch(c, x0, y0, x1, y1, n, len, ang, o = {}) {
  const { col = '222,208,186', a = .3, w = 3.2, jit = 9, k = 0 } = o;
  c.save(); c.lineCap = 'round';
  for (let i = 0; i <= n; i++) {
    const v = i / n, x = lerp(x0, x1, v) + (hh(i * 3.1 + k) - .5) * jit, y = lerp(y0, y1, v) + (hh(i * 5.7 + k) - .5) * jit;
    const L = len * (.55 + .75 * hh(i * 2.3 + k)), th = ang + (hh(i * 7.1 + k) - .5) * .42;
    c.globalAlpha = a * (.4 + .85 * hh(i * 1.9 + k)) * (.35 + .65 * Math.sin(Math.PI * clamp(v * 1.08 + .02)));
    c.lineWidth = w * (.5 + .9 * hh(i * 4.1 + k));
    c.strokeStyle = `rgba(${col},1)`;
    c.beginPath(); c.moveTo(x - Math.cos(th) * L / 2, y - Math.sin(th) * L / 2);
    c.lineTo(x + Math.cos(th) * L / 2, y + Math.sin(th) * L / 2); c.stroke();
  }
  c.restore();
}
// one charcoal edge: a drawn line with a smudge behind it
function edge(c, pts, o = {}) {
  const { col = '236,224,204', a = .62, w = 3.4 } = o;
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  c.globalAlpha = a * .4; c.filter = 'blur(6px)'; c.strokeStyle = `rgba(${col},1)`; c.lineWidth = w * 3.4;
  c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.filter = 'none'; c.globalAlpha = a; c.lineWidth = w;
  c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.restore();
}
const bez = (p0, p1, p2, p3, n) => { const o = []; for (let i = 0; i <= n; i++) { const t = i / n, u = 1 - t;
  o.push([u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0],
          u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1]]); } return o; };

export function sc7(c, t, a) {
  const lamp = ss(seg(t, 22.70, 23.60));
  const plate= ss(seg(t, 23.10, 24.30));
  const serve= ss(seg(t, 23.90, 25.60));
    c.drawImage(ground(), 0, 0);

  // the wall, and the lamp standing on the floor at the left. Everything else in this picture
  // is a SHADOW thrown on that wall — the way a lamp in a mud house actually draws people.
  const LX = 176, LY = 1148;
  { const g = c.createRadialGradient(LX, LY - 40, 10, LX, LY - 40, 980);
    g.addColorStop(0, `rgba(255,196,110,${.42 * lamp})`); g.addColorStop(.42, `rgba(214,142,64,${.16 * lamp})`);
    g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
  c.save(); c.globalAlpha = .5 * lamp; c.strokeStyle = 'rgba(226,206,178,.55)'; c.lineWidth = 3;
  c.beginPath(); c.moveTo(0, 1222); c.lineTo(W, 1214); c.stroke(); c.restore();   // where wall meets floor

  // ── HER POT AND HIS PLATE, and nothing else in the room. The pot is still warm, the ladle
  // is still in it, and the food has just gone from one to the other. Hands and figures were
  // tried here and every one of them read wrong, so they are gone: the two vessels say it.
  if (serve > .01) {
    const px = 858, py = 1086, s2 = 1.0;
    c.save(); c.globalAlpha = serve;
    const body = cc => { cc.beginPath();
      cc.moveTo(px - 72 * s2, py - 96 * s2);
      cc.bezierCurveTo(px - 176 * s2, py - 40 * s2, px - 168 * s2, py + 76 * s2, px - 86 * s2, py + 118 * s2);
      cc.bezierCurveTo(px - 30 * s2, py + 142 * s2, px + 30 * s2, py + 142 * s2, px + 86 * s2, py + 118 * s2);
      cc.bezierCurveTo(px + 168 * s2, py + 76 * s2, px + 176 * s2, py - 40 * s2, px + 72 * s2, py - 96 * s2);
      cc.closePath(); };
    const pg = c.createLinearGradient(px - 160, py - 90, px + 160, py + 120);
    pg.addColorStop(0, '#120d09'); pg.addColorStop(.38, '#2c2018'); pg.addColorStop(.62, '#5a3c1e');
    pg.addColorStop(1, '#1a120c');
    c.fillStyle = pg; body(c); c.fill();
    c.strokeStyle = 'rgba(255,198,120,.42)'; c.lineWidth = 4; body(c); c.stroke();
    c.beginPath(); c.ellipse(px, py - 96 * s2, 76 * s2, 24 * s2, 0, 0, 7);     // the mouth
    c.fillStyle = '#0b0806'; c.fill();
    c.strokeStyle = 'rgba(255,206,134,.55)'; c.lineWidth = 5; c.stroke();
    // the ladle left standing in it
    c.strokeStyle = 'rgba(16,11,8,.95)'; c.lineWidth = 15; c.lineCap = 'round';
    c.beginPath(); c.moveTo(px + 34, py - 104); c.lineTo(px + 146, py - 286); c.stroke();
    c.strokeStyle = 'rgba(255,198,120,.30)'; c.lineWidth = 4;
    c.beginPath(); c.moveTo(px + 34, py - 104); c.lineTo(px + 146, py - 286); c.stroke();
    c.restore();
    glow(c, px, py - 40, 300, .16 * serve, '255,186,96');
    for (let k = 0; k < 5; k++) {                                              // steam off the pot
      const u = ((t * .19) + k / 5) % 1;
      c.save(); c.globalAlpha = serve * (1 - u) * .18; c.strokeStyle = 'rgba(255,232,200,.9)';
      c.lineWidth = 6 - u * 3; c.lineCap = 'round'; c.beginPath();
      const bx2 = px - 54 + k * 28;
      c.moveTo(bx2, py - 110 - u * 40);
      c.bezierCurveTo(bx2 + 22, py - 220 - u * 130, bx2 - 22, py - 300 - u * 160, bx2 + 8, py - 380 - u * 180);
      c.stroke(); c.restore();
    }
  }
  // ── THE ARC: the rim of the brass plate on the floor, lit, with the rice already on it.
  if (plate > .01) {
    const q = K.pts(a, 140, 0, plate);
    c.save(); c.globalAlpha = plate;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.closePath();
    const pg = c.createLinearGradient(a.cx - a.rx, a.cy - a.ry, a.cx + a.rx, a.cy + a.ry);
    pg.addColorStop(0, '#6b4716'); pg.addColorStop(.3, '#d7a martial'.replace(' martial','a24'));
    pg.addColorStop(.55, '#f3d58a'); pg.addColorStop(1, '#7a5316');
    c.fillStyle = pg; c.fill();
    c.lineWidth = 7; c.strokeStyle = '#f6e6b4'; c.stroke();
    c.restore();
    // the rice, heaped
    c.save(); c.globalAlpha = plate * .96;
    const rg = c.createRadialGradient(a.cx - 40, a.cy - 34, 6, a.cx, a.cy, 190);
    rg.addColorStop(0, '#fff6e2'); rg.addColorStop(.6, '#e9d7b2'); rg.addColorStop(1, 'rgba(210,186,146,0)');
    c.fillStyle = rg; c.beginPath(); c.ellipse(a.cx, a.cy - 6, 176, 62, 0, 0, 7); c.fill();
    for (let k = 0; k < 110; k++) { const g2 = hh(k * 2.3) * 6.283, r = Math.sqrt(hh(k * 4.1)) * 1;
      c.globalAlpha = plate * (.25 + hh(k * 7.7) * .5); c.fillStyle = '#fffaf0';
      c.save(); c.translate(a.cx + Math.cos(g2) * 164 * r, a.cy - 6 + Math.sin(g2) * 56 * r);
      c.rotate(hh(k * 9.1) * 3.14); c.beginPath(); c.ellipse(0, 0, 5.4, 2.2, 0, 0, 7); c.fill(); c.restore(); }
    c.restore();
    glow(c, a.cx, a.cy - 20, 330, .3 * plate, '255,214,150');
    for (let k = 0; k < 7; k++) {                                     // steam
      const u = ((t * .22) + k / 7) % 1;
      c.save(); c.globalAlpha = plate * (1 - u) * .22; c.strokeStyle = 'rgba(255,236,208,.9)';
      c.lineWidth = 7 - u * 4; c.lineCap = 'round'; c.beginPath();
      const bx = a.cx - 110 + k * 36;
      c.moveTo(bx, a.cy - 40 - u * 40);
      c.bezierCurveTo(bx + 24, a.cy - 150 - u * 150, bx - 24, a.cy - 230 - u * 180, bx + 10, a.cy - 320 - u * 200);
      c.stroke(); c.restore();
    }
  }
  // the lamp itself
  c.save(); c.globalAlpha = lamp;
  c.fillStyle = '#2a211a'; c.beginPath();
  c.moveTo(LX - 56, LY - 18); c.bezierCurveTo(LX - 44, LY + 22, LX + 44, LY + 22, LX + 56, LY - 18); c.closePath(); c.fill();
  const fl = .8 + Math.sin(t * 8.3) * .2;
  c.globalAlpha = lamp * fl; c.fillStyle = 'rgba(255,214,140,.95)';
  c.beginPath(); c.moveTo(LX, LY - 110); c.bezierCurveTo(LX + 18, LY - 68, LX + 14, LY - 32, LX, LY - 26);
  c.bezierCurveTo(LX - 14, LY - 32, LX - 18, LY - 68, LX, LY - 110); c.fill(); c.restore();
  vignette(c, .86, true);
}
