// 2D worlds: the sunset walk (silhouettes against a low sun over flooded paddy) and the Pipili appliqué (chandua) panel.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import * as B from './body.js';
import { vimana, pidha } from './sc_temple.js';
const rgb = (a) => `rgb(${a.map(Math.round).join(',')})`, mixc = (a, b, t) => a.map((v, i) => lerp(v, b[i], t));
// —— the sunset walk ——  o: {walkX (world px the man has walked), sunY, dusk 0..1, sari, books, kite (0 flying … 1 folded away), home (0..1 lit window), sag}
export function sunsetWalk(c, t, o = {}) {
  const { dusk = 0, sari = 0, books = 0, kite = 0, home = 0, manX = 470, groundY = 1330, sunY = 930, scale = .66, ph = t * 4.2, wx = t * 80 } = o;
  // sky: deep red-orange at the top → gold at the horizon (no violet)
  const top = mixc([164, 46, 26], [70, 18, 12], dusk), mid = mixc([238, 108, 38], [180, 60, 26], dusk), hor = mixc([255, 196, 96], [244, 140, 60], dusk);
  let g = c.createLinearGradient(0, 0, 0, groundY); g.addColorStop(0, rgb(top)); g.addColorStop(.6, rgb(mid)); g.addColorStop(1, rgb(hor)); c.fillStyle = g; c.fillRect(0, 0, W, groundY + 2);
  // the sun, huge and low, its glow
  const sr = 330; c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(540, sunY, sr * .6, 540, sunY, sr * 3); g.addColorStop(0, 'rgba(255,220,150,.55)'); g.addColorStop(1, 'rgba(255,140,60,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
  g = c.createRadialGradient(540, sunY - 60, 10, 540, sunY, sr); g.addColorStop(0, '#fff6d0'); g.addColorStop(.7, '#ffd27a'); g.addColorStop(1, '#ffb050'); c.fillStyle = g; c.beginPath(); c.arc(540, sunY, sr, 0, 7); c.fill();
  // thin cloud bars across the sun
  c.fillStyle = rgb(mixc([200, 70, 34], [120, 34, 20], dusk)); for (let k = 0; k < 4; k++) { const y = sunY - 220 + k * 120 + 20 * Math.sin(k * 2); c.beginPath(); c.ellipse(((k * 330 + wx * (.06 + k * .01)) % 1600) - 200, y, 260 + 80 * k, 7 + 3 * k, 0, 0, 7); c.fill(); }
  // far palms and the village line
  const far = '#2a0e06';
  c.fillStyle = far; c.fillRect(0, groundY - 30, W, 40);
  for (let k = -2; k < 18; k++) { const x = ((k * 86 - wx * .15) % 1720 + 1720) % 1720 - 200, h = 90 + 90 * hh(k * 3 + 1); palm(c, x, groundY - 20, h, far, (hh(k * 7) - .5) * 30); }
  // the lit window of home (far right), at dusk
  if (home > 0) { const hx = lerp(1300, 860, eo(home)); c.fillStyle = far; c.beginPath(); c.moveTo(hx - 90, groundY - 20); c.lineTo(hx - 90, groundY - 110); c.lineTo(hx - 120, groundY - 110); c.lineTo(hx, groundY - 190); c.lineTo(hx + 120, groundY - 110); c.lineTo(hx + 90, groundY - 110); c.lineTo(hx + 90, groundY - 20); c.fill();
    c.save(); c.globalCompositeOperation = 'lighter'; const k = ss(home * 1.5); c.fillStyle = `rgba(255,200,110,${k})`; c.fillRect(hx - 20, groundY - 92, 40, 44); g = c.createRadialGradient(hx, groundY - 70, 0, hx, groundY - 70, 200); g.addColorStop(0, `rgba(255,190,100,${.5 * k})`); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(hx - 220, groundY - 280, 440, 440); c.restore(); }
  // flooded paddy: the sky in the water, broken by rows of seedlings
  g = c.createLinearGradient(0, groundY, 0, H); g.addColorStop(0, rgb(mixc(hor, [120, 40, 20], .3))); g.addColorStop(.25, rgb(mixc(mid, [40, 10, 6], .5))); g.addColorStop(1, '#0e0402'); c.fillStyle = g; c.fillRect(0, groundY, W, H - groundY);
  c.save(); c.globalCompositeOperation = 'lighter'; for (let k = 0; k < 26; k++) { const y = groundY + 12 + k * k * .9, w = 300 - k * 8; c.fillStyle = `rgba(255,210,130,${.35 - k * .012})`; c.fillRect(540 - w / 2 + Math.sin(t * 2 + k) * 10, y, w, 2 + k * .15); } c.restore();
  // the bund the man walks on (a black strip with grass), and the caption-safe dark below it
  c.fillStyle = '#120604'; c.beginPath(); c.moveTo(0, groundY + 40); c.quadraticCurveTo(540, groundY + 10, W, groundY + 40); c.lineTo(W, groundY + 90); c.quadraticCurveTo(540, groundY + 70, 0, groundY + 90); c.fill();
  c.strokeStyle = '#120604'; c.lineWidth = 3; for (let i = 0; i < 140; i++) { const x = ((hh(i * 2.3) * 2400 - wx) % 1200 + 1200) % 1200 - 60, y = groundY + 30 + 10 * hh(i); c.beginPath(); c.moveTo(x, y + 12); c.lineTo(x + (hh(i * 5) - .5) * 10, y - 10 - 18 * hh(i * 7)); c.stroke(); }
  g = c.createLinearGradient(0, groundY + 80, 0, groundY + 220); g.addColorStop(0, 'rgba(14,4,2,0)'); g.addColorStop(1, 'rgba(14,4,2,.9)'); c.fillStyle = g; c.fillRect(0, groundY + 80, W, H);
  // his kite, his own wish, high over the field (flying → reeled in and folded away into the basket)
  const man = [manX, groundY + 34];
  // the man, the pole, the baskets
  c.save(); c.translate(man[0], man[1]); c.scale(scale, scale); c.fillStyle = '#0c0402'; c.strokeStyle = '#0c0402';
  const P = B.person(c, 'man', B.walk(ph, .1, .2 - .12 * ss(home)));
  const R = B.pole(c, { x: 30, y: -880, sag: .6 + .25 * sari + .25 * books });
  // what goes into the baskets: a folded sari (its red-gold border catches the sun), copies and a slate
  if (sari > 0) { const [bx, by] = R.front; c.save(); c.globalAlpha = clamp(sari * 2); c.fillStyle = '#0c0402'; c.beginPath(); c.roundRect(bx - 76, by - 44 * eo(sari), 152, 46, 10); c.fill(); c.fillStyle = `rgba(214,48,30,${.95})`; c.fillRect(bx - 76, by - 44 * eo(sari) + 8, 152, 7); c.fillStyle = '#f2c050'; c.fillRect(bx - 76, by - 44 * eo(sari) + 15, 152, 3); c.restore(); }
  if (books > 0) { const [bx, by] = R.back; c.save(); c.globalAlpha = clamp(books * 2); c.fillStyle = '#0c0402'; c.fillRect(bx - 66, by - 34 * eo(books), 120, 34); c.save(); c.translate(bx + 30, by - 40 * eo(books)); c.rotate(-.2); c.fillRect(-30, -76, 60, 80); c.fillStyle = 'rgba(255,214,150,.9)'; c.font = '700 40px "OdiaSans"'; c.textAlign = 'center'; c.fillText('ଅ', 0, -24); c.restore(); c.restore(); }
  c.restore();
  if (kite < 1) { const hand = [man[0] + P.hand[0] * scale, man[1] + P.hand[1] * scale], k = eio(kite), kx = lerp(800 + 30 * Math.sin(t * 1.3), hand[0] + 40, k), ky = lerp(330 + 24 * Math.sin(t * 1.7), hand[1] - 40, k), ks = lerp(1, .25, k);
    c.save(); c.strokeStyle = 'rgba(20,6,4,.8)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(hand[0], hand[1]); c.quadraticCurveTo((hand[0] + kx) / 2, (hand[1] + ky) / 2 + 160 * (1 - k), kx, ky + 50 * ks); c.stroke();
      c.translate(kx, ky); c.scale(ks, ks); c.rotate(.15 * Math.sin(t * 2)); c.fillStyle = '#0c0402'; c.beginPath(); c.moveTo(0, -60); c.lineTo(46, 0); c.lineTo(0, 60); c.lineTo(-46, 0); c.closePath(); c.fill(); c.fillStyle = 'rgba(214,48,30,.9)'; c.beginPath(); c.moveTo(0, -60); c.lineTo(46, 0); c.lineTo(0, 0); c.fill();
      c.strokeStyle = '#0c0402'; c.lineWidth = 3; c.beginPath(); c.moveTo(0, 60); for (let i = 1; i <= 8; i++) c.lineTo(Math.sin(i * .9 + t * 3) * 14, 60 + i * 22); c.stroke(); c.restore(); }
  // egrets crossing the sun
  c.fillStyle = '#1a0804'; for (let k = 0; k < 5; k++) { const x = ((k * 160 + t * 60) % 1500) - 200, y = 520 + k * 26 + 8 * Math.sin(t * 2 + k), f = Math.sin(t * 6 + k); c.beginPath(); c.moveTo(x - 26, y + f * 10); c.quadraticCurveTo(x - 10, y - 6, x, y); c.quadraticCurveTo(x + 10, y - 6, x + 26, y + f * 10); c.quadraticCurveTo(x + 8, y + 2, x, y + 4); c.quadraticCurveTo(x - 8, y + 2, x - 26, y + f * 10); c.fill(); }
}
function palm(c, x, y, h, col, lean = 0) {
  c.fillStyle = col; c.strokeStyle = col; c.lineWidth = Math.max(3, h * .03); c.lineCap = 'round'; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + lean * .4, y - h * .55, x + lean, y - h); c.stroke();
  for (let k = 0; k < 8; k++) { const a = -Math.PI / 2 + (k - 3.5) * .5, L = h * .38; c.beginPath(); c.moveTo(x + lean, y - h); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .6, y - h + Math.sin(a) * L * .6 - L * .18, x + lean + Math.cos(a) * L, y - h + Math.sin(a) * L + L * .32); c.quadraticCurveTo(x + lean + Math.cos(a) * L * .55, y - h + Math.sin(a) * L * .5, x + lean, y - h + 3); c.fill(); }
}

