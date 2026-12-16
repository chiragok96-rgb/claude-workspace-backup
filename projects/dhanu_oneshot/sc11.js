// ── 11. ମକର ସଂକ୍ରାନ୍ତି — Ma Lakshmi returns.  (41.51 – 43.61)
// Back to the palm leaf of scene 3, because the month is measured there and this is where it
// ends: the arrow that was loosed from Dhanu lands, and the Makara takes it. She is not drawn
// — her return is her feet coming back over the threshold, incised. THE ARC IS THE MAKARA'S CURL.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';
import { footprint } from './patta.js';

const SOOT = '#2a1b10', LIP = 'rgba(255,240,205,.55)';
let LF;
function leaf() {
  if (LF) return LF;
  LF = mk(W, H); const c = LF.getContext('2d');
  const g = c.createLinearGradient(0, 0, 0, H);
  g.addColorStop(0, '#e2cb95'); g.addColorStop(.46, '#d6bc86'); g.addColorStop(1, '#bda168');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  for (let k = 0; k < 150; k++) {                          // fibre along the leaf
    const y = hh(k * 3.1) * H;
    c.strokeStyle = hh(k * 1.7) > .55 ? 'rgba(255,244,212,.14)' : 'rgba(122,84,34,.11)';
    c.lineWidth = .6 + hh(k * 5.3) * 1.8;
    c.beginPath(); c.moveTo(0, y);
    for (let x = 0; x <= W; x += 90) c.lineTo(x, y + Math.sin(x * .004 + k) * 1.6); c.stroke(); }
  for (let k = 0; k < 160; k++) {                          // age
    c.fillStyle = `rgba(108,62,20,${.04 + hh(k * 7.1) * .09})`;
    c.beginPath(); c.ellipse(hh(k * 2.3) * W, hh(k * 4.9) * H,
      1 + hh(k) * 5, .8 + hh(k + 2) * 2.6, 0, 0, 7); c.fill(); }
  return LF;
}
function incise(c, path, w = 2.6, a = 1) {
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.globalAlpha = a;
  c.strokeStyle = LIP; c.lineWidth = w * .9;
  c.translate(1, 1.2); c.beginPath(); path(c); c.stroke(); c.translate(-1, -1.2);
  c.strokeStyle = SOOT; c.lineWidth = w; c.beginPath(); path(c); c.stroke(); c.restore();
}

