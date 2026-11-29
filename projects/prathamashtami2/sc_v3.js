// Prathamashtami v3, first half: A paper-cut (day) · B stained glass (Mahaprabhu) · C watercolour (night). The constant: the bhara pole.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import * as B from './body.js';
export const PROP = typeof location !== 'undefined' && new URLSearchParams(location.search).get('prop') === '1';   // proposal look (awaiting approval)
const DBG = typeof location !== 'undefined' ? new URLSearchParams(location.search).get('dbg') : '';
const DBGX = k => (DBG || '').split(',').includes(k);
let ctx; export function bindCtx(c) { ctx = c; }
const Q = new URLSearchParams(location.search);
export const P = f => { const p = new Path2D(); f(p); return p; };
export const ell = (p, x, y, rx, ry, r = 0) => { p.moveTo(x + rx * Math.cos(r), y + rx * Math.sin(r)); p.ellipse(x, y, rx, ry, r, 0, Math.PI * 2); };
const poly = (p, pts) => { p.moveTo(...pts[0]); for (const q of pts.slice(1)) p.lineTo(...q); p.closePath(); };
const ei = x => { x = clamp(x); return x * x * x; };

// ---------- textures ----------
export function noiseTex(n, sc, amp, seed) { const c = mk(n, n), g = c.getContext('2d'), d = g.createImageData(n, n);
  for (let i = 0; i < n * n; i++) { const v = 128 + (hh(i * .37 + seed) - .5) * amp; d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v; d.data[i * 4 + 3] = 255; }
  g.putImageData(d, 0, 0); if (sc > 0) { const c2 = mk(n, n), g2 = c2.getContext('2d'); g2.filter = `blur(${sc}px)`; g2.drawImage(c, 0, 0); g2.filter = 'none'; g2.globalAlpha = .5; g2.drawImage(c, 0, 0); return c2; } return c; }
const FIB = noiseTex(512, 0.6, 90, 1), BLOT = noiseTex(512, 7, 255, 7);
let FIBP, BLOTP; export const pat = () => { FIBP ||= ctx.createPattern(FIB, 'repeat'); BLOTP ||= ctx.createPattern(BLOT, 'repeat'); };
export function texture(c, path, p, a, op = 'multiply', rule = 'evenodd') { c.save(); c.clip(path, rule); c.globalCompositeOperation = op; c.globalAlpha *= a; c.fillStyle = p; c.fillRect(-2000, -2000, 5000, 6000); c.restore(); }

