// ── 2. ବାପଘର — the road out of Puri.  (3.99 – 7.97)
// Same painted cloth, same border, same hand: the panel does not change material, the picture
// inside it opens out. Her gold pallu edge straightens and becomes the near edge of the road.
// "ପୁରା ଏକ ମାସ ପାଇଁ" is the top register: the moon walks its whole month above the road.
import { W, H, clamp, lerp, seg, ss, eo, hh, glow, vignette } from './common.js';
import * as K from './arc.js';
import { PIG, cloth, texOver, paint, line, dots, border, rosette, petal, creeper, along, bez } from './patta.js';
import { lakshmi } from './pfig.js';

export function initSc2() {}                      // the watercolour paper is no longer used

// offset a polyline sideways by d (positive = to the left of travel)
function off(q, d) {
  const o = [];
  for (let i = 0; i < q.length; i++) {
    const p0 = q[Math.max(0, i - 1)], p1 = q[Math.min(q.length - 1, i + 1)];
    let dx = p1[0] - p0[0], dy = p1[1] - p0[1]; const L = Math.hypot(dx, dy) || 1;
    o.push([q[i][0] + (dy / L) * d, q[i][1] - (dx / L) * d]);
  }
  return o;
}
const poly = (c, q) => { c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); };

// a moon at phase f (0 = full, .5 = new, 1 = full again): the dark disc, then the lit lune
function moon(c, x, y, r, f) {
  const a = r * Math.cos(f * Math.PI * 2);
  c.save(); c.translate(x, y); if (f > .5) c.scale(-1, 1);
  paint(c, k => k.arc(0, 0, r, 0, 7), '#2b2520', { lw: 0 });
  paint(c, k => {
    k.ellipse(0, 0, r, r, 0, -Math.PI / 2, Math.PI / 2, false);
    k.ellipse(0, 0, Math.abs(a), r, 0, Math.PI / 2, -Math.PI / 2, a > 0);
    k.closePath();
  }, '#f4ead6', { lw: 0 });
  line(c, k => k.arc(0, 0, r, 0, 7), 2.4);
  c.restore();
}

// her father's house: a Kalinga pidha roof — stacked slabs, amalaka, kalasa. Not a dome.
function house(c, x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  paint(c, k => { k.rect(-150, -30, 300, 44); }, '#b3762f', { lw: 2.2 });        // the plinth
  for (const d of [-1, 1]) paint(c, k => { k.rect(d * 110 - 18, -200, 36, 172); }, PIG.ochre || '#b3762f', { lw: 2 });
  paint(c, k => { k.rect(-126, -214, 252, 22); }, '#c99445', { lw: 2 });          // the lintel
  paint(c, k => { k.moveTo(-54, -28); k.lineTo(-54, -176); k.quadraticCurveTo(0, -206, 54, -176);
    k.lineTo(54, -28); k.closePath(); }, PIG.black, { lw: 2 });                   // the dark doorway
  const RW = [120, 104, 88, 70, 50];                                             // the pidha slabs
  for (let i = 0; i < RW.length; i++) {
    const yy = -238 - i * 38;
    paint(c, k => { k.moveTo(-RW[i], yy); k.lineTo(RW[i], yy); k.lineTo(RW[i] - 12, yy - 30);
      k.lineTo(-RW[i] + 12, yy - 30); k.closePath(); }, i % 2 ? '#c99445' : '#b3762f', { lw: 2 });
    dots(c, along([-RW[i] + 20, yy - 15], [RW[i] - 20, yy - 15], 5 - (i > 2 ? 2 : 0)), 3, PIG.red);
  }
  paint(c, k => { k.ellipse(0, -452, 52, 22, 0, 0, 7); }, '#c99445', { lw: 2.2 });  // amalaka
  for (let i = 0; i < 7; i++) line(c, k => { k.moveTo(-44 + i * 15, -468); k.lineTo(-44 + i * 15, -436); }, 1.6);
  paint(c, k => { k.moveTo(-16, -474); k.quadraticCurveTo(0, -516, 16, -474); k.closePath(); }, PIG.red, { lw: 2 });
  line(c, k => { k.moveTo(0, -496); k.lineTo(0, -560); }, 4);
  paint(c, k => { k.moveTo(2, -558); k.lineTo(62, -540); k.lineTo(2, -522); k.closePath(); }, PIG.red, { lw: 1.8 });
  c.restore();
}

