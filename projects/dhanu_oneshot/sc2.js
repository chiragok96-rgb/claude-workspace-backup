// ── 2. ବାପଘର — the road out of Puri, before light.  (3.99 – 7.97)
// Watercolour: wet-edge washes on cold-press paper. She is small and already far down the road;
// the month ahead is the distance. THE ARC IS THE BEND OF THE ROAD.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow } from './common.js';
import { motherStanding, setLook } from './sc_people.js';
import * as K from './arc.js';

let PAPER = null;
export function initSc2(img) { PAPER = img; }
let WASH;
// one wash: a soft shape with a darker rim where the pigment dried
function wash(c, pts, col, o = {}) {
  const { a = .5, rim = .5, blur = 26, close = true } = o;
  c.save(); c.filter = `blur(${blur}px)`; c.globalAlpha = a; c.fillStyle = col;
  c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); if (close) c.closePath(); c.fill();
  c.filter = 'none'; c.restore();
  if (rim > 0) { c.save(); c.globalAlpha = a * rim; c.strokeStyle = col; c.lineWidth = 7; c.filter = 'blur(5px)';
    c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); if (close) c.closePath(); c.stroke(); c.filter = 'none'; c.restore(); }
}
export function sc2(c, t, a) {
  const walk = ss(seg(t, 4.0, 8.9));
  // paper
  c.fillStyle = '#efe6d4'; c.fillRect(0, 0, W, H);
  if (PAPER) { c.save(); c.globalAlpha = .30; c.drawImage(PAPER, 0, 0, W, H); c.restore(); }
  // dawn sky: cold at the top, a rose band where the sun has not risen yet
  wash(c, [[-80, -60], [1160, -60], [1160, 760], [-80, 820]], '#7f93ab', { a: .55, blur: 60, rim: 0 });
  wash(c, [[-80, 560], [1160, 500], [1160, 1000], [-80, 1040]], '#e0a781', { a: .56, blur: 70, rim: 0 });
  wash(c, [[-80, 840], [1160, 790], [1160, 1120], [-80, 1150]], '#f6d3a0', { a: .6, blur: 54, rim: 0 });
  // ── A WHOLE MONTH, written across the sky the only way a month can be drawn: the moon,
  // the same moon, seven times, from the thin new one to full and thin again.
  for (let k = 0; k < 7; k++) {
    const mx = 170 + k * 124, my = 320 + Math.sin(k * .9) * 16, ph = k / 6;
    const r = 40, off = Math.cos(ph * Math.PI * 2) * r * 1.22;
    const mb = mk(W, H), m = mb.getContext('2d');
    m.fillStyle = 'rgba(252,246,232,.96)'; m.beginPath(); m.arc(mx, my, r, 0, 7); m.fill();
    if (Math.abs(off) < r * 1.9) { m.globalCompositeOperation = 'destination-out';
      m.beginPath(); m.arc(mx + off, my, r * 1.02, 0, 7); m.fill(); }
    c.save(); c.globalAlpha = .88; c.filter = 'blur(.6px)'; c.drawImage(mb, 0, 0); c.filter = 'none';
    c.globalAlpha = .18; c.strokeStyle = 'rgba(120,104,84,.7)'; c.lineWidth = 2;
    c.beginPath(); c.arc(mx, my, r, 0, 7); c.stroke(); c.restore();
  }
  // the temple behind her, dissolving into the wash — she is leaving it
  const tx = 250, ty = 1120;
  c.save(); c.globalAlpha = .48; c.filter = 'blur(2.5px)'; c.fillStyle = '#5f5c6c';
  c.beginPath(); c.moveTo(tx - 150, ty);
  for (let i = 0; i <= 28; i++) { const u = i / 28; c.lineTo(tx - 150 + 300 * u, ty - 520 * Math.pow(Math.sin(Math.PI * u), .55) * (1 - .1 * Math.sin(u * 22))); }
  c.closePath(); c.fill();
  c.fillStyle = '#5d5a68'; c.fillRect(tx - 250, ty - 150, 500, 150);
  c.filter = 'none'; c.restore();
  // the land: two low washes, and the road — the carrier
  wash(c, [[-80, 1180], [420, 1120], [1160, 1210], [1160, 1500], [-80, 1500]], '#9aa784', { a: .42, blur: 46, rim: .4 });
  wash(c, [[-80, 1380], [540, 1330], [1160, 1420], [1160, 1920], [-80, 1920]], '#7d8a66', { a: .5, blur: 40, rim: .4 });
  // the road itself, laid along the arc
  const q = K.pts(a, 120, .06, .94);
  c.save(); c.lineCap = 'round';
  c.strokeStyle = 'rgba(214,190,152,.95)'; c.lineWidth = 86; c.filter = 'blur(13px)';
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.strokeStyle = 'rgba(236,220,186,.9)'; c.lineWidth = 52; c.filter = 'blur(7px)';
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.strokeStyle = 'rgba(150,120,86,.42)'; c.lineWidth = 3; c.filter = 'blur(1.6px)';
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.filter = 'none'; c.restore();
  // two roadside palms, washed in
  for (const [px, ph, sc] of [[905, 1216, 1], [992, 1244, .78]]) {
    c.save(); c.globalAlpha = .5; c.filter = 'blur(2px)'; c.strokeStyle = '#4e5a3e'; c.lineWidth = 7 * sc; c.lineCap = 'round';
    c.beginPath(); c.moveTo(px, ph); c.quadraticCurveTo(px - 10 * sc, ph - 150 * sc, px + 6 * sc, ph - 280 * sc); c.stroke();
    for (let k = 0; k < 7; k++) { const an = -2.5 + k * .5; c.lineWidth = 5 * sc;
      c.beginPath(); c.moveTo(px + 6 * sc, ph - 280 * sc);
      c.quadraticCurveTo(px + 6 * sc + Math.cos(an) * 70 * sc, ph - 280 * sc + Math.sin(an) * 60 * sc, px + 6 * sc + Math.cos(an) * 116 * sc, ph - 258 * sc + Math.sin(an) * 104 * sc); c.stroke(); }
    c.filter = 'none'; c.restore();
  }
  // Ma Lakshmi, small, well down the road, her pallu the one warm note left in the picture
  const u = lerp(.74, .30, walk), [fx, fy] = K.at(a, u), sz = lerp(.38, .56, 1 - u);
  setLook({ saree: '#b8352a', sareeD: '#8d2219', border: '#d9b45e', crown: false, skin: '#b2764f' });
  c.save(); c.globalAlpha = .96;
  motherStanding(c, fx + 6, fy + 10, sz, { t, wind: 1 });
  c.restore();
  c.save(); c.globalAlpha = .22; c.filter = 'blur(6px)'; c.fillStyle = '#6b5a44';
  c.beginPath(); c.ellipse(fx + 10, fy + 12, 54 * sz * 2.2, 11 * sz * 2.2, 0, 0, 7); c.fill(); c.filter = 'none'; c.restore();
  // paper tooth over everything
  if (PAPER) { c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = .3; c.drawImage(PAPER, 0, 0, W, H); c.restore(); }
  const vg = c.createRadialGradient(540, 980, 420, 540, 980, 1240);
  vg.addColorStop(0, 'rgba(120,104,80,0)'); vg.addColorStop(1, 'rgba(120,104,80,.3)');
  c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