// ---------- A · layered paper ----------
export function paper(c, path, fill, d = 1, o = {}) {
  c.save(); c.shadowColor = `rgba(45,16,6,${o.sh ?? .42})`; c.shadowBlur = 9 * d; c.shadowOffsetX = 3 * d; c.shadowOffsetY = 6 * d; c.fillStyle = fill; c.fill(path, 'evenodd'); c.restore();
  texture(c, path, FIBP, .22);
  c.save(); c.clip(path, 'evenodd'); c.translate(1.4, 1.6); c.lineWidth = 2.4; c.strokeStyle = 'rgba(255,246,224,.32)'; c.stroke(path); c.restore();
}
const SKIN = '#9a5d3c', SKIN2 = '#86492d';
export function foot(p, x, y, s, flip) {   // a bare foot seen from the front, toes forward
  const k = flip ? -1 : 1, X = u => x + u * s * k;
  p.moveTo(X(-20), y - 70 * s); p.bezierCurveTo(X(-24), y - 30 * s, X(-34), y - 14 * s, X(-34), y - 2 * s);
  p.quadraticCurveTo(X(-32), y + 8 * s, X(-18), y + 8 * s); p.lineTo(X(26), y + 8 * s); p.quadraticCurveTo(X(40), y + 6 * s, X(38), y - 8 * s);
  p.bezierCurveTo(X(36), y - 22 * s, X(24), y - 30 * s, X(20), y - 70 * s); p.closePath();
}
export function legs(c, x, y, s, hemY, hem, border) {   // a child's two shins and feet, standing; hem cloth above
  const shin = P(p => { for (const dx of [-40, 40]) { const X = x + dx * s; p.moveTo(X - 19 * s, hemY); p.bezierCurveTo(X - 23 * s, lerp(hemY, y, .5), X - 17 * s, y - 80 * s, X - 16 * s, y - 60 * s); p.lineTo(X + 16 * s, y - 60 * s); p.bezierCurveTo(X + 17 * s, y - 80 * s, X + 23 * s, lerp(hemY, y, .5), X + 19 * s, hemY); p.closePath(); } });
  paper(c, shin, SKIN, 1.2);
  paper(c, P(p => { foot(p, x - 40 * s, y, s, false); foot(p, x + 40 * s, y, s, true); }), SKIN2, 1.2);
  c.save(); c.fillStyle = 'rgba(236,206,176,.55)'; for (const dx of [-40, 40]) for (let k = 0; k < 4; k++) { const tx = x + dx * s + (dx < 0 ? 1 : -1) * (-22 + k * 12) * s; c.beginPath(); c.ellipse(tx, y + 2 * s, (k ? 4 : 6) * s, 3 * s, 0, 0, 7); c.fill(); } c.restore();
  const h = P(p => { p.moveTo(x - 86 * s, hemY - 140 * s); p.lineTo(x + 86 * s, hemY - 140 * s); p.quadraticCurveTo(x + 92 * s, hemY - 40 * s, x + 84 * s, hemY + 6 * s); p.quadraticCurveTo(x, hemY + 16 * s, x - 84 * s, hemY + 6 * s); p.quadraticCurveTo(x - 92 * s, hemY - 40 * s, x - 86 * s, hemY - 140 * s); p.closePath(); });
  paper(c, h, hem, 1.6);
  if (border) { const b = P(p => { p.moveTo(x - 85 * s, hemY - 8 * s); p.quadraticCurveTo(x, hemY + 4 * s, x + 85 * s, hemY - 8 * s); p.lineTo(x + 84 * s, hemY + 6 * s); p.quadraticCurveTo(x, hemY + 16 * s, x - 84 * s, hemY + 6 * s); p.closePath(); }); paper(c, b, border, .6, { sh: .2 }); }
}
export function basket(c, x, y, s, fill, content) {   // woven cane basket hanging from three cords meeting at (x, y)
  const top = y + 190 * s, bw = 128 * s, bh = 112 * s;
  c.save(); c.strokeStyle = '#3d2414'; c.lineWidth = 2.4 * s; c.beginPath(); for (const dx of [-1, 0, 1]) { c.moveTo(x, y); c.lineTo(x + dx * bw * .92, top + (dx ? 0 : 6 * s)); } c.stroke(); c.restore();
  if (content) content(c, x, top, s, fill);
  const body = P(p => { p.moveTo(x - bw, top); p.lineTo(x + bw, top); p.bezierCurveTo(x + bw * .98, top + bh * .7, x + bw * .62, top + bh, x, top + bh); p.bezierCurveTo(x - bw * .62, top + bh, x - bw * .98, top + bh * .7, x - bw, top); p.closePath(); });
  paper(c, body, '#b98243', 1.4);
  c.save(); c.clip(body); c.strokeStyle = 'rgba(92,52,20,.55)'; c.lineWidth = 2.2 * s; for (let k = 1; k < 7; k++) { c.beginPath(); c.moveTo(x - bw * 1.1, top + k * bh / 7); c.quadraticCurveTo(x, top + k * bh / 7 + 10 * s, x + bw * 1.1, top + k * bh / 7); c.stroke(); }
  c.strokeStyle = 'rgba(244,214,160,.35)'; c.lineWidth = 1.4 * s; for (let k = -9; k <= 9; k++) { c.beginPath(); c.moveTo(x + k * 15 * s, top); c.lineTo(x + k * 11 * s, top + bh); c.stroke(); } c.restore();
  paper(c, P(p => { p.roundRect(x - bw - 6 * s, top - 9 * s, 2 * bw + 12 * s, 17 * s, 8 * s); }), '#8c5a2a', 1);
}
export function gifts(c, x, top, s, f) {   // heaped: folded new cloth (red, gold border), green coconut, bananas
  if (f <= 0) return; const up = (1 - f) * 120 * s;
  c.save(); c.translate(0, up); c.globalAlpha *= clamp(f * 2);
  paper(c, P(p => ell(p, x + 62 * s, top - 30 * s, 50 * s, 44 * s, -.3)), '#5f7b2e', 1.2);
  paper(c, P(p => { for (let k = 0; k < 4; k++) { const a = -2.3 + k * .18; p.moveTo(x - 100 * s, top - 6 * s); p.quadraticCurveTo(x - 90 * s + Math.cos(a) * 30 * s, top - 90 * s - k * 6 * s, x - 30 * s + k * 8 * s, top - 100 * s - k * 8 * s); p.quadraticCurveTo(x - 60 * s, top - 60 * s, x - 76 * s, top - 4 * s); p.closePath(); } }), '#e0b23c', 1.1);
  paper(c, P(p => p.roundRect(x - 78 * s, top - 64 * s, 120 * s, 58 * s, 7 * s)), '#a8261d', 1.3);
  paper(c, P(p => p.rect(x - 78 * s, top - 22 * s, 120 * s, 12 * s)), '#e3b65a', .4, { sh: .2 });
  c.restore();
}
export function pole(c, x, y, ang, len, s) {   // bamboo kandha with nodes
  c.save(); c.translate(x, y); c.rotate(ang);
  const b = P(p => p.roundRect(-len / 2, -11 * s, len, 22 * s, 11 * s)); paper(c, b, '#c9a259', 1.6);
  c.save(); c.clip(b); c.fillStyle = 'rgba(255,240,200,.35)'; c.fillRect(-len / 2, -8 * s, len, 5 * s); c.fillStyle = 'rgba(110,70,24,.6)'; for (let k = -3; k <= 3; k++) c.fillRect(k * 132 * s - 3 * s, -12 * s, 6 * s, 24 * s); c.restore();
  c.restore();
}
export function hand(c, x, y, s, ang) {   // the uncle's hand gripping the pole from above: forearm from the top edge, brass bangle, gamuchha at the wrist
  c.save(); c.translate(x, y); c.rotate(ang * .4);
  paper(c, P(p => { p.moveTo(-74 * s, -900); p.lineTo(70 * s, -900); p.bezierCurveTo(72 * s, -500 * s, 50 * s, -260 * s, 44 * s, -30 * s); p.lineTo(-44 * s, -30 * s); p.bezierCurveTo(-48 * s, -200 * s, -60 * s, -420 * s, -74 * s, -900); p.closePath(); }), SKIN, 1.6);
  c.save(); c.fillStyle = 'rgba(255,220,180,.12)'; c.beginPath(); c.moveTo(-40 * s, -900); c.bezierCurveTo(-34 * s, -500 * s, -26 * s, -250 * s, -22 * s, -40 * s); c.lineTo(-34 * s, -40 * s); c.bezierCurveTo(-42 * s, -260 * s, -54 * s, -520 * s, -62 * s, -900); c.fill(); c.restore();
  const sl = P(p => { p.moveTo(-110 * s, -900); p.lineTo(104 * s, -900); p.lineTo(96 * s, -400 * s); p.quadraticCurveTo(0, -372 * s, -100 * s, -392 * s); p.closePath(); });
  paper(c, sl, '#efe3c8', 1.8); paper(c, P(p => { p.moveTo(-100 * s, -392 * s); p.quadraticCurveTo(0, -372 * s, 96 * s, -400 * s); p.lineTo(96 * s, -384 * s); p.quadraticCurveTo(0, -356 * s, -100 * s, -376 * s); p.closePath(); }), '#9a2a1e', .5, { sh: .2 });
  paper(c, P(p => { p.moveTo(-50 * s, -150 * s); p.lineTo(50 * s, -150 * s); p.lineTo(46 * s, -118 * s); p.lineTo(-46 * s, -118 * s); p.closePath(); }), '#d2a64a', .8);
  const gam = P(p => { p.moveTo(-54 * s, -230 * s); p.lineTo(54 * s, -244 * s); p.lineTo(56 * s, -178 * s); p.lineTo(-52 * s, -168 * s); p.closePath(); p.moveTo(34 * s, -200 * s); p.lineTo(78 * s, -120 * s); p.lineTo(58 * s, -110 * s); p.lineTo(30 * s, -176 * s); p.closePath(); });
  paper(c, gam, '#b52b22', 1); c.save(); c.clip(gam); c.fillStyle = 'rgba(246,232,210,.75)'; for (let k = -6; k < 6; k++) { c.fillRect(k * 18 * s, -260 * s, 4 * s, 160 * s); } c.fillRect(-80 * s, -214 * s, 170 * s, 4 * s); c.restore();
  // fist wrapped over the pole
  paper(c, P(p => { p.moveTo(-50 * s, -40 * s); p.bezierCurveTo(-62 * s, 0, -58 * s, 26 * s, -36 * s, 30 * s); p.lineTo(40 * s, 30 * s); p.bezierCurveTo(64 * s, 24 * s, 62 * s, -10 * s, 50 * s, -40 * s); p.closePath(); }), SKIN2, 1.4);
  c.save(); c.strokeStyle = 'rgba(60,26,12,.45)'; c.lineWidth = 2 * s; for (let k = 0; k < 3; k++) { c.beginPath(); c.moveTo(-24 * s + k * 22 * s, 12 * s); c.lineTo(-22 * s + k * 22 * s, 30 * s); c.stroke(); } c.restore();
  c.restore();
}
export function smallHand(c, x, y, s, reach, open) {   // the younger's hand, entering from the right edge, palm up, reaching
  c.save(); c.translate(x, y); c.rotate(-.35 - .25 * reach);
  paper(c, P(p => { p.moveTo(700, -34 * s); p.bezierCurveTo(300, -38 * s, 120 * s, -30 * s, 40 * s, -26 * s); p.lineTo(40 * s, 26 * s); p.bezierCurveTo(120 * s, 28 * s, 300, 34 * s, 700, 40 * s); p.closePath(); }), '#3e4c6e', 1.4);
  paper(c, P(p => { p.moveTo(52 * s, -22 * s); p.lineTo(0, -24 * s); p.bezierCurveTo(-30 * s, -26 * s, -44 * s, -30 * s, -70 * s, -34 * s - 10 * open * s); p.quadraticCurveTo(-80 * s, -30 * s, -72 * s, -20 * s);
    p.lineTo(-34 * s, -10 * s); p.lineTo(-76 * s, -6 * s - 6 * open * s); p.quadraticCurveTo(-84 * s, 2 * s, -74 * s, 8 * s); p.lineTo(-36 * s, 6 * s); p.lineTo(-68 * s, 18 * s + 4 * open * s);
    p.quadraticCurveTo(-74 * s, 28 * s, -62 * s, 30 * s); p.lineTo(-20 * s, 22 * s); p.quadraticCurveTo(-16 * s, 34 * s, -40 * s, 44 * s + 8 * open * s); p.quadraticCurveTo(-42 * s, 54 * s, -28 * s, 52 * s); p.bezierCurveTo(0, 42 * s, 30 * s, 30 * s, 52 * s, 24 * s); p.closePath(); }), SKIN, 1.2);
  paper(c, P(p => p.roundRect(30 * s, -30 * s, 28 * s, 60 * s, 6 * s)), '#c43a26', .5, { sh: .2 });
  c.restore();
}
export const archP = (p, i, R = 400, cx = 540, cy = 660, bot = 1250) => { p.moveTo(cx - R + i, bot); p.lineTo(cx - R + i, cy); p.arc(cx, cy, R - i, Math.PI, 0); p.lineTo(cx + R - i, bot); p.closePath(); };
export function chitaArch(c, inside) {   // a doorway of nested paper arches receding into the warm dark room; a scalloped, punched first layer
  const cols = ['#e2cb98', '#d2ae6c', '#b8864a', '#8a5530'], ins = [0, 44, 84, 120];
  c.save(); const inner = P(p => archP(p, 150)); c.fillStyle = '#4a1f10'; c.fill(inner);
  const g = c.createRadialGradient(540, 760, 40, 540, 900, 600); g.addColorStop(0, 'rgba(255,176,96,.35)'); g.addColorStop(1, 'rgba(10,3,1,.35)'); c.fillStyle = g; c.fill(inner); c.restore();
  if (inside) { c.save(); c.clip(inner); inside(); c.restore(); }
  for (let k = 3; k >= 0; k--) {
    const f = P(p => { if (k === 0) { p.rect(-100, -100, W + 200, 1350); } else archP(p, ins[k] - 40); archP(p, ins[k]); });
    paper(c, f, k === 0 ? '#e9d8b2' : cols[k], 1.4 + .5 * (3 - k), { sh: .5 });
  }
  // scallops and punched dots on the first layer's inner edge
  const sc = P(p => { const R = 400, n = 40; for (let k = 0; k <= n; k++) { const a = Math.PI + Math.PI * k / n; ell(p, 540 + R * Math.cos(a), 660 + R * Math.sin(a), 11, 11); }
    for (let y = 680; y <= 1240; y += 28) { ell(p, 140, y, 11, 11); ell(p, 940, y, 11, 11); } });
  paper(c, sc, '#e9d8b2', 1.2, { sh: .35 });
  c.save(); c.fillStyle = '#7a3a1c'; const R2 = 432; for (let k = 0; k <= 28; k++) { const a = Math.PI + Math.PI * k / 28; c.beginPath(); c.arc(540 + R2 * Math.cos(a), 660 + R2 * Math.sin(a), k % 2 ? 3 : 5, 0, 7); c.fill(); }
  for (let y = 700; y <= 1230; y += 40) { c.beginPath(); c.arc(108, y, 4, 0, 7); c.arc(972, y, 4, 0, 7); c.fill(); } c.restore();
  const lg = c.createRadialGradient(260, 200, 50, 420, 600, 1400); lg.addColorStop(0, 'rgba(255,250,232,.35)'); lg.addColorStop(1, 'rgba(90,46,18,.22)'); c.fillStyle = lg; c.fillRect(-100, -100, W + 200, 1350);
}
export function cam(c, wx, wy, z, sx = 540, sy = 850) { c.translate(sx, sy); c.scale(z, z); c.translate(-wx, -wy); }
export const KEYS = (t, ks) => { let i = 0; while (i < ks.length - 2 && t > ks[i + 1][0]) i++; const [t0, ...a] = ks[i], [t1, ...b] = ks[i + 1], u = eio(seg(t, t0, t1)); return a.map((v, k) => k === 2 ? Math.exp(lerp(Math.log(v), Math.log(b[k]), u)) : lerp(v, b[k], u)); };
function peekBody(c, t, a) {
   // the younger girl, half hidden by the door frame (the same girl who stepped out of the doorway): hair with a parting and a marigold, brow, one eye watching
  const dx = lerp(90, 0, a), ex = 770 + dx, ey = 800, hx = ex + 22;
  const SK = '#6e3d26';
  if (!DBGX('frock')) {  paper(c, P(p => { p.moveTo(hx - 52, 1250); p.lineTo(hx - 40, 930); p.quadraticCurveTo(hx - 2, 946, hx + 38, 930); p.lineTo(hx + 52, 1250); p.closePath(); }), '#d8921c', 1.2);}   // her marigold frock
  if (!DBGX('frock')) {  paper(c, P(p => { p.moveTo(hx - 40, 930); p.quadraticCurveTo(hx - 2, 950, hx + 38, 930); p.lineTo(hx + 38, 946); p.quadraticCurveTo(hx - 2, 966, hx - 40, 946); p.closePath(); }), '#b0241a', .5, { sh: .2 });}
  if (!DBGX('neck')) {  paper(c, P(p => p.roundRect(hx - 22, 872, 46, 70, 16)), SK, .8);}   // neck
  if (!DBGX('head')) {  paper(c, P(p => ell(p, hx, ey - 4, 74, 88)), SK, 1.4);}   // a child's head: short, rounded
  if (!DBGX('head')) {  c.save(); c.clip(P(p => ell(p, hx, ey - 4, 74, 88))); c.fillStyle = 'rgba(200,90,70,.25)'; c.beginPath(); c.ellipse(ex - 34, ey + 44, 26, 18, 0, 0, 7); c.fill(); c.restore();}
  if (!DBGX('hair')) {  paper(c, P(p => { p.moveTo(hx - 78, ey - 20); p.bezierCurveTo(hx - 84, ey - 112, hx - 26, ey - 142, hx + 14, ey - 142); p.bezierCurveTo(hx + 62, ey - 142, hx + 86, ey - 100, hx + 80, ey - 20); p.lineTo(hx + 76, ey - 54);
    for (let k = 0; k < 6; k++) { const x = hx + 76 - k * 26; p.quadraticCurveTo(x - 6, ey - 36 + (k % 2) * 10, x - 24, ey - 56 + (k % 3) * 6); } p.lineTo(hx - 70, ey - 40); p.quadraticCurveTo(hx - 84, ey + 20, hx - 70, ey + 70); p.quadraticCurveTo(hx - 82, ey + 8, hx - 78, ey - 20); p.closePath(); }), '#1c1210', 1.6);}
  c.save(); c.strokeStyle = 'rgba(255,225,190,.28)'; c.lineWidth = 3; c.beginPath(); c.moveTo(hx + 12, ey - 140); c.quadraticCurveTo(hx + 8, ey - 96, hx - 10, ey - 66); c.stroke(); c.restore();   // the parting
  paper(c, P(p => ell(p, hx - 40, ey - 98, 15, 15)), '#e8a020', .5, { sh: .2 });   // a marigold in her hair
  paper(c, P(p => { p.moveTo(ex - 46, ey - 44); p.quadraticCurveTo(ex, ey - 60, ex + 52, ey - 46); p.lineTo(ex + 50, ey - 38); p.quadraticCurveTo(ex, ey - 50, ex - 44, ey - 36); p.closePath(); }), '#2a1a14', .6, { sh: .2 });
  const look = Math.sin(t * .8) * 3, blink = 0;
  const eyeP = P(p => { p.moveTo(ex - 50, ey); p.quadraticCurveTo(ex, ey - 34 * (1 - blink), ex + 50, ey - 2); p.quadraticCurveTo(ex, ey + 26 * (1 - blink), ex - 50, ey); p.closePath(); });
  paper(c, eyeP, '#f3ead8', .5, { sh: .25 });
  c.save(); c.clip(eyeP); c.fillStyle = '#4a2a18'; c.beginPath(); c.arc(ex - 6 + look, ey - 3, 21, 0, 7); c.fill(); c.fillStyle = '#0c0606'; c.beginPath(); c.arc(ex - 6 + look, ey - 3, 11, 0, 7); c.fill();
  c.fillStyle = 'rgba(255,250,236,.9)'; c.beginPath(); c.arc(ex - 12 + look, ey - 10, 4.5, 0, 7); c.fill(); c.restore();
  c.save(); c.strokeStyle = '#1c1210'; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(ex - 50, ey); c.quadraticCurveTo(ex, ey - 34 * (1 - blink), ex + 50, ey - 2); c.stroke(); c.restore();
}
let PFC; export function peekFace(c, t) {   // drawn on its own small sheet, then laid into the doorway (keeps the many clipped paper shapes away from the main canvas's clip)
  if (DBG === 'nopeek') return; const a = ss(seg(t, 14.6, 15.2)); if (a <= 0) return;
  PFC ||= mk(380, 640); PFC.width = 380; PFC.height = 640; const k = PFC.getContext('2d'); k.translate(-630, -640); peekBody(k, t, a);
  c.save(); c.globalAlpha *= a; c.drawImage(PFC, 630, 640); c.restore();
}
export function aarati(c, t, bx, by) {   // a brass aarati plate with its flame circling the eldest's basket, leaving a gold arc
  const u = seg(t, 4.4, 6.0), a = ss(seg(t, 4.3, 4.6)) * (1 - ss(seg(t, 6.0, 6.5))); if (a <= 0) return;
  const ang = Math.PI * .5 + u * Math.PI * 2.1, P0 = th => [bx + Math.cos(th) * 190, by + Math.sin(th) * 80];
  c.save(); c.globalAlpha *= a; c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
  for (let k = 0; k < 40; k++) { const th0 = ang - k * .045, th1 = ang - (k + 1) * .045; if (th1 < Math.PI * .5) break; const [x0, y0] = P0(th0), [x1, y1] = P0(th1);
    c.strokeStyle = `rgba(255,196,96,${.8 * (1 - k / 40)})`; c.lineWidth = 7 * (1 - k / 40) + 1; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke(); }
  c.restore();
  const [x, y] = P0(ang); c.save(); c.globalAlpha *= a;
  paper(c, P(p => ell(p, x, y + 10, 46, 13)), '#c8963a', 1); paper(c, P(p => { p.moveTo(x - 20, y + 4); p.quadraticCurveTo(x, y + 18, x + 20, y + 4); p.quadraticCurveTo(x, y - 2, x - 20, y + 4); p.closePath(); }), '#a87628', .6);
  c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(x, y - 18, 1, x, y - 18, 90); g.addColorStop(0, 'rgba(255,200,110,.6)'); g.addColorStop(1, 'rgba(255,140,60,0)'); c.fillStyle = g; c.fillRect(x - 90, y - 110, 180, 180);
  c.fillStyle = 'rgba(255,226,150,1)'; c.beginPath(); c.moveTo(x, y - 40); c.quadraticCurveTo(x + 10, y - 12, x, y - 2); c.quadraticCurveTo(x - 10, y - 12, x, y - 40); c.fill(); c.restore();
}
export function newDress(c, t, bx, top) {   // a new kurta lifts out of the eldest's basket and presents itself, then settles back
  const u = eo(seg(t, 5.8, 6.6)) * (1 - ei(seg(t, 7.3, 7.9))); if (u <= 0) return;
  c.save(); c.translate(bx, top - 40 - 230 * u); c.scale(.55 + .45 * u, .55 + .45 * u); c.globalAlpha *= clamp(u * 3);
  const k = P(p => { p.moveTo(-34, -120); p.quadraticCurveTo(0, -96, 34, -120); p.lineTo(80, -104); p.lineTo(150, -40); p.lineTo(120, -6); p.lineTo(78, -44); p.lineTo(84, 130); p.quadraticCurveTo(0, 142, -84, 130); p.lineTo(-78, -44); p.lineTo(-120, -6); p.lineTo(-150, -40); p.lineTo(-80, -104); p.closePath(); });
  paper(c, k, '#a8261d', 1.8);
  c.save(); c.clip(k); c.fillStyle = '#e3b65a'; c.fillRect(-100, 112, 200, 26); c.fillRect(-6, -110, 12, 110); c.save(); c.translate(135, -23); c.rotate(.73); c.fillRect(-26, -6, 52, 14); c.restore(); c.save(); c.translate(-135, -23); c.rotate(-.73); c.fillRect(-26, -6, 52, 14); c.restore();
  c.fillStyle = 'rgba(255,214,120,.8)'; for (let j = 0; j < 5; j++) { c.beginPath(); c.arc(-50 + j * 25, 60, 4, 0, 7); c.fill(); } c.restore();
  c.save(); c.strokeStyle = '#e3b65a'; c.lineWidth = 6; c.beginPath(); c.moveTo(-34, -120); c.quadraticCurveTo(0, -96, 34, -120); c.stroke(); c.restore();
  c.restore();
}
export function enduri(c, t, x, y) {   // the turmeric leaf rises out of the basket and opens: enduri pitha, a curl of steam
  const r = eo(seg(t, 10.3, 11.0)), o = eio(seg(t, 11.0, 11.9)), a = 1 - ss(seg(t, 14.0, 14.6)); if (r <= 0 || a <= 0) return;
  c.save(); c.globalAlpha *= a; c.translate(x, y - 70 * r); c.scale(.62, .62); c.rotate(-.08);
  const half = sgn => P(p => { p.moveTo(-190, 0); p.bezierCurveTo(-120, sgn * (40 + 70 * o), 120, sgn * (40 + 70 * o), 200, sgn * 6); p.bezierCurveTo(120, sgn * 10, -120, sgn * 10, -190, 0); p.closePath(); });
  paper(c, half(1), '#5f7b2e', 1.4); paper(c, half(-1), '#6f8c34', 1.4);
  if (o > 0) { paper(c, P(p => ell(p, 0, 0, 120 * o, 34 * o)), '#efe6cf', 1.2); c.save(); c.fillStyle = 'rgba(120,90,50,.35)'; for (let k = 0; k < 18; k++) { c.beginPath(); c.arc((hh(k) - .5) * 200 * o, (hh(k + 9) - .5) * 40 * o, 2.2, 0, 7); c.fill(); } c.restore(); }
  c.save(); c.strokeStyle = 'rgba(40,60,20,.55)'; c.lineWidth = 2.4; c.beginPath(); c.moveTo(-190, 0); c.lineTo(200, 4); c.stroke(); c.restore();
  if (o > .5) { c.save(); c.globalAlpha *= (o - .5) * 2 * .8; c.strokeStyle = 'rgba(255,252,240,.9)'; c.lineWidth = 8; c.lineCap = 'round';
    for (let k = 0; k < 3; k++) { c.beginPath(); for (let j = 0; j <= 20; j++) { const yy = -30 - j * 12 - ((t * 40) % 12), xx = (k - 1) * 46 + Math.sin(j * .5 + t * 2 + k) * 16; j ? c.lineTo(xx, yy) : c.moveTo(xx, yy); } c.stroke(); } c.restore(); }
  c.restore();
}
function kid(c, kind, x, y, s, flip, pose, a = 1) {   // a child as a warm-rimmed paper silhouette (the elder, the younger) standing in the doorway
  if (a <= 0) return; c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(flip ? -s : s, s);
  c.fillStyle = '#e9b866'; c.save(); c.translate(-6, -3); B.person(c, kind, pose); c.restore();
  c.shadowColor = 'rgba(30,8,2,.55)'; c.shadowBlur = 16; c.shadowOffsetY = 5; c.fillStyle = '#2b1409'; B.person(c, kind, pose); c.restore();
}
let KSC; function kidShadow(c, kind, x, y, s, flip, pose, a = 1) {   // cast on the doorway's back wall: soft, warm, translucent, clipped to the inner arch
  if (a <= 0) return; KSC ||= mk(760, 1200); const k = KSC.getContext('2d'); k.setTransform(1, 0, 0, 1, 0, 0); k.clearRect(0, 0, 760, 1200); k.save(); k.translate(380, 1140); k.scale(flip ? -s : s, s); k.fillStyle = '#000'; B.person(k, kind, pose); k.restore();
  c.save(); c.clip(P(p => archP(p, 150))); c.globalAlpha *= a * .46; c.filter = 'blur(4px)'; c.drawImage(KSC, x - 380, y - 1140); c.filter = 'none'; c.restore();
}
function kids(c, t) {
  if (DBG === 'nokids') return;
  const sw = Math.sin(t * 1.6), reach = ss(seg(t, .6, 2.4)) * (1 - ss(seg(t, 3.3, 4.4))), look = ss(seg(t, 5.6, 6.6)) * (1 - ss(seg(t, 7.6, 8.4)));
  // the elder: stands under the full basket and looks up at each gift
  const KD = PROP ? kidShadow : kid, ex0 = PROP ? 360 : 262, gx = PROP ? 720 : 832, ks = PROP ? 1.18 : 1;
  KD(c, 'boy', ex0, 1238, .62 * ks, false, { lean: .03 + .02 * sw - .03 * look, bow: -.08 - .12 * look, legs: [[.03, 0], [-.03, 0]], arms: [[.06 + .05 * look, .1], [-.05, .1]] });
  // the younger: reaches up toward the basket, drops her arms when it tips away, reaches again for the empty one, then steps out of the door
  const back = ss(seg(t, 13.6, 14.4)) * (1 - ss(seg(t, 14.5, 14.9))), r = Math.max(reach, back * .7), ex = ss(seg(t, 14.2, 15.0));
  KD(c, 'girl', gx + 260 * ex, 1238, .58 * ks, true, { bow: -.28 - .25 * r + .04 * (1 - r) * sw, legs: [[.03, 0], [-.03, 0]], arms: [[.4 + 2.3 * r, 1.0 - .95 * r], [.3, 1.1]] }, 1 - ss(seg(t, 14.5, 15.0)));
}
const A_KEYS = [[0, 540, 850, 1], [4.4, 540, 830, 1.06], [5.4, 360, 880, 1.3], [7.7, 360, 880, 1.3], [8.6, 540, 880, 1], [10.0, 540, 900, 1], [11.0, 330, 1000, 1.45], [13.4, 330, 1000, 1.5], [14.4, 830, 1000, 1.45], [15.2, 770, 800, 2.4], [15.75, 764, 797, 2.5], [16.55, 764, 797, 60]];
export const zAt = t => KEYS(t, A_KEYS)[2];
export function sceneA(c, t) {
  pat();
  // camera keys: [t, worldX, worldY, zoom] — world point shown at screen (540, 850)
  const ex = 770, ey = 800;
  const [wx, wy, z] = KEYS(t, A_KEYS);
  const [sx, sy] = t > 15.3 ? [lerp(540, 442, eio(seg(t, 15.75, 16.55))), lerp(850, 570, eio(seg(t, 15.75, 16.55)))] : [540, 850];
  c.save(); cam(c, wx, wy, z, sx, sy);
  c.fillStyle = '#e7d5ae'; c.fillRect(-300, -300, W + 600, H + 600);
  chitaArch(c, () => peekFace(c, t));
  paper(c, P(p => p.rect(-300, 1250, W + 600, 900)), '#6b2716', 2.4);
  const fg = c.createLinearGradient(0, 1250, 0, 1920); fg.addColorStop(0, 'rgba(0,0,0,0)'); fg.addColorStop(1, 'rgba(20,6,2,.8)'); c.fillStyle = fg; c.fillRect(-300, 1250, W + 600, 900);
  // the bhara: tips on "unfair", is lowered to the floor on "the uncle's bhara", the hand lets go and rises away
  const tip = ss(seg(t, 2.95, 3.5)), sp = Math.sin(seg(t, 3.2, 5.2) * Math.PI * 2.5) * Math.exp(-3 * seg(t, 3.2, 5.2)) * .05;
  const low = eio(seg(t, 8.0, 9.4)), px = 540, py = lerp(470, 948, low), L = 740;
  const ang = -(.2 * tip + sp * tip) * (1 - low);
  const exx = k => px + Math.cos(ang) * k * L / 2 * .93, eyy = k => py + Math.sin(ang) * k * L / 2 * .93;
  if (t < 15.4) kids(c, t);
  aarati(c, t, exx(-1), eyy(-1) + 230);
  basket(c, exx(-1), eyy(-1), 1.05, tip, gifts);
  newDress(c, t, exx(-1), eyy(-1) + 190 * 1.05);
  basket(c, exx(1), eyy(1), .95, 0, null);
  pole(c, px, py, ang, L, 1);
  const up = ei(seg(t, 9.5, 10.4)); hand(c, px, py - 1300 * up, 1, ang);
  enduri(c, t, exx(-1) + 20, eyy(-1) + 170);
  // the younger's hand: reaching on the hook, falling away; reaching for the empty basket on "and the younger?"; withdrawing
  const reach = ss(seg(t, .6, 2.6)), drop = ss(seg(t, 3.4, 4.6)), back = ss(seg(t, 13.7, 14.6)) * (1 - ss(seg(t, 15.0, 15.6)));
  const hx = lerp(lerp(1220, 905, reach) + 70 * drop + 200 * drop, 960, back), hy2 = lerp(lerp(1010, 930, reach) + 50 * drop, 1120, back);
  c.restore();
}
// ---------- B · stained glass ----------
export function glass(c, path, col, o = {}) {
  c.save(); c.fillStyle = col; c.fill(path, 'evenodd'); c.restore();
  texture(c, path, BLOTP, o.tex ?? .28, 'overlay'); texture(c, path, FIBP, .12, 'multiply');
  if (o.glow) { c.save(); c.clip(path, 'evenodd'); c.globalCompositeOperation = 'lighter'; c.globalAlpha *= o.glow; c.fillStyle = col; c.fill(path); c.restore(); }
  c.save(); c.lineJoin = 'round'; c.strokeStyle = '#17110c'; c.lineWidth = o.lead ?? 7; c.stroke(path); c.strokeStyle = 'rgba(160,130,90,.35)'; c.lineWidth = 1.4; c.translate(-1, -1); c.stroke(path); c.restore();
}
export const WIN = p => { p.moveTo(130, 1250); p.lineTo(130, 670); p.arc(540, 670, 410, Math.PI, 0); p.lineTo(950, 1250); p.closePath(); };
function halo2(c) {   // lotus-petal halo: two rings of pointed petals over deep indigo, gold beads on the rim
  const cx = 540, cy = 600;
  glass(c, P(p => p.rect(0, 0, W, 1300)), '#161a42', { tex: .2, lead: 0 });
  c.save(); c.fillStyle = 'rgba(255,214,140,.7)'; for (let k = 0; k < 90; k++) { const a = k * 2.399, r = 360 + 280 * Math.sqrt(hh(k + 3)); c.beginPath(); c.arc(cx + r * Math.cos(a), cy + r * Math.sin(a) * .9, 1.6 + 1.6 * hh(k), 0, 7); c.fill(); } c.restore();
  const ring = (n, r0, r1, wd, cols, off, glow) => { for (let k = 0; k < n; k++) { const a = -Math.PI / 2 + (k + off) * 2 * Math.PI / n, ca = Math.cos(a), sa = Math.sin(a), nx = -sa, ny = ca;
    const pth = P(p => { p.moveTo(cx + r0 * ca, cy + r0 * sa); p.bezierCurveTo(cx + (r0 + (r1 - r0) * .3) * ca + nx * wd, cy + (r0 + (r1 - r0) * .3) * sa + ny * wd, cx + (r0 + (r1 - r0) * .75) * ca + nx * wd * .8, cy + (r0 + (r1 - r0) * .75) * sa + ny * wd * .8, cx + r1 * ca, cy + r1 * sa);
      p.bezierCurveTo(cx + (r0 + (r1 - r0) * .75) * ca - nx * wd * .8, cy + (r0 + (r1 - r0) * .75) * sa - ny * wd * .8, cx + (r0 + (r1 - r0) * .3) * ca - nx * wd, cy + (r0 + (r1 - r0) * .3) * sa - ny * wd, cx + r0 * ca, cy + r0 * sa); p.closePath(); });
    glass(c, pth, cols[k % cols.length], { glow: glow, lead: 4 });
  } };
  ring(16, 300, 700, 92, ['#7a1824', '#9a2430'], .5, .16); ring(16, 240, 540, 74, ['#e0a02c', '#eeb840'], 0, .26);
  c.save(); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(cx, cy, 120, cx, cy, 700); g.addColorStop(0, 'rgba(255,196,110,.32)'); g.addColorStop(1, 'rgba(255,196,110,0)'); c.fillStyle = g; c.fillRect(0, 0, W, 1300); c.restore();
}
export function halo(c) {
  if (PROP) return halo2(c);   // radiating saffron-to-indigo panes behind the face
  const cx = 540, cy = 600, n = 18;
  for (let r = 0; r < 4; r++) for (let k = 0; k < n; k++) {
    const r0 = [0, 300, 420, 560][r], r1 = [300, 420, 560, 900][r], a0 = -Math.PI / 2 + (k + (r % 2) * .5) * 2 * Math.PI / n, a1 = a0 + 2 * Math.PI / n;
    const pth = P(p => { p.moveTo(cx + r0 * Math.cos(a0), cy + r0 * Math.sin(a0)); p.arc(cx, cy, r1, a0, a1); p.arc(cx, cy, r0, a1, a0, true); p.closePath(); });
    const cols = [['#f0b23a', '#e59a2c'], ['#d9622a', '#c8452a'], ['#7a2a5a', '#5a2a6a'], ['#2a3a7a', '#1f2c66']][r];
    glass(c, pth, cols[k % 2], { glow: .18 - r * .04 });
  }
}
function jagannath2(c, cx, cy, s, lit) {   // Mahaprabhu, composed and dignified: calm half-lowered gaze, slim red lips, tiered crown, garland
  const S = v => v * s, face = '#14111c';
  for (const d of [-1, 1]) { const x = cx + d * S(222), y = cy + S(54); glass(c, P(p => ell(p, x, y, S(30), S(30))), '#e8b43c', { glow: .3, lead: 4 }); glass(c, P(p => ell(p, x, y, S(13), S(13))), '#a8262b', { lead: 2 }); glass(c, P(p => { p.moveTo(x - S(6), y + S(28)); p.lineTo(x + S(6), y + S(28)); p.lineTo(x + S(4), y + S(96)); p.lineTo(x - S(4), y + S(96)); p.closePath(); }), '#e8b43c', { lead: 2, glow: .2 }); }
  glass(c, P(p => { p.moveTo(cx - S(196), cy - S(150)); p.quadraticCurveTo(cx - S(206), cy - S(176), cx - S(160), cy - S(178)); p.lineTo(cx + S(160), cy - S(178)); p.quadraticCurveTo(cx + S(206), cy - S(176), cx + S(196), cy - S(150)); p.quadraticCurveTo(cx + S(220), cy + S(60), cx + S(168), cy + S(236)); p.quadraticCurveTo(cx, cy + S(290), cx - S(168), cy + S(236)); p.quadraticCurveTo(cx - S(220), cy + S(60), cx - S(196), cy - S(150)); p.closePath(); }), face, { tex: .14, lead: 6 });
  // crown: a gold band, then a tiered spire with ruby studs
  glass(c, P(p => { p.moveTo(cx - S(214), cy - S(168)); p.lineTo(cx + S(214), cy - S(168)); p.lineTo(cx + S(204), cy - S(206)); p.lineTo(cx - S(204), cy - S(206)); p.closePath(); }), '#e0a830', { glow: .3, lead: 4 });
  for (const [dx, h, w] of [[0, 150, 44], [-96, 104, 36], [96, 104, 36], [-176, 62, 28], [176, 62, 28]]) { const x = cx + S(dx); glass(c, P(p => { p.moveTo(x - S(w), cy - S(206)); p.bezierCurveTo(x - S(w), cy - S(206 + h * .6), x - S(w * .3), cy - S(206 + h * .85), x, cy - S(206 + h)); p.bezierCurveTo(x + S(w * .3), cy - S(206 + h * .85), x + S(w), cy - S(206 + h * .6), x + S(w), cy - S(206)); p.closePath(); }), '#f0c25a', { glow: .3, lead: 4 });
    glass(c, P(p => ell(p, x, cy - S(206 + h * .42), S(w * .3), S(w * .3))), '#b81f2c', { glow: .35, lead: 2 }); }
  for (let k = -4; k <= 4; k++) glass(c, P(p => ell(p, cx + S(k * 48), cy - S(187), S(9), S(9))), k % 2 ? '#b81f2c' : '#f6efdc', { glow: .3, lead: 2 });
  // eyes: large round, red-gold rims, a deep iris ring, and a calm upper lid
  for (const d of [-1, 1]) { const ex = cx + d * S(98), ey = cy - S(30);
    glass(c, P(p => ell(p, ex, ey, S(84), S(78))), '#b81f2c', { glow: .3, lead: 5 });
    glass(c, P(p => ell(p, ex, ey, S(70), S(65))), '#e8b43c', { glow: .25, lead: 3 });
    glass(c, P(p => ell(p, ex, ey, S(60), S(56))), '#f4efe2', { glow: .35 * lit, lead: 3 });
    glass(c, P(p => ell(p, ex, ey, S(44), S(44))), '#1e3350', { glow: .15, lead: 3 });
    glass(c, P(p => ell(p, ex, ey, S(30), S(30))), '#07060a', { tex: .05, lead: 2 });
    c.save(); c.strokeStyle = `rgba(255,248,230,${.45 + .3 * lit})`; c.lineWidth = S(5); c.lineCap = 'round'; c.beginPath(); c.arc(ex, ey, S(37), Math.PI * 1.1, Math.PI * 1.38); c.stroke(); c.restore();
    c.save(); c.beginPath(); ell(c, ex, ey, S(84), S(78)); c.clip(); c.fillStyle = face; c.fillRect(ex - S(90), ey - S(90), S(180), S(90 - 52)); c.strokeStyle = '#e0a830'; c.lineWidth = S(5); c.beginPath(); c.moveTo(ex - S(86), ey - S(52)); c.lineTo(ex + S(86), ey - S(52)); c.stroke(); c.restore(); }
  glass(c, P(p => { p.moveTo(cx - S(12), cy - S(150)); p.lineTo(cx + S(12), cy - S(150)); p.lineTo(cx + S(9), cy + S(36)); p.quadraticCurveTo(cx, cy + S(48), cx - S(9), cy + S(36)); p.closePath(); }), '#f2ead8', { glow: .3, lead: 3 });
  glass(c, P(p => { p.moveTo(cx - S(3), cy - S(130)); p.lineTo(cx + S(3), cy - S(130)); p.lineTo(cx + S(2), cy + S(8)); p.lineTo(cx - S(2), cy + S(8)); p.closePath(); }), '#b81f2c', { lead: 1 });
  glass(c, P(p => { p.moveTo(cx - S(62), cy + S(150)); p.bezierCurveTo(cx - S(30), cy + S(160), cx + S(30), cy + S(160), cx + S(62), cy + S(150)); p.bezierCurveTo(cx + S(40), cy + S(172), cx + S(20), cy + S(176), cx, cy + S(176)); p.bezierCurveTo(cx - S(20), cy + S(176), cx - S(40), cy + S(172), cx - S(62), cy + S(150)); p.closePath(); }), '#a8262b', { glow: .25, lead: 3 });
  // the garland over the chest: gold beads and flowers
  for (let k = 0; k <= 16; k++) { const u = k / 16, x = cx + S(-200 + 400 * u), y = cy + S(262 + 70 * Math.sin(u * Math.PI)); glass(c, P(p => ell(p, x, y, S(k % 2 ? 13 : 17), S(k % 2 ? 13 : 17))), k % 2 ? '#e8b43c' : '#b81f2c', { glow: .3, lead: 3 }); }
}
export function jagannath(c, cx, cy, s, lit) {
  if (PROP) return jagannath2(c, cx, cy, s, lit);   // Mahaprabhu in glass: dark face, great round eyes, tilak, red smile, gold crown
  const S = v => v * s;
  glass(c, P(p => { p.moveTo(cx - S(190), cy - S(170)); p.lineTo(cx + S(190), cy - S(170)); p.quadraticCurveTo(cx + S(214), cy + S(60), cx + S(170), cy + S(250)); p.quadraticCurveTo(cx, cy + S(300), cx - S(170), cy + S(250)); p.quadraticCurveTo(cx - S(214), cy + S(60), cx - S(190), cy - S(170)); p.closePath(); }), '#1b1826', { tex: .18 });
  for (let k = 0; k < 7; k++) { const x = cx + S((k - 3) * 58); glass(c, P(p => { p.moveTo(x - S(26), cy - S(176)); p.quadraticCurveTo(x - S(26), cy - S(250), x, cy - S(290) - (k % 2 ? 0 : S(26))); p.quadraticCurveTo(x + S(26), cy - S(250), x + S(26), cy - S(176)); p.closePath(); }), k % 2 ? '#c8352a' : '#e8b43c', { glow: .2 }); }
  glass(c, P(p => p.rect(cx - S(204), cy - S(196), S(408), S(34))), '#e8b43c', { glow: .2 });
  for (const d of [-1, 1]) { const ex = cx + d * S(98), ey = cy - S(30);
    glass(c, P(p => ell(p, ex, ey, S(82), S(76))), '#c8352a', { glow: .25 });
    glass(c, P(p => ell(p, ex, ey, S(64), S(60))), '#f4efe2', { glow: .35 * lit });
    glass(c, P(p => ell(p, ex, ey, S(30), S(30))), '#0d0b12', { tex: .1 });
    c.save(); c.fillStyle = `rgba(255,250,236,${.55 + .4 * lit})`; c.beginPath(); c.arc(ex - S(9), ey - S(10), S(6), 0, 7); c.fill(); c.restore(); }
  glass(c, P(p => { p.moveTo(cx - S(16), cy - S(160)); p.lineTo(cx + S(16), cy - S(160)); p.lineTo(cx + S(10), cy + S(40)); p.quadraticCurveTo(cx, cy + S(52), cx - S(10), cy + S(40)); p.closePath(); }), '#f2ead8', { glow: .3 });
  glass(c, P(p => { p.moveTo(cx - S(5), cy - S(140)); p.lineTo(cx + S(5), cy - S(140)); p.lineTo(cx + S(4), cy + S(10)); p.lineTo(cx - S(4), cy + S(10)); p.closePath(); }), '#c8352a', { lead: 3 });
  glass(c, P(p => { p.moveTo(cx - S(124), cy + S(128)); p.bezierCurveTo(cx - S(70), cy + S(150), cx + S(70), cy + S(150), cx + S(124), cy + S(128)); p.bezierCurveTo(cx + S(104), cy + S(206), cx + S(40), cy + S(236), cx, cy + S(236)); p.bezierCurveTo(cx - S(40), cy + S(236), cx - S(104), cy + S(206), cx - S(124), cy + S(128)); p.closePath(); }), '#c8352a', { glow: .3 });
}
export function bearer(c, x, y, s, ph, ba = 1) {   // a bearer in dark glass: pole on the shoulder, two gold baskets swinging
  const S = v => v * s, sw = Math.sin(ph) * .06, st = Math.sin(ph);
  const body = P(p => { ell(p, x, y - S(150), S(15), S(17)); p.moveTo(x - S(14), y - S(130)); p.lineTo(x + S(14), y - S(130)); p.lineTo(x + S(18), y - S(60)); p.lineTo(x - S(18), y - S(60)); p.closePath();
    p.moveTo(x - S(20), y - S(62)); p.lineTo(x + S(20), y - S(62)); p.lineTo(x + S(26), y - S(30)); p.lineTo(x - S(26), y - S(30)); p.closePath();
    for (const d of [-1, 1]) { const f = d * st * S(14); p.moveTo(x - S(8) + d * S(6), y - S(32)); p.lineTo(x + S(2) + d * S(6), y - S(32)); p.lineTo(x + f + S(4), y); p.lineTo(x + f - S(6), y); p.closePath(); } });
  if (ba > 0) { c.save(); c.globalAlpha *= ba; glass(c, body, '#2a1a28', { lead: 4 }); c.restore(); }
  c.save(); c.translate(x, y - S(128)); c.rotate(sw * .3); glass(c, P(p => p.rect(-S(95), -S(5), S(190), S(9))), '#d9a648', { lead: 3 });
  for (const d of [-1, 1]) { c.save(); c.translate(d * S(86), 0); c.rotate(-sw); c.strokeStyle = '#17110c'; c.lineWidth = 2; c.beginPath(); c.moveTo(0, 0); c.lineTo(-S(16), S(42)); c.moveTo(0, 0); c.lineTo(S(16), S(42)); c.stroke();
    glass(c, P(p => { p.moveTo(-S(24), S(42)); p.lineTo(S(24), S(42)); p.quadraticCurveTo(S(20), S(72), 0, S(72)); p.quadraticCurveTo(-S(20), S(72), -S(24), S(42)); p.closePath(); }), '#e8b43c', { lead: 3, glow: .2 }); c.restore(); }
  c.restore();
}
export function rekha(p, x, y, s) { const S = v => v * s; p.moveTo(x - S(44), y); p.lineTo(x - S(40), y - S(70)); p.bezierCurveTo(x - S(40), y - S(140), x - S(26), y - S(176), x - S(14), y - S(184)); p.lineTo(x - S(26), y - S(186)); p.quadraticCurveTo(x, y - S(204), x + S(26), y - S(186)); p.lineTo(x + S(14), y - S(184));
  p.bezierCurveTo(x + S(26), y - S(176), x + S(40), y - S(140), x + S(40), y - S(70)); p.lineTo(x + S(44), y); p.closePath(); p.moveTo(x - S(5), y - S(196)); p.quadraticCurveTo(x, y - S(222), x + S(5), y - S(196)); p.closePath(); }
