// Prathamashtami v3, first half: A paper-cut (day) · B stained glass (Mahaprabhu) · C watercolour (night). The constant: the bhara pole.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d');
const Q = new URLSearchParams(location.search);
const P = f => { const p = new Path2D(); f(p); return p; };
const ell = (p, x, y, rx, ry, r = 0) => { p.moveTo(x + rx * Math.cos(r), y + rx * Math.sin(r)); p.ellipse(x, y, rx, ry, r, 0, Math.PI * 2); };
const poly = (p, pts) => { p.moveTo(...pts[0]); for (const q of pts.slice(1)) p.lineTo(...q); p.closePath(); };
const ei = x => { x = clamp(x); return x * x * x; };

// ---------- textures ----------
function noiseTex(n, sc, amp, seed) { const c = mk(n, n), g = c.getContext('2d'), d = g.createImageData(n, n);
  for (let i = 0; i < n * n; i++) { const v = 128 + (hh(i * .37 + seed) - .5) * amp; d.data[i * 4] = d.data[i * 4 + 1] = d.data[i * 4 + 2] = v; d.data[i * 4 + 3] = 255; }
  g.putImageData(d, 0, 0); if (sc > 0) { const c2 = mk(n, n), g2 = c2.getContext('2d'); g2.filter = `blur(${sc}px)`; g2.drawImage(c, 0, 0); g2.filter = 'none'; g2.globalAlpha = .5; g2.drawImage(c, 0, 0); return c2; } return c; }
const FIB = noiseTex(512, 0.6, 90, 1), BLOT = noiseTex(512, 7, 255, 7);
let FIBP, BLOTP; const pat = () => { FIBP ||= ctx.createPattern(FIB, 'repeat'); BLOTP ||= ctx.createPattern(BLOT, 'repeat'); };
function texture(c, path, p, a, op = 'multiply', rule = 'evenodd') { c.save(); c.clip(path, rule); c.globalCompositeOperation = op; c.globalAlpha *= a; c.fillStyle = p; c.fillRect(-2000, -2000, 5000, 6000); c.restore(); }

