// ── 5. ପରମ୍ପରା କହେ — ମା' ଯଶୋଦା.  (14.52 – 16.50)
// Pipili appliqué (chandua) — the temple's own craft, and the only medium in this film that is
// literally sewn. Tradition is cloth cut and stitched down by hand, which is what the line says.
// THE ARC IS THE SCALLOPED ARCH, and it opens to give us her.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk } from './common.js';
import * as K from './arc.js';
import { motherStanding, setLook } from './sc_people.js';

const RED = '#b81f18', BLK = '#140f10', YEL = '#eeb52f', WHT = '#f2e9d6', GRN = '#1f6b45', ORG = '#e0621d';
let CLOTH;
function base() {
  if (CLOTH) return CLOTH;
  CLOTH = mk(1080, 1920); const c = CLOTH.getContext('2d');
  c.fillStyle = BLK; c.fillRect(0, 0, 1080, 1920);
  for (let y = 0; y < 1920; y += 3) { c.fillStyle = `rgba(255,236,210,${.012 + .02 * hh(y * .7)})`; c.fillRect(0, y, 1080, 1.2); }
  for (let x = 0; x < 1080; x += 3) { c.fillStyle = `rgba(0,0,0,${.05 + .05 * hh(x * 1.3)})`; c.fillRect(x, 0, 1.2, 1920); }
  return CLOTH;
}
// a piece of cloth cut and sewn down: flat colour, a turned edge, and a running stitch round it
function piece(c, build, fill, o = {}) {
  const { stitch = WHT, a = 1, lift = 1 } = o;
  c.save(); c.globalAlpha = a;
  c.save(); c.filter = 'blur(6px)'; c.globalAlpha = a * .5 * lift; c.fillStyle = 'rgba(0,0,0,.85)';
  c.translate(3, 7); build(c); c.fill(); c.restore();                                // the cloth stands off the base
  c.fillStyle = fill; build(c); c.fill();
  c.save(); c.clip(); const g = c.createLinearGradient(0, 0, 420, 1920);             // a little sheen across the weave
  g.addColorStop(0, 'rgba(255,255,255,.1)'); g.addColorStop(.5, 'rgba(255,255,255,0)'); g.addColorStop(1, 'rgba(0,0,0,.14)');
  c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
  c.setLineDash([7, 9]); c.lineWidth = 3.2; c.strokeStyle = stitch; c.globalAlpha = a * .85; build(c); c.stroke();
  c.setLineDash([]); c.restore();
}
function lotusPetalRing(c, x, y, r, n, fill, a) {
  for (let k = 0; k < n; k++) { const an = k / n * 6.283;
    piece(c, cc => { cc.beginPath();
      cc.moveTo(x + Math.cos(an) * r * .35, y + Math.sin(an) * r * .35);
      cc.quadraticCurveTo(x + Math.cos(an - .26) * r, y + Math.sin(an - .26) * r, x + Math.cos(an) * r * 1.3, y + Math.sin(an) * r * 1.3);
      cc.quadraticCurveTo(x + Math.cos(an + .26) * r, y + Math.sin(an + .26) * r, x + Math.cos(an) * r * .35, y + Math.sin(an) * r * .35);
      cc.closePath(); }, fill, { a, lift: .6 });
  }
}
// Yashoda, cut from cloth. The silhouette comes from the figure engine (so the anatomy is the one
// that is already proven), then it is treated the way Pipili treats a shape: flat colour, a turned
// edge that stands off the base, and a running stitch round the outline.
let FG, fx;
function yashoda(c, x, y, s, a, t) {
  if (a <= .01) return;
  if (!FG) { FG = mk(1080, 1920); fx = FG.getContext('2d'); }
  fx.setTransform(1, 0, 0, 1, 0, 0); fx.globalCompositeOperation = 'source-over'; fx.globalAlpha = 1; fx.filter = 'none';
  fx.clearRect(0, 0, 1080, 1920);
  setLook({ saree: '#000', sareeD: '#000', border: '#000', crown: false, skin: '#000' });
  motherStanding(fx, x, y, s, { t, wind: .2 });
  fx.globalCompositeOperation = 'source-in'; fx.fillStyle = '#000'; fx.fillRect(0, 0, 1080, 1920);
  c.save(); c.globalAlpha = a;
  c.save(); c.globalAlpha = a * .5; c.filter = 'blur(7px)'; c.translate(4, 9); c.drawImage(FG, 0, 0); c.restore();
  // the body, in cloth
  c.save(); c.globalCompositeOperation = 'source-over';
  const body = mk(1080, 1920), bx2 = body.getContext('2d');
  bx2.drawImage(FG, 0, 0); bx2.globalCompositeOperation = 'source-in';
  const g = bx2.createLinearGradient(x - 200 * s, y - 900 * s, x + 220 * s, y);
  g.addColorStop(0, '#c9271d'); g.addColorStop(.5, RED); g.addColorStop(1, '#8e1511');
  bx2.fillStyle = g; bx2.fillRect(0, 0, 1080, 1920);
  c.drawImage(body, 0, 0); c.restore();
  // the pallu, a second piece of cloth laid over the first
  c.save(); c.globalAlpha = a; c.fillStyle = YEL;
  c.beginPath(); c.moveTo(x - 78 * s, y - 300 * s);
  c.quadraticCurveTo(x - 104 * s, y - 470 * s, x + 4 * s, y - 516 * s);
  c.quadraticCurveTo(x + 112 * s, y - 470 * s, x + 92 * s, y - 300 * s);
  c.quadraticCurveTo(x + 56 * s, y - 392 * s, x + 4 * s, y - 398 * s);
  c.quadraticCurveTo(x - 48 * s, y - 392 * s, x - 78 * s, y - 300 * s); c.closePath();
  c.fill(); c.setLineDash([7, 9]); c.lineWidth = 3; c.strokeStyle = WHT; c.stroke(); c.setLineDash([]); c.restore();
  // the stitch round the whole outline
  const ring = mk(1080, 1920), rx2 = ring.getContext('2d');
  rx2.drawImage(FG, 0, 0); rx2.globalCompositeOperation = 'source-in'; rx2.fillStyle = YEL; rx2.fillRect(0, 0, 1080, 1920);
  rx2.globalCompositeOperation = 'destination-out'; rx2.drawImage(FG, 0, -4); rx2.drawImage(FG, 4, 0); rx2.drawImage(FG, -4, 0);
  c.save(); c.globalAlpha = a * .95; c.drawImage(ring, 0, 0); c.restore();
  c.restore();
}
export function sc5(c, t, a) {
  const open = ss(seg(t, 14.45, 15.60));      // the arch is sewn
  const her  = ss(seg(t, 15.05, 16.05));      // ...and she is under it, on the word ଯଶୋଦା (15.95)
  c.drawImage(base(), 0, 0);
  // the chandua's own borders
  piece(c, cc => { cc.beginPath(); cc.rect(44, 150, 992, 1500); }, RED, { a: .95, stitch: YEL, lift: .5 });
  piece(c, cc => { cc.beginPath(); cc.rect(86, 194, 908, 1412); }, BLK, { a: 1, stitch: WHT, lift: .3 });
  for (let k = 0; k < 11; k++) {              // the toothed border Pipili always runs
    const x = 110 + k * 86;
    piece(c, cc => { cc.beginPath(); cc.moveTo(x, 196); cc.lineTo(x + 43, 258); cc.lineTo(x + 86, 196); cc.closePath(); }, k % 2 ? YEL : WHT, { a: .9, lift: .35 });
    piece(c, cc => { cc.beginPath(); cc.moveTo(x, 1604); cc.lineTo(x + 43, 1542); cc.lineTo(x + 86, 1604); cc.closePath(); }, k % 2 ? WHT : YEL, { a: .9, lift: .35 });
  }
  // ── THE ARCH — the carrier, scalloped the way an appliqué arch is scalloped
  const q = K.pts(a, 160);
  piece(c, cc => {
    cc.beginPath(); cc.moveTo(q[0][0], q[0][1]);
    const n = Math.max(2, Math.round(160 * open));
    for (let i = 1; i <= n; i++) cc.lineTo(q[i][0], q[i][1]);
    for (let i = n; i >= 0; i--) { const [x, y] = q[i], dx = x - a.cx, dy = y - a.cy, m = Math.hypot(dx, dy) || 1;
      const sc2 = 1 + .085 * Math.abs(Math.sin(i / 160 * Math.PI * 9));               // the scallops
      cc.lineTo(x + dx / m * 54 * sc2, y + dy / m * 54 * sc2); }
    cc.closePath();
  }, RED, { a: 1, stitch: YEL });
  if (open > .5) lotusPetalRing(c, a.cx, a.cy - a.ry + 18, 62, 12, YEL, (open - .5) * 2 * .9);
  // two parrots on the arch — Pipili's commonest motif, and they are watching her
  for (const [px, fl] of [[218, 1], [862, -1]]) {
    const o2 = clamp((open - .55) * 2.6);
    if (o2 <= .02) continue;
    c.save(); c.translate(px, 1056); c.scale(fl, 1);
    piece(c, cc => { cc.beginPath(); cc.moveTo(0, 0); cc.bezierCurveTo(44, -16, 62, -64, 36, -104);
      cc.bezierCurveTo(16, -132, -22, -128, -34, -98); cc.bezierCurveTo(-46, -62, -30, -18, 0, 0); cc.closePath(); }, GRN, { a: o2, stitch: YEL });
    piece(c, cc => { cc.beginPath(); cc.moveTo(-28, -104); cc.quadraticCurveTo(-58, -116, -62, -96); cc.quadraticCurveTo(-48, -86, -30, -90); cc.closePath(); }, RED, { a: o2, stitch: WHT, lift: .4 });
    piece(c, cc => { cc.beginPath(); cc.moveTo(10, -4); cc.quadraticCurveTo(58, 46, 96, 40); cc.quadraticCurveTo(66, 4, 42, -22); cc.closePath(); }, YEL, { a: o2, stitch: RED, lift: .25 });
    piece(c, cc => { cc.beginPath(); cc.moveTo(4, -40); cc.quadraticCurveTo(34, -58, 40, -84); cc.quadraticCurveTo(14, -78, -2, -62); cc.closePath(); }, WHT, { a: o2 * .9, stitch: RED });
    c.save(); c.globalAlpha = o2; c.fillStyle = '#efe6d2'; c.beginPath(); c.arc(-14, -98, 7.5, 0, 7); c.fill();
    c.fillStyle = '#1a1310'; c.beginPath(); c.arc(-14, -98, 3.6, 0, 7); c.fill(); c.restore();
    c.restore();
  }
  yashoda(c, 486, 1286, .92, her, t);
  if (her > .06) { const hp = ss(seg(t, 15.3, 16.1));
    c.save(); c.globalAlpha = her * hp; c.translate(792, 1166); c.scale(.82, .82);
    piece(c, cc => { cc.beginPath(); cc.moveTo(-66, -34); cc.bezierCurveTo(-92, 6, -82, 62, -42, 82);
      cc.bezierCurveTo(-8, 98, 26, 92, 50, 66); cc.bezierCurveTo(74, 38, 70, -8, 44, -34); cc.closePath(); }, '#9a6b2e', { a: 1, stitch: YEL });
    piece(c, cc => { cc.beginPath(); cc.ellipse(-10, -38, 66, 17, 0, 0, 7); cc.closePath(); }, WHT, { a: 1, stitch: RED, lift: .5 });
    c.restore(); }
  const vg = c.createRadialGradient(540, 980, 460, 540, 980, 1280);
  vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.52)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
