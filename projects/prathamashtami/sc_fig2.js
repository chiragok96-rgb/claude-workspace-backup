// New people for Prathamashtami, in the same profile / rim-lit / painted look as sc_fig.js (facing +x, feet at 0,0):
// the eldest as a boy, the eldest as a man carrying the bhara pole, the maternal uncle, and Aai (grandmother).
import { figure, ik, limb, arm, setLook, setHair, motherHead } from './sc_fig.js';
import { lerp, clamp, ss, seg, hh } from './common.js';
const SK = '#a8694a', SKD = '#7a4630', HR = '#16100c';

function foot(f, x, y, col, anklet = false) {
  f.fillStyle = col; f.beginPath(); f.moveTo(x - 14, y); f.quadraticCurveTo(x - 17, y - 10, x - 8, y - 22); f.lineTo(x + 6, y - 22); f.quadraticCurveTo(x + 22, y - 13, x + 34, y - 5); f.quadraticCurveTo(x + 39, y - 1, x + 33, y); f.closePath(); f.fill();
  f.strokeStyle = 'rgba(40,16,8,.35)'; f.lineWidth = 1.2; for (let k = 0; k < 3; k++) { f.beginPath(); f.moveTo(x + 26 + k * 2.5, y - 5 + k); f.lineTo(x + 33 + k * 1.5, y - 1); f.stroke(); }
  if (anklet) { f.strokeStyle = '#ece6d6'; f.lineWidth = 3.4; f.beginPath(); f.ellipse(x - 1, y - 26, 10, 3.6, 0, 0, 7); f.stroke(); f.fillStyle = '#fff'; for (let k = 0; k < 5; k++) { f.beginPath(); f.arc(x - 9 + k * 4.6, y - 22.5 + (k % 2) * 1.2, 2, 0, 7); f.fill(); } }
}

