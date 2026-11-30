// A paddy-field bund in the last light: the day sinks from gold to amber-brown, shadows lengthen, a banyan passes the lens, huts light their windows.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
export const FEET = 1335, HORZ = 1030;
const mix = (a, b, t) => a.map((v, i) => Math.round(lerp(v, b[i], t)));
const rgb = a => `rgb(${a[0]},${a[1]},${a[2]})`;
const soft = (c, px, fn) => { c.save(); c.filter = `blur(${px}px)`; fn(); c.restore(); };
function palmS(c, x, y, h, col, lean = 0) {
  c.fillStyle = col; c.strokeStyle = col; c.lineWidth = Math.max(3, h * .024); c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + lean * .4, y - h * .55, x + lean, y - h); c.stroke();
  for (let k = 0; k < 8; k++) { const a = -Math.PI / 2 + (k - 3.5) * .5 + (hh(x + k) - .5) * .15, L = h * (.34 + .08 * hh(k + x)); c.beginPath(); c.moveTo(x + lean, y - h); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .6, y - h + Math.sin(a) * L * .6 - L * .18, x + lean + Math.cos(a) * L, y - h + Math.sin(a) * L + L * .32); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .55, y - h + Math.sin(a) * L * .5, x + lean, y - h + 3); c.fill(); }
}
export function hut(c, x, y, s, lit, t, dusk) {   // a mud hut with a thatched roof; a lit window and doorway at dusk
  c.save(); c.translate(x, y); c.scale(s, s);
  c.fillStyle = 'rgba(30,14,6,.3)'; c.beginPath(); c.ellipse(20, 6, 190, 16, 0, 0, 7); c.fill();
  let g = c.createLinearGradient(0, -170, 0, 0); g.addColorStop(0, rgb(mix([176, 122, 76], [96, 56, 34], dusk))); g.addColorStop(1, rgb(mix([150, 100, 62], [70, 40, 26], dusk))); c.fillStyle = g; c.fillRect(-150, -170, 300, 170);
  c.fillStyle = rgb(mix([214, 190, 140], [110, 78, 48], dusk)); c.fillRect(-150, -34, 300, 34);   // the limewashed plinth
  g = c.createLinearGradient(0, -300, 0, -150); g.addColorStop(0, rgb(mix([142, 102, 50], [70, 44, 22], dusk))); g.addColorStop(1, rgb(mix([186, 140, 70], [96, 62, 30], dusk))); c.fillStyle = g;
  c.beginPath(); c.moveTo(-200, -146); c.lineTo(-70, -300); c.lineTo(70, -300); c.lineTo(200, -146); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(60,34,10,.4)'; c.lineWidth = 2; for (let k = -9; k <= 9; k++) { c.beginPath(); c.moveTo(k * 21, -150); c.lineTo(k * 12, -298); c.stroke(); }
  c.fillStyle = '#1a0e06'; c.fillRect(-34, -120, 68, 120);   // the doorway
  c.fillStyle = '#1a0e06'; c.fillRect(70, -128, 60, 52);   // a window
  if (lit > 0) { c.save(); c.globalCompositeOperation = 'lighter'; const fl = .9 + .1 * Math.sin(t * 7 + x);
    g = c.createLinearGradient(0, -120, 0, 0); g.addColorStop(0, `rgba(255,190,100,${.75 * lit * fl})`); g.addColorStop(1, `rgba(255,214,140,${.95 * lit * fl})`); c.fillStyle = g; c.fillRect(-34, -120, 68, 120); c.fillStyle = `rgba(255,200,110,${.9 * lit * fl})`; c.fillRect(70, -128, 60, 52);
    g = c.createRadialGradient(0, -60, 0, 0, -60, 240); g.addColorStop(0, `rgba(255,176,90,${.34 * lit})`); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(-260, -300, 520, 400); c.restore(); }
  c.restore();
}
export function banyan(c, x, dusk) {   // a banyan trunk close to the lens: dark, buttressed, aerial roots hanging from a canopy
  c.save(); const col = rgb(mix([62, 40, 24], [24, 14, 8], dusk));
  c.fillStyle = col; c.beginPath(); c.moveTo(x - 190, 1560); c.bezierCurveTo(x - 120, 1500, x - 110, 1400, x - 96, 1200); c.bezierCurveTo(x - 90, 900, x - 110, 500, x - 120, -80); c.lineTo(x + 130, -80); c.bezierCurveTo(x + 100, 500, x + 100, 900, x + 100, 1200); c.bezierCurveTo(x + 110, 1400, x + 150, 1500, x + 220, 1560); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(0,0,0,.3)'; c.lineWidth = 5; for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(x - 80 + k * 30, 1500); c.bezierCurveTo(x - 70 + k * 28, 1100, x - 90 + k * 30, 600, x - 100 + k * 34, -60); c.stroke(); }
  c.strokeStyle = 'rgba(255,200,130,.28)'; c.lineWidth = 3; c.beginPath(); c.moveTo(x - 94, 1300); c.bezierCurveTo(x - 90, 900, x - 108, 500, x - 118, -60); c.stroke();   // the sun's edge
  for (let k = 0; k < 9; k++) { const rx = x - 360 + k * 90 + (hh(k) - .5) * 40; c.strokeStyle = col; c.lineWidth = 5 + 4 * hh(k * 3); c.beginPath(); c.moveTo(rx, 240); c.lineTo(rx + (hh(k * 5) - .5) * 30, 240 + 360 + 400 * hh(k * 7)); c.stroke(); }
  c.fillStyle = rgb(mix([40, 56, 24], [18, 22, 10], dusk)); for (let k = 0; k < 40; k++) { c.beginPath(); c.ellipse(x - 400 + hh(k * 1.7) * 880, 60 + hh(k * 2.9) * 260, 90 + 120 * hh(k), 50 + 70 * hh(k * 3), 0, 0, 7); c.fill(); }
  c.restore();
}
// dusk: 0 gold … 1 amber-brown; camX: how far the camera has gone along the bund
export function bundWorld(c, t, camX, dusk, o = {}) {
  const sunY = lerp(800, 1000, dusk), SX = 860;
  let g = c.createLinearGradient(0, 0, 0, HORZ); g.addColorStop(0, rgb(mix([240, 204, 150], [86, 40, 26], dusk))); g.addColorStop(.55, rgb(mix([246, 190, 126], [200, 92, 44], dusk))); g.addColorStop(1, rgb(mix([248, 196, 128], [244, 150, 76], dusk))); c.fillStyle = g; c.fillRect(0, 0, W, HORZ + 2);
  soft(c, 14, () => { c.fillStyle = `rgba(${mix([244, 150, 110], [250, 120, 60], dusk)},.32)`; for (let k = 0; k < 5; k++) { c.beginPath(); c.ellipse(120 + k * 230 - camX * .03, 480 + (k % 3) * 150, 280, 16 + 8 * (k % 2), 0, 0, 7); c.fill(); } });
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(SX, sunY, 0, SX, sunY, 800); g.addColorStop(0, 'rgba(255,230,160,.8)'); g.addColorStop(.25, `rgba(255,170,90,${.38 + .1 * dusk})`); g.addColorStop(1, 'rgba(255,150,80,0)'); c.fillStyle = g; c.fillRect(-300, 0, 1700, 1500); c.restore();
  c.fillStyle = `rgba(255,${244 - 30 * dusk},${200 - 70 * dusk},.95)`; c.beginPath(); c.arc(SX, sunY, 58, 0, 7); c.fill();
  // far village: palms and a few huts, lit at dusk
  const farCol = rgb(mix([150, 108, 74], [46, 24, 14], dusk));
  soft(c, 2.5, () => { for (let k = -2; k < 20; k++) { const x = k * 84 - ((camX * .1) % 84) + hh(k) * 30; palmS(c, x, HORZ - 14, 110 + 80 * hh(k * 3 + Math.floor(camX * .1 / 84)), farCol, (hh(k * 7) - .5) * 40); } });
  c.fillStyle = rgb(mix([186, 142, 96], [74, 40, 24], dusk)); c.fillRect(0, HORZ - 30, W, 36);
  for (let k = -1; k < 5; k++) { const hx = ((k * 520 - camX * .2) % 2600 + 2600) % 2600 - 300; hut(c, hx, HORZ + 4, .26, ss(seg(dusk, .55, .9)), t, dusk); }
  // the paddy field: ripe gold, rows running away; darker toward the bund
  g = c.createLinearGradient(0, HORZ, 0, 1290); g.addColorStop(0, rgb(mix([214, 176, 84], [120, 70, 34], dusk))); g.addColorStop(1, rgb(mix([150, 140, 52], [64, 40, 20], dusk))); c.fillStyle = g; c.fillRect(0, HORZ + 2, W, 1290 - HORZ);
  c.strokeStyle = `rgba(${mix([120, 100, 30], [30, 16, 8], dusk)},.28)`; c.lineWidth = 2; for (let k = 0; k < 26; k++) { const y = HORZ + 6 + Math.pow(k / 26, 1.7) * 280; c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); }
  c.fillStyle = `rgba(255,236,150,${.16 * (1 - dusk)})`; for (let i = 0; i < 400; i++) { const y = HORZ + 8 + Math.pow(hh(i * 3.3), 1.4) * 270, x = ((hh(i * 1.9) * 2400 - camX * (.35 + (y - HORZ) / 600)) % 1200 + 1200) % 1200 - 60; c.fillRect(x, y, 6 + 14 * (y - HORZ) / 270, 1.5); }
  // the bund: a raised earth path
  g = c.createLinearGradient(0, 1270, 0, 1440); g.addColorStop(0, rgb(mix([196, 148, 94], [96, 54, 30], dusk))); g.addColorStop(1, rgb(mix([150, 104, 62], [60, 34, 20], dusk))); c.fillStyle = g; c.fillRect(0, 1270, W, 170);
  c.fillStyle = `rgba(255,224,170,${.25 * (1 - dusk)})`; c.fillRect(0, 1270, W, 5);
  c.strokeStyle = rgb(mix([110, 120, 40], [40, 28, 12], dusk)); c.lineWidth = 3; c.lineCap = 'round'; for (let i = 0; i < 160; i++) { const x = ((hh(i * 2.3) * 3000 - camX) % 1300 + 1300) % 1300 - 100, y = 1262 + (hh(i * 3.7) > .5 ? 0 : 172) + hh(i) * 8; c.beginPath(); c.moveTo(x, y); c.lineTo(x + (hh(i * 5) - .5) * 12, y - 12 - 16 * hh(i * 7)); c.stroke(); }
  for (let i = 0; i < 120; i++) { const x = ((hh(i * 1.3) * 2600 - camX) % 1300 + 1300) % 1300 - 80; c.fillStyle = `rgba(${hh(i) > .5 ? '255,226,170' : '50,26,10'},${.12 + .1 * hh(i * 3)})`; c.fillRect(x, 1285 + hh(i * 4) * 140, 3 + 8 * hh(i * 5), 2); }
  // the foreground, falling to a deep shade where the words will sit
  g = c.createLinearGradient(0, 1430, 0, 1920); g.addColorStop(0, rgb(mix([96, 76, 34], [40, 26, 12], dusk))); g.addColorStop(.35, rgb(mix([54, 40, 18], [22, 14, 8], dusk))); g.addColorStop(1, '#0e0804'); c.fillStyle = g; c.fillRect(0, 1430, W, 500);
  c.strokeStyle = rgb(mix([84, 90, 30], [30, 22, 10], dusk)); c.lineWidth = 4; for (let i = 0; i < 90; i++) { const x = ((hh(i * 2.9) * 2600 - camX * 1.1) % 1300 + 1300) % 1300 - 80, y = 1440 + hh(i * 1.7) * 60; c.beginPath(); c.moveTo(x, y + 30); c.lineTo(x + (hh(i * 3) - .5) * 20, y - 20 - 30 * hh(i * 5)); c.stroke(); }
}