// a pattachitra tree: a trunk, and a canopy of petals round a dotted centre
function tree(c, x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  paint(c, k => { k.moveTo(-15, 0); k.bezierCurveTo(-11, -70, -19, -130, -26, -186);
    k.lineTo(22, -186); k.bezierCurveTo(17, -130, 11, -70, 15, 0); k.closePath(); }, '#7a4a22', { lw: 2 });
  for (let i = 0; i < 12; i++) {
    const an = i / 12 * Math.PI * 2;
    petal(c, Math.cos(an) * 86, -250 + Math.sin(an) * 86, 78, 42, an, i % 2 ? '#4e7a35' : '#3d6129', { lw: 1.8 });
  }
  rosette(c, 0, -250, 58, 9, '#4e7a35', PIG.yel, { lw: 1.8 });
  c.restore();
}

export function sc2(c, t, a) {
  const open = ss(seg(t, 3.05, 3.45));            // the land fills in behind the road
  const walk = ss(seg(t, 3.70, 8.60));            // she goes
  const sky  = ss(seg(t, 4.60, 6.40));            // the month appears above her

  cloth(c, '#e8d6ae');
  border(c, 44, 150, W - 88, 1080, {});

  // ── THE LAND either side of the road, laid flat the way the chitrakar lays colour.
  const q = K.pts(a, 120);
  if (open > .01) {
    c.save(); c.globalAlpha = open;
    c.beginPath(); c.rect(134, 236, 812, 914); c.clip();
    c.fillStyle = '#cdb785'; c.fillRect(134, 236, 812, 914);
    const near = off(q, -118);
    c.fillStyle = '#b89a66'; poly(c, [...near, [1480, 2400], [-400, 2400]]); c.closePath(); c.fill();
    c.restore();
  }

  // ── THE ROAD. Her pallu's gold edge is its near side; that is the whole of the handover.
  {
    c.save(); c.beginPath(); c.rect(134, 236, 812, 914); c.clip();
    c.lineJoin = 'round'; c.lineCap = 'round';
    c.strokeStyle = '#d8b878'; c.lineWidth = Math.max(2, a.w * 9);
    poly(c, q); c.stroke();
    const e1 = off(q, a.w * 4.5), e2 = off(q, -a.w * 4.5);
    c.strokeStyle = PIG.black; c.lineWidth = 2.6; poly(c, e1); c.stroke();
    c.strokeStyle = PIG.yel;   c.lineWidth = 9;   poly(c, e2); c.stroke();
    c.strokeStyle = PIG.black; c.lineWidth = 2.2; poly(c, e2); c.stroke();
    c.globalAlpha = .75 * open;
    dots(c, q.filter((_, i) => i % 9 === 4), 3.2, PIG.white);
    c.restore();
  }

  // ── THE MONTH, written across the sky above her road: the moon full, worn away to nothing,
  // and full again. That is "ପୁରା ଏକ ମାସ ପାଇଁ".
  if (sky > .01) {
    for (let i = 0; i < 7; i++) {
      const u = i / 6, k2 = Math.min(1, Math.max(0, (sky * 9) - i * 1.1));
      if (k2 < .02) continue;
      c.save(); c.globalAlpha = sky * k2;
      moon(c, lerp(188, 716, u), 404 - Math.sin(u * Math.PI) * 26, 27, u);
      c.restore();
    }
  }

  // ── HER FATHER'S HOUSE, at the far end of the road, with its flag up for her.
  if (open > .25) {
    c.save(); c.globalAlpha = ss(seg(t, 3.15, 4.10)); house(c, 866, 584, .40); c.restore();
  }
  if (open > .2) {
    c.save(); c.globalAlpha = open * .95;
    tree(c, 262, 704, .56); tree(c, 884, 1004, .46); c.restore();
  }

  // ── MA LAKSHMI, walking away down it. The same figure, no longer at a hearth.
  {
    const u = lerp(.93, .34, walk), p = K.at(a, u), s = lerp(.33, .19, walk);
    c.save(); c.globalAlpha = Math.min(1, ss(seg(t, 3.10, 3.60)) * 1.2);
    lakshmi(c, p[0] - 26, p[1] + 16, s, { hand: [162, -470] });
    c.restore();
  }

  creeper(c, 96, W - 96, 1216, 12);
  texOver(c, .5);
  vignette(c, .6);
}