// the face, in a man's proportions, from the same profile as the mother's but with a firmer jaw
function faceBase(c, skin, skinD, man) {
  c.fillStyle = skin; c.beginPath(); c.moveTo(30, -26); c.quadraticCurveTo(36, -18, 36, -8); c.quadraticCurveTo(38, 2, 40, 8); c.quadraticCurveTo(39, 13, 38, 16); c.quadraticCurveTo(44, 26, 48.5, 34); c.quadraticCurveTo(47, 39, 40.5, 40);
  c.quadraticCurveTo(42, 43, 42, 45); c.quadraticCurveTo(45, 47, 44, 50); c.quadraticCurveTo(41, 53, 40, 54); c.quadraticCurveTo(43, 56, 42, 59); c.quadraticCurveTo(39, 62, 38, 64); c.quadraticCurveTo(41, 68, 40, 74);
  c.quadraticCurveTo(36, 82, 26, 82); c.quadraticCurveTo(19, 84, 18, 92); c.lineTo(22, 130); c.lineTo(-24, 130); c.quadraticCurveTo(-18, 90, -16, 72); c.quadraticCurveTo(-40, 40, -36, 10); c.quadraticCurveTo(-34, -36, 0, -44); c.quadraticCurveTo(20, -42, 30, -26); c.fill();
  if (man) { c.beginPath(); c.moveTo(22, 52); c.quadraticCurveTo(42, 64, 40, 80); c.quadraticCurveTo(32, 95, 8, 93); c.lineTo(-14, 86); c.lineTo(-14, 48); c.closePath(); c.fill();   // the jaw
    c.beginPath(); c.moveTo(-28, 72); c.lineTo(24, 78); c.lineTo(34, 132); c.lineTo(-36, 132); c.closePath(); c.fill(); }   // the neck, thicker
  c.fillStyle = man ? 'rgba(60,26,16,.16)' : 'rgba(60,26,16,.42)'; c.beginPath(); c.moveTo(18, 30); c.quadraticCurveTo(30, 54, 26, 84); c.lineTo(8, 86); c.quadraticCurveTo(12, 54, 16, 30); c.fill();   // the hollow of the cheek
}
export function manHead(c, o = {}) {
  const { skin = SK, skinD = SKD, grey = 0, cloth = false, eye = 'down', smile = 0 } = o, hair = grey ? '#6e665c' : HR;
  faceBase(c, skin, skinD, true);
  c.fillStyle = 'rgba(30,14,8,.10)'; c.beginPath(); c.moveTo(14, 50); c.quadraticCurveTo(38, 62, 40, 82); c.quadraticCurveTo(30, 94, 6, 92); c.lineTo(-12, 84); c.lineTo(-12, 56); c.closePath(); c.fill();   // a day's stubble
  c.fillStyle = skinD; c.beginPath(); c.ellipse(-5, 18, 8, 13, .1, 0, 7); c.fill(); c.strokeStyle = 'rgba(40,16,8,.5)'; c.lineWidth = 1.6; c.beginPath(); c.arc(-4, 18, 4.4, -1.3, 1.9); c.stroke();   // the ear
  c.fillStyle = 'rgba(120,36,28,.85)'; c.beginPath(); c.moveTo(44, 50); c.quadraticCurveTo(41, 53, 40, 54); c.quadraticCurveTo(43, 56, 42, 59); c.quadraticCurveTo(38, 56, 36, 54); c.quadraticCurveTo(37, 51, 44, 50); c.fill();   // lips
  c.fillStyle = hair; c.beginPath(); c.moveTo(46, 41); c.quadraticCurveTo(40, 49, 28, 49); c.quadraticCurveTo(34, 41, 46, 41); c.fill();   // the moustache
  c.strokeStyle = hair; c.lineCap = 'round'; c.lineWidth = 2.8; c.beginPath(); c.moveTo(21, 2); c.quadraticCurveTo(31, -3, 39, 2); c.stroke();   // brow
  c.lineWidth = 1.9; c.beginPath(); if (eye === 'down') { c.moveTo(27, 13); c.quadraticCurveTo(32, 16, 38, 13); } else { c.moveTo(27, 11); c.quadraticCurveTo(32, 8, 38, 11); } c.stroke();
  if (eye !== 'down') { c.fillStyle = '#f2e8d8'; c.beginPath(); c.ellipse(33, 12.4, 4.4, 2.6, 0, 0, 7); c.fill(); c.fillStyle = hair; c.beginPath(); c.arc(34.6, 12.4, 2.5, 0, 7); c.fill(); }
  if (grey) { c.strokeStyle = 'rgba(40,16,8,.3)'; c.lineWidth = 1.4; c.beginPath(); c.moveTo(34, 22); c.quadraticCurveTo(26, 30, 24, 40); c.stroke(); c.beginPath(); c.moveTo(20, 8); c.quadraticCurveTo(26, 12, 28, 18); c.stroke(); }   // age lines
  if (cloth) {   // a cotton gamchha wound round the head, the knot at the nape
    c.fillStyle = '#efe6d2'; c.beginPath(); c.moveTo(34, -22); c.quadraticCurveTo(24, -62, -18, -56); c.quadraticCurveTo(-58, -42, -52, 8); c.quadraticCurveTo(-50, 22, -38, 20); c.quadraticCurveTo(-30, -2, -6, -12); c.quadraticCurveTo(18, -18, 34, -22); c.fill();
    c.strokeStyle = 'rgba(120,80,40,.35)'; c.lineWidth = 2; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(30 - k * 12, -24 - k * 3); c.quadraticCurveTo(14 - k * 14, -50 + k * 6, -30 - k * 6, -46 + k * 12); c.stroke(); }
    c.fillStyle = '#c8281c'; c.fillRect(-52, -2, 18, 4); c.fillStyle = '#efe6d2'; c.beginPath(); c.moveTo(-50, 8); c.quadraticCurveTo(-72, 18, -66, 44); c.lineTo(-54, 40); c.quadraticCurveTo(-56, 24, -42, 14); c.fill();
  } else {
    c.fillStyle = hair; c.beginPath(); c.moveTo(34, -22); c.quadraticCurveTo(26, -52, -4, -52); c.quadraticCurveTo(-44, -44, -42, 4); c.quadraticCurveTo(-42, 24, -32, 34); c.lineTo(-18, 26); c.quadraticCurveTo(-16, 4, -6, -10); c.quadraticCurveTo(10, -18, 22, -12); c.quadraticCurveTo(28, -18, 34, -22); c.fill();
        c.strokeStyle = 'rgba(255,230,190,.22)'; c.lineWidth = 2; c.beginPath(); c.moveTo(24, -36); c.quadraticCurveTo(0, -50, -26, -38); c.stroke();
  }
  if (smile) { c.strokeStyle = 'rgba(60,20,12,.6)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(34, 60); c.quadraticCurveTo(38, 56, 41, 55); c.stroke(); }
}

