// ── 10. ଘିଅ ଖେଚେଡ଼ି, ଗରମ ପିଠା, ଧନୁ ମୁଆଁ.  (37.26 – 40.99)
// The one scene where the food must be food. A brass thali, and the three things named, each
// arriving on its own word so you see what you hear. THE ARC IS THE RIM, NOW REAL METAL.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';

const R = s => { const x = Math.sin(s * 91.7 + 7.3) * 43758.5; return x - Math.floor(x); };

export function sc10(c, t, a) {
  const tha = ss(seg(t, 37.1, 38.1));
  const kh  = ss(seg(t, 37.9, 38.9));                      // ghee khechudi
  const pi  = ss(seg(t, 38.9, 39.8));                      // hot pitha
  const mu  = ss(seg(t, 39.8, 40.7));                      // Dhanu Muan
  const g = c.createRadialGradient(540, 1060, 40, 540, 1060, 1100);
  g.addColorStop(0, '#2b1a0c'); g.addColorStop(.46, '#150c05'); g.addColorStop(1, '#070301');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  glow(c, 540, 980, 820, .5 * tha, '255,186,96');

  // ── THE RIM, now beaten brass: the carrier arc given thickness and a lit edge
  const cx = a.cx, cy = a.cy, rx = a.rx * (.6 + .4 * tha), ry = a.ry * (.6 + .4 * tha);
  c.save();
  const bg = c.createLinearGradient(cx - rx, 0, cx + rx, 0);
  bg.addColorStop(0, '#4a3011'); bg.addColorStop(.26, '#c89a3e');
  bg.addColorStop(.52, '#8a6020'); bg.addColorStop(.78, '#e0b45c'); bg.addColorStop(1, '#3e280d');
  c.fillStyle = bg; c.beginPath(); c.ellipse(cx, cy + 30, rx * 1.06, ry * 1.06, 0, 0, 7); c.fill();
  c.fillStyle = '#9d7430'; c.beginPath(); c.ellipse(cx, cy + 16, rx, ry, 0, 0, 7); c.fill();
  const in2 = c.createLinearGradient(0, cy - ry, 0, cy + ry);
  in2.addColorStop(0, '#6b4e1e'); in2.addColorStop(.5, '#a8803a'); in2.addColorStop(1, '#815d22');
  c.fillStyle = in2; c.beginPath(); c.ellipse(cx, cy + 16, rx * .88, ry * .84, 0, 0, 7); c.fill();
  c.save(); c.beginPath(); c.ellipse(cx, cy + 16, rx, ry, 0, 0, 7); c.clip();
  // Beaten brass has scattered hammer dishes, not concentric grooves - the grooves made it
  // read as a record. Each dish is a shallow lens with its own highlight.
  for (let k = 0; k < 190; k++) {
    const A2 = R(k) * 6.28, d = Math.sqrt(R(k + 5)) * .92;
    const px = cx + Math.cos(A2) * rx * d, py = cy + 16 + Math.sin(A2) * ry * d;
    const rr = 12 + R(k + 2) * 20;
    const hg = c.createRadialGradient(px - rr * .3, py - rr * .3, 1, px, py, rr);
    hg.addColorStop(0, `rgba(255,236,186,${.05 + R(k + 7) * .09})`);
    hg.addColorStop(.6, 'rgba(120,86,30,.05)'); hg.addColorStop(1, 'rgba(60,40,12,0)');
    c.fillStyle = hg; c.beginPath(); c.ellipse(px, py, rr, rr * .42, 0, 0, 7); c.fill(); }
  c.strokeStyle = 'rgba(70,46,14,.3)'; c.lineWidth = 3;    // one engraved line inside the rim
  c.beginPath(); c.ellipse(cx, cy + 16, rx * .9, ry * .88, 0, 0, 7); c.stroke();
  c.restore();
  c.strokeStyle = 'rgba(255,238,190,.55)'; c.lineWidth = 4;   // the lit edge
  c.beginPath(); c.ellipse(cx, cy + 16, rx, ry, 0, Math.PI * 1.08, Math.PI * 1.95); c.stroke();
  c.restore();

  // ── ghee khechudi: a heap, with ghee catching the lamp and steam still coming off it
  if (kh > .01) {
    c.save(); c.globalAlpha = Math.min(1, kh * 1.3);
    const hx = cx - 148, hy = cy - 18, s = eo(kh);
    c.fillStyle = '#e4c069';
    c.beginPath(); c.ellipse(hx, hy + 26, 186 * s, 52 * s, 0, 0, 7); c.fill();
    c.fillStyle = '#efd484';
    c.beginPath(); c.ellipse(hx, hy + 10, 176 * s, 76 * s, 0, Math.PI, 0); c.fill();
    for (let k = 0; k < 150; k++) {                         // the grains, so it is rice not paste
      const A = R(k) * 6.28, rr = Math.sqrt(R(k + 3)) * 164 * s;
      const gx = hx + Math.cos(A) * rr, gy = hy + 8 - Math.abs(Math.sin(A)) * 54 * s + R(k + 7) * 20;
      c.fillStyle = R(k + 9) > .6 ? '#fbeab2' : '#d9b65c';
      c.save(); c.translate(gx, gy); c.rotate(R(k + 11) * 3);
      c.beginPath(); c.ellipse(0, 0, 9.5, 4.2, 0, 0, 7); c.fill(); c.restore(); }
    c.fillStyle = 'rgba(255,246,206,.55)';                 // the pool of ghee on top
    c.beginPath(); c.ellipse(hx - 22, hy - 26, 50 * s, 22 * s, -.3, 0, 7); c.fill();
    c.restore();
    c.save(); c.globalAlpha = .3 * kh; c.lineCap = 'round';   // it is hot
    for (let k = 0; k < 4; k++) { const ph = t * 1.4 + k * 1.7;
      c.strokeStyle = 'rgba(255,244,222,.6)'; c.lineWidth = 9 - k;
      c.beginPath(); c.moveTo(hx - 30 + k * 22, hy - 40);
      c.quadraticCurveTo(hx - 30 + k * 22 + Math.sin(ph) * 30, hy - 150,
                         hx - 30 + k * 22 + Math.sin(ph * .7) * 18, hy - 250); c.stroke(); }
    c.restore();
  }
  // ── pitha: two of them, stacked, with the scorch of the pan on their faces
  if (pi > .01) {
    c.save(); c.globalAlpha = Math.min(1, pi * 1.3);
    const px = cx + 186, py = cy - 6, s = eo(pi);
    for (let n = 1; n >= 0; n--) {
      const oy = py - n * 38, rr = (96 - n * 5) * s;
      c.fillStyle = n ? '#d79c48' : '#c98f3e';
      c.beginPath(); c.ellipse(px + n * 8, oy, rr, rr * .42, -.1, 0, 7); c.fill();
      c.fillStyle = 'rgba(120,70,20,.3)';
      for (let k = 0; k < 7; k++) { c.beginPath();
        c.ellipse(px + n * 8 - rr * .5 + R(k + n * 9) * rr, oy - 4 + R(k + 2) * 8,
          5 + R(k) * 9, 3 + R(k + 1) * 4, 0, 0, 7); c.fill(); }
      c.strokeStyle = 'rgba(255,230,180,.4)'; c.lineWidth = 2;
      c.beginPath(); c.ellipse(px + n * 8, oy, rr, rr * .42, -.1, Math.PI * 1.1, Math.PI * 1.9); c.stroke();
    }
    c.restore();
  }
  // ── Dhanu Muan: the sweet ball of puffed rice and jaggery, its grains showing
  if (mu > .01) {
    c.save(); c.globalAlpha = Math.min(1, mu * 1.3);
    const mx = cx + 14, my = cy + 124, s = eo(mu), rr = 84 * s;
    c.fillStyle = '#a2651f'; c.beginPath(); c.arc(mx, my, rr, 0, 7); c.fill();
    for (let k = 0; k < 190; k++) {                        // the puffed rice it is pressed from
      const A = R(k) * 6.28, d = Math.sqrt(R(k + 5)) * rr;
      c.fillStyle = R(k + 8) > .5 ? '#e4c07a' : '#c08a3a';
      c.save(); c.translate(mx + Math.cos(A) * d, my + Math.sin(A) * d); c.rotate(R(k + 2) * 3);
      c.beginPath(); c.ellipse(0, 0, 8, 4.4, 0, 0, 7); c.fill(); c.restore(); }
    c.fillStyle = 'rgba(255,230,170,.3)';
    c.beginPath(); c.ellipse(mx - rr * .32, my - rr * .34, rr * .3, rr * .2, -.5, 0, 7); c.fill();
    c.restore();
  }
  vignette(c, .78, true);
}
