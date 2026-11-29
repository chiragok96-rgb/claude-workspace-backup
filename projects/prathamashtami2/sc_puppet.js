// Ravana Chhaya: carved leather shadow puppets pressed to a lamp-lit cloth. Monochrome hide, lace punched through it, thin rods.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import * as B from './body.js';
import { vimana } from './sc_temple.js';
export const TOWER = () => puppet('tower', x => { x.scale(.8, .8); vimana(x, 0, 0, 900, 0, 1); x.globalCompositeOperation = 'source-in'; x.fillStyle = '#000'; x.fillRect(-600, -1300, 1200, 1400); x.globalCompositeOperation = 'source-over'; });
export const BEARER = i => puppet('bear' + i, x => { x.scale(.72, .72); B.person(x, 'man', B.walk(i * .8, .1, .14)); B.pole(x, { x: 30, y: -880, drop: 300, lw: 22 }); });
let CL; function clothTex() { if (CL) return CL; CL = mk(W, H); const x = CL.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, W, H);
  for (let i = 0; i < 1400; i++) { x.fillStyle = `rgba(120,90,60,${.03 + .04 * hh(i)})`; x.fillRect(0, hh(i * 1.7) * H, W, 1); x.fillRect(hh(i * 2.9) * W, 0, 1, H); }
  for (let k = 0; k < 9; k++) { const g = x.createLinearGradient(k * 130, 0, k * 130 + 130, 0); g.addColorStop(0, 'rgba(90,60,40,0)'); g.addColorStop(.5, 'rgba(90,60,40,.07)'); g.addColorStop(1, 'rgba(90,60,40,0)'); x.fillStyle = g; x.fillRect(k * 130, 0, 130, H); } return CL; }
const PUP = {};
function puppet(key, draw) {   // silhouette + lace (rows of crescents and dots) + rivets, cached
  if (PUP[key]) return PUP[key]; const cv = mk(900, 1300), x = cv.getContext('2d'); x.fillStyle = '#000'; x.strokeStyle = '#000'; x.save(); x.translate(450, 1260); draw(x); x.restore();
  x.globalCompositeOperation = 'destination-out'; x.lineWidth = 2.6; x.lineCap = 'round';
  for (let r = 0; r < 70; r++) for (let q = 0; q < 46; q++) { const px = q * 20 + (r % 2) * 10, py = r * 18; if ((q + r) % 5 === 0) { x.beginPath(); x.arc(px, py, 2.6, 0, 7); x.fill(); } else if ((q * 3 + r) % 4 === 0) { x.beginPath(); x.arc(px, py, 6, .15 * Math.PI, .85 * Math.PI); x.stroke(); } }
  return (PUP[key] = cv);
}
export const AAI = () => puppet('aai', x => { x.scale(.92, .92); B.person(x, 'aai', { lean: .14, bow: .36, legs: [[.02, 0], [-.02, 0]], arms: [[1.0, .28], [.1, .2]] }); });
export const BOY = () => puppet('boy', x => { x.scale(.92, .92); B.person(x, 'boy', { bow: -.12, legs: [[.03, 0], [-.03, 0]], arms: [[.05, .1], [-.05, .1]] }); });
export const BOYH = () => puppet('boyh', x => { x.scale(.92, .92); B.person(x, 'boy', { bow: .04, legs: [[.03, 0], [-.03, 0]], arms: [[2.75, .15], [2.85, .1]] }); });
export const MANH = () => puppet('manh', x => { x.scale(.92, .92); B.person(x, 'man', { bow: .04, legs: [[.06, 0], [-.06, 0]], arms: [[2.75, .15], [2.85, .1]] }); });
export const UNCLE = i => puppet('uncle' + i, x => { x.scale(.72, .72); B.person(x, 'man', B.walk(i * .8, .08, .1)); B.pole(x, { x: 30, y: -880, drop: 300, lw: 22 }); });
export const HUT = () => puppet('hut', x => { x.beginPath(); x.moveTo(-330, -40); x.lineTo(0, -330); x.lineTo(330, -40); x.lineTo(280, -40); x.lineTo(280, 0); x.lineTo(-280, 0); x.lineTo(-280, -40); x.closePath(); x.fill(); });
export const SCALE = () => puppet('scale', x => { x.lineWidth = 16; x.lineCap = 'round'; x.beginPath(); x.moveTo(0, 0); x.lineTo(0, -560); x.stroke(); x.beginPath(); x.ellipse(0, 0, 120, 22, 0, 0, 7); x.fill(); x.save(); x.translate(0, -540); x.rotate(-.2); x.lineWidth = 12; x.beginPath(); x.moveTo(-300, 0); x.lineTo(300, 0); x.stroke();
  for (const [sx, d] of [[-1, 0], [1, 0]]) { x.lineWidth = 4; x.beginPath(); x.moveTo(sx * 300, 0); x.lineTo(sx * 300 - 90, 230); x.moveTo(sx * 300, 0); x.lineTo(sx * 300 + 90, 230); x.stroke(); x.save(); x.translate(sx * 300, 240); x.rotate(.2); x.beginPath(); x.ellipse(0, 0, 110, 26, 0, 0, Math.PI); x.fill(); x.restore(); } x.restore();
  x.beginPath(); for (let k = 0; k < 5; k++) x.arc(-300 + (k - 2) * 34 - 40, -540 + 260 + 70 - (k % 2) * 30, 18, 0, 7); x.fill(); });