// —— the bhara: a bamboo shoulder pole with a round bamboo basket at each end ——
export function basket(f, cx, cy, o = {}) {
  const { sari = 0, books = 0, wish = -1, a = 1, fruit = 0, cloth = 0, drop = 150, lamp = 0 } = o;
  f.save(); f.translate(cx, cy);
  if (lamp > 0) { f.save(); f.globalAlpha *= lamp; f.strokeStyle = '#7a5a20'; f.lineWidth = 2.4; for (const sx of [-1, 1]) { f.beginPath(); f.moveTo(0, -drop); f.lineTo(sx * 46, 6); f.stroke(); }
    let g = f.createLinearGradient(-60, 0, 60, 0); g.addColorStop(0, '#8a6018'); g.addColorStop(.5, '#f6d070'); g.addColorStop(1, '#a87a22'); f.fillStyle = g; f.beginPath(); f.moveTo(-58, 0); f.quadraticCurveTo(-52, 34, 0, 40); f.quadraticCurveTo(52, 34, 58, 0); f.quadraticCurveTo(0, 14, -58, 0); f.fill(); f.beginPath(); f.ellipse(0, 0, 58, 14, 0, 0, 7); f.fillStyle = '#c89830'; f.fill(); f.fillStyle = '#3a1a08'; f.beginPath(); f.ellipse(0, 1, 44, 9, 0, 0, 7); f.fill();
    f.save(); f.globalCompositeOperation = 'lighter'; g = f.createRadialGradient(0, -34, 0, 0, -34, 240); g.addColorStop(0, 'rgba(255,208,120,.7)'); g.addColorStop(.35, 'rgba(255,176,80,.25)'); g.addColorStop(1, 'rgba(255,150,60,0)'); f.fillStyle = g; f.fillRect(-260, -280, 520, 520); f.restore();
    f.fillStyle = 'rgba(255,244,200,.98)'; f.beginPath(); f.moveTo(0, -78 * lamp); f.quadraticCurveTo(20, -36, 0, -4); f.quadraticCurveTo(-20, -36, 0, -78 * lamp); f.fill(); f.fillStyle = 'rgba(255,170,60,.9)'; f.beginPath(); f.moveTo(0, -54 * lamp); f.quadraticCurveTo(10, -30, 0, -8); f.quadraticCurveTo(-10, -30, 0, -54 * lamp); f.fill(); f.restore(); f.globalAlpha *= (1 - lamp); if (lamp >= .99) { f.restore(); return; } }
  f.strokeStyle = '#5a3a18'; f.lineWidth = 2.4; if (o.ropes !== false) for (const sx of [-1, 1]) { f.beginPath(); f.moveTo(0, -drop); f.lineTo(sx * 64, -2); f.stroke(); }   // ropes (to the pole end, which sits 150 above)
  f.fillStyle = '#2a160a'; f.beginPath(); f.ellipse(0, 0, 70, 19, 0, 0, 7); f.fill();   // inside the basket
  if (sari > 0) { f.save(); f.translate(0, -12 - 12 * sari); f.globalAlpha *= clamp(sari * 3); const g = f.createLinearGradient(-52, 0, 52, 0); g.addColorStop(0, '#8a1a12'); g.addColorStop(1, '#c8281c'); f.fillStyle = g; f.beginPath(); f.roundRect(-54, -18, 108, 38, 8); f.fill();
    f.fillStyle = '#e2b04a'; f.fillRect(-54, -8, 108, 6); f.fillStyle = '#7a1210'; f.fillRect(-54, -2, 108, 2.4); f.strokeStyle = 'rgba(40,6,4,.35)'; f.lineWidth = 1.4; for (let k = -2; k <= 2; k++) { f.beginPath(); f.moveTo(k * 20, -16); f.lineTo(k * 20 + 3, 18); f.stroke(); } f.restore(); }
  if (fruit > 0) { for (let k = 0; k < 7; k++) { const px = -50 + k * 17 + (hh(k) - .5) * 8, py = -10 - 8 * Math.sin(k * 1.3) - 10 * fruit; f.fillStyle = k % 3 === 0 ? '#e0a020' : k % 3 === 1 ? '#c8461c' : '#6a9a3a'; f.beginPath(); f.arc(px, py, 14, 0, 7); f.fill(); f.fillStyle = 'rgba(255,240,200,.35)'; f.beginPath(); f.arc(px - 4, py - 5, 4, 0, 7); f.fill(); } }
  if (books > 0) { f.save(); f.globalAlpha *= clamp(books * 3); f.translate(-8, -20 - 8 * books);
    f.fillStyle = '#f0e4c4'; f.fillRect(-46, -2, 92, 22); f.fillStyle = '#4a2a18'; f.fillRect(-46, 16, 92, 8); f.fillStyle = '#d8c8a0'; f.fillRect(-40, 4, 80, 2);   // two copies
    f.save(); f.rotate(-.16); f.translate(30, -40); f.fillStyle = '#7a5230'; f.fillRect(-30, -4, 60, 86); f.fillStyle = '#26221e'; f.fillRect(-25, 1, 50, 76);   // the slate
    f.fillStyle = 'rgba(250,246,236,.95)'; f.font = '700 40px "OdiaSerif"'; f.textAlign = 'center'; f.textBaseline = 'middle'; f.fillText('ଅ', 0, 28); f.font = '600 22px "OdiaSerif"'; f.fillText('ଆ ଇ', 0, 62); f.restore(); f.restore(); }
  if (wish >= 0) { f.save(); f.translate(0, -16);   // his own wish: a small brass lamp; wish=1 → covered with cloth, its glow leaking through
    const cov = clamp(wish);
    f.fillStyle = '#d8a838'; f.beginPath(); f.ellipse(0, 4, 30, 11, 0, 0, 7); f.fill(); f.fillStyle = '#8a6018'; f.beginPath(); f.ellipse(0, 1, 22, 6.5, 0, 0, 7); f.fill();
    f.save(); f.globalCompositeOperation = 'lighter'; const gl = f.createRadialGradient(0, -14, 0, 0, -14, 90); gl.addColorStop(0, `rgba(255,200,110,${.55 - .25 * cov})`); gl.addColorStop(1, 'rgba(255,170,80,0)'); f.fillStyle = gl; f.fillRect(-90, -110, 180, 180); f.restore();
    if (cov < .98) { f.fillStyle = `rgba(255,236,170,${1 - cov})`; f.beginPath(); f.moveTo(0, -42); f.quadraticCurveTo(10, -22, 0, -4); f.quadraticCurveTo(-10, -22, 0, -42); f.fill(); }
    if (cov > 0) { f.globalAlpha *= cov; f.fillStyle = '#c8841c'; f.beginPath(); f.moveTo(-62, 10); f.quadraticCurveTo(-52, -40, -8, -52); f.quadraticCurveTo(30, -50, 54, -14); f.quadraticCurveTo(66, 4, 70, 12); f.quadraticCurveTo(0, 22, -62, 10); f.fill();
      f.strokeStyle = 'rgba(80,40,10,.45)'; f.lineWidth = 2; for (let k = 0; k < 4; k++) { f.beginPath(); f.moveTo(-40 + k * 26, -40 + Math.abs(k - 1.5) * 8); f.quadraticCurveTo(-34 + k * 26, -10, -44 + k * 28, 14); f.stroke(); } }
    f.restore(); }
  // the basket's body: woven bamboo
  f.save(); const B = new Path2D(); B.moveTo(-72, 0); B.bezierCurveTo(-72, 30, -56, 64, -42, 78); B.quadraticCurveTo(0, 92, 42, 78); B.bezierCurveTo(56, 64, 72, 30, 72, 0); B.quadraticCurveTo(0, 22, -72, 0);
  const g = f.createLinearGradient(-72, 0, 72, 0); g.addColorStop(0, '#6e4a22'); g.addColorStop(.5, '#b98a48'); g.addColorStop(1, '#8a6030'); f.fillStyle = g; f.fill(B); f.clip(B);
  f.strokeStyle = 'rgba(40,22,8,.45)'; f.lineWidth = 2; for (let k = -6; k <= 6; k++) { f.beginPath(); f.moveTo(k * 11, 6); f.lineTo(k * 8, 90); f.stroke(); } for (let r = 0; r < 6; r++) { f.beginPath(); f.moveTo(-76, 8 + r * 14); f.quadraticCurveTo(0, 22 + r * 14, 76, 8 + r * 14); f.stroke(); }
  f.restore(); f.strokeStyle = '#4a2e12'; f.lineWidth = 6; f.beginPath(); f.ellipse(0, 0, 71, 19, 0, .02, Math.PI - .02); f.stroke(); f.strokeStyle = 'rgba(255,224,160,.35)'; f.lineWidth = 2; f.beginPath(); f.ellipse(0, -1, 70, 18, 0, Math.PI * 1.1, Math.PI * 1.9); f.stroke();
  f.restore();
}
export function pole(f, o = {}) {
  const { px = 0, py = -482, load = 1, back = {}, front = {}, len = 1, glowEnds = 0, words = 0, drop = 150 } = o, bx = px - 262 * len, fx = px + 300 * len, by = py + 30 * load, fy = py + 44 * load;
  const P = u => { const v = 1 - u; return [v * v * bx + 2 * v * u * (px + 18) + u * u * fx, v * v * by + 2 * v * u * (py - 22 + 8 * load) + u * u * fy]; };
  f.lineCap = 'round'; const pts = []; for (let i = 0; i <= 24; i++) pts.push(P(i / 24));
  f.strokeStyle = 'rgba(30,16,6,.5)'; f.lineWidth = 15; f.beginPath(); pts.forEach(([x, y], i) => i ? f.lineTo(x, y + 4) : f.moveTo(x, y + 4)); f.stroke();
  f.strokeStyle = '#a2802c'; f.lineWidth = 12; f.beginPath(); pts.forEach(([x, y], i) => i ? f.lineTo(x, y) : f.moveTo(x, y)); f.stroke();
  f.strokeStyle = '#d8b660'; f.lineWidth = 3.4; f.beginPath(); pts.forEach(([x, y], i) => i ? f.lineTo(x, y - 3) : f.moveTo(x, y - 3)); f.stroke();
  f.strokeStyle = '#5e4414'; f.lineWidth = 2.6; for (const u of [.08, .24, .42, .62, .8, .95]) { const [x, y] = P(u); f.beginPath(); f.moveTo(x, y - 8); f.lineTo(x, y + 8); f.stroke(); }   // the nodes of the bamboo
  f.strokeStyle = '#3a2410'; f.lineWidth = 5; for (const [x, y] of [P(0), P(1)]) { f.beginPath(); f.moveTo(x, y - 7); f.lineTo(x, y + 9); f.stroke(); }
  const E0 = P(0), E1 = P(1);
  f.save(); f.translate(E0[0], E0[1]); f.translate(-E0[0], -E0[1] + 0);
  basket(f, E0[0], E0[1] + drop, { drop, ...back }); basket(f, E1[0], E1[1] + drop, { drop, ...front }); f.restore();
  return { back: [E0[0], E0[1] + drop], front: [E1[0], E1[1] + drop], P };
}

