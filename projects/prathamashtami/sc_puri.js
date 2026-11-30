// Puri at sunrise, in soft watercolour washes: the great rekha deula of Srimandir with its wheel and flag, the Singhadwara, and the long Bada Danda
// where the maternal home's bhara arrives, carried on shoulder poles. (screen space 1080x1920, horizon at y = 1180)
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import { manWalking } from './sc_fig2.js';
import { setLook, setHair } from './sc_fig.js';
export const HOR = 1020, GATE = { x: 800, w: 250 };
let PAPER;
function paper() { if (PAPER) return; PAPER = mk(540, 540); const x = PAPER.getContext('2d'), d = x.createImageData(540, 540); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hh(i * .25 + .5) - .5) * 70 + (hh(i * .013) - .5) * 40; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } x.putImageData(d, 0, 0); }
const soft = (c, px, fn) => { c.save(); c.filter = `blur(${px}px)`; fn(); c.restore(); };
function palm(c, x, y, h, col, lean = 0) {   // a coconut palm silhouette
  c.fillStyle = col; c.strokeStyle = col; c.lineWidth = Math.max(3, h * .022); c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + lean * .4, y - h * .55, x + lean, y - h); c.stroke();
  for (let k = 0; k < 8; k++) { const a = -Math.PI / 2 + (k - 3.5) * .5 + (hh(x + k) - .5) * .15, L = h * (.34 + .08 * hh(k + x)); c.beginPath(); c.moveTo(x + lean, y - h); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .6, y - h + Math.sin(a) * L * .6 - L * .18, x + lean + Math.cos(a) * L, y - h + Math.sin(a) * L + L * .32); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .55, y - h + Math.sin(a) * L * .5, x + lean, y - h + 3); c.fill(); }
}
function vimana(c, x, y, h, t, lit) {   // the rekha deula: a tall curving tower, ribbed, an amalaka, a kalasa, the Nilachakra and the flag
  const hw = hN => { const P = [[0, 1], [.2, .975], [.4, .91], [.55, .82], [.7, .66], [.8, .52], [.88, .4], [.93, .33]]; for (let i = 0; i < P.length - 1; i++) if (hN <= P[i + 1][0]) return lerp(P[i][1], P[i + 1][1], (hN - P[i][0]) / (P[i + 1][0] - P[i][0])); return .33; };
  const W0 = 128, pts = []; for (let i = 0; i <= 40; i++) { const hn = i / 40 * .93; pts.push([hw(hn) * W0, -hn * h]); }
  const body = new Path2D(); body.moveTo(x - pts[0][0], y); pts.forEach(([hx, hy]) => body.lineTo(x - hx, y + hy)); body.lineTo(x - hw(.93) * W0, y - .93 * h); body.lineTo(x + hw(.93) * W0, y - .93 * h); for (let i = pts.length - 1; i >= 0; i--) body.lineTo(x + pts[i][0], y + pts[i][1]); body.closePath();
  c.save(); let g = c.createLinearGradient(x - 160, 0, x + 160, 0); g.addColorStop(0, '#d4a672'); g.addColorStop(.5, '#b58452'); g.addColorStop(1, '#7c5636'); c.fillStyle = g; c.fill(body); c.clip(body);
  c.strokeStyle = 'rgba(60,34,16,.38)'; c.lineWidth = 3; for (const f of [-.66, -.33, 0, .33, .66]) { c.beginPath(); pts.forEach(([hx, hy], i) => i ? c.lineTo(x + f * hx, y + hy) : c.moveTo(x + f * hx, y + hy)); c.stroke(); }
  c.strokeStyle = 'rgba(255,230,180,.28)'; c.lineWidth = 2; for (let k = 1; k < 26; k++) { const hn = k / 27 * .93, w = hw(hn) * W0; c.beginPath(); c.moveTo(x - w, y - hn * h); c.lineTo(x + w, y - hn * h); c.stroke(); }   // the courses of stone
  g = c.createLinearGradient(0, y - h, 0, y); g.addColorStop(0, 'rgba(255,200,140,0)'); g.addColorStop(1, 'rgba(255,214,170,.55)'); c.fillStyle = g; c.fillRect(x - 200, y - h, 400, h);   // the morning haze at its foot
  c.restore();
  const ay = y - .93 * h, aw = hw(.93) * W0;   // amalaka (the ribbed crown disc), kalasa, wheel, flag
  c.fillStyle = '#a47444'; c.beginPath(); c.ellipse(x, ay - 6, aw + 18, 24, 0, 0, 7); c.fill(); c.strokeStyle = 'rgba(60,34,16,.45)'; c.lineWidth = 2; for (let k = -6; k <= 6; k++) { c.beginPath(); c.moveTo(x + k * (aw + 12) / 6.4, ay - 28); c.lineTo(x + k * (aw + 18) / 6.4, ay + 14); c.stroke(); }
  c.fillStyle = '#b88850'; c.beginPath(); c.ellipse(x, ay - 40, 40, 20, 0, 0, 7); c.fill(); c.fillStyle = '#d4a460'; c.beginPath(); c.moveTo(x - 14, ay - 52); c.quadraticCurveTo(x - 20, ay - 84, x, ay - 100); c.quadraticCurveTo(x + 20, ay - 84, x + 14, ay - 52); c.fill();
  c.strokeStyle = '#8a5a28'; c.lineWidth = 6; c.beginPath(); c.moveTo(x, ay - 100); c.lineTo(x, ay - 130); c.stroke();
  c.save(); c.translate(x, ay - 156); c.strokeStyle = '#b8862c'; c.lineWidth = 5; c.beginPath(); c.arc(0, 0, 30, 0, 7); c.stroke(); c.lineWidth = 3; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(0, 0); c.lineTo(Math.cos(k * .785) * 30, Math.sin(k * .785) * 30); c.stroke(); } c.restore();   // the Nilachakra
  const fx = x + 8, fy = ay - 196, wv = Math.sin(t * 2.2);   // the flag, red and gold, streaming
  c.strokeStyle = '#6a4220'; c.lineWidth = 3; c.beginPath(); c.moveTo(x, ay - 126); c.lineTo(x, fy - 30); c.stroke();
  c.fillStyle = '#d02a1c'; c.beginPath(); c.moveTo(x + 2, fy - 28); for (let i = 0; i <= 12; i++) c.lineTo(x + 2 + i * 12, fy - 28 + Math.sin(i * .7 - t * 3) * 7 * (i / 12) + i * .5); for (let i = 12; i >= 0; i--) c.lineTo(x + 2 + i * 12, fy + 8 + Math.sin(i * .7 - t * 3) * 7 * (i / 12) + i * .9); c.closePath(); c.fill();
  c.fillStyle = '#f2c040'; c.fillRect(x + 4, fy - 12, 70, 6);
}
function pidha(c, x, y, w, h, tiers, col1, col2) {   // a stepped pyramid roof (jagamohana, natamandira…)
  c.save(); let g = c.createLinearGradient(x - w / 2, 0, x + w / 2, 0); g.addColorStop(0, col1); g.addColorStop(1, col2); c.fillStyle = g; c.fillRect(x - w / 2, y - h * .3, w, h * .3);
  for (let k = 0; k < tiers; k++) { const u = k / tiers, ww = w * (1 - u * .62), th = h * .7 / tiers; c.beginPath(); c.moveTo(x - ww / 2, y - h * .3 - k * th); c.lineTo(x - ww / 2 + 10, y - h * .3 - (k + .75) * th); c.lineTo(x + ww / 2 - 10, y - h * .3 - (k + .75) * th); c.lineTo(x + ww / 2, y - h * .3 - k * th); c.closePath(); c.fill(); c.strokeStyle = 'rgba(50,28,12,.35)'; c.lineWidth = 2; c.stroke(); }
  const ty = y - h; c.fillStyle = '#a87848'; c.beginPath(); c.ellipse(x, ty + 8, 22, 9, 0, 0, 7); c.fill(); c.fillStyle = '#c89c58'; c.beginPath(); c.moveTo(x - 6, ty); c.lineTo(x, ty - 30); c.lineTo(x + 6, ty); c.fill();
  c.restore();
}
export function puriVista(c, t, o = {}) {
  paper(); const { hazeA = 1, car = 0, push = 0, carriers = true } = o;
  c.save(); const Z = Math.exp(Math.log(1.7) * push), fx = 760, fy = 1300; c.translate(fx, fy); c.scale(Z, Z); c.translate(-fx, -fy);
  // sky: gold at the top, rose-orange where the sun is
  let g = c.createLinearGradient(0, -400, 0, HOR); g.addColorStop(0, '#f0cf98'); g.addColorStop(.45, '#f6c48a'); g.addColorStop(.8, '#f4a468'); g.addColorStop(1, '#f6bf84'); c.fillStyle = g; c.fillRect(-600, -1000, 2400, HOR + 1000);
  soft(c, 16, () => { c.fillStyle = 'rgba(244,138,96,.35)'; for (let k = 0; k < 6; k++) { c.beginPath(); c.ellipse(200 + k * 190, 520 + (k % 3) * 160, 300, 18 + 8 * (k % 2), 0, 0, 7); c.fill(); } c.fillStyle = 'rgba(255,240,200,.45)'; for (let k = 0; k < 4; k++) { c.beginPath(); c.ellipse(120 + k * 280, 760 + (k % 2) * 120, 240, 14, 0, 0, 7); c.fill(); } });
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(240, HOR - 30, 0, 240, HOR - 30, 700); g.addColorStop(0, 'rgba(255,236,170,.9)'); g.addColorStop(.25, 'rgba(255,196,120,.38)'); g.addColorStop(1, 'rgba(255,170,100,0)'); c.fillStyle = g; c.fillRect(-500, 0, 1800, 1500); c.restore();
  c.fillStyle = 'rgba(255,248,214,.95)'; c.beginPath(); c.arc(240, HOR - 40, 54, 0, 7); c.fill();
  // distant palms, the town in haze
  soft(c, 3, () => { for (let k = 0; k < 20; k++) palm(c, -60 + k * 66 + hh(k) * 30, HOR - 20, 120 + 70 * hh(k * 3), 'rgba(140,100,70,.55)', (hh(k * 7) - .5) * 40); });
  c.fillStyle = 'rgba(214,160,116,.75)'; c.fillRect(-200, HOR - 26, 1700, 40);
  // Srimandir
  soft(c, 1.2, () => { vimana(c, 700, HOR + 6, 740, t, 1); pidha(c, 440, HOR + 6, 260, 270, 4, '#c89a66', '#9a6c44'); pidha(c, 230, HOR + 6, 220, 200, 3, '#c49462', '#966846'); pidha(c, 40, HOR + 6, 190, 150, 3, '#c09060', '#946644'); });
  // the boundary wall with its crenellations, and the Singhadwara
  g = c.createLinearGradient(0, HOR - 90, 0, HOR + 30); g.addColorStop(0, '#b0825a'); g.addColorStop(1, '#8a5e3c'); c.fillStyle = g; c.fillRect(-300, HOR - 80, 1700, 110);
  c.fillStyle = '#b8895e'; for (let x = -300; x < 1400; x += 30) { c.beginPath(); c.moveTo(x, HOR - 80); c.lineTo(x + 13, HOR - 106); c.lineTo(x + 26, HOR - 80); c.fill(); }
  c.fillStyle = 'rgba(50,26,10,.25)'; c.fillRect(-300, HOR - 80, 1700, 6);
  const gx = GATE.x, gw = GATE.w; g = c.createLinearGradient(gx - gw / 2, 0, gx + gw / 2, 0); g.addColorStop(0, '#c4966a'); g.addColorStop(1, '#8a5e3c'); c.fillStyle = g; c.fillRect(gx - gw / 2, HOR - 270, gw, 300);
  pidha(c, gx, HOR - 230, gw + 40, 150, 3, '#c4966a', '#8a5e3c');
  c.fillStyle = '#2a1408'; c.beginPath(); c.moveTo(gx - 62, HOR + 30); c.lineTo(gx - 62, HOR - 120); c.quadraticCurveTo(gx, HOR - 178, gx + 62, HOR - 120); c.lineTo(gx + 62, HOR + 30); c.fill();   // the gateway
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(gx, HOR - 40, 0, gx, HOR - 40, 140); g.addColorStop(0, 'rgba(255,190,100,.6)'); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(gx - 140, HOR - 200, 280, 260); c.restore();
  for (const sx of [-1, 1]) { c.fillStyle = '#d0a070'; c.beginPath(); c.roundRect(gx + sx * 98 - 22, HOR - 90, 44, 110, 10); c.fill(); c.fillStyle = '#e8c490'; c.beginPath(); c.arc(gx + sx * 98, HOR - 100, 17, 0, 7); c.fill(); }   // the lions
  // the avenue: warm sand, dust in the low light, the steps of Baisi Pahacha
  g = c.createLinearGradient(0, HOR + 30, 0, 1920); g.addColorStop(0, '#e4bd84'); g.addColorStop(.38, '#b88a58'); g.addColorStop(.62, '#6a4426'); g.addColorStop(1, '#241408'); c.fillStyle = g; c.fillRect(-600, HOR + 30, 2400, 1500);
  c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = .3; for (let x = -600; x < 1800; x += 540) for (let y = HOR + 30; y < 2100; y += 540) c.drawImage(PAPER, x, y); c.restore();
  for (let k = 0; k < 6; k++) { c.fillStyle = `rgba(${200 - k * 14},${150 - k * 12},${96 - k * 8},1)`; c.fillRect(gx - 150 - k * 14, HOR + 30 + k * 18, 300 + k * 28, 18); c.fillStyle = 'rgba(255,230,180,.3)'; c.fillRect(gx - 150 - k * 14, HOR + 30 + k * 18, 300 + k * 28, 3); }
  // the procession of bhara-bearers, walking toward the gate: each a man with a shoulder pole, nearest at the lower left
  if (carriers) {
    const C = [[-30, HOR + 345, .62, 3.6, '#efe6d0'], [250, HOR + 268, .5, 1.2, '#f0d890'], [500, HOR + 205, .41, 5.4, '#efe6d0'], [690, HOR + 150, .34, .3, '#f2dca0']];
    for (let i = C.length - 1; i >= 0; i--) { const [x, y, s, ph, ku] = C[i], adv = 70 * car * (1 + (3 - i) * .1);
      c.fillStyle = 'rgba(60,30,10,.28)'; c.beginPath(); c.ellipse(x + adv + 40 * s, y + 4, 150 * s, 18 * s, 0, 0, 7); c.fill();
      manWalking(c, x + adv, y, s, { ph: ph + car * 14, load: 1, kurta: ku, kurtaD: '#b8a47a', drop: 210, items: { front: { sari: 1, fruit: 1 }, back: { fruit: 1, sari: i % 2 } }, rimCol: '255,214,150', rim: .8, shade: .35, step: .9 }); }
  }
  // roofs and palms in the foreground, framing
  c.restore();
  c.save(); c.globalAlpha = .1 * hazeA; c.globalCompositeOperation = 'multiply'; for (let x = 0; x < W; x += 540) for (let y = 0; y < H; y += 540) c.drawImage(PAPER, x, y); c.restore();
}