// draw a puppet on the cloth: px = feet x, py = feet y, s = scale, press 1 = flat on the cloth (sharp), 0 = near the lamp (big, soft)
export function put(c, cv, px, py, s, a = 1, press = 1, flip = false, rod = true) {
  if (a <= 0) return; const k = s * (1 + 1.1 * (1 - press)), bl = 1 + 22 * (1 - press);
  c.save(); c.globalAlpha *= a * (.55 + .45 * press); c.globalCompositeOperation = 'multiply'; c.filter = `blur(${bl}px) brightness(0.18)`;
  c.translate(px, py); c.scale(flip ? -k : k, k); c.drawImage(cv, -450, -1260); c.restore();
  if (rod) { c.save(); c.globalAlpha *= a * .5 * press; c.strokeStyle = 'rgba(40,24,14,.7)'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(px + (flip ? -1 : 1) * 30 * s, py - 900 * s); c.lineTo(px + 60 * s, H); c.stroke(); c.restore(); }
}
export function puppetPlay(c, t, o = {}) {
  const { lit = 1, q = 0, aai = 0, uncle = 0, give = 0, hut = 0, grow = 0, zoom = 1 } = o;
  c.fillStyle = '#0a0503'; c.fillRect(0, 0, W, H);
  c.save(); c.translate(540, 900); c.scale(zoom, zoom); c.translate(-540, -900);
  // the lamps behind the cloth
  c.save(); c.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 3; k++) { const lx = 250 + k * 290, ly = 980, I = lit * (1 + .05 * Math.sin(t * 13 + k * 2) + .03 * Math.sin(t * 29 + k)); const g = c.createRadialGradient(lx, ly, 0, lx, ly, 820); g.addColorStop(0, `rgba(255,214,150,${.55 * I})`); g.addColorStop(.4, `rgba(255,170,90,${.25 * I})`); g.addColorStop(1, 'rgba(255,140,60,0)'); c.fillStyle = g; c.fillRect(-200, -200, W + 400, H + 400); }
  c.restore();
  c.save(); c.globalCompositeOperation = 'multiply'; c.drawImage(clothTex(), 0, 0); c.restore();
  const F = 1330;   // the puppets' feet line on the cloth
  put(c, SCALE(), 540, F, .9, q * (1 - aai));
  put(c, AAI(), 210, F, .85, aai * (1 - .5 * hut));
  const boyA = aai * (1 - hut);
  put(c, BOY(), 500, F, .85, boyA, 1, true);
  put(c, UNCLE(Math.round(t * 6) % 8), lerp(1350, 820, give), F, .8, uncle * (1 - hut), 1, true);
  if (hut > 0) { const hy = lerp(380, F - 640 * lerp(.68, 1, grow) * .85, eio(hut)); put(c, HUT(), 500, hy, .9, hut, 1, false, false); }
  const near = Math.sin(Math.PI * clamp(grow * 1.0));   // the child steps to the lamp, his shadow swells; at the peak it is the man; he steps back
  put(c, BOYH(), 500, F, .85, hut * (grow < .5 ? 1 : 0), 1 - .9 * near);
  put(c, MANH(), 500, F, .85, hut * (grow >= .5 ? 1 : 0), 1 - .9 * near);
  c.restore();
}