// —— Pipili appliqué (chandua): cut cloth on a red ground, stitched edges, mirror-work; the bhara-bearers march to Srimandir ——
let CLOTH = {};
function feltTex(col, seed) { if (CLOTH[col]) return CLOTH[col]; const cv = mk(512, 512), x = cv.getContext('2d'); x.fillStyle = col; x.fillRect(0, 0, 512, 512);
  for (let i = 0; i < 9000; i++) { const v = hh(i * 1.3 + seed); x.fillStyle = v > .5 ? 'rgba(255,255,255,.05)' : 'rgba(0,0,0,.07)'; x.fillRect(hh(i * 2.1 + seed) * 512, hh(i * 3.7 + seed) * 512, 1 + 2 * hh(i), 1); }
  for (let y = 0; y < 512; y += 3) { x.fillStyle = 'rgba(0,0,0,.04)'; x.fillRect(0, y, 512, 1); } return (CLOTH[col] = x.createPattern(cv, 'repeat')); }
function stitched(c, path, fill, o = {}) {   // a cut-cloth shape: its own felt, a shadow (it is sewn on top), and a running stitch inside the edge
  c.save(); c.translate(1.5, 3.5); c.fillStyle = 'rgba(40,6,4,.38)'; c.fill(path); c.restore(); c.save(); c.fillStyle = feltTex(fill, fill.length * 7); c.fill(path); c.restore();
  c.save(); c.clip(path); c.strokeStyle = o.stitch || 'rgba(255,246,220,.85)'; c.lineWidth = 2.2; c.setLineDash([7, 6]); c.lineDashOffset = 2; c.stroke(path); c.restore();
}
function mirror(c, x, y, r, t) { c.save(); c.fillStyle = '#2a2a2a'; c.beginPath(); c.arc(x, y, r + 3, 0, 7); c.fill(); const g = c.createRadialGradient(x - r * .3, y - r * .3, 0, x, y, r); g.addColorStop(0, '#ffffff'); g.addColorStop(.4, '#c8d0d8'); g.addColorStop(1, '#5a6068'); c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
  const tw = Math.max(0, Math.sin(t * 3 + x * .05)); if (tw > .7) { c.globalCompositeOperation = 'lighter'; c.fillStyle = `rgba(255,240,200,${(tw - .7) * 2})`; c.beginPath(); c.arc(x - r * .3, y - r * .3, r * 1.6, 0, 7); c.fill(); } c.restore(); }