// —— the eldest as a man (or the uncle): walking, head bowed under the pole ——
export function manWalking(c, x, y, s, o = {}) {
  const { ph = 0, kurta = '#efe6d0', kurtaD = '#c4b48e', load = 1, bow = .2, cloth = false, grey = 0, skin = SK, skinD = SKD, items = {}, hands = null, hasPole = true, step = 1 } = o;
  setLook({ skin, skinD }); setHair(grey ? '#6e665c' : HR);
  figure(c, x, y, s, f => {
    const H0 = [-2, -296], stride = 44 * step, lift = 22 * step;
    const fa = [10 + stride * Math.sin(ph), -lift * Math.max(0, Math.cos(ph))], fb = [10 - stride * Math.sin(ph), -lift * Math.max(0, -Math.cos(ph))];
    const kA = ik(H0[0] + 8, H0[1], fa[0] - 8, fa[1] - 22, 150, 150, -1), kB = ik(H0[0] - 8, H0[1], fb[0] - 8, fb[1] - 22, 150, 150, -1);
    // far leg, then near leg (bare calves; the dhoti falls over the knees)
    limb(f, [[H0[0] - 8, H0[1]], kB, [fb[0] - 8, fb[1] - 22]], 46, 28, skinD); foot(f, fb[0], fb[1], skinD, false);
    limb(f, [[H0[0] + 8, H0[1]], kA, [fa[0] - 8, fa[1] - 22]], 48, 30, skin); foot(f, fa[0], fa[1], skin, false);
    const kx = Math.max(kA[0], kB[0]), kb = Math.min(kA[0], kB[0]), hem = Math.max(kA[1], kB[1]) + 44;
    const D = new Path2D(); D.moveTo(-52, -312); D.lineTo(54, -312); D.bezierCurveTo(60, -250, kx + 36, hem - 90, kx + 30, hem); D.lineTo(kb - 30, hem + 4); D.bezierCurveTo(kb - 36, hem - 90, -62, -250, -52, -312); D.closePath();
    f.fillStyle = '#f2ead8'; f.fill(D); f.save(); f.clip(D); const dg = f.createLinearGradient(-60, 0, 70, 0); dg.addColorStop(0, 'rgba(120,90,60,.5)'); dg.addColorStop(.6, 'rgba(120,90,60,.08)'); dg.addColorStop(1, 'rgba(255,255,255,0)'); f.fillStyle = dg; f.fillRect(-120, -330, 260, 400);
    f.strokeStyle = 'rgba(110,84,56,.4)'; f.lineWidth = 2.4; for (let k = 0; k < 6; k++) { f.beginPath(); f.moveTo(-34 + k * 15, -304); f.quadraticCurveTo(-28 + k * 16, -200, (-40 + k * 20) + 6 * Math.sin(ph + k), hem); f.stroke(); }
    f.fillStyle = '#c8281c'; f.fillRect(-90, hem - 22, 220, 8); f.fillStyle = '#d8a838'; f.fillRect(-90, hem - 14, 220, 5); f.restore();
    // kurta
    const T = new Path2D(); T.moveTo(-24, -476); T.bezierCurveTo(8, -490, 42, -470, 48, -428); T.bezierCurveTo(52, -388, 48, -350, 52, -318); T.lineTo(58, -214); T.lineTo(-62, -214); T.bezierCurveTo(-56, -270, -56, -340, -52, -404); T.bezierCurveTo(-50, -450, -40, -470, -24, -476); T.closePath();
    const kg = f.createLinearGradient(-60, 0, 56, 0); kg.addColorStop(0, kurtaD); kg.addColorStop(.7, kurta); kg.addColorStop(1, kurta); f.fillStyle = kg; f.fill(T);
    f.save(); f.clip(T); f.strokeStyle = 'rgba(110,90,56,.35)'; f.lineWidth = 2.4; for (let k = 0; k < 5; k++) { f.beginPath(); f.moveTo(-40 + k * 20, -330); f.quadraticCurveTo(-36 + k * 21, -270, -46 + k * 24, -216); f.stroke(); } f.strokeStyle = 'rgba(110,90,56,.5)'; f.lineWidth = 2; f.beginPath(); f.moveTo(22, -470); f.lineTo(30, -330); f.stroke(); f.restore();
    // the far arm (behind), and the neck, head
    const SH = [4, -452]; if (hasPole) arm(f, [SH[0] - 6, SH[1] + 4], ik(SH[0] - 6, SH[1] + 4, -14, -472, 110, 100, 1), [-14, -472], 28, 21, skinD, false, kurtaD);
    f.save(); f.translate(28, -596); f.rotate(bow); manHead(f, { skin, skinD, grey, cloth, eye: 'down' }); f.restore();
    f.fillStyle = kurta; f.beginPath(); f.moveTo(-30, -468); f.quadraticCurveTo(10, -486, 44, -462); f.lineTo(40, -446); f.quadraticCurveTo(10, -470, -28, -452); f.fill();   // the collar band
    // the pole on his near shoulder, a folded gamchha beneath it
    if (hasPole) {
      const PL = pole(f, { px: 0, py: -484, load, drop: o.drop || 150, back: items.back || {}, front: items.front || {} });
      f.fillStyle = '#f0e6d2'; f.beginPath(); f.moveTo(-34, -470); f.quadraticCurveTo(0, -498, 40, -466); f.lineTo(34, -454); f.quadraticCurveTo(0, -478, -30, -452); f.fill(); f.fillStyle = '#c8281c'; f.fillRect(-20, -476, 44, 4);
      const hd = hands || [150, -482 + 20 * load]; arm(f, SH, ik(SH[0], SH[1], hd[0], hd[1], 112, 104, 1), hd, 30, 22, skin, false, kurta);
    } else { const hd = hands || [40, -330]; arm(f, SH, ik(SH[0], SH[1], hd[0], hd[1], 112, 104, 1), hd, 30, 22, skin, false, kurta); }
  }, { shade: .5, rim: .9, ...o });
}

