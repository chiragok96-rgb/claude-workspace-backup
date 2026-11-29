// The courtyard at dawn: a lattice window in a mud wall, its sunlight a bright patch on the floor — the festival's attention, falling on one child.
// All drawing is in world units (screen at identity camera = 0..1080 x 0..1920); `cam` = {x, y, z} puts world (x, y) at the screen centre.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import { figure, setLook, setHair, girlKneeling } from './sc_fig.js';
import { manWalking, boyStanding, aaiStanding, basket } from './sc_fig2.js';
export const FLOOR_Y = 1180, EAVE_Y = -120, WIN = { x0: 40, x1: 620, y0: 420, y1: 880 };
export const mapP = (cam, x, y) => [540 + (x - cam.x) * cam.z, 960 + (y - cam.y) * cam.z];
export const worldT = (c, cam) => { c.translate(540 - cam.x * cam.z, 960 - cam.y * cam.z); c.scale(cam.z, cam.z); };
const SKEW = .46;   // the window's light falls to the right as it comes toward us
export const patchX = (x, y) => x + SKEW * (y - FLOOR_Y);

let WALLT, FLOORT;
function textures() {
  if (WALLT) return;
  WALLT = mk(1400, 1500); let x = WALLT.getContext('2d');   // mud plaster: mottled, hand-smoothed
  for (let i = 0; i < 260; i++) { x.fillStyle = hh(i) > .5 ? `rgba(255,226,180,${.025 + .03 * hh(i * 3)})` : `rgba(40,20,8,${.03 + .04 * hh(i * 3)})`; x.filter = 'blur(18px)'; x.beginPath(); x.ellipse(hh(i * 1.3) * 1400, hh(i * 2.1) * 1500, 40 + 130 * hh(i * 5), 30 + 90 * hh(i * 7), hh(i) * 3, 0, 7); x.fill(); }
  x.filter = 'none'; for (let i = 0; i < 6000; i++) { x.fillStyle = `rgba(${hh(i) > .5 ? '255,236,200' : '50,28,12'},${.05 + .05 * hh(i * 3)})`; x.fillRect(hh(i * 1.7) * 1400, hh(i * 2.3) * 1500, 1.6, 1.6); }
  FLOORT = mk(1400, 800); x = FLOORT.getContext('2d');
  for (let i = 0; i < 200; i++) { x.fillStyle = hh(i) > .5 ? `rgba(255,220,170,${.03 + .03 * hh(i * 3)})` : `rgba(20,10,4,${.05 + .05 * hh(i * 3)})`; x.filter = 'blur(14px)'; x.beginPath(); x.ellipse(hh(i * 1.3) * 1400, hh(i * 2.1) * 800, 50 + 120 * hh(i * 5), 10 + 30 * hh(i * 7), 0, 0, 7); x.fill(); }
  x.filter = 'none'; for (let i = 0; i < 5000; i++) { x.fillStyle = `rgba(${hh(i) > .5 ? '255,230,190' : '30,16,8'},${.06 + .06 * hh(i * 3)})`; x.fillRect(hh(i * 1.7) * 1400, hh(i * 2.3) * 800, 1.8, 1.4); }
}
// the wall, the window, the door, the floor and the patch of sun (world coords). o.light 0..1, o.dawn tint
export function courtWorld(c, t, o = {}) {
  textures(); const { light = 1, motes = 1, patchA = 1, shrink = 0, night = 0 } = o;
  const X0 = -700, X1 = 1800;
  // wall
  let g = c.createLinearGradient(0, EAVE_Y, 0, FLOOR_Y); g.addColorStop(0, '#2e190c'); g.addColorStop(.3, '#74492a'); g.addColorStop(1, '#a97a4a'); c.fillStyle = g; c.fillRect(X0, EAVE_Y, X1 - X0, FLOOR_Y - EAVE_Y);
  c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = .9; for (let x = X0; x < X1; x += 1400) c.drawImage(WALLT, x, EAVE_Y - 100, 1400, 1500); c.restore();
  // the roof's edge: thatch with a fringe of straw, in deep shade
  g = c.createLinearGradient(0, EAVE_Y - 130, 0, EAVE_Y + 40); g.addColorStop(0, '#120a05'); g.addColorStop(1, '#3a2312'); c.fillStyle = g; c.fillRect(X0, EAVE_Y - 130, X1 - X0, 150);
  c.strokeStyle = 'rgba(170,126,60,.55)'; c.lineWidth = 2.4; for (let i = 0; i < 520; i++) { const x = X0 + i * (X1 - X0) / 520, L = 18 + 36 * hh(i * 1.9); c.beginPath(); c.moveTo(x, EAVE_Y + 10); c.lineTo(x + (hh(i) - .5) * 6, EAVE_Y + 10 + L); c.stroke(); }
  c.fillStyle = 'rgba(0,0,0,.28)'; c.fillRect(X0, EAVE_Y + 20, X1 - X0, 120);   // the shadow under the eave
  // the lime band at the base of the wall, with a painted ochre line and a row of rice-paste dots
  c.fillStyle = '#d8c6a0'; c.fillRect(X0, FLOOR_Y - 130, X1 - X0, 130); c.fillStyle = 'rgba(0,0,0,.14)'; c.fillRect(X0, FLOOR_Y - 130, X1 - X0, 130);
  c.fillStyle = '#9a3a1c'; c.fillRect(X0, FLOOR_Y - 134, X1 - X0, 12); c.fillStyle = 'rgba(250,244,232,.8)'; for (let x = X0; x < X1; x += 38) { c.beginPath(); c.arc(x, FLOOR_Y - 68, 5, 0, 7); c.fill(); c.beginPath(); c.arc(x + 19, FLOOR_Y - 88, 3, 0, 7); c.fill(); }
  // a doorway on the right: deep, warm dark; a brass lamp hangs inside it
  c.fillStyle = '#4a2a14'; c.fillRect(706, 540, 330, 650); c.fillStyle = '#120a06'; c.fillRect(726, 560, 290, 620);
  g = c.createRadialGradient(870, 800, 10, 870, 800, 260); g.addColorStop(0, 'rgba(200,120,50,.28)'); g.addColorStop(1, 'rgba(200,120,50,0)'); c.fillStyle = g; c.fillRect(726, 560, 290, 620);
  c.save(); c.globalCompositeOperation = 'lighter'; const fl = .85 + .15 * Math.sin(t * 9); g = c.createRadialGradient(870, 700, 0, 870, 700, 70); g.addColorStop(0, `rgba(255,200,110,${.9 * fl})`); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(780, 620, 180, 160); c.restore();
  c.strokeStyle = '#6a4a22'; c.lineWidth = 3; c.beginPath(); c.moveTo(870, 560); c.lineTo(870, 678); c.stroke(); c.fillStyle = '#b8862c'; c.beginPath(); c.ellipse(870, 694, 20, 9, 0, 0, 7); c.fill();
  c.fillStyle = '#3a2212'; c.fillRect(696, 1156, 350, 24);   // the threshold
  // the window: dark wood frame, a glowing dawn, a palm, the bars
  const { x0, x1, y0, y1 } = WIN;
  c.fillStyle = '#1e0f06'; c.fillRect(x0 - 30, y0 - 30, x1 - x0 + 60, y1 - y0 + 60);
  g = c.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, night > .5 ? '#0e0804' : '#ffeab4'); g.addColorStop(.55, night > .5 ? '#1c0f06' : '#ffd68a'); g.addColorStop(1, night > .5 ? '#2e1a0a' : '#f2a850'); c.fillStyle = g; c.fillRect(x0, y0, x1 - x0, y1 - y0);
  if (night > .5) { c.fillStyle = 'rgba(255,236,190,.85)'; for (let k = 0; k < 40; k++) { c.beginPath(); c.arc(x0 + 20 + hh(k * 3) * (x1 - x0 - 40), y0 + 10 + hh(k * 7) * (y1 - y0) * .8, .8 + 1.4 * hh(k * 11), 0, 7); c.fill(); } c.fillStyle = 'rgba(255,240,200,.95)'; c.beginPath(); c.arc(130, y0 + 90, 22, 0, 7); c.fill(); c.fillStyle = '#1c0f06'; c.beginPath(); c.arc(142, y0 + 84, 20, 0, 7); c.fill(); }
  c.save(); c.beginPath(); c.rect(x0, y0, x1 - x0, y1 - y0); c.clip();
  if (night < .5) { c.fillStyle = 'rgba(255,248,214,.9)'; c.beginPath(); c.arc(190, y1 - 70, 70, 0, 7); c.fill(); }   // the low sun
  c.fillStyle = '#4a2e16'; c.fillRect(0, y1 - 40, 700, 80);   // far trees on the horizon
  c.fillStyle = '#22140a'; c.beginPath(); c.moveTo(470, y1); c.quadraticCurveTo(486, y0 + 220, 520, y0 + 120); c.lineTo(530, y0 + 124); c.quadraticCurveTo(500, y0 + 230, 492, y1); c.fill();   // a coconut palm
  for (let k = 0; k < 7; k++) { const an = -2.5 + k * .55; c.save(); c.translate(524, y0 + 120); c.rotate(an); c.beginPath(); c.moveTo(0, 0); c.quadraticCurveTo(60, -28, 130, 6); c.quadraticCurveTo(60, -4, 0, 4); c.fill(); c.restore(); }
  c.restore();
  c.fillStyle = '#2a160a'; for (let x = x0 + 40; x < x1; x += 58) c.fillRect(x, y0, 14, y1 - y0); c.fillRect(x0, (y0 + y1) / 2 - 8, x1 - x0, 14);   // the bars
  c.fillStyle = 'rgba(255,214,140,.22)'; for (let x = x0 + 54; x < x1; x += 58) c.fillRect(x, y0, 2.4, y1 - y0);
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient((x0 + x1) / 2, (y0 + y1) / 2, 40, (x0 + x1) / 2, (y0 + y1) / 2, 520); g.addColorStop(0, `rgba(255,200,120,${.38 * light})`); g.addColorStop(1, 'rgba(255,170,80,0)'); c.fillStyle = g; c.fillRect(x0 - 400, y0 - 400, x1 - x0 + 800, y1 - y0 + 800); c.restore();
  // the floor: packed earth, lit softly from the wall, going dark toward us
  g = c.createLinearGradient(0, FLOOR_Y, 0, 2500); g.addColorStop(0, '#6a4426'); g.addColorStop(.35, '#3c2414'); g.addColorStop(1, '#170c06'); c.fillStyle = g; c.fillRect(X0, FLOOR_Y, X1 - X0, 1500);
  c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = .8; for (let x = X0; x < X1; x += 1400) c.drawImage(FLOORT, x, FLOOR_Y, 1400, 800); c.restore();
  c.fillStyle = 'rgba(0,0,0,.35)'; c.fillRect(X0, FLOOR_Y, X1 - X0, 6);
  // the patch of sun on the floor (a parallelogram, soft-edged), barred by the window's shadows; it shrinks onto the eldest as the gifts arrive
  const sh = shrink * 70, patchA0 = patchA * (1 - night), A = [x0 + sh, FLOOR_Y], B = [x1 - sh, FLOOR_Y], Bn = [patchX(x1 - sh, 1420), 1420], An = [patchX(x0 + sh, 1420), 1420];
  c.save(); c.filter = 'blur(10px)'; c.beginPath(); c.moveTo(...A); c.lineTo(...B); c.lineTo(...Bn); c.lineTo(...An); c.closePath(); c.clip(); c.filter = 'none';
  g = c.createLinearGradient(0, FLOOR_Y, 0, 1400); g.addColorStop(0, `rgba(255,214,140,${.78 * light * patchA0})`); g.addColorStop(.5, `rgba(255,208,128,${.5 * light * patchA0})`); g.addColorStop(1, 'rgba(255,200,120,0)'); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(-200, FLOOR_Y, 1600, 400);
  c.globalCompositeOperation = 'multiply'; c.fillStyle = 'rgba(80,40,10,.16)'; for (let x = x0 + 40; x < x1; x += 58) { c.beginPath(); c.moveTo(patchX(x, FLOOR_Y), FLOOR_Y); c.lineTo(patchX(x + 14, FLOOR_Y), FLOOR_Y); c.lineTo(patchX(x + 14, 1420), 1420); c.lineTo(patchX(x, 1420), 1420); c.fill(); }
  c.restore();
  // rice-paste jhoti: a lotus laid on the floor, in perspective
  c.save(); c.translate(patchX(330, 1296), 1296); c.scale(1, .15); c.strokeStyle = `rgba(252,246,234,${.8})`; c.lineWidth = 5; c.lineCap = 'round';
  for (const r of [120, 176]) { c.beginPath(); c.arc(0, 0, r, 0, 7); c.stroke(); }
  c.setLineDash([2, 14]); c.beginPath(); c.arc(0, 0, 232, 0, 7); c.stroke(); c.setLineDash([]);
  for (let k = 0; k < 16; k++) { const a = k / 16 * 6.283; c.save(); c.rotate(a); c.translate(0, -204); c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-26, -26, -18, -70, 0, -88); c.bezierCurveTo(18, -70, 26, -26, 0, 0); c.stroke(); c.restore(); }
  c.restore();
  // the beams in the air, and dust turning in them
  if (night < .5) { c.save(); c.globalCompositeOperation = 'lighter';
  for (let k = 0; k < 4; k++) { const ax = lerp(x0 + 40, x1 - 40, k / 3.4 + .06), w = 70 + 40 * hh(k), g2 = c.createLinearGradient(0, y1, 0, 1500); g2.addColorStop(0, `rgba(255,214,140,${.2 * light})`); g2.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = g2;
    c.beginPath(); c.moveTo(ax, y1); c.lineTo(ax + w, y1); c.lineTo(patchX(ax + w, 1500), 1500); c.lineTo(patchX(ax, 1500), 1500); c.closePath(); c.fill(); }
  for (let i = 0; i < 70; i++) { const u = (hh(i * 3.1) + t * .012 * (1 + hh(i))) % 1, y = lerp(y0 + 60, 1500, u), xx = patchX(lerp(x0 + 20, x1 - 20, hh(i * 1.7)), y) + Math.sin(t * .7 + i) * 14; if (xx > patchX(x1, y) || xx < patchX(x0, y)) continue; c.fillStyle = `rgba(255,236,190,${motes * (.12 + .3 * hh(i * 7)) * (.6 + .4 * Math.sin(t * 2 + i))})`; c.beginPath(); c.arc(xx, y, 1.2 + 1.6 * hh(i * 9), 0, 7); c.fill(); }
  c.restore(); }
  if (night > 0) { c.save(); c.fillStyle = `rgba(8,4,2,${.66 * night})`; c.fillRect(X0, EAVE_Y - 140, X1 - X0, 2900); c.restore(); }
}