const shape = fn => { const p = new Path2D(); fn(p); return p; };
export function applique(c, t, o = {}) {
  const { pan = 0, march = 0, glowBack = 0 } = o;   // pan: the camera across the canopy; march: the bearers' progress
  c.fillStyle = feltTex('#a8141c', 1); c.fillRect(0, 0, W, H);
  // borders: bands of black, yellow, green with a running row of triangles (the chandua's edge)
  const band = (y, h, col, tri) => { stitched(c, shape(p => p.rect(-20, y, W + 40, h)), col); if (tri) { for (let x = -40 + (pan % 60); x < W + 40; x += 60) stitched(c, shape(p => { p.moveTo(x, y + h); p.lineTo(x + 30, y + h - tri); p.lineTo(x + 60, y + h); p.closePath(); }), '#f2b822'); } };
  band(0, 120, '#1a1210'); band(118, 34, '#f2b822'); band(150, 60, '#1f6a34', 34);
  band(1590, 60, '#1f6a34', 0); band(1648, 34, '#f2b822'); band(1680, 260, '#1a1210');
  for (let x = 40 + (pan % 120); x < W; x += 120) { mirror(c, x, 60, 18, t); mirror(c, x + 60, 1790, 18, t); }
  // the sun and moon motifs, the parrots
  stitched(c, shape(p => p.arc(160, 360, 78, 0, 7)), '#f2b822'); for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283; stitched(c, shape(p => { p.moveTo(160 + Math.cos(a - .12) * 84, 360 + Math.sin(a - .12) * 84); p.lineTo(160 + Math.cos(a) * 118, 360 + Math.sin(a) * 118); p.lineTo(160 + Math.cos(a + .12) * 84, 360 + Math.sin(a + .12) * 84); }), '#f2b822'); }
  stitched(c, shape(p => { p.arc(920, 340, 76, 0, 7); }), '#f4efe2'); stitched(c, shape(p => { p.arc(950, 324, 66, 0, 7); }), '#a8141c', { stitch: 'rgba(0,0,0,0)' });
  // Srimandir: the rekha deula in yellow cloth outlined in black, the Nilachakra and flag in appliqué
  const tx = 700 - pan * .3, ty = 1290;
  stitched(c, shape(p => { p.moveTo(tx - 150, ty); p.bezierCurveTo(tx - 150, ty - 300, tx - 120, ty - 520, tx - 50, ty - 600); p.lineTo(tx + 50, ty - 600); p.bezierCurveTo(tx + 120, ty - 520, tx + 150, ty - 300, tx + 150, ty); p.closePath(); }), '#1a1210');
  stitched(c, shape(p => { p.moveTo(tx - 124, ty); p.bezierCurveTo(tx - 124, ty - 290, tx - 98, ty - 500, tx - 40, ty - 576); p.lineTo(tx + 40, ty - 576); p.bezierCurveTo(tx + 98, ty - 500, tx + 124, ty - 290, tx + 124, ty); p.closePath(); }), '#f2b822');
  for (let k = 1; k < 7; k++) stitched(c, shape(p => p.rect(tx - 120 + k * 4, ty - k * 78, 240 - k * 8, 10)), '#1a1210', { stitch: 'rgba(0,0,0,0)' });
  stitched(c, shape(p => p.ellipse(tx, ty - 610, 62, 20, 0, 0, 7)), '#1f6a34'); stitched(c, shape(p => p.arc(tx, ty - 690, 36, 0, 7)), '#f4efe2'); for (let k = 0; k < 8; k++) { c.save(); c.strokeStyle = '#1a1210'; c.lineWidth = 5; c.beginPath(); c.moveTo(tx, ty - 690); c.lineTo(tx + Math.cos(k * .785) * 34, ty - 690 + Math.sin(k * .785) * 34); c.stroke(); c.restore(); }
  stitched(c, shape(p => { p.moveTo(tx + 4, ty - 760); for (let i = 0; i <= 8; i++) p.lineTo(tx + 6 + i * 16, ty - 760 + Math.sin(i * .8 - t * 3) * 8); for (let i = 8; i >= 0; i--) p.lineTo(tx + 6 + i * 16, ty - 720 + Math.sin(i * .8 - t * 3) * 8); p.closePath(); }), '#f2b822');
  c.save(); c.strokeStyle = '#1a1210'; c.lineWidth = 6; c.beginPath(); c.moveTo(tx, ty - 720); c.lineTo(tx, ty - 770); c.stroke(); c.restore();
  stitched(c, shape(p => p.rect(tx - 260, ty - 40, 520, 50)), '#1a1210'); stitched(c, shape(p => p.rect(tx - 250, ty - 34, 500, 14)), '#f2b822');
  // the bearers: cut-cloth men with the bhara pole, walking right in a row toward the temple
  stitched(c, shape(p => p.rect(-20, 1292, W + 40, 16)), '#f2b822');
  for (let i = 0; i < 3; i++) { const x = -240 + i * 300 + march * 380 - pan * .6, y = 1290; if (x < -300 || x > tx - 190) continue;
    const col = ['#f4efe2', '#f2b822', '#f4efe2', '#1f6a34'][i];
    const cvs = mk(560, 560), cx = cvs.getContext('2d'); cx.translate(280, 540); cx.scale(.36, .36); cx.fillStyle = '#000'; cx.strokeStyle = '#000'; B.person(cx, 'man', B.walk(t * 4 + i * 1.7, .1, .14)); B.pole(cx, { x: 30, y: -880, drop: 330, lw: 22 });
    c.save(); c.translate(x - 280, y - 537); c.drawImage(tint(cvs, '#1a1210'), 0, 0); c.restore();
    c.save(); c.translate(x - 280, y - 540); c.drawImage(tint(cvs, col, .86), 0, 0); c.restore(); }
  // a stitched diya motif in the empty left of the canopy: its cloth flame is the one that will become a real flame
  stitched(c, shape(p => { p.moveTo(200, 1060); p.quadraticCurveTo(250, 1110, 300, 1060); p.lineTo(286, 1050); p.lineTo(214, 1050); p.closePath(); }), '#f2b822'); stitched(c, shape(p => { p.moveTo(250, 960); p.quadraticCurveTo(274, 1010, 250, 1046); p.quadraticCurveTo(226, 1010, 250, 960); }), '#f4efe2');
  drape(c);
  // a rows of lotuses along the bottom band
}
export function drape(c) { const g = c.createLinearGradient(0, 0, W, 0); for (let k = 0; k <= 6; k++) g.addColorStop(k / 6, k % 2 ? 'rgba(0,0,0,.16)' : 'rgba(255,240,220,.05)'); c.fillStyle = g; c.fillRect(0, 0, W, H); }
function tint(cvs, col, inset = 1) { const o = mk(cvs.width, cvs.height), x = o.getContext('2d'); if (inset < 1) { x.save(); x.translate(cvs.width * (1 - inset) / 2, cvs.height * (1 - inset)); x.scale(inset, inset); x.drawImage(cvs, 0, 0); x.restore(); } else x.drawImage(cvs, 0, 0); x.globalCompositeOperation = 'source-in'; x.fillStyle = col; x.fillRect(0, 0, o.width, o.height); return o; }