export function frieze(c, t) {   // Niali to Srimandir along the Prachi: dawn bands, river, temple, bearers walking toward the face
  const y0 = 910, y1 = 1250;
  const bands = ['#f3c46a', '#eaa456', '#d9784a', '#b9563e'];
  for (let k = 0; k < 4; k++) glass(c, P(p => { const a = y0 + k * 52, b = a + 52; p.moveTo(130, a); for (let x = 130; x <= 950; x += 82) p.lineTo(x, a + (k ? 6 * Math.sin(x * .02 + k) : 0)); p.lineTo(950, b); p.lineTo(130, b); p.closePath(); }), bands[k], { glow: .25 });
  for (let k = 0; k < 2; k++) glass(c, P(p => { const a = y1 - 120 + k * 60; p.moveTo(130, a); for (let x = 130; x <= 950; x += 40) p.lineTo(x, a + 8 * Math.sin(x * .04 + k * 2 + t * .8)); p.lineTo(950, a + 60); p.lineTo(130, a + 60); p.closePath(); }), k ? '#1f3f6e' : '#2d5a8a', { glow: .15 });
  const nl = ss(seg(t, 20.1, 20.7));
  glass(c, P(p => rekha(p, 846, y1 - 120, 1.05)), '#3a2440', { glow: .5 * nl });
  glass(c, P(p => { p.moveTo(846, y1 - 352); p.lineTo(846, y1 - 384); p.lineTo(872, y1 - 376); p.lineTo(846, y1 - 368); p.closePath(); }), '#e8b43c', { lead: 2, glow: .2 + .6 * nl });
  for (const px of [190, 260]) glass(c, P(p => { p.moveTo(px, y1 - 120); p.quadraticCurveTo(px + 6, y1 - 200, px + 12, y1 - 260); p.lineTo(px + 20, y1 - 260); p.quadraticCurveTo(px + 12, y1 - 200, px + 8, y1 - 120); p.closePath(); for (let k = 0; k < 5; k++) { const a = -2.6 + k * .55; p.moveTo(px + 16, y1 - 262); p.quadraticCurveTo(px + 16 + Math.cos(a) * 40, y1 - 262 + Math.sin(a) * 40 - 10, px + 16 + Math.cos(a) * 70, y1 - 262 + Math.sin(a) * 70 + 14); p.lineTo(px + 16, y1 - 256); p.closePath(); } }), '#2f4a2a', { lead: 3 });
  const walk = seg(t, 16.8, 21.4);
  for (let i = 0; i < 3; i++) { const x = lerp(820, 330, walk) - i * 150 + 120; if (x < 180 || x > 760) continue; bearer(c, x, y1 - 124, .95, t * 5.2 + i * 1.7, 1 - ss(seg(t, 20.2, 20.6))); }
}
export function sceneB(c, t) {
  pat();
  c.fillStyle = '#15100c'; c.fillRect(0, 0, W, H);
  c.save(); c.strokeStyle = 'rgba(0,0,0,.45)'; c.lineWidth = 3; for (let y = 0; y < H; y += 96) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); for (let x = (y / 96) % 2 ? 0 : 90; x < W; x += 180) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 96); c.stroke(); } } c.restore();
  texture(c, P(p => p.rect(0, 0, W, H)), BLOTP, .25, 'overlay');
  // spill of coloured light on the wall and sill
  const sg = c.createRadialGradient(540, 1300, 50, 540, 1400, 700); sg.addColorStop(0, 'rgba(240,160,80,.22)'); sg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = sg; c.fillRect(0, 900, W, 1020);
  // camera: out of Mahaprabhu's left pupil, then a slow drift down to the frieze
  const walk = seg(t, 16.8, 21.4), bx = lerp(820, 330, walk) + 120, by = 1004;
  let fx, fy, sx, sy, z;
  if (t < 18.4) { const zm = 11 * zAt(Math.min(t, 16.55)) / 27.6, u = eio(seg(t, 16.55, 18.4)); z = Math.exp(lerp(Math.log(zm), 0, u)); fx = 449.8; fy = 572.4; sx = lerp(442, 449.8, u); sy = lerp(570, 572.4, u); }
  else if (t < 20.2) { z = 1; fx = sx = 540; fy = sy = 760; }
  else { const u = eio(seg(t, 20.2, 21.15)); z = Math.exp(lerp(0, Math.log(4.1), u)); fx = lerp(540, bx, u); fy = lerp(760, by, u); sx = 540; sy = lerp(760, 560, u); }
  c.save(); c.translate(sx, sy); c.scale(z, z); c.translate(-fx, -fy);
  const win = P(WIN);
  c.save(); c.clip(win); c.fillStyle = '#1a1420'; c.fillRect(0, 0, W, H); halo(c);
  glass(c, P(p => p.rect(130, 880, 820, 30)), '#3b2a1a', { lead: 5 });
  frieze(c, t);
  jagannath(c, 540, 600, .92, ss(seg(t, 17.5, 17.9)));
  c.restore();
  c.save(); c.lineWidth = 22; c.strokeStyle = '#2a1e14'; c.stroke(win); c.lineWidth = 3; c.strokeStyle = 'rgba(200,160,100,.25)'; c.stroke(win); c.restore();
  const bl = c.createRadialGradient(540, 640, 80, 540, 700, 700); bl.addColorStop(0, 'rgba(255,200,120,.16)'); bl.addColorStop(1, 'rgba(255,200,120,0)'); c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = bl; c.fillRect(0, 0, W, 1300); c.restore();
  paper(c, P(p => p.rect(100, 1250, 880, 34)), '#3a2a1c', 1.5);
  c.restore();
}