// —— things on the floor ——
export function dressFolded(c, x, y, s = 1, a = 1) {   // the new Prathamashtami clothes, folded, tied with a thread
  if (a <= 0) return; c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.38)'; c.beginPath(); c.ellipse(8, 4, 118, 16, 0, 0, 7); c.fill();
  const layer = (yy, col, col2, h) => { const g = c.createLinearGradient(0, yy - h, 0, yy); g.addColorStop(0, col); g.addColorStop(1, col2); c.fillStyle = g; c.beginPath(); c.roundRect(-96, yy - h, 192, h, 7); c.fill(); };
  layer(0, '#c8821c', '#9a5c10', 34); layer(-30, '#e8aa2c', '#c88a1c', 32); layer(-60, '#f0b83a', '#d89a24', 30);
  c.fillStyle = '#b0241a'; c.fillRect(-96, -22, 192, 8); c.fillStyle = '#f4d070'; c.fillRect(-96, -22, 192, 2.6); c.fillStyle = '#b0241a'; c.fillRect(-96, -52, 192, 8); c.fillStyle = '#f4d070'; c.fillRect(-96, -52, 192, 2.6);
  c.fillStyle = 'rgba(255,240,190,.3)'; for (let k = 0; k < 30; k++) { c.beginPath(); c.arc(-88 + hh(k) * 176, -86 + hh(k * 3) * 84, 2, 0, 7); c.fill(); }
  c.strokeStyle = '#8a1a12'; c.lineWidth = 5; c.beginPath(); c.moveTo(-6, -90); c.lineTo(-6, 0); c.stroke(); c.beginPath(); c.moveTo(-96, -44); c.lineTo(96, -44); c.stroke();   // the red thread
  c.fillStyle = '#d8281c'; c.beginPath(); c.arc(-6, -44, 9, 0, 7); c.fill(); c.restore();
}
export function thali(c, t, x, y, s = 1, o = {}) {   // a brass plate of enduri pitha, wrapped in turmeric leaf, steaming
  const { a = 1, steam = 1, n = 5 } = o; if (a <= 0) return; c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.4)'; c.beginPath(); c.ellipse(6, 10, 190, 30, 0, 0, 7); c.fill();
  let g = c.createLinearGradient(-170, 0, 170, 0); g.addColorStop(0, '#8a6018'); g.addColorStop(.45, '#f0cf6a'); g.addColorStop(1, '#a77a22'); c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 172, 40, 0, 0, 7); c.fill();
  c.strokeStyle = '#fff0b0'; c.lineWidth = 3; c.beginPath(); c.ellipse(0, -2, 164, 36, 0, Math.PI * 1.05, Math.PI * 1.95); c.stroke();
  g = c.createLinearGradient(0, -30, 0, 20); g.addColorStop(0, '#8a5e18'); g.addColorStop(1, '#d8aa44'); c.fillStyle = g; c.beginPath(); c.ellipse(0, 2, 136, 28, 0, 0, 7); c.fill();
  const P = [[-80, -4, -.2], [-8, -10, .1], [66, -4, .3], [-40, -34, .15], [32, -36, -.1], [0, -62, 0]];
  for (let k = 0; k < Math.min(n, P.length); k++) { const [px, py, rot] = P[k]; c.save(); c.translate(px, py); c.rotate(rot);
    g = c.createLinearGradient(0, -22, 0, 22); g.addColorStop(0, '#c6c24c'); g.addColorStop(1, '#7c8c2c'); c.fillStyle = g; c.beginPath(); c.moveTo(-52, 0); c.quadraticCurveTo(-30, -26, 0, -24); c.quadraticCurveTo(34, -26, 54, 0); c.quadraticCurveTo(34, 22, 0, 24); c.quadraticCurveTo(-30, 22, -52, 0); c.fill();
    c.strokeStyle = 'rgba(50,60,10,.5)'; c.lineWidth = 2; c.beginPath(); c.moveTo(-50, 0); c.quadraticCurveTo(0, -6, 52, 0); c.stroke(); for (let q = -3; q <= 3; q++) { c.beginPath(); c.moveTo(q * 13, -3); c.lineTo(q * 13 + 8, -18 + Math.abs(q) * 2); c.moveTo(q * 13, -3); c.lineTo(q * 13 + 8, 14 - Math.abs(q) * 2); c.stroke(); }
    c.strokeStyle = '#e8d8a0'; c.lineWidth = 2.6; c.beginPath(); c.moveTo(-12, -24); c.lineTo(-12, 24); c.stroke(); c.restore(); }
  if (steam > 0) { c.save(); c.globalCompositeOperation = 'lighter'; for (let k = 0; k < 6; k++) { const bx = -70 + k * 30, ph = t * .9 + k * 1.7; c.strokeStyle = `rgba(255,238,200,${.11 * steam})`; c.lineCap = 'round';
      c.filter = 'blur(7px)'; for (const [lw, al] of [[34, .45], [16, 1]]) { c.lineWidth = lw; c.globalAlpha = al; c.beginPath(); for (let j = 0; j <= 16; j++) { const u = j / 16, yy = -50 - u * 330 * (.8 + .4 * hh(k)), xx = bx + Math.sin(u * 5 + ph) * (10 + 26 * u) + u * 24; j ? c.lineTo(xx, yy) : c.moveTo(xx, yy); } c.stroke(); } } c.filter = 'none'; c.restore(); }
  c.restore();
}
// soft cast shadow of a figure on the floor, falling toward us and to the right (the light comes through the window)
let SH; export function castShadow(c, x, y, drawFn, a = .38, o = {}) {
  const { dir = 1, skew = .55, sq = .34, blur = 7 } = o;
  if (!SH) SH = mk(W, H); const sx = SH.getContext('2d'); sx.setTransform(1, 0, 0, 1, 0, 0); sx.globalCompositeOperation = 'source-over'; sx.clearRect(0, 0, W, H);
  drawFn(sx); sx.globalCompositeOperation = 'source-in'; sx.fillStyle = '#0c0502'; sx.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha *= a; c.filter = `blur(${blur}px)`; c.translate(x, y); c.transform(1, 0, -dir * skew, -sq, 0, 0); c.translate(-x, -y); c.drawImage(SH, 0, 0); c.restore();
}
export function bharaRest(c, x, y, s = 1, a = 1) {   // the maternal uncle's bhara, set down: two baskets heaped with fruit and new cloth, the bamboo pole laid across
  if (a <= 0) return; c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.4)'; c.beginPath(); c.ellipse(0, 90, 330, 26, 0, 0, 7); c.fill();
  basket(c, -150, 0, { ropes: false, fruit: 1, sari: 1 }); basket(c, 150, -4, { ropes: false, fruit: 1 });
  c.lineCap = 'round'; const Pp = [[-330, -60], [330, -52]]; c.strokeStyle = 'rgba(30,16,6,.45)'; c.lineWidth = 15; c.beginPath(); c.moveTo(Pp[0][0], Pp[0][1] + 4); c.lineTo(Pp[1][0], Pp[1][1] + 4); c.stroke();
  c.strokeStyle = '#a2802c'; c.lineWidth = 12; c.beginPath(); c.moveTo(...Pp[0]); c.lineTo(...Pp[1]); c.stroke(); c.strokeStyle = '#d8b660'; c.lineWidth = 3.4; c.beginPath(); c.moveTo(Pp[0][0], Pp[0][1] - 3); c.lineTo(Pp[1][0], Pp[1][1] - 3); c.stroke();
  c.strokeStyle = '#5e4414'; c.lineWidth = 2.6; for (const u of [.06, .22, .4, .62, .8, .94]) { const px = lerp(Pp[0][0], Pp[1][0], u), py = lerp(Pp[0][1], Pp[1][1], u); c.beginPath(); c.moveTo(px, py - 8); c.lineTo(px, py + 8); c.stroke(); }
  c.restore();
}