export function sc11(c, t, a) {
  const sun  = ss(seg(t, 41.35, 42.60));                   // the sun crosses into Makara
  const door = ss(seg(t, 41.55, 42.55));                   // the threshold is cut
  const back = ss(seg(t, 42.00, 43.60));                   // her feet come in over it
  c.drawImage(leaf(), 0, 0);

  // ── the panji band. Twelve notches: the twelve rasi. The sun walks the band and on this day
  // it steps into the last one. The glyph is a MARGINAL MARK, the size a scribe would cut it —
  // drawn large it only ever read as a fish.
  const by = 372, x0 = 150, x1 = 836;
  for (let r = 0; r < 4; r++) incise(c, p => {          // the scribe's ruled text above it
    p.moveTo(132, 180 + r * 42); p.lineTo(132 + 560 + (r % 2) * 120, 180 + r * 42); }, 7, .16);
  incise(c, p => { p.moveTo(x0 - 40, by); p.lineTo(x1 + 40, by); }, 2.2, .45);
  for (let k = 0; k <= 11; k++) { const nx = x0 + k * (x1 - x0) / 11;
    incise(c, p => { p.moveTo(nx, by - 13); p.lineTo(nx, by + 13); }, 2, k === 11 ? .9 : .4); }
  { const sx = lerp(x0, x1, eo(sun)), sy = by - 4;
    glow(c, sx, sy, 250, .3 * sun, '255,206,124');
    c.save(); c.globalAlpha = .9; c.fillStyle = 'rgba(190,118,32,.45)';
    c.beginPath(); c.arc(sx, sy, 50, 0, 7); c.fill(); c.restore();
    incise(c, p => { p.arc(sx, sy, 50, 0, 7); }, 4, 1);
    incise(c, p => { for (let k = 0; k < 16; k++) { const g = k / 16 * 6.283 + .1;
      p.moveTo(sx + Math.cos(g) * 62, sy + Math.sin(g) * 62);
      p.lineTo(sx + Math.cos(g) * (k % 2 ? 84 : 102), sy + Math.sin(g) * (k % 2 ? 84 : 102)); } }, 2.6, .85); }

  // ── the door of the house. THE ARC IS ITS LINTEL — the camera will come down off it onto
  // the last scene. She is not drawn; a house says Lakshmi has come back by what is on its floor.
  const SILL = 1246, J = a.rx, CX = a.cx;
  if (door > .01) {
    const q = K.pts(a, 70, 0, door);
    c.save(); c.lineCap = 'round'; c.globalAlpha = door;
    c.strokeStyle = LIP; c.lineWidth = 8; c.translate(1, 1.2);
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.translate(-1, -1.2); c.strokeStyle = SOOT; c.lineWidth = 9;
    c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
    const jy = lerp(a.cy, SILL, door);
    for (const d of [-1, 1]) incise(c, p => { p.moveTo(CX + d * J, a.cy); p.lineTo(CX + d * J, jy); }, 8, door);
    incise(c, p => { p.moveTo(CX - J - 150, SILL); p.lineTo(CX + J + 150, SILL); }, 4, door * .9);
    // the house is lit inside: the warm mouth of the doorway is why the frame is not empty
    c.save(); c.globalAlpha = door; c.beginPath();
    c.moveTo(CX - J, SILL); c.lineTo(CX - J, a.cy);
    c.ellipse(CX, a.cy, J, a.ry, 0, Math.PI, 0); c.lineTo(CX + J, SILL); c.closePath(); c.clip();
    const gg = c.createRadialGradient(CX, a.cy + 120, 20, CX, a.cy + 120, 520);
    gg.addColorStop(0, 'rgba(255,196,104,.60)'); gg.addColorStop(.55, 'rgba(226,150,62,.26)');
    gg.addColorStop(1, 'rgba(180,108,36,0)'); c.fillStyle = gg; c.fillRect(0, 0, W, H);
    c.restore();
    // the eave of the house, and its rafters
    const EV = a.cy - a.ry - 96;
    incise(c, p => { p.moveTo(76, EV); p.lineTo(W - 76, EV);
      p.moveTo(104, EV + 26); p.lineTo(W - 104, EV + 26); }, 5, door * .8);
    incise(c, p => { p.moveTo(104, EV + 26); p.lineTo(104, SILL);
      p.moveTo(W - 104, EV + 26); p.lineTo(W - 104, SILL); }, 5, door * .7);
    // the dipa burning on the sill for her
    { const lx = CX + J + 112, ly = SILL - 10, fl = .72 + Math.sin(t * 9.1) * .2;
      glow(c, lx, ly - 78, 230, .46 * door, '255,190,96');
      incise(c, p => { p.moveTo(lx - 52, ly - 24); p.bezierCurveTo(lx - 40, ly + 18, lx + 40, ly + 18, lx + 52, ly - 24); p.closePath();
        p.moveTo(lx - 56, ly - 24); p.lineTo(lx + 56, ly - 24); }, 4, door);
      c.save(); c.globalAlpha = door * fl; c.fillStyle = 'rgba(255,212,136,.95)';
      c.beginPath(); c.moveTo(lx, ly - 110); c.bezierCurveTo(lx + 17, ly - 70, lx + 13, ly - 34, lx, ly - 28);
      c.bezierCurveTo(lx - 13, ly - 34, lx - 17, ly - 70, lx, ly - 110); c.fill(); c.restore(); }
    // jhoti: the rice-paste dots a woman lays on the sill for her
    incise(c, p => { for (let k = 0; k < 19; k++) {
      p.moveTo(CX - J - 100 + k * 29, SILL - 18); p.arc(CX - J - 100 + k * 29, SILL - 18, 4.5, 0, 7); } }, 2, door * .7);
  }
  // ── her return: alta footprints coming IN and crossing the sill. Five steps, no figure.
  if (back > .01) {
    const P = [[196, 1198, .07], [314, 1180, -.05], [430, 1166, .06], [538, 1156, -.04], [630, 1150, .04]];
    for (let k = 0; k < P.length; k++) {
      const u = clamp((back * 5.4) - k * .9); if (u <= 0) continue;
      const [fx, fy, ang] = P[k];
      c.save(); c.globalAlpha = u * (.62 + k * .09);
      footprint(c, fx, fy, .98, ang, '#b0201a', k % 2 ? -1 : 1, 1);
      c.restore();
    }
  }
  glow(c, 540, 900, 740, .13, '255,206,130');
  vignette(c, .8, true);
}