// ---------- C · paper lightbox at night: told in hands ----------
export function lb(c, path, col, o = {}) {   // a dark cut sheet in front of the lit paper: soft cast shadow behind, warm rim on its edge
  c.save(); c.shadowColor = 'rgba(30,8,2,.55)'; c.shadowBlur = 14 * (o.d ?? 1); c.shadowOffsetY = 4; c.fillStyle = col; c.fill(path, 'evenodd'); c.restore();
  texture(c, path, FIBP, .2);
  if (o.glowCol) { texture(c, path, BLOTP, .35, 'overlay'); c.save(); c.clip(path, 'evenodd'); c.globalCompositeOperation = 'lighter'; c.globalAlpha *= o.glow ?? .25; c.fillStyle = o.glowCol; c.fill(path); c.restore(); }
  c.save(); c.clip(path, 'evenodd'); c.lineWidth = o.rim ?? 3; c.strokeStyle = o.rimCol || 'rgba(255,170,90,.35)'; c.stroke(path); c.restore();
}
export function litPaper(c, x, y, r, warm = 1) {
  const g = c.createRadialGradient(x, y, 20, x, y, r); g.addColorStop(0, '#ffe3a8'); g.addColorStop(.35, '#f0a95a'); g.addColorStop(.75, '#8a3d1a'); g.addColorStop(1, '#2a0e06');
  c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600); texture(c, P(p => p.rect(-300, -300, W + 600, H + 600)), BLOTP, .4, 'overlay'); texture(c, P(p => p.rect(-300, -300, W + 600, H + 600)), FIBP, .25);
}
export function bangleHand(c, x, y, s, rot, o = {}) {   // Aai's hand coming down from the upper right: sari sleeve, red and gold bangles, fingers relaxed
  c.save(); c.translate(x, y); c.rotate(rot); const S = v => v * s;
  lb(c, P(p => { p.moveTo(S(40), -S(40)); p.bezierCurveTo(S(150), -S(200), S(300), -S(420), S(420), -S(900)); p.lineTo(S(560), -S(900)); p.bezierCurveTo(S(400), -S(400), S(240), -S(160), S(110), S(10));
    p.bezierCurveTo(S(80), S(60), S(40), S(80), S(0), S(84)); p.lineTo(-S(70), S(82)); p.quadraticCurveTo(-S(84), S(74), -S(70), S(64)); p.lineTo(-S(20), S(56));
    p.lineTo(-S(86), S(52)); p.quadraticCurveTo(-S(100), S(42), -S(84), S(34)); p.lineTo(-S(24), S(30)); p.lineTo(-S(80), S(18)); p.quadraticCurveTo(-S(92), S(6), -S(74), 0); p.lineTo(-S(20), S(4));
    p.lineTo(-S(60), -S(18)); p.quadraticCurveTo(-S(70), -S(30), -S(52), -S(32)); p.bezierCurveTo(-S(20), -S(26), S(10), -S(36), S(40), -S(40)); p.closePath(); }), '#3a1a10', { rimCol: 'rgba(255,190,110,.55)' });
  for (let k = 0; k < 5; k++) { const yy = -S(150) - k * S(22), xx = S(118) + k * S(13); lb(c, P(p => { p.moveTo(xx - S(78), yy + S(30)); p.quadraticCurveTo(xx, yy + S(50), xx + S(68), yy - S(4)); p.lineTo(xx + S(66), yy - S(16)); p.quadraticCurveTo(xx, yy + S(36), xx - S(80), yy + S(18)); p.closePath(); }), k % 2 ? '#d9a23c' : '#b3261e', { glowCol: k % 2 ? '#ffd27a' : '#ff5a3a', glow: .35, rim: 1 }); }
  lb(c, P(p => { p.moveTo(S(230), -S(300)); p.bezierCurveTo(S(330), -S(420), S(380), -S(600), S(420), -S(900)); p.lineTo(S(700), -S(900)); p.bezierCurveTo(S(560), -S(560), S(420), -S(380), S(300), -S(250)); p.closePath(); }), '#7e1a14', { glowCol: '#ff4a2a', glow: .3 });
  c.restore();
}
export function kidHand(c, x, y, s, grip, grow = 0) {   // a child's hand from below gripping something at (x, y); grows into a man's hand when grow -> 1
  const k = lerp(1, 1.55, grow); c.save(); c.translate(x, y); c.scale(s * k, s * k);
  lb(c, P(p => { p.moveTo(-34, 700); p.bezierCurveTo(-36, 300, -40, 120, -38, 40); p.bezierCurveTo(-46, 10, -44, -20, -30, -30); p.lineTo(-26, -6 + 10 * (1 - grip)); p.lineTo(-14, -38); p.lineTo(-4, -8 + 10 * (1 - grip));
    p.lineTo(8, -38); p.lineTo(16, -6 + 10 * (1 - grip)); p.lineTo(28, -32); p.bezierCurveTo(40, -20, 40, 10, 36, 40); p.bezierCurveTo(38, 120, 36, 300, 34, 700); p.closePath(); }), grow > .5 ? '#2c160c' : '#33190e', { rimCol: 'rgba(255,190,110,.5)' });
  lb(c, P(p => p.rect(-38, 150 + 40 * grow, 76, 16)), '#c43a26', { glowCol: '#ff6a3a', glow: .3 * (1 - grow), rim: 1 });
  c.restore();
}
export function homeBasket(c, x, y, s, a) {   // their home, cut in paper, its window lit, settling into the basket
  if (a <= 0) return; c.save(); c.globalAlpha *= a; const S = v => v * s;
  lb(c, P(p => { p.moveTo(x - S(70), y); p.lineTo(x - S(70), y - S(70)); p.lineTo(x - S(96), y - S(70)); p.lineTo(x, y - S(150)); p.lineTo(x + S(96), y - S(70)); p.lineTo(x + S(70), y - S(70)); p.lineTo(x + S(70), y); p.closePath();
    p.rect(x - S(26), y - S(56), S(22), S(26)); p.rect(x + S(14), y - S(46), S(24), S(46)); }), '#2a1208');
  c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,200,110,.85)'; c.fillRect(x - S(26), y - S(56), S(22), S(26)); c.fillRect(x + S(14), y - S(46), S(24), S(46)); c.restore();
  c.restore();
}
export function lbBasket(c, x, y, s) { const S = v => v * s; lb(c, P(p => { p.moveTo(x - S(110), y - S(90)); p.lineTo(x + S(110), y - S(90)); p.bezierCurveTo(x + S(104), y - S(20), x + S(70), y, x, y); p.bezierCurveTo(x - S(70), y, x - S(104), y - S(20), x - S(110), y - S(90)); p.closePath();
  for (let k = 0; k < 4; k++) { const yy = y - S(74) + k * S(18); p.moveTo(x - S(90) + k * S(8), yy); p.lineTo(x + S(90) - k * S(8), yy); p.lineTo(x + S(90) - k * S(8), yy + S(6)); p.lineTo(x - S(90) + k * S(8), yy + S(6)); p.closePath(); } }), '#2e1409'); }