// ---------- A · layered paper ----------
function paper(c, path, fill, d = 1, o = {}) {
  c.save(); c.shadowColor = `rgba(45,16,6,${o.sh ?? .42})`; c.shadowBlur = 9 * d; c.shadowOffsetX = 3 * d; c.shadowOffsetY = 6 * d; c.fillStyle = fill; c.fill(path, 'evenodd'); c.restore();
  texture(c, path, FIBP, .22);
  c.save(); c.clip(path, 'evenodd'); c.translate(1.4, 1.6); c.lineWidth = 2.4; c.strokeStyle = 'rgba(255,246,224,.32)'; c.stroke(path); c.restore();
}
const SKIN = '#9a5d3c', SKIN2 = '#86492d';
function foot(p, x, y, s, flip) {   // a bare foot seen from the front, toes forward
  const k = flip ? -1 : 1, X = u => x + u * s * k;
  p.moveTo(X(-20), y - 70 * s); p.bezierCurveTo(X(-24), y - 30 * s, X(-34), y - 14 * s, X(-34), y - 2 * s);
  p.quadraticCurveTo(X(-32), y + 8 * s, X(-18), y + 8 * s); p.lineTo(X(26), y + 8 * s); p.quadraticCurveTo(X(40), y + 6 * s, X(38), y - 8 * s);
  p.bezierCurveTo(X(36), y - 22 * s, X(24), y - 30 * s, X(20), y - 70 * s); p.closePath();
}
function legs(c, x, y, s, hemY, hem, border) {   // a child's two shins and feet, standing; hem cloth above
  const shin = P(p => { for (const dx of [-40, 40]) { const X = x + dx * s; p.moveTo(X - 19 * s, hemY); p.bezierCurveTo(X - 23 * s, lerp(hemY, y, .5), X - 17 * s, y - 80 * s, X - 16 * s, y - 60 * s); p.lineTo(X + 16 * s, y - 60 * s); p.bezierCurveTo(X + 17 * s, y - 80 * s, X + 23 * s, lerp(hemY, y, .5), X + 19 * s, hemY); p.closePath(); } });
  paper(c, shin, SKIN, 1.2);
  paper(c, P(p => { foot(p, x - 40 * s, y, s, false); foot(p, x + 40 * s, y, s, true); }), SKIN2, 1.2);
  c.save(); c.fillStyle = 'rgba(236,206,176,.55)'; for (const dx of [-40, 40]) for (let k = 0; k < 4; k++) { const tx = x + dx * s + (dx < 0 ? 1 : -1) * (-22 + k * 12) * s; c.beginPath(); c.ellipse(tx, y + 2 * s, (k ? 4 : 6) * s, 3 * s, 0, 0, 7); c.fill(); } c.restore();
  const h = P(p => { p.moveTo(x - 86 * s, hemY - 140 * s); p.lineTo(x + 86 * s, hemY - 140 * s); p.quadraticCurveTo(x + 92 * s, hemY - 40 * s, x + 84 * s, hemY + 6 * s); p.quadraticCurveTo(x, hemY + 16 * s, x - 84 * s, hemY + 6 * s); p.quadraticCurveTo(x - 92 * s, hemY - 40 * s, x - 86 * s, hemY - 140 * s); p.closePath(); });
  paper(c, h, hem, 1.6);
  if (border) { const b = P(p => { p.moveTo(x - 85 * s, hemY - 8 * s); p.quadraticCurveTo(x, hemY + 4 * s, x + 85 * s, hemY - 8 * s); p.lineTo(x + 84 * s, hemY + 6 * s); p.quadraticCurveTo(x, hemY + 16 * s, x - 84 * s, hemY + 6 * s); p.closePath(); }); paper(c, b, border, .6, { sh: .2 }); }
}
function basket(c, x, y, s, fill, content) {   // woven cane basket hanging from three cords meeting at (x, y)
  const top = y + 190 * s, bw = 128 * s, bh = 112 * s;
  c.save(); c.strokeStyle = '#3d2414'; c.lineWidth = 2.4 * s; c.beginPath(); for (const dx of [-1, 0, 1]) { c.moveTo(x, y); c.lineTo(x + dx * bw * .92, top + (dx ? 0 : 6 * s)); } c.stroke(); c.restore();
  if (content) content(c, x, top, s, fill);
  const body = P(p => { p.moveTo(x - bw, top); p.lineTo(x + bw, top); p.bezierCurveTo(x + bw * .98, top + bh * .7, x + bw * .62, top + bh, x, top + bh); p.bezierCurveTo(x - bw * .62, top + bh, x - bw * .98, top + bh * .7, x - bw, top); p.closePath(); });
  paper(c, body, '#b98243', 1.4);
  c.save(); c.clip(body); c.strokeStyle = 'rgba(92,52,20,.55)'; c.lineWidth = 2.2 * s; for (let k = 1; k < 7; k++) { c.beginPath(); c.moveTo(x - bw * 1.1, top + k * bh / 7); c.quadraticCurveTo(x, top + k * bh / 7 + 10 * s, x + bw * 1.1, top + k * bh / 7); c.stroke(); }
  c.strokeStyle = 'rgba(244,214,160,.35)'; c.lineWidth = 1.4 * s; for (let k = -9; k <= 9; k++) { c.beginPath(); c.moveTo(x + k * 15 * s, top); c.lineTo(x + k * 11 * s, top + bh); c.stroke(); } c.restore();
  paper(c, P(p => { p.roundRect(x - bw - 6 * s, top - 9 * s, 2 * bw + 12 * s, 17 * s, 8 * s); }), '#8c5a2a', 1);
}
function gifts(c, x, top, s, f) {   // heaped: folded new cloth (red, gold border), green coconut, bananas
  if (f <= 0) return; const up = (1 - f) * 120 * s;
  c.save(); c.translate(0, up); c.globalAlpha *= clamp(f * 2);
  paper(c, P(p => ell(p, x + 62 * s, top - 30 * s, 50 * s, 44 * s, -.3)), '#5f7b2e', 1.2);
  paper(c, P(p => { for (let k = 0; k < 4; k++) { const a = -2.3 + k * .18; p.moveTo(x - 100 * s, top - 6 * s); p.quadraticCurveTo(x - 90 * s + Math.cos(a) * 30 * s, top - 90 * s - k * 6 * s, x - 30 * s + k * 8 * s, top - 100 * s - k * 8 * s); p.quadraticCurveTo(x - 60 * s, top - 60 * s, x - 76 * s, top - 4 * s); p.closePath(); } }), '#e0b23c', 1.1);
  paper(c, P(p => p.roundRect(x - 78 * s, top - 64 * s, 120 * s, 58 * s, 7 * s)), '#a8261d', 1.3);
  paper(c, P(p => p.rect(x - 78 * s, top - 22 * s, 120 * s, 12 * s)), '#e3b65a', .4, { sh: .2 });
  c.restore();
}
function pole(c, x, y, ang, len, s) {   // bamboo kandha with nodes
  c.save(); c.translate(x, y); c.rotate(ang);
  const b = P(p => p.roundRect(-len / 2, -11 * s, len, 22 * s, 11 * s)); paper(c, b, '#c9a259', 1.6);
  c.save(); c.clip(b); c.fillStyle = 'rgba(255,240,200,.35)'; c.fillRect(-len / 2, -8 * s, len, 5 * s); c.fillStyle = 'rgba(110,70,24,.6)'; for (let k = -3; k <= 3; k++) c.fillRect(k * 132 * s - 3 * s, -12 * s, 6 * s, 24 * s); c.restore();
  c.restore();
}
function hand(c, x, y, s, ang) {   // the uncle's hand gripping the pole from above: forearm from the top edge, brass bangle, gamuchha at the wrist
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
function smallHand(c, x, y, s, reach, open) {   // the younger's hand, entering from the right edge, palm up, reaching
  c.save(); c.translate(x, y); c.rotate(-.35 - .25 * reach);
  paper(c, P(p => { p.moveTo(700, -34 * s); p.bezierCurveTo(300, -38 * s, 120 * s, -30 * s, 40 * s, -26 * s); p.lineTo(40 * s, 26 * s); p.bezierCurveTo(120 * s, 28 * s, 300, 34 * s, 700, 40 * s); p.closePath(); }), '#3e4c6e', 1.4);
  paper(c, P(p => { p.moveTo(52 * s, -22 * s); p.lineTo(0, -24 * s); p.bezierCurveTo(-30 * s, -26 * s, -44 * s, -30 * s, -70 * s, -34 * s - 10 * open * s); p.quadraticCurveTo(-80 * s, -30 * s, -72 * s, -20 * s);
    p.lineTo(-34 * s, -10 * s); p.lineTo(-76 * s, -6 * s - 6 * open * s); p.quadraticCurveTo(-84 * s, 2 * s, -74 * s, 8 * s); p.lineTo(-36 * s, 6 * s); p.lineTo(-68 * s, 18 * s + 4 * open * s);
    p.quadraticCurveTo(-74 * s, 28 * s, -62 * s, 30 * s); p.lineTo(-20 * s, 22 * s); p.quadraticCurveTo(-16 * s, 34 * s, -40 * s, 44 * s + 8 * open * s); p.quadraticCurveTo(-42 * s, 54 * s, -28 * s, 52 * s); p.bezierCurveTo(0, 42 * s, 30 * s, 30 * s, 52 * s, 24 * s); p.closePath(); }), SKIN, 1.2);
  paper(c, P(p => p.roundRect(30 * s, -30 * s, 28 * s, 60 * s, 6 * s)), '#c43a26', .5, { sh: .2 });
  c.restore();
}
const archP = (p, i, R = 400, cx = 540, cy = 660, bot = 1250) => { p.moveTo(cx - R + i, bot); p.lineTo(cx - R + i, cy); p.arc(cx, cy, R - i, Math.PI, 0); p.lineTo(cx + R - i, bot); p.closePath(); };
function chitaArch(c, inside) {   // a doorway of nested paper arches receding into the warm dark room; a scalloped, punched first layer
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
function cam(c, wx, wy, z, sx = 540, sy = 850) { c.translate(sx, sy); c.scale(z, z); c.translate(-wx, -wy); }
const KEYS = (t, ks) => { let i = 0; while (i < ks.length - 2 && t > ks[i + 1][0]) i++; const [t0, ...a] = ks[i], [t1, ...b] = ks[i + 1], u = eio(seg(t, t0, t1)); return a.map((v, k) => k === 2 ? Math.exp(lerp(Math.log(v), Math.log(b[k]), u)) : lerp(v, b[k], u)); };
function peekFace(c, t) {   // the younger, half hidden by the door frame: hair fringe, brow, one eye watching
  const a = ss(seg(t, 14.6, 15.2)); if (a <= 0) return; const dx = lerp(90, 0, a), ex = 770 + dx, ey = 800;
  paper(c, P(p => { p.moveTo(ex - 70, 1250); p.bezierCurveTo(ex - 76, 1000, ex - 92, 880, ex - 78, 790); p.bezierCurveTo(ex - 66, 720, ex - 20, 690, ex + 60, 690); p.lineTo(ex + 200, 690); p.lineTo(ex + 200, 1250); p.closePath(); }), '#6a3a24', 1.4);
  paper(c, P(p => { p.moveTo(ex - 60, 600); p.bezierCurveTo(ex - 20, 560, ex + 120, 560, ex + 200, 600); p.lineTo(ex + 200, 730); for (let k = 0; k < 7; k++) { const x = ex + 180 - k * 38; p.quadraticCurveTo(x - 8, 752 - (k % 2) * 12, x - 30, 726 + (k % 3) * 6); } p.bezierCurveTo(ex - 100, 730, ex - 104, 660, ex - 60, 600); p.closePath(); }), '#1c1210', 1.6);
  paper(c, P(p => { p.moveTo(ex - 46, ey - 44); p.quadraticCurveTo(ex, ey - 60, ex + 52, ey - 46); p.lineTo(ex + 50, ey - 38); p.quadraticCurveTo(ex, ey - 50, ex - 44, ey - 36); p.closePath(); }), '#2a1a14', .6, { sh: .2 });
  const look = Math.sin(t * .8) * 3, blink = Math.max(0, 1 - Math.abs(t - 15.95) / .07);
  const eyeP = P(p => { p.moveTo(ex - 50, ey); p.quadraticCurveTo(ex, ey - 34 * (1 - blink), ex + 50, ey - 2); p.quadraticCurveTo(ex, ey + 26 * (1 - blink), ex - 50, ey); p.closePath(); });
  paper(c, eyeP, '#f3ead8', .5, { sh: .25 });
  c.save(); c.clip(eyeP); c.fillStyle = '#4a2a18'; c.beginPath(); c.arc(ex - 6 + look, ey - 3, 21, 0, 7); c.fill(); c.fillStyle = '#0c0606'; c.beginPath(); c.arc(ex - 6 + look, ey - 3, 11, 0, 7); c.fill();
  c.fillStyle = 'rgba(255,250,236,.9)'; c.beginPath(); c.arc(ex - 12 + look, ey - 10, 4.5, 0, 7); c.fill(); c.restore();
  c.save(); c.strokeStyle = '#1c1210'; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(ex - 50, ey); c.quadraticCurveTo(ex, ey - 34 * (1 - blink), ex + 50, ey - 2); c.stroke(); c.restore();
}
function aarati(c, t, bx, by) {   // a brass aarati plate with its flame circling the eldest's basket, leaving a gold arc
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
function newDress(c, t, bx, top) {   // a new kurta lifts out of the eldest's basket and presents itself, then settles back
  const u = eo(seg(t, 5.8, 6.6)) * (1 - ei(seg(t, 7.3, 7.9))); if (u <= 0) return;
  c.save(); c.translate(bx, top - 40 - 230 * u); c.scale(.55 + .45 * u, .55 + .45 * u); c.globalAlpha *= clamp(u * 3);
  const k = P(p => { p.moveTo(-34, -120); p.quadraticCurveTo(0, -96, 34, -120); p.lineTo(80, -104); p.lineTo(150, -40); p.lineTo(120, -6); p.lineTo(78, -44); p.lineTo(84, 130); p.quadraticCurveTo(0, 142, -84, 130); p.lineTo(-78, -44); p.lineTo(-120, -6); p.lineTo(-150, -40); p.lineTo(-80, -104); p.closePath(); });
  paper(c, k, '#a8261d', 1.8);
  c.save(); c.clip(k); c.fillStyle = '#e3b65a'; c.fillRect(-100, 112, 200, 26); c.fillRect(-6, -110, 12, 110); c.save(); c.translate(135, -23); c.rotate(.73); c.fillRect(-26, -6, 52, 14); c.restore(); c.save(); c.translate(-135, -23); c.rotate(-.73); c.fillRect(-26, -6, 52, 14); c.restore();
  c.fillStyle = 'rgba(255,214,120,.8)'; for (let j = 0; j < 5; j++) { c.beginPath(); c.arc(-50 + j * 25, 60, 4, 0, 7); c.fill(); } c.restore();
  c.save(); c.strokeStyle = '#e3b65a'; c.lineWidth = 6; c.beginPath(); c.moveTo(-34, -120); c.quadraticCurveTo(0, -96, 34, -120); c.stroke(); c.restore();
  c.restore();
}
function enduri(c, t, x, y) {   // the turmeric leaf rises out of the basket and opens: enduri pitha, a curl of steam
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
function sceneA(c, t) {
  pat();
  // camera keys: [t, worldX, worldY, zoom] — world point shown at screen (540, 850)
  const ex = 770, ey = 800;
  const [wx, wy, z] = KEYS(t, [[0, 540, 850, 1], [4.4, 540, 830, 1.06], [5.4, 360, 880, 1.3], [7.7, 360, 880, 1.3], [8.6, 540, 880, 1], [10.0, 540, 900, 1], [11.0, 330, 1000, 1.45], [13.4, 330, 1000, 1.5],
    [14.4, 830, 1000, 1.45], [15.2, ex, ey, 2.4], [15.75, ex - 6, ey - 3, 2.5], [16.55, ex - 6, ey - 3, 60]]);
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
  if (reach * (1 - drop) + back > 0.01) smallHand(c, hx, hy2, 1.35, Math.max(reach * (1 - drop), back), 1 - .6 * drop * (1 - back));
  c.restore();
}
// ---------- B · stained glass ----------
function glass(c, path, col, o = {}) {
  c.save(); c.fillStyle = col; c.fill(path, 'evenodd'); c.restore();
  texture(c, path, BLOTP, o.tex ?? .28, 'overlay'); texture(c, path, FIBP, .12, 'multiply');
  if (o.glow) { c.save(); c.clip(path, 'evenodd'); c.globalCompositeOperation = 'lighter'; c.globalAlpha = o.glow; c.fillStyle = col; c.fill(path); c.restore(); }
  c.save(); c.lineJoin = 'round'; c.strokeStyle = '#17110c'; c.lineWidth = o.lead ?? 7; c.stroke(path); c.strokeStyle = 'rgba(160,130,90,.35)'; c.lineWidth = 1.4; c.translate(-1, -1); c.stroke(path); c.restore();
}
const WIN = p => { p.moveTo(130, 1250); p.lineTo(130, 670); p.arc(540, 670, 410, Math.PI, 0); p.lineTo(950, 1250); p.closePath(); };
function halo(c) {   // radiating saffron-to-indigo panes behind the face
  const cx = 540, cy = 600, n = 18;
  for (let r = 0; r < 4; r++) for (let k = 0; k < n; k++) {
    const r0 = [0, 300, 420, 560][r], r1 = [300, 420, 560, 900][r], a0 = -Math.PI / 2 + (k + (r % 2) * .5) * 2 * Math.PI / n, a1 = a0 + 2 * Math.PI / n;
    const pth = P(p => { p.moveTo(cx + r0 * Math.cos(a0), cy + r0 * Math.sin(a0)); p.arc(cx, cy, r1, a0, a1); p.arc(cx, cy, r0, a1, a0, true); p.closePath(); });
    const cols = [['#f0b23a', '#e59a2c'], ['#d9622a', '#c8452a'], ['#7a2a5a', '#5a2a6a'], ['#2a3a7a', '#1f2c66']][r];
    glass(c, pth, cols[k % 2], { glow: .18 - r * .04 });
  }
}
function jagannath(c, cx, cy, s, lit) {   // Mahaprabhu in glass: dark face, great round eyes, tilak, red smile, gold crown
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
function bearer(c, x, y, s, ph, ba = 1) {   // a bearer in dark glass: pole on the shoulder, two gold baskets swinging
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
function rekha(p, x, y, s) { const S = v => v * s; p.moveTo(x - S(44), y); p.lineTo(x - S(40), y - S(70)); p.bezierCurveTo(x - S(40), y - S(140), x - S(26), y - S(176), x - S(14), y - S(184)); p.lineTo(x - S(26), y - S(186)); p.quadraticCurveTo(x, y - S(204), x + S(26), y - S(186)); p.lineTo(x + S(14), y - S(184));
  p.bezierCurveTo(x + S(26), y - S(176), x + S(40), y - S(140), x + S(40), y - S(70)); p.lineTo(x + S(44), y); p.closePath(); p.moveTo(x - S(5), y - S(196)); p.quadraticCurveTo(x, y - S(222), x + S(5), y - S(196)); p.closePath(); }
function frieze(c, t) {   // Niali to Srimandir along the Prachi: dawn bands, river, temple, bearers walking toward the face
  const y0 = 910, y1 = 1250;
  const bands = ['#f3c46a', '#eaa456', '#d9784a', '#b9563e'];
  for (let k = 0; k < 4; k++) glass(c, P(p => { const a = y0 + k * 52, b = a + 52; p.moveTo(130, a); for (let x = 130; x <= 950; x += 82) p.lineTo(x, a + (k ? 6 * Math.sin(x * .02 + k) : 0)); p.lineTo(950, b); p.lineTo(130, b); p.closePath(); }), bands[k], { glow: .25 });
  for (let k = 0; k < 2; k++) glass(c, P(p => { const a = y1 - 120 + k * 60; p.moveTo(130, a); for (let x = 130; x <= 950; x += 40) p.lineTo(x, a + 8 * Math.sin(x * .04 + k * 2 + t * .8)); p.lineTo(950, a + 60); p.lineTo(130, a + 60); p.closePath(); }), k ? '#1f3f6e' : '#2d5a8a', { glow: .15 });
  const nl = ss(seg(t, 20.1, 20.7));
  glass(c, P(p => rekha(p, 846, y1 - 120, 1.05)), '#3a2440', { glow: .5 * nl });
  glass(c, P(p => { p.moveTo(846, y1 - 352); p.lineTo(846, y1 - 384); p.lineTo(872, y1 - 376); p.lineTo(846, y1 - 368); p.closePath(); }), '#e8b43c', { lead: 2, glow: .2 + .6 * nl });
  for (const px of [190, 260]) glass(c, P(p => { p.moveTo(px, y1 - 120); p.quadraticCurveTo(px + 6, y1 - 200, px + 12, y1 - 260); p.lineTo(px + 20, y1 - 260); p.quadraticCurveTo(px + 12, y1 - 200, px + 8, y1 - 120); p.closePath(); for (let k = 0; k < 5; k++) { const a = -2.6 + k * .55; p.moveTo(px + 16, y1 - 262); p.quadraticCurveTo(px + 16 + Math.cos(a) * 40, y1 - 262 + Math.sin(a) * 40 - 10, px + 16 + Math.cos(a) * 70, y1 - 262 + Math.sin(a) * 70 + 14); p.lineTo(px + 16, y1 - 256); p.closePath(); } }), '#2f4a2a', { lead: 3 });
  const walk = seg(t, 16.8, 21.4);
  for (let i = 0; i < 3; i++) { const x = lerp(820, 330, walk) - i * 150 + 120; if (x < 180 || x > 760) continue; bearer(c, x, y1 - 124, .95, t * 5.2 + i * 1.7, 1 - ss(seg(t, 20.7, 21.0))); }
}
function sceneB(c, t) {
  pat();
  c.fillStyle = '#15100c'; c.fillRect(0, 0, W, H);
  c.save(); c.strokeStyle = 'rgba(0,0,0,.45)'; c.lineWidth = 3; for (let y = 0; y < H; y += 96) { c.beginPath(); c.moveTo(0, y); c.lineTo(W, y); c.stroke(); for (let x = (y / 96) % 2 ? 0 : 90; x < W; x += 180) { c.beginPath(); c.moveTo(x, y); c.lineTo(x, y + 96); c.stroke(); } } c.restore();
  texture(c, P(p => p.rect(0, 0, W, H)), BLOTP, .25, 'overlay');
  // spill of coloured light on the wall and sill
  const sg = c.createRadialGradient(540, 1300, 50, 540, 1400, 700); sg.addColorStop(0, 'rgba(240,160,80,.22)'); sg.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = sg; c.fillRect(0, 900, W, 1020);
  // camera: out of Mahaprabhu's left pupil, then a slow drift down to the frieze
  const walk = seg(t, 16.8, 21.4), bx = lerp(820, 330, walk) + 120, by = 1004;
  let fx, fy, sx, sy, z;
  if (t < 18.4) { const u = eio(seg(t, 16.3, 18.4)); z = Math.exp(lerp(Math.log(25), 0, u)); fx = 449.8; fy = 572.4; sx = lerp(442, 449.8, u); sy = lerp(570, 572.4, u); }
  else if (t < 20.6) { z = 1; fx = sx = 540; fy = sy = 760; }
  else { const u = eio(seg(t, 20.6, 21.3)); z = Math.exp(lerp(0, Math.log(4.1), u)); fx = lerp(540, bx, u); fy = lerp(760, by, u); sx = 540; sy = lerp(760, 560, u); }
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
function lb(c, path, col, o = {}) {   // a dark cut sheet in front of the lit paper: soft cast shadow behind, warm rim on its edge
  c.save(); c.shadowColor = 'rgba(30,8,2,.55)'; c.shadowBlur = 14 * (o.d ?? 1); c.shadowOffsetY = 4; c.fillStyle = col; c.fill(path, 'evenodd'); c.restore();
  texture(c, path, FIBP, .2);
  if (o.glowCol) { texture(c, path, BLOTP, .35, 'overlay'); c.save(); c.clip(path, 'evenodd'); c.globalCompositeOperation = 'lighter'; c.globalAlpha = o.glow ?? .25; c.fillStyle = o.glowCol; c.fill(path); c.restore(); }
  c.save(); c.clip(path, 'evenodd'); c.lineWidth = o.rim ?? 3; c.strokeStyle = o.rimCol || 'rgba(255,170,90,.35)'; c.stroke(path); c.restore();
}
function litPaper(c, x, y, r, warm = 1) {
  const g = c.createRadialGradient(x, y, 20, x, y, r); g.addColorStop(0, '#ffe3a8'); g.addColorStop(.35, '#f0a95a'); g.addColorStop(.75, '#8a3d1a'); g.addColorStop(1, '#2a0e06');
  c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600); texture(c, P(p => p.rect(-300, -300, W + 600, H + 600)), BLOTP, .4, 'overlay'); texture(c, P(p => p.rect(-300, -300, W + 600, H + 600)), FIBP, .25);
}
function bangleHand(c, x, y, s, rot, o = {}) {   // Aai's hand coming down from the upper right: sari sleeve, red and gold bangles, fingers relaxed
  c.save(); c.translate(x, y); c.rotate(rot); const S = v => v * s;
  lb(c, P(p => { p.moveTo(S(40), -S(40)); p.bezierCurveTo(S(150), -S(200), S(300), -S(420), S(420), -S(900)); p.lineTo(S(560), -S(900)); p.bezierCurveTo(S(400), -S(400), S(240), -S(160), S(110), S(10));
    p.bezierCurveTo(S(80), S(60), S(40), S(80), S(0), S(84)); p.lineTo(-S(70), S(82)); p.quadraticCurveTo(-S(84), S(74), -S(70), S(64)); p.lineTo(-S(20), S(56));
    p.lineTo(-S(86), S(52)); p.quadraticCurveTo(-S(100), S(42), -S(84), S(34)); p.lineTo(-S(24), S(30)); p.lineTo(-S(80), S(18)); p.quadraticCurveTo(-S(92), S(6), -S(74), 0); p.lineTo(-S(20), S(4));
    p.lineTo(-S(60), -S(18)); p.quadraticCurveTo(-S(70), -S(30), -S(52), -S(32)); p.bezierCurveTo(-S(20), -S(26), S(10), -S(36), S(40), -S(40)); p.closePath(); }), '#3a1a10', { rimCol: 'rgba(255,190,110,.55)' });
  for (let k = 0; k < 5; k++) { const yy = -S(150) - k * S(22), xx = S(118) + k * S(13); lb(c, P(p => { p.moveTo(xx - S(78), yy + S(30)); p.quadraticCurveTo(xx, yy + S(50), xx + S(68), yy - S(4)); p.lineTo(xx + S(66), yy - S(16)); p.quadraticCurveTo(xx, yy + S(36), xx - S(80), yy + S(18)); p.closePath(); }), k % 2 ? '#d9a23c' : '#b3261e', { glowCol: k % 2 ? '#ffd27a' : '#ff5a3a', glow: .35, rim: 1 }); }
  lb(c, P(p => { p.moveTo(S(230), -S(300)); p.bezierCurveTo(S(330), -S(420), S(380), -S(600), S(420), -S(900)); p.lineTo(S(700), -S(900)); p.bezierCurveTo(S(560), -S(560), S(420), -S(380), S(300), -S(250)); p.closePath(); }), '#7e1a14', { glowCol: '#ff4a2a', glow: .3 });
  c.restore();
}
function kidHand(c, x, y, s, grip, grow = 0) {   // a child's hand from below gripping something at (x, y); grows into a man's hand when grow -> 1
  const k = lerp(1, 1.55, grow); c.save(); c.translate(x, y); c.scale(s * k, s * k);
  lb(c, P(p => { p.moveTo(-34, 700); p.bezierCurveTo(-36, 300, -40, 120, -38, 40); p.bezierCurveTo(-46, 10, -44, -20, -30, -30); p.lineTo(-26, -6 + 10 * (1 - grip)); p.lineTo(-14, -38); p.lineTo(-4, -8 + 10 * (1 - grip));
    p.lineTo(8, -38); p.lineTo(16, -6 + 10 * (1 - grip)); p.lineTo(28, -32); p.bezierCurveTo(40, -20, 40, 10, 36, 40); p.bezierCurveTo(38, 120, 36, 300, 34, 700); p.closePath(); }), grow > .5 ? '#2c160c' : '#33190e', { rimCol: 'rgba(255,190,110,.5)' });
  lb(c, P(p => p.rect(-38, 150 + 40 * grow, 76, 16)), '#c43a26', { glowCol: '#ff6a3a', glow: .3 * (1 - grow), rim: 1 });
  c.restore();
}
function homeBasket(c, x, y, s, a) {   // their home, cut in paper, its window lit, settling into the basket
  if (a <= 0) return; c.save(); c.globalAlpha *= a; const S = v => v * s;
  lb(c, P(p => { p.moveTo(x - S(70), y); p.lineTo(x - S(70), y - S(70)); p.lineTo(x - S(96), y - S(70)); p.lineTo(x, y - S(150)); p.lineTo(x + S(96), y - S(70)); p.lineTo(x + S(70), y - S(70)); p.lineTo(x + S(70), y); p.closePath();
    p.rect(x - S(26), y - S(56), S(22), S(26)); p.rect(x + S(14), y - S(46), S(24), S(46)); }), '#2a1208');
  c.save(); c.globalCompositeOperation = 'lighter'; c.fillStyle = 'rgba(255,200,110,.85)'; c.fillRect(x - S(26), y - S(56), S(22), S(26)); c.fillRect(x + S(14), y - S(46), S(24), S(46)); c.restore();
  c.restore();
}
function lbBasket(c, x, y, s) { const S = v => v * s; lb(c, P(p => { p.moveTo(x - S(110), y - S(90)); p.lineTo(x + S(110), y - S(90)); p.bezierCurveTo(x + S(104), y - S(20), x + S(70), y, x, y); p.bezierCurveTo(x - S(70), y, x - S(104), y - S(20), x - S(110), y - S(90)); p.closePath();
  for (let k = 0; k < 4; k++) { const yy = y - S(74) + k * S(18); p.moveTo(x - S(90) + k * S(8), yy); p.lineTo(x + S(90) - k * S(8), yy); p.lineTo(x + S(90) - k * S(8), yy + S(6)); p.lineTo(x - S(90) + k * S(8), yy + S(6)); p.closePath(); } }), '#2e1409'); }
function bentPole(c, x0, x1, y, sag, col = '#3a1c0c') {   // the bamboo pole as a bending curve; returns its point at u
  const P2 = P(p => { p.moveTo(x0, y - 10); p.quadraticCurveTo((x0 + x1) / 2, y - 10 + 2 * sag, x1, y - 10); p.lineTo(x1, y + 10); p.quadraticCurveTo((x0 + x1) / 2, y + 10 + 2 * sag, x0, y + 10); p.closePath(); });
  lb(c, P2, col, { glowCol: '#ffb35a', glow: .1 });
  return u => [lerp(x0, x1, u), y + 4 * sag * u * (1 - u)];
}
function cord(c, x0, y0, x1, y1) { c.save(); c.strokeStyle = '#1e0c05'; c.lineWidth = 3; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1, y1); c.stroke(); c.restore(); }
function sceneC(c, t) {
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

// ---------- shared ----------
function vignette(c, a = .55) { const g = c.createRadialGradient(540, 820, 400, 540, 900, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(8,3,1,${a})`); c.fillStyle = g; c.fillRect(0, 0, W, H); }
const CAPS = [
  [0.25, 4.35, ['For the *younger* ones of the house,', 'the most unfair day of the year…']],
  [4.5, 5.7, ['*Prathamashtami*.']], [5.75, 7.7, ['A new dress — for the *eldest*.']], [7.9, 10.1, ['The uncle’s *bhara* — for the eldest.']],
  [10.3, 13.4, ['Even the turmeric-leaf *enduri* —', 'for the eldest.']], [13.6, 15.2, ['And the *younger*?']], [15.3, 16.5, ['Just *watches*.']],
  [16.55, 21.1, ['Even Mahaprabhu’s bhara comes', 'from his uncle’s home in *Niali*!']], [21.45, 23.3, ['But why only the *eldest*?']], [23.6, 24.75, ['Aai used to *say*—']],
  [24.85, 27.2, ['“The uncle’s bhara comes to the *eldest*…”']], [27.35, 30.4, ['because one day, he will carry', 'the *house’s* load too.']], [30.6, 32.3, ['And he truly *did*.']],
];
function capLine(c, ln, y, sz = 1) {
  const parts = ln.split('*'), fnt = j => j % 2 ? `italic 600 ${Math.round(56 * sz)}px "CormorantG"` : `600 ${Math.round(50 * sz)}px "CormorantG"`;
  c.letterSpacing = '0.5px'; const ws = parts.map((p, j) => { c.font = fnt(j); return c.measureText(p).width; }); let x = 540 - ws.reduce((a, b) => a + b, 0) / 2;
  parts.forEach((p, j) => { if (!p) return; c.font = fnt(j); c.fillStyle = j % 2 ? '#f0c672' : '#f6ecdc'; c.shadowColor = 'rgba(8,3,2,.9)'; c.shadowBlur = 12; c.shadowOffsetY = 1.5; c.fillText(p, x, y); c.shadowBlur = 3; c.shadowOffsetY = 0; c.fillText(p, x, y); x += ws[j]; });
}
function captions(c, t) {
  if (Q.get('cap') === '0') return;
  for (const [a, b, lines] of CAPS) { const k = ss(seg(t, a - .05, a + .3)) * (1 - ss(seg(t, b - .28, b + .02))); if (k <= 0) continue;
    c.save(); c.globalAlpha = k; c.textAlign = 'left'; c.textBaseline = 'alphabetic'; const dy = (1 - eo(seg(t, a - .05, a + .5))) * 10;
    lines.forEach((ln, i) => capLine(c, ln, 1452 - (lines.length - 1 - i) * 62 + dy, ln.length > 38 ? .92 : 1)); c.restore(); }
}
window.DUR = 32.6;
window.render = t => {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
  const ab = ss(seg(t, 16.42, 16.6)), bc = ss(seg(t, 21.05, 21.35));
  if (t < 16.6) { sceneA(ctx, t); vignette(ctx, .35); }
  if (t >= 16.42 && t < 21.35) { ctx.save(); ctx.globalAlpha = ab; sceneB(ctx, t); ctx.restore(); }
  if (t >= 21.05) { ctx.save(); ctx.globalAlpha = bc; sceneC(ctx, t); ctx.restore(); }
  const sh = ss(seg(t, 15.0, 15.4)) * (1 - ss(seg(t, 18.0, 18.5)));   // during the eye push: the cheek and the glass eye's rim fall into soft shadow under the caption
  if (sh > 0) { const g = ctx.createLinearGradient(0, 1080, 0, 1920); g.addColorStop(0, 'rgba(10,4,2,0)'); g.addColorStop(.35, `rgba(10,4,2,${.72 * sh})`); g.addColorStop(1, `rgba(10,4,2,${.85 * sh})`); ctx.fillStyle = g; ctx.fillRect(0, 1080, W, 840); }
  captions(ctx, t);
};
document.fonts.load('600 50px "CormorantG"').then(() => document.fonts.ready).then(() => { window.render(0); window.READY = true; });