// —— dawn at Srimandir, in restraint: pearl-rose sky, mist, the temple and the bhara-bearers as silhouettes ——
let TSIL;
export function templeDawn(c, t, o = {}) {
  const { march = 0, dusk = 0, push = 0 } = o, HZ = 1240;
  let g = c.createLinearGradient(0, 0, 0, HZ); g.addColorStop(0, `rgb(${[236 - 120 * dusk, 222 - 140 * dusk, 204 - 150 * dusk].map(Math.round)})`); g.addColorStop(.55, `rgb(${[240 - 60 * dusk, 196 - 90 * dusk, 168 - 100 * dusk].map(Math.round)})`); g.addColorStop(1, `rgb(${[238 - 20 * dusk, 168 - 50 * dusk, 120 - 60 * dusk].map(Math.round)})`);
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(560, HZ - 260, 0, 560, HZ - 260, 900); g.addColorStop(0, `rgba(255,226,180,${.5 * (1 - dusk)})`); g.addColorStop(1, 'rgba(255,200,150,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
  c.save(); const Z = 1 + .12 * push; c.translate(560, HZ); c.scale(Z, Z); c.translate(-560, -HZ);
  if (!TSIL) { TSIL = mk(W, H); const x = TSIL.getContext('2d'); vimana(x, 600, HZ, 900, 0, 1); pidha(x, 300, HZ, 300, 300, 4, '#000', '#000'); pidha(x, 90, HZ, 230, 210, 3, '#000', '#000'); x.globalCompositeOperation = 'source-in'; x.fillStyle = '#2a1a14'; x.fillRect(0, 0, W, H); }
  c.drawImage(TSIL, 0, 0);
  c.fillStyle = '#2a1a14'; for (let x = 0; x < W; x += 34) { c.beginPath(); c.moveTo(x, HZ - 70); c.lineTo(x + 15, HZ - 96); c.lineTo(x + 30, HZ - 70); c.fill(); } c.fillRect(0, HZ - 72, W, 80);   // the boundary wall
  c.restore();
  for (let k = 0; k < 4; k++) { c.save(); c.filter = 'blur(18px)'; c.fillStyle = `rgba(250,236,220,${.22 - k * .04})`; c.fillRect(-100, HZ - 160 + k * 40 + 10 * Math.sin(t * .3 + k), W + 200, 60); c.restore(); }   // morning mist
  g = c.createLinearGradient(0, HZ, 0, H); g.addColorStop(0, '#3a2418'); g.addColorStop(.35, '#1e120c'); g.addColorStop(1, '#0c0705'); c.fillStyle = g; c.fillRect(0, HZ, W, H - HZ);
  c.fillStyle = '#140b07'; c.strokeStyle = '#140b07';   // the bearers walk toward the gate, small, in a quiet line
  if (o.crowd) for (let i = 0; i < 3; i++) { const x = -160 + i * 250 + march * 420; if (x > 520) continue; c.save(); c.translate(x, HZ + 70); c.scale(.3, .3); B.person(c, 'man', B.walk(t * 4.2 + i * 1.7, .1, .14)); B.pole(c, { x: 30, y: -880, drop: 320 }); c.restore(); }
}
// —— the palm leaf: Aai's words engraved; soot-filled figures; the camera travels along it ——
let LEAF;
function leafTexture() { if (LEAF) return LEAF; LEAF = mk(1600, 700); const x = LEAF.getContext('2d'); let g = x.createLinearGradient(0, 0, 0, 700); g.addColorStop(0, '#d8b67a'); g.addColorStop(.5, '#e6c88e'); g.addColorStop(1, '#c49c60'); x.fillStyle = g; x.fillRect(0, 0, 1600, 700);
  for (let i = 0; i < 260; i++) { x.strokeStyle = `rgba(${hh(i) > .5 ? '120,84,40' : '255,240,200'},${.06 + .08 * hh(i * 3)})`; x.lineWidth = 1 + 2 * hh(i * 5); const y = hh(i * 1.7) * 700; x.beginPath(); x.moveTo(0, y); x.lineTo(1600, y + (hh(i * 7) - .5) * 8); x.stroke(); }
  for (let i = 0; i < 3000; i++) { x.fillStyle = `rgba(90,60,30,${.06 * hh(i)})`; x.fillRect(hh(i * 2.3) * 1600, hh(i * 3.1) * 700, 2, 1); } return LEAF; }
// engraved line art: the silhouette's outline cut in, a little cross-hatching inside, soot in the grooves
const ENG = {}; function engraved(key, drawFn, w = 700, h = 900) {
  if (ENG[key]) return ENG[key]; const sil = mk(w, h), x = sil.getContext('2d'); x.fillStyle = '#000'; x.strokeStyle = '#000'; drawFn(x);
  const o = mk(w, h), y = o.getContext('2d'); for (const [dx, dy] of [[-3, 0], [3, 0], [0, -3], [0, 3], [-2, -2], [2, 2], [-2, 2], [2, -2]]) y.drawImage(sil, dx, dy);
  y.globalCompositeOperation = 'destination-out'; y.drawImage(sil, 0, 0); y.globalCompositeOperation = 'source-over';
  const hatch = mk(w, h), z = hatch.getContext('2d'); z.strokeStyle = '#000'; z.lineWidth = 1.6; for (let k = -h; k < w; k += 9) { z.beginPath(); z.moveTo(k, 0); z.lineTo(k + h * .6, h); z.stroke(); } z.globalCompositeOperation = 'destination-in'; z.drawImage(sil, 0, 0);
  y.globalAlpha = .55; y.drawImage(hatch, 0, 0); y.globalAlpha = 1; y.globalCompositeOperation = 'source-in'; y.fillStyle = '#2a1608'; y.fillRect(0, 0, w, h); return (ENG[key] = o); }
const fig = (kind, pose, extra) => x => { x.translate(350, 880); x.scale(.62, .62); B.person(x, kind, pose); if (extra) extra(x); };
export function palmLeaf(c, t, camX, o = {}) {   // a lamp-lit pothi leaf, close: incised borders, string holes with red thread, engraved figures
  const { words = 0, uncle = 0, give = 0, roof = 0, grow = 0, reveal = 1 } = o, Y0 = 360, LH = 940, X = x => 540 + x - camX;
  c.fillStyle = '#0e0805'; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha *= reveal;
  for (let k = 3; k >= 1; k--) { c.save(); c.translate(0, k * 14); c.fillStyle = `rgba(${150 - k * 20},${110 - k * 16},${60 - k * 10},1)`; c.beginPath(); c.roundRect(X(-500), Y0, 4000, LH, 120); c.fill(); c.restore(); }   // the bundle beneath
  c.save(); c.beginPath(); c.roundRect(X(-500), Y0, 4000, LH, 120); c.clip(); for (let x0 = -500; x0 < 3500; x0 += 1600) c.drawImage(leafTexture(), X(x0), Y0, 1600, LH);
  let g = c.createLinearGradient(0, Y0, 0, Y0 + LH); g.addColorStop(0, 'rgba(60,30,8,.35)'); g.addColorStop(.15, 'rgba(60,30,8,0)'); g.addColorStop(.85, 'rgba(60,30,8,0)'); g.addColorStop(1, 'rgba(60,30,8,.45)'); c.fillStyle = g; c.fillRect(0, Y0, W, LH);   // the leaf's curl
  const ink = '#2a1608'; c.strokeStyle = ink; c.fillStyle = ink;
  for (const yy of [Y0 + 46, Y0 + 62, Y0 + LH - 62, Y0 + LH - 46]) { c.lineWidth = 2.2; c.beginPath(); c.moveTo(X(-500), yy); c.lineTo(X(3500), yy); c.stroke(); }   // incised borders
  for (let xx = -480; xx < 3500; xx += 34) { c.beginPath(); c.arc(X(xx), Y0 + 84, 3.2, 0, 7); c.fill(); c.beginPath(); c.arc(X(xx + 17), Y0 + LH - 84, 3.2, 0, 7); c.fill(); }
  for (let xx = -460; xx < 3500; xx += 120) { c.lineWidth = 2; c.beginPath(); c.moveTo(X(xx), Y0 + 30); c.quadraticCurveTo(X(xx + 30), Y0 + 8, X(xx + 60), Y0 + 30); c.quadraticCurveTo(X(xx + 90), Y0 + 52, X(xx + 120), Y0 + 30); c.stroke(); }
  if (o.q > 0) { c.save(); c.globalAlpha *= o.q * (1 - words); c.translate(X(390), Y0 + LH / 2 + 40); c.rotate(.16); c.lineWidth = 5; c.strokeStyle = ink; c.beginPath(); c.moveTo(0, -200); c.lineTo(0, 190); c.moveTo(-90, 190); c.lineTo(90, 190); c.moveTo(-210, -150); c.lineTo(210, -150); c.stroke();
    for (const [sx, d] of [[-1, 120], [1, 40]]) { c.beginPath(); c.moveTo(sx * 210, -150); c.lineTo(sx * 210 - 70, -150 + d); c.moveTo(sx * 210, -150); c.lineTo(sx * 210 + 70, -150 + d); c.stroke(); c.beginPath(); c.moveTo(sx * 210 - 85, -150 + d); c.quadraticCurveTo(sx * 210, -150 + d + 50, sx * 210 + 85, -150 + d); c.closePath(); c.stroke(); }
    for (let k = 0; k < 5; k++) { c.beginPath(); c.arc(-210 + (k - 2) * 24, -150 + 108 - (k % 2) * 16, 11, 0, 7); c.stroke(); } c.restore(); }
  if (words > 0) { c.save(); c.beginPath(); c.rect(X(-40), Y0, 900 * words, LH); c.clip(); c.font = '700 136px "OdiaSans"'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillStyle = 'rgba(255,240,210,.5)'; c.fillText('ଆଈ କହୁଥିଲା', X(392), Y0 + LH / 2 + 3); c.fillStyle = ink; c.fillText('ଆଈ କହୁଥିଲା', X(390), Y0 + LH / 2); c.restore(); }
  const put = (img, x, a) => { if (a <= 0) return; c.save(); c.globalAlpha *= a; c.drawImage(img, X(x) - 350, Y0 + LH - 110 - 880); c.save(); c.globalAlpha *= .5; c.globalCompositeOperation = 'lighter'; c.drawImage(img, X(x) - 349, Y0 + LH - 110 - 878); c.restore(); c.restore(); };
  if (uncle > 0) { put(engraved('uncle' + Math.round(t * 6) % 8, fig('man', B.walk((Math.round(t * 6) % 8) * .8, .08, .1), x => B.pole(x, { x: 30, y: -880, drop: 300, lw: 18 }))), lerp(820, 1120, give), uncle);
    put(engraved('boyL', fig('boy', { bow: -.12, legs: [[.03, 0], [-.03, 0]], arms: [[.5, .6], [-.05, .1]] })), 1560, uncle); }
  if (roof > 0) { const bx = 2300, top = Y0 + LH - 110 - lerp(.62 * 700, .62 * 1000, grow) * .98;
    c.save(); c.globalAlpha *= roof; c.lineWidth = 5; c.beginPath(); c.moveTo(X(bx - 300), top); c.lineTo(X(bx), top - 170); c.lineTo(X(bx + 300), top); c.closePath(); c.stroke();
    for (let k = -6; k <= 6; k++) { c.lineWidth = 1.6; c.beginPath(); c.moveTo(X(bx + k * 46), top); c.lineTo(X(bx + k * 22), top - 170 * (1 - Math.abs(k) / 7)); c.stroke(); } c.restore();
    put(engraved('boyR', fig('boy', { bow: .05, legs: [[.03, 0], [-.03, 0]], arms: [[2.75, .15], [2.85, .1]] })), bx, roof * (1 - grow));
    put(engraved('manR', fig('man', { bow: .05, legs: [[.03, 0], [-.03, 0]], arms: [[2.75, .15], [2.85, .1]] })), bx, roof * grow); }
  c.restore();
  for (const hx of [-320, 3300]) { c.fillStyle = '#0e0805'; c.beginPath(); c.arc(X(hx), Y0 + LH / 2, 20, 0, 7); c.fill(); c.strokeStyle = '#9a1a12'; c.lineWidth = 5; c.beginPath(); c.moveTo(X(hx), Y0 + LH / 2); c.bezierCurveTo(X(hx - 30), Y0 + LH + 60, X(hx + 20), Y0 + LH + 160, X(hx - 10), H); c.stroke(); }   // the string holes and red thread
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(540, 820, 50, 540, 820, 900); g.addColorStop(0, 'rgba(255,180,90,.18)'); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
  c.restore();
}