export function bentPole(c, x0, x1, y, sag, col = '#3a1c0c') {   // the bamboo pole as a bending curve; returns its point at u
  const P2 = P(p => { p.moveTo(x0, y - 10); p.quadraticCurveTo((x0 + x1) / 2, y - 10 + 2 * sag, x1, y - 10); p.lineTo(x1, y + 10); p.quadraticCurveTo((x0 + x1) / 2, y + 10 + 2 * sag, x0, y + 10); p.closePath(); });
  lb(c, P2, col, { glowCol: '#ffb35a', glow: .1 });
  return u => [lerp(x0, x1, u), y + 4 * sag * u * (1 - u)];
}
export function cord(c, x0, y0, x1, y1) { c.save(); c.strokeStyle = '#1e0c05'; c.lineWidth = 3; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke(); c.restore(); }
export function sceneC(c, t) {
  pat();
  const [wx, wy, z] = KEYS(t, [[21.2, 540, 850, 1], [22.8, 540, 850, 1.04], [24.0, 800, 895, 1.35], [24.9, 800, 895, 1.35], [26.2, 330, 900, 1.3], [28.9, 340, 895, 1.36], [30.4, 540, 830, 1], [32.6, 540, 830, 1.03]]);
  const dawn = ss(seg(t, 30.6, 32.4));
  c.save(); cam(c, wx, wy, z);
  litPaper(c, 540, 820, 1150);
  if (dawn > 0) { c.save(); c.globalAlpha = dawn * .6; c.globalCompositeOperation = 'screen'; const g = c.createLinearGradient(0, 300, 0, 1250); g.addColorStop(0, '#ffe9b8'); g.addColorStop(1, '#ff9e5a'); c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600); c.restore(); }
  // distant village on the lit paper: palms and roofs (a paler, farther sheet)
  lb(c, P(p => { p.moveTo(100, 1260); p.lineTo(100, 1150); for (let k = 0; k < 7; k++) { const x = 160 + k * 120, h = 50 + 30 * hh(k); p.lineTo(x - 50, 1150); p.lineTo(x, 1150 - h); p.lineTo(x + 50, 1150); } p.lineTo(980, 1150); p.lineTo(980, 1260); p.closePath();
    for (const px of [230, 700, 830]) { p.moveTo(px - 5, 1150); p.quadraticCurveTo(px, 1050, px + 10, 980); p.lineTo(px + 16, 980); p.quadraticCurveTo(px + 8, 1050, px + 5, 1150); p.closePath();
      for (let k = 0; k < 6; k++) { const a = -2.8 + k * .5; p.moveTo(px + 13, 978); p.quadraticCurveTo(px + 13 + Math.cos(a) * 50, 970 + Math.sin(a) * 50 - 12, px + 13 + Math.cos(a) * 86, 978 + Math.sin(a) * 86 + 16); p.lineTo(px + 13, 984); p.closePath(); } } }), '#7a3818', { rimCol: 'rgba(255,200,130,.2)' });
  // the doorway of the house (the same arch as the morning, now lit from behind), a crescent moon cut above
  lb(c, P(p => { p.rect(-300, -300, W + 600, H + 600); archP(p, 0); p.moveTo(210, 262); p.arc(210, 300, 38, -Math.PI / 2, Math.PI / 2, true); p.bezierCurveTo(186, 320, 186, 280, 210, 262); p.closePath(); }), '#241007', { d: 2.5 });
  c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,236,190,.18)'; c.beginPath(); c.arc(200, 300, 70, 0, 7); c.fill(); c.restore();
  lb(c, P(p => p.rect(-300, 1250, W + 600, 900)), '#160803', { d: 2 });
  // the bhara on its hook, still tipped toward the eldest; the house settles into his basket and the pole bends
  const hb = ss(seg(t, 27.5, 28.7)), sag = 26 * hb + 6, lift = eio(seg(t, 30.6, 31.8));
  const tilt = lerp(-.12, 0, ss(seg(t, 24.9, 26.4))) * (1 - lift), hy = lerp(560, 500, lift);
  c.save(); c.translate(540, hy); c.rotate(tilt); c.translate(-540, -hy);
  if (lift < 1) { c.save(); c.globalAlpha *= 1 - lift; cord(c, 540, 250, 540, hy - 8); lb(c, P(p => { p.moveTo(528, 250); p.lineTo(552, 250); p.lineTo(552, 270); p.lineTo(528, 270); p.closePath(); }), '#3a1c0c'); c.restore(); }
  const at = bentPole(c, 170, 910, hy, sag);
  for (const [u, s, house] of [[.04, 1, true], [.96, .92, false]]) { const [x, y] = at(u), by = y + 250;
    cord(c, x, y, x - 92 * s, by - 90 * s); cord(c, x, y, x + 92 * s, by - 90 * s);
    if (house) homeBasket(c, x, by - 92 + 260 * 0, 1.05, hb), (hb < 1 && hb > 0) && null;
    if (!house) { const pa = eo(seg(t, 23.3, 24.2)) * (1 - ss(seg(t, 26.6, 27.4)));   // Aai's pallu: crimson, gold border, drifting over the younger's empty basket
      if (pa > 0) { c.save(); c.globalAlpha *= Math.min(1, pa * 1.4); const dx = lerp(420, 0, pa), sw = Math.sin(t * 1.6) * 10;
        const X = x + dx + sw * .5, Y = by;   // Aai's pallu: a broad drape falling down the right of the doorway, its gold border brushing the younger's empty basket
        const edge = [[860 + dx, -80], [800 + dx + sw * .3, 300], [X - 70, Y - 260], [X - 40, Y + 40]];
        const pal = P(p => { p.moveTo(...edge[0]); p.bezierCurveTo(...edge[1], ...edge[2], ...edge[3]); p.bezierCurveTo(X + 60, Y + 120, 1100 + dx, Y + 60, 1300, Y + 120); p.lineTo(1300, -80); p.closePath(); });
        lb(c, pal, '#7a1810', { glowCol: '#ff3a24', glow: .42 });
        c.save(); c.clip(pal); c.strokeStyle = 'rgba(40,6,4,.28)'; c.lineWidth = 7; for (let k = 1; k < 5; k++) { c.beginPath(); c.moveTo(860 + dx + k * 70, -80); c.bezierCurveTo(800 + dx + k * 80, 300, X - 40 + k * 70, Y - 200, X + k * 60, Y + 80); c.stroke(); }
        c.lineWidth = 22; c.strokeStyle = '#c89432'; c.beginPath(); c.moveTo(edge[0][0] + 8, edge[0][1]); c.bezierCurveTo(edge[1][0] + 8, edge[1][1], edge[2][0] + 8, edge[2][1], edge[3][0] + 8, edge[3][1]); c.stroke();
        c.lineWidth = 5; c.strokeStyle = '#7a1810'; c.beginPath(); c.moveTo(edge[0][0] + 22, edge[0][1]); c.bezierCurveTo(edge[1][0] + 22, edge[1][1], edge[2][0] + 22, edge[2][1], edge[3][0] + 22, edge[3][1]); c.stroke(); c.restore();
        c.restore(); } }
    lbBasket(c, x, by, s);
  }
  c.restore();
  // "and he truly did": a man's head and shoulders rise into the doorway from below and take the pole off the hook
  if (lift > 0) { const y = lerp(1500, hy + 18, lift);
    lb(c, P(p => { p.moveTo(250, y + 1600); p.bezierCurveTo(250, y + 300, 270, y + 90, 340, y + 50); p.bezierCurveTo(420, y + 16, 490, y + 12, 506, y - 6); p.lineTo(508, y - 40);
      p.bezierCurveTo(484, y - 58, 478, y - 110, 486, y - 140); p.bezierCurveTo(496, y - 182, 584, y - 182, 594, y - 140); p.bezierCurveTo(602, y - 110, 596, y - 58, 572, y - 40); p.lineTo(574, y - 6);
      p.bezierCurveTo(590, y + 12, 660, y + 16, 740, y + 50); p.bezierCurveTo(810, y + 90, 830, y + 300, 830, y + 1600); p.closePath(); ell(p, 482, y - 100, 6, 14); ell(p, 598, y - 100, 6, 14); }), '#170904', { d: 2, rimCol: 'rgba(255,200,130,.6)', rim: 4 }); lb(c, P(p => p.rect(-300, 1250, W + 600, 900)), '#160803', { d: 2 }); }
  c.restore();
  const vg = c.createRadialGradient(540, 900, 300, 540, 960, 1250); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(6,2,1,.55)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}


export { FIBP, BLOTP, FIB, BLOT, SKIN };