// —— the eldest as a boy, in the new Prathamashtami kurta ——
function boyHead(c, o = {}) {
  const { eye = 'down', smile = .6 } = o;
  c.fillStyle = SK; c.beginPath(); c.moveTo(24, -30); c.quadraticCurveTo(34, -18, 34, -4); c.quadraticCurveTo(34, 2, 33, 4); c.quadraticCurveTo(40, 12, 41, 16); c.quadraticCurveTo(39, 19, 34, 19); c.quadraticCurveTo(37, 22, 36, 25);
  c.quadraticCurveTo(34, 27, 34, 28); c.quadraticCurveTo(36, 30, 34, 33); c.quadraticCurveTo(33, 40, 26, 43); c.quadraticCurveTo(18, 46, 12, 46); c.lineTo(12, 80); c.lineTo(-16, 80); c.lineTo(-16, 46); c.quadraticCurveTo(-40, 30, -38, 0); c.quadraticCurveTo(-34, -40, 0, -42); c.quadraticCurveTo(16, -40, 24, -30); c.fill();
  c.fillStyle = 'rgba(200,90,70,.32)'; c.beginPath(); c.ellipse(16, 22, 10, 7, 0, 0, 7); c.fill();
  c.fillStyle = SKD; c.beginPath(); c.ellipse(-8, 12, 7, 11, .1, 0, 7); c.fill(); c.strokeStyle = 'rgba(40,16,8,.45)'; c.lineWidth = 1.4; c.beginPath(); c.arc(-7, 12, 3.6, -1.3, 1.9); c.stroke();
  c.strokeStyle = 'rgba(110,40,30,.8)'; c.lineWidth = 2; c.beginPath(); c.moveTo(31, 28); c.quadraticCurveTo(34 + smile * 2, 27 - smile * 2.5, 36, 25 - smile * 3); c.stroke();
  c.strokeStyle = HR; c.lineCap = 'round'; c.lineWidth = 2.2; c.beginPath(); c.moveTo(18, -4); c.quadraticCurveTo(26, -8, 33, -3); c.stroke(); c.lineWidth = 1.9; c.beginPath(); if (eye === 'down') { c.moveTo(21, 7); c.quadraticCurveTo(27, 12, 33, 8); } else { c.moveTo(21, 6); c.quadraticCurveTo(27, 2, 33, 6); } c.stroke();
  if (eye !== 'down') { c.fillStyle = '#f6efe2'; c.beginPath(); c.ellipse(27, 6.4, 4.6, 2.8, 0, 0, 7); c.fill(); c.fillStyle = '#1a0f0a'; c.beginPath(); c.arc(28.6, 6.4, 2.7, 0, 7); c.fill(); }
  c.fillStyle = HR; c.beginPath(); c.moveTo(28, -28); c.quadraticCurveTo(12, -48, -18, -43); c.quadraticCurveTo(-44, -30, -41, 2); c.quadraticCurveTo(-40, 20, -33, 30); c.lineTo(-18, 22); c.quadraticCurveTo(-16, 0, -6, -12); c.quadraticCurveTo(10, -22, 28, -28); c.fill();   // short cropped hair
  c.strokeStyle = 'rgba(255,230,190,.25)'; c.lineWidth = 2; c.beginPath(); c.moveTo(20, -36); c.quadraticCurveTo(-6, -46, -30, -30); c.stroke();
  c.fillStyle = '#d8281c'; c.beginPath(); c.ellipse(29, -7, 1.8, 3.2, 0, 0, 7); c.fill();   // a small red tilak
}
export function boyStanding(c, x, y, s, o = {}) {
  const { kurta = '#e2a42a', kurtaD = '#aa7210', tilt = .12, eye = 'down', smile = .7, hold = 1, t = 0 } = o;
  setLook({ skin: SK, skinD: SKD });
  figure(c, x, y, s, f => {
    limb(f, [[-14, -86], [-14, -18]], 22, 17, SKD); foot(f, -14, 0, SKD, true);
    limb(f, [[12, -86], [12, -18]], 24, 18, SK); foot(f, 12, 0, SK, true);
    const D = new Path2D(); D.moveTo(-42, -190); D.lineTo(46, -190); D.bezierCurveTo(52, -140, 56, -100, 54, -66); D.lineTo(-52, -60); D.bezierCurveTo(-52, -100, -50, -150, -42, -190); D.closePath();
    f.fillStyle = '#f2ead8'; f.fill(D); f.fillStyle = '#c8281c'; f.fillRect(-56, -80, 112, 8); f.fillStyle = '#d8a838'; f.fillRect(-56, -72, 112, 4);
    f.save(); f.translate(10, -350 + 2 * Math.sin(t * 1.4)); f.rotate(tilt); boyHead(f, { eye, smile }); f.restore();
    const T = new Path2D(); T.moveTo(-8, -324); T.bezierCurveTo(20, -330, 38, -304, 38, -268); T.bezierCurveTo(38, -236, 42, -196, 46, -150); T.lineTo(52, -102); T.lineTo(-54, -100); T.bezierCurveTo(-48, -160, -46, -240, -34, -292); T.bezierCurveTo(-28, -312, -18, -322, -8, -324); T.closePath();
    const kg = f.createLinearGradient(-50, 0, 50, 0); kg.addColorStop(0, kurtaD); kg.addColorStop(.7, kurta); kg.addColorStop(1, kurta); f.fillStyle = kg; f.fill(T);
    f.save(); f.clip(T); f.fillStyle = 'rgba(255,236,170,.22)'; for (let k = 0; k < 40; k++) { f.beginPath(); f.arc(-40 + hh(k) * 90, -310 + hh(k * 3) * 200, 2.2, 0, 7); f.fill(); }   // new, brocaded cloth
    f.fillStyle = '#b0241a'; f.fillRect(-60, -116, 120, 14); f.fillStyle = '#e8c060'; f.fillRect(-60, -116, 120, 4); f.fillStyle = '#e8c060'; f.fillRect(-60, -104, 120, 2.4);
    f.strokeStyle = 'rgba(80,50,10,.4)'; f.lineWidth = 2; f.beginPath(); f.moveTo(14, -322); f.lineTo(20, -124); f.stroke(); f.restore();
    const hd = [lerp(40, 46, hold), lerp(-228, -134, hold)]; arm(f, [2, -300], ik(2, -300, hd[0], hd[1], 78, 72, 1), hd, 22, 17, SK, false, kurta);
  }, { shade: .5, rim: 1, ...o });
}

// —— Aai: white sari with a thin red border, a little stooped, her hand reaching to the boy's head ——
export function aaiStanding(c, x, y, s, o = {}) {
  const { t = 0, reach = [96, -430], stoop = .06, sari = '#efe8d6', sariD = '#bdb090' } = o;
  setLook({ saree: sari, sareeD: sariD, border: '#b0241a', crown: false, skin: '#9a6044', skinD: '#6e4030' }); setHair('#c8c2b6');
  figure(c, x, y, s, f => {
    f.rotate(stoop);
    const B = new Path2D(); B.moveTo(20, -410); B.bezierCurveTo(50, -398, 62, -366, 54, -338); B.bezierCurveTo(46, -322, 42, -308, 44, -290); B.bezierCurveTo(50, -262, 54, -232, 54, -198); B.bezierCurveTo(58, -130, 64, -60, 74, 0);
    B.lineTo(-58, 0); B.bezierCurveTo(-58, -80, -64, -160, -68, -230); B.bezierCurveTo(-72, -296, -60, -360, -42, -398); B.bezierCurveTo(-32, -410, -24, -414, -18, -418); B.closePath();
    f.fillStyle = sari; f.fill(B); f.save(); f.clip(B); f.strokeStyle = 'rgba(110,96,70,.45)'; f.lineWidth = 3; for (let k = 0; k < 7; k++) { f.beginPath(); f.moveTo(20 + k * 3, -240); f.quadraticCurveTo(26 + k * 6, -120, 6 + k * 11, 0); f.stroke(); }
    f.fillStyle = '#b0241a'; f.fillRect(-80, -20, 180, 9); f.fillStyle = '#e2b04a'; f.fillRect(-80, -11, 180, 3); f.restore();
    const D = new Path2D(); D.moveTo(-58, -418); D.bezierCurveTo(-72, -370, -82, -310, -84, -240); D.bezierCurveTo(-86, -200, -84, -170, -80, -140); D.bezierCurveTo(-58, -150, -40, -164, -26, -178); D.bezierCurveTo(-16, -260, -8, -340, -6, -418); D.closePath();
    f.fillStyle = sari; f.fill(D); f.save(); f.clip(D); f.strokeStyle = 'rgba(110,96,70,.45)'; f.lineWidth = 3; for (let k = 0; k < 5; k++) { f.beginPath(); f.moveTo(-54 + k * 9, -410); f.bezierCurveTo(-62 + k * 10, -320, -66 + k * 11, -240, -70 + k * 12, -146); f.stroke(); } f.fillStyle = '#b0241a'; f.fillRect(-100, -150, 90, 7); f.restore();
    const el = ik(4, -382, reach[0], reach[1], 108, 100, 1);
    f.save(); f.translate(0, -520); motherHead(f, { eye: 'down' }); f.strokeStyle = 'rgba(40,16,8,.55)'; f.lineWidth = 1.6; for (const [a, b, c2, d] of [[20, 10, 28, 16], [24, 40, 34, 52], [18, 56, 28, 66]]) { f.beginPath(); f.moveTo(a, b); f.quadraticCurveTo((a + c2) / 2 + 3, (b + d) / 2, c2, d); f.stroke(); }
    f.fillStyle = '#c8c2b6'; f.beginPath(); f.moveTo(14, -36); f.quadraticCurveTo(34, -32, 36, -12); f.quadraticCurveTo(30, -22, 14, -26); f.fill(); f.restore();   // grey at the parting
    arm(f, [4, -382], el, reach, 25, 19, '#9a6044', false, sariD);
  }, { shade: .5, rim: .9, ...o });
}
