// ── the twelve beats of Dhanu / Pahili Bhoga, full bleed, a different material for each stretch.
// Nothing is framed in a box. The bottom 560 px of every beat is kept quiet for the caption.
import { W, H, clamp, lerp, hh, rnd, glow } from './common.js';
import { PIG, cloth, texOver, paint, line, dots, rosette, creeper, along, bez, petal } from './patta.js';
import { lakshmi, jagannath } from './pfig.js';
import * as KK from './kit.js';
const { vgrad, band, tooth, nib, nibShape, hatch, stars, constellation, softGlow, tornRect, vig } = KK;

// ════════════════════════════════════════════════════════════════════ 1. the sanctum, painted
// Pattachitra pigment, full bleed. She has set the ladle down; the fire is out; the plate is empty.
function sanctum(c, o = {}) {
  const lid = o.lid !== false, her = o.her !== false, sc = o.scale || 1, cam = o.cam || 0;
  c.save(); if (cam) { c.translate(W / 2, 1180); c.scale(1 - cam * .55, 1 - cam * .55); c.translate(-W / 2, -1180); }

  // the wall of the kitchen-sanctum, and the floor it stands on
  vgrad(c, 0, H, [[0, '#8e5d2c'], [.26, '#b4813f'], [.62, '#c29553'], [1, '#c29553']]);
  band(c, 1150, 1282, '#9e2b25');                       // the red dado
  band(c, 1282, H, '#8a5c2e');                          // the floor — quiet under the words
  // a row of temple mouldings along the top, so the ceiling is a ceiling
  for (let i = 0; i < 3; i++) band(c, 96 + i * 34, 96 + i * 34 + 22, ['#7d4d24', '#a8702f', '#7d4d24'][i]);
  dots(c, along([60, 206], [W - 60, 206], 21), 5, PIG.yel);
  // the torana arch over the sanctum, so the wall above them is architecture and not a blank
  c.save(); c.globalAlpha = .95;
  for (const [px, m] of [[150, 1], [930, -1]]) {
    paint(c, k => { k.rect(px - 34, 236, 68, 700); }, '#a8702f', { lw: 2.4 });
    for (let i = 0; i < 6; i++) paint(c, k => { k.rect(px - 46, 268 + i * 112, 92, 22); }, '#7d4d24', { lw: 1.8 });
    paint(c, k => { k.moveTo(px + m * 34, 300);
      k.bezierCurveTo(px + m * 150, 286, px + m * 280, 318, px + m * 390, 404);
      k.lineTo(px + m * 384, 466); k.bezierCurveTo(px + m * 276, 384, px + m * 150, 352, px + m * 34, 366);
      k.closePath(); }, '#a8702f', { lw: 2.2 });
  }
  rosette(c, W / 2, 428, 54, 10, PIG.yel, PIG.red);
  c.restore();
  // the white jhoti creeper the women paint on the floor line
  creeper(c, 40, W - 40, 1220, 16);

  // ── the hearth, between the two of them
  const HX = 540, HY = 1150;
  paint(c, k => { k.moveTo(HX - 136, HY); k.lineTo(HX + 136, HY);
    k.lineTo(HX + 118, HY - 230); k.lineTo(HX - 118, HY - 230); k.closePath(); }, '#7a4a22', { lw: 2.6 });
  paint(c, k => { k.moveTo(HX - 62, HY); k.lineTo(HX + 62, HY);
    k.lineTo(HX + 46, HY - 92); k.lineTo(HX - 46, HY - 92); k.closePath(); }, '#2a1a10', { lw: 2.2 });
  // grey ash where the fire was
  paint(c, k => { k.moveTo(HX - 44, HY - 6); k.quadraticCurveTo(HX, HY - 54, HX + 44, HY - 6);
    k.closePath(); }, '#8d8578', { lw: 1.6 });
  dots(c, along([HX - 34, HY - 18], [HX + 34, HY - 18], 7), 3.4, '#5b534a');
  // the pot, with its lid on
  paint(c, k => { k.ellipse(HX, HY - 268, 118, 104, 0, 0, 7); }, '#8a5a2a', { lw: 2.8 });
  paint(c, k => { k.ellipse(HX, HY - 342, 78, 24, 0, 0, 7); }, '#6d4420', { lw: 2.2 });
  if (lid) {
    paint(c, k => { k.moveTo(HX - 96, HY - 352); k.quadraticCurveTo(HX, HY - 424, HX + 96, HY - 352);
      k.quadraticCurveTo(HX, HY - 330, HX - 96, HY - 352); k.closePath(); }, '#b3762f', { lw: 2.4 });
    paint(c, k => { k.ellipse(HX, HY - 420, 17, 13, 0, 0, 7); }, PIG.yel, { lw: 1.8 });
    // the ladle laid down across the lid — her hand is empty now
    line(c, k => { k.moveTo(HX - 150, HY - 330); k.lineTo(HX + 126, HY - 386); }, 11, '#2a1b10');
    line(c, k => { k.moveTo(HX - 150, HY - 330); k.lineTo(HX + 126, HY - 386); }, 5, PIG.yel);
    paint(c, k => { k.ellipse(HX - 172, HY - 324, 42, 24, -.2, 0, 7); }, PIG.yel, { lw: 2.4 });
  }

  // ── the ratnavedi and Mahaprabhu on it
  const VX = 858, VT = 1150;
  paint(c, k => { k.moveTo(VX - 196, VT); k.lineTo(VX + 212, VT);
    k.lineTo(VX + 188, VT + 128); k.lineTo(VX - 172, VT + 128); k.closePath(); }, '#b3762f', { lw: 2.4 });
  paint(c, k => { k.rect(VX - 214, VT - 26, 448, 26); }, '#c99445', { lw: 2 });
  dots(c, along([VX - 160, VT + 64], [VX + 164, VT + 64], 11), 4.2, PIG.red);
  jagannath(c, VX, VT - 480 * .96, .96);
  rosette(c, VX, 318, 46, 8, PIG.yel, PIG.red);
  line(c, k => { k.moveTo(VX, 272); k.lineTo(VX, 150); }, 6);
  paint(c, k => { k.moveTo(VX, 152); k.lineTo(VX + 108, 182); k.lineTo(VX, 212); k.closePath(); }, PIG.red, { lw: 2 });
  // the empty bhoga plate before him
  paint(c, k => { k.ellipse(VX - 34, VT - 8, 104, 30, 0, 0, 7); }, '#c08b33', { lw: 2.6 });
  paint(c, k => { k.ellipse(VX - 34, VT - 14, 72, 19, 0, 0, 7); }, '#d8b878', { lw: 1.8 });

  // ── Ma Lakshmi, tall at the left, her near hand come away empty
  if (her) lakshmi(c, 236, 1266, 1.00 * sc, { hand: [128, -300] });

  texOver(c, .42); c.restore();
  vig(c, .42, '28,12,4');
}
const B1 = { cap: ['From today, Ma Lakshmi will not cook', 'for *Mahaprabhu*.'], draw: c => sanctum(c) };

// ════════════════════════════════════════════════════════════════ 2. the road, pen on paper
// A different material entirely: warm rag paper, sepia nib, thin washes. She is small on it now.
function roadWorld(c, o = {}) {
  const road = clamp(o.road ?? 1), trees = o.trees ?? 2, temple = clamp(o.temple ?? 1);
  const moons = o.moons ?? 0, walk = clamp(o.walk ?? 1), her = o.her ?? 1;

  vgrad(c, 0, H, [[0, '#efe6cc'], [.40, '#e7dcbe'], [.62, '#dccfab'], [1, '#cdba8e']]);
  // the wash of distance, and the near field the words sit on
  c.save(); c.globalAlpha = .45; band(c, 800, 940, '#cbb98e'); c.restore();
  band(c, 1336, H, '#c0ab7e');
  c.save(); c.globalAlpha = .30; nib(c, [[0, 1336], [W, 1336]], 3, '#6b5131', 2.6, 21); c.restore();

  // the road: a long curve out of the bottom-left, away to the right
  const rp = bez([-170, 1330], [230, 1232], [520, 1078], [972, 918], 96);
  const take = Math.max(2, Math.round(rp.length * road));
  const seen = rp.slice(0, take);
  const off = (q, d) => q.map((p, i) => {
    const a = q[Math.max(0, i - 1)], b = q[Math.min(q.length - 1, i + 1)];
    const vx = b[0] - a[0], vy = b[1] - a[1], m = Math.hypot(vx, vy) || 1;
    return [p[0] + vy / m * d, p[1] - vx / m * d];
  });
  const wid = i => lerp(168, 30, Math.pow(i / Math.max(1, seen.length - 1), .82));
  const L = seen.map((p, i) => off([p], wid(i))[0] ? null : null);   // (kept simple below)
  const lo = [], ro = [];
  seen.forEach((p, i) => {
    const a = seen[Math.max(0, i - 1)], b = seen[Math.min(seen.length - 1, i + 1)];
    const vx = b[0] - a[0], vy = b[1] - a[1], m = Math.hypot(vx, vy) || 1;
    lo.push([p[0] + vy / m * wid(i), p[1] - vx / m * wid(i)]);
    ro.push([p[0] - vy / m * wid(i), p[1] + vx / m * wid(i)]);
  });
  c.save(); c.beginPath();
  lo.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
  for (let i = ro.length - 1; i >= 0; i--) c.lineTo(ro[i][0], ro[i][1]);
  c.closePath(); c.fillStyle = '#c6ab76'; c.fill(); c.restore();
  nib(c, lo, 3.4, '#5b4428', 1.4, 2); nib(c, ro, 3.4, '#5b4428', 1.4, 9);
  // the cart ruts
  c.save(); c.globalAlpha = .45;
  nib(c, seen.map((p, i) => [p[0] + wid(i) * .34, p[1] - wid(i) * .1]), 1.8, '#6b5131', 1.2, 4);
  nib(c, seen.map((p, i) => [p[0] - wid(i) * .34, p[1] + wid(i) * .1]), 1.8, '#6b5131', 1.2, 6);
  c.restore();

  // the trees, drawn one at a time as the camera reaches them
  const TREE = [[210, 1178, 1.08, 3], [782, 892, .64, 8]];
  for (let i = 0; i < Math.min(trees, TREE.length); i++) {
    const [x, y, s, sd] = TREE[i];
    nib(c, [[x, y], [x - 6 * s, y - 150 * s], [x + 4 * s, y - 250 * s]], 9 * s, '#55402a', 1.4, sd);
    c.save(); c.globalAlpha = .9;
    for (let k = 0; k < 11; k++) {
      const a = k / 11 * Math.PI * 2, rr = (78 + hh(k + sd) * 30) * s;
      petal(c, x + Math.cos(a) * rr * .72, y - 262 * s + Math.sin(a) * rr * .56,
        74 * s, 46 * s, a, '#7d8a4e', { lw: 2, ink: '#45502a' });
    }
    c.restore();
    rosette(c, x + 2 * s, y - 266 * s, 40 * s, 8, '#8d9a58', '#c9a44a', { lw: 1.8 });
  }

  // the temple she is leaving, far behind on the left
  if (temple > .02) {
    c.save(); c.globalAlpha = temple;
    const TX = 158, TY = 952, s = .86;
    nibShape(c, [[TX - 96 * s, TY], [TX + 96 * s, TY], [TX + 96 * s, TY - 150 * s], [TX - 96 * s, TY - 150 * s]], '#cdbb92', 3, '#5b4428', 11);
    const RW = [150, 128, 104, 78, 52];
    RW.forEach((w, i) => nibShape(c, [[TX - w * s, TY - (150 + i * 46) * s], [TX + w * s, TY - (150 + i * 46) * s],
      [TX + (w - 18) * s, TY - (150 + (i + 1) * 46) * s], [TX - (w - 18) * s, TY - (150 + (i + 1) * 46) * s]],
      '#d6c69e', 2.6, '#5b4428', 12 + i));
    c.save(); c.beginPath(); c.ellipse(TX, TY - 400 * s, 44 * s, 20 * s, 0, 0, 7);
    c.fillStyle = '#cdbb92'; c.fill(); c.strokeStyle = '#5b4428'; c.lineWidth = 2.4; c.stroke(); c.restore();
    nib(c, [[TX, TY - 416 * s], [TX, TY - 486 * s]], 4, '#5b4428', 1, 14);
    nibShape(c, [[TX, TY - 486 * s], [TX + 74 * s, TY - 464 * s], [TX, TY - 442 * s]], '#a8402f', 2.4, '#5b4428', 15);
    c.restore();
  }

  // the moons, counted out across the sky, one for each turn of the month
  for (let i = 0; i < moons; i++) {
    const x = lerp(176, 940, i / 7), y = 330 - Math.sin(i / 7 * Math.PI) * 54, r = 30;
    const f = i / 7;
    c.save();
    c.beginPath(); c.arc(x, y, r, 0, 7); c.fillStyle = '#cfc09a'; c.fill();
    c.strokeStyle = '#6b5131'; c.lineWidth = 2; c.stroke();
    c.beginPath();
    if (f <= .5) { c.arc(x, y, r, -Math.PI / 2, Math.PI / 2); c.ellipse(x, y, r * (1 - f * 4 > 0 ? 1 - f * 4 : (f * 4 - 1)), r, 0, Math.PI / 2, -Math.PI / 2, f * 4 < 1); }
    else { c.arc(x, y, r, Math.PI / 2, -Math.PI / 2); c.ellipse(x, y, r * Math.abs(3 - f * 4), r, 0, -Math.PI / 2, Math.PI / 2, f * 4 < 3); }
    c.fillStyle = '#f6edd4'; c.fill(); c.restore();
  }

  // Ma Lakshmi, now small, walking away up the road
  if (her > .02) {
    const u = clamp(walk), p = [lerp(176, 716, u), lerp(1276, 952, u)], s = lerp(.40, .20, u);
    c.save(); c.globalAlpha = her;
    lakshmi(c, p[0], p[1], s, { hand: [150, -500] });
    c.restore();
  }
  tooth(c, .07, 4);
  vig(c, .30, '70,52,28');
}
const B2 = { pale: true, cap: ['She is going to her *father\u2019s house* —', 'for a whole month.'],
  draw: c => roadWorld(c, { road: 1, trees: 2, temple: 1, moons: 8, walk: 1 }) };

// ══════════════════════════════════════════════════════ 3. Dhanu to Makar, as the sky itself
// Indigo night, white chalk. The bow and the sea-creature are STARS, not a goddess bent into a shape.
function skyChart(c, o = {}) {
  const sun = clamp(o.sun ?? 1);
  vgrad(c, 0, H, [[0, '#0d1430'], [.46, '#172342'], [.8, '#22304c'], [1, '#2b3a56']]);
  stars(c, 320, 0, 1360, 5);
  // the horizon, a thin dark line of land, and quiet sky under it for the words
  c.save(); c.fillStyle = '#0a1024'; c.beginPath();
  c.moveTo(0, 1372); c.lineTo(W, 1352); c.lineTo(W, H); c.lineTo(0, H); c.closePath(); c.fill(); c.restore();

  // DHANU — the archer's bow, in stars, on the left
  // the stave of the bow, bent
  constellation(c, [[196, 668], [136, 782, 1.2], [122, 912], [168, 1036], [252, 1116, 1.1]], '#dfe8ff', 1.6, 4.6);
  // the string, straight from nock to nock
  constellation(c, [[196, 668], [206, 892, .9], [252, 1116]], '#dfe8ff', 1.4, 3.6);
  // the arrow on it, pointing the way the month runs
  constellation(c, [[206, 892], [330, 884], [452, 876, 1.3]], '#dfe8ff', 1.4, 3.8);
  constellation(c, [[452, 876, 1.3], [404, 838]], '#dfe8ff', 1.1, 2.6);
  constellation(c, [[452, 876, 1.3], [404, 914]], '#dfe8ff', 1.1, 2.6);
  // MAKARA — the sea-creature, in stars, on the right
  // the long snout, the head, the body, and the tail curled up the way a makara's does
  constellation(c, [[596, 1042], [688, 1004, 1.2], [760, 1012], [818, 1056, 1.3], [870, 1120],
    [934, 1156], [998, 1120, 1.1], [1014, 1046], [962, 1002, 1.2]], '#dfe8ff', 1.6, 4.4);
  constellation(c, [[818, 1056], [790, 1136], [856, 1176, .9]], '#dfe8ff', 1.3, 3.2);
  constellation(c, [[688, 1004], [656, 946, .9]], '#dfe8ff', 1.2, 2.8);

  // the sun's own road between the two, the thing that takes a month to cross
  const arc = bez([250, 820], [440, 452], [726, 486], [896, 1008], 80);
  c.save(); c.setLineDash([9, 13]); c.strokeStyle = '#8fa4d8'; c.globalAlpha = .75; c.lineWidth = 2.4;
  c.beginPath(); arc.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke(); c.restore();
  // and the sun on it
  const p = arc[Math.round(clamp(sun) * 0.06 * (arc.length - 1))];
  softGlow(c, p[0], p[1], 190, 'rgb(255,206,120)', .55);
  c.save(); c.fillStyle = '#ffd98a'; c.beginPath(); c.arc(p[0], p[1], 44, 0, 7); c.fill();
  c.strokeStyle = '#ffeec4'; c.lineWidth = 2;
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2;
    c.beginPath(); c.moveTo(p[0] + Math.cos(a) * 56, p[1] + Math.sin(a) * 56);
    c.lineTo(p[0] + Math.cos(a) * 80, p[1] + Math.sin(a) * 80); c.stroke(); }
  c.restore();
  // the two names, chalked under their figures the way a star chart labels them
  c.save(); c.globalAlpha = .62; c.fillStyle = '#c3d0f0'; c.textAlign = 'center';
  c.font = 'italic 600 44px "CormorantG"';
  c.fillText('DHANU', 210, 1222); c.fillText('MAKARA', 812, 1268); c.restore();
  tooth(c, .05, 9);
  vig(c, .5, '2,6,20');
}
const B3 = { cap: ['From *Dhanu* Sankranti to *Makar* Sankranti.'], draw: c => skyChart(c) };

// ══════════════════════════════════════════════════ 4. the Rosaghara, cold. Gouache, lamplight.
// The great temple kitchen with nobody in it: the stack unused, the ladles hung, the hearths grey.
function coldKitchen(c) {
  vgrad(c, 0, H, [[0, '#19110a'], [.3, '#2a1c11'], [.62, '#3b2816'], [1, '#4a3420']]);
  // one shaft of morning through a high window, the only light in the room
  c.save(); c.globalAlpha = .5;
  const g = c.createLinearGradient(640, 0, 980, 1200);
  g.addColorStop(0, 'rgba(255,220,150,.42)'); g.addColorStop(1, 'rgba(255,220,150,0)');
  c.fillStyle = g; c.beginPath();
  c.moveTo(560, 0); c.lineTo(880, 0); c.lineTo(1080, 1180); c.lineTo(700, 1180); c.closePath(); c.fill();
  c.restore();
  band(c, 1252, H, '#53391f');                    // the floor, quiet for the words
  c.save(); c.globalAlpha = .35; band(c, 1252, 1276, '#6b4a28'); c.restore();

  // the beam, and the ladles hung from it where nobody has taken them down
  band(c, 236, 276, '#2d1d10');
  band(c, 276, 288, '#1b1009');
  [[206, 92, 46], [372, 58, 36], [540, 104, 41], [706, 70, 32]].forEach(([x, d, r], i) => {
    const hy = 288 + d;                                  // the hook, then the long handle, then the bowl
    line(c, k => { k.moveTo(x, 288); k.lineTo(x, hy); }, 4, '#120b06');
    line(c, k => { k.moveTo(x, hy); k.lineTo(x + 8, hy + 230); }, 10, '#2d1d10');
    line(c, k => { k.moveTo(x, hy); k.lineTo(x + 8, hy + 230); }, 5, '#6b4a28');
    paint(c, k => { k.moveTo(x + 8 - r, hy + 232);
      k.bezierCurveTo(x + 8 - r - 10, hy + 296, x + 8 + r + 10, hy + 296, x + 8 + r, hy + 232);
      k.quadraticCurveTo(x + 8, hy + 210, x + 8 - r, hy + 232); k.closePath(); }, '#a8762e', { lw: 2.4, ink: '#120b06' });
    paint(c, k => { k.ellipse(x + 8, hy + 230, r * .74, r * .24, 0, 0, 7); }, '#c89a44', { lw: 1.6, ink: '#120b06' });
  });

  // the stack of clay pots — the kitchen that feeds a lakh of people, standing idle
  const ROWS = [[6, 1246, 54], [5, 1152, 52], [4, 1062, 50], [3, 976, 48], [2, 894, 46], [1, 816, 44]];
  for (const [n, y, r] of ROWS) for (let i = 0; i < n; i++) {
    const x = 332 + (i - (n - 1) / 2) * (r * 2.16);
    paint(c, k => { k.ellipse(x, y - r, r, r * .96, 0, 0, 7); }, '#8a5a2a', { lw: 2.4, ink: '#160d06' });
    paint(c, k => { k.ellipse(x, y - r * 1.74, r * .64, r * .2, 0, 0, 7); }, '#6d4420', { lw: 1.8, ink: '#160d06' });
    c.save(); c.globalAlpha = .22; c.fillStyle = '#f0d6a0';
    c.beginPath(); c.ellipse(x - r * .34, y - r * 1.1, r * .22, r * .4, -.4, 0, 7); c.fill(); c.restore();
  }

  // the hearths, swept and grey
  for (const [hx, hs] of [[756, 1], [946, .86]]) {
    const hb = 1252, hh2 = 196 * hs, hw = 128 * hs;
    paint(c, k => { k.moveTo(hx - hw, hb); k.lineTo(hx + hw, hb);
      k.lineTo(hx + hw * .74, hb - hh2); k.lineTo(hx - hw * .74, hb - hh2); k.closePath(); }, '#3a2615', { lw: 2.6, ink: '#160d06' });
    paint(c, k => { k.moveTo(hx - hw * .5, hb); k.lineTo(hx + hw * .5, hb);
      k.lineTo(hx + hw * .36, hb - hh2 * .52); k.lineTo(hx - hw * .36, hb - hh2 * .52); k.closePath(); }, '#15100b', { lw: 2 });
    // swept ash, grey and cold
    paint(c, k => { k.moveTo(hx - hw * .42, hb - 6); k.quadraticCurveTo(hx, hb - hh2 * .44, hx + hw * .42, hb - 6);
      k.closePath(); }, '#8d8578', { lw: 1.4, ink: '#2a2018' });
    dots(c, along([hx - hw * .3, hb - 22], [hx + hw * .3, hb - 22], 6), 3.4, '#5b534a');
  }
  // and the one plate that should have been full, standing in the only light there is
  glow(c, 790, 1012, 360, .3, '255,214,154');
  paint(c, k => { k.ellipse(790, 1026, 124, 34, 0, 0, 7); }, '#a8762e', { lw: 2.8, ink: '#160d06' });
  paint(c, k => { k.ellipse(790, 1018, 86, 22, 0, 0, 7); }, '#c89a44', { lw: 1.8, ink: '#160d06' });
  paint(c, k => { k.ellipse(790, 1014, 50, 12, 0, 0, 7); }, '#8a5a2a', { lw: 1.4, ink: '#160d06' });
  vig(c, .62, '0,0,0');
}
const B4 = { cap: ['Then who will cook for Mahaprabhu?'], draw: c => coldKitchen(c) };

export const BEATS = [B1, B2, B3, B4];

// ── the opening move, broken into the four steps the camera actually takes
export const STAGE = [
  { cap: ['From today, Ma Lakshmi will not cook', 'for *Mahaprabhu*.'], draw: c => sanctum(c) },
  { cap: null, draw: c => sanctum(c, { cam: .55 }) },
  { pale: true, cap: null, draw: c => roadWorld(c, { road: .34, trees: 0, temple: 1, moons: 0, walk: .12 }) },
  { pale: true, cap: ['She is going to her *father\u2019s house* —', 'for a whole month.'],
    draw: c => roadWorld(c, { road: .72, trees: 1, temple: 1, moons: 3, walk: .52 }) },
];

// ── Ma Yashoda is one woman, and she wears the same deep-green sari every time she appears.
const YSARI = '#2f6b5c';
const yashoda = (c, x, y, s, o = {}) =>
  lakshmi(c, x, y, s, Object.assign({ crown: false, lotus: false, cloth: YSARI }, o));

// ══════════════════════════════════════════════════ 5. Ma Yashoda, in her own courtyard. Painted.
function courtyard(c) {
  vgrad(c, 0, H, [[0, '#8fb2c4'], [.30, '#bcd0d2'], [.52, '#d8c9a4'], [1, '#c9a86f']]);
  // the wall of the house behind her, washed ochre, with a jhoti band
  paint(c, k => { k.rect(0, 470, 712, 830); }, '#cf9f5c', { lw: 0 });
  for (let i = 0; i < 3; i++) paint(c, k => { k.rect(0, 470 + i * 30, 740 - i * 26, 18); }, '#a8702f', { lw: 0 });
  creeper(c, 20, 700, 612, 15);
  band(c, 1300, H, '#b08a53');                        // the swept courtyard — quiet for the words
  c.save(); c.globalAlpha = .35; band(c, 1300, 1326, '#c9a86f'); c.restore();
  // the jhoti the women paint on the ground every morning
  c.save(); c.globalAlpha = .8;
  for (let i = 0; i < 5; i++) rosette(c, 150 + i * 196, 1348, 34, 8, '#f4ead2', '#e3cf9c', { lw: 1.4 });
  c.restore();

  // the butter: the pot, the churn, the rope
  const BX = 690, BY = 1300;
  paint(c, k => { k.ellipse(BX, BY - 150, 160, 150, 0, 0, 7); }, '#8a5a2a', { lw: 2.8 });
  paint(c, k => { k.ellipse(BX, BY - 290, 104, 32, 0, 0, 7); }, '#6d4420', { lw: 2.2 });
  paint(c, k => { k.moveTo(BX - 92, BY - 296); k.bezierCurveTo(BX - 60, BY - 372, BX + 62, BY - 372, BX + 94, BY - 296);
    k.quadraticCurveTo(BX, BY - 266, BX - 92, BY - 296); k.closePath(); }, '#f6efdc', { lw: 2 });
  dots(c, [[BX - 40, BY - 322], [BX + 18, BY - 338], [BX + 58, BY - 312]], 7, '#e7dcc0');
  line(c, k => { k.moveTo(BX + 6, BY - 356); k.lineTo(BX + 22, BY - 672); }, 11, '#2a1b10');
  line(c, k => { k.moveTo(BX + 6, BY - 356); k.lineTo(BX + 22, BY - 672); }, 5, '#b3762f');
  for (let i = 0; i < 7; i++) line(c, k => { k.moveTo(BX + 8 + i * 2, BY - 400 - i * 16);
    k.quadraticCurveTo(BX + 54, BY - 410 - i * 16, BX + 12 + i * 2, BY - 420 - i * 16); }, 2.4, '#6b5131');

  // the cow in the yard behind, because this is a cowherd's house
  c.save(); c.globalAlpha = .95;
  paint(c, k => { k.moveTo(880, 1140); k.bezierCurveTo(880, 1022, 1010, 1010, 1046, 1052);
    k.bezierCurveTo(1080, 1096, 1070, 1180, 1050, 1210); k.lineTo(1024, 1210); k.lineTo(1020, 1148);
    k.lineTo(946, 1148); k.lineTo(942, 1210); k.lineTo(912, 1210); k.closePath(); }, '#e6dcc6', { lw: 2.4 });
  paint(c, k => { k.moveTo(880, 1052); k.bezierCurveTo(846, 1040, 828, 1072, 840, 1106);
    k.quadraticCurveTo(866, 1122, 886, 1104); k.closePath(); }, '#e6dcc6', { lw: 2.2 });
  paint(c, k => { k.moveTo(846, 1044); k.quadraticCurveTo(826, 1014, 850, 1010); k.closePath(); }, '#b3762f', { lw: 1.8 });
  dots(c, [[852, 1072]], 5, PIG.black);
  c.restore();

  // and Yashoda herself, her hand on the churn
  yashoda(c, 380, 1308, .98, { hand: [168, -520] });
  texOver(c, .34);
  vig(c, .34, '60,38,14');
}
const B5 = { cap: ['Tradition says — *Ma Yashoda*.'], draw: c => courtyard(c) };

// ════════════════════════════════════ 6. our own homes, as cut paper against the evening
// Flat cut shapes, backlit. No faces, no line work — a completely different hand from the painted beats.
function cutLane(c) {
  vgrad(c, 0, H, [[0, '#2a2552'], [.28, '#6b3f63'], [.52, '#c46a4c'], [.72, '#e8a059'], [1, '#f2c278']]);
  softGlow(c, 700, 1060, 620, 'rgb(255,206,130)', .55);
  // the far village, one flat cut
  const far = y => { c.fillStyle = '#7a4a63'; c.beginPath(); c.moveTo(0, y);
    [[70, -56], [140, -20], [210, -86], [300, -40], [372, -112], [470, -52], [560, -96], [660, -34],
     [760, -78], [860, -30], [980, -70], [1080, -40]].forEach(([x, d]) => c.lineTo(x, y + d));
    c.lineTo(W, H); c.lineTo(0, H); c.closePath(); c.fill(); };
  far(1066);
  // the near houses, cut darker, with one doorway full of light
  c.save(); c.fillStyle = '#3f2340';
  c.beginPath();
  c.moveTo(0, 1240); c.lineTo(0, 900); c.lineTo(250, 900); c.lineTo(250, 806);
  c.lineTo(392, 740); c.lineTo(534, 806); c.lineTo(534, 1240); c.closePath(); c.fill();
  c.beginPath();
  c.moveTo(760, 1240); c.lineTo(760, 862); c.lineTo(900, 782); c.lineTo(1080, 880); c.lineTo(1080, 1240);
  c.closePath(); c.fill(); c.restore();
  // the lit doorway she is leaving
  c.save(); c.fillStyle = '#ffd58a';
  c.beginPath(); c.moveTo(300, 1240); c.lineTo(300, 1016);
  c.quadraticCurveTo(378, 924, 456, 1016); c.lineTo(456, 1240); c.closePath(); c.fill();
  softGlow(c, 378, 1080, 300, 'rgb(255,214,140)', .6); c.restore();
  // the mother standing in it, a cut silhouette
  c.save(); c.fillStyle = '#2a1830';
  c.translate(366, 1240); c.scale(.46, .46);
  c.beginPath(); c.moveTo(-96, 0); c.bezierCurveTo(-118, -300, -108, -560, -76, -700);
  c.bezierCurveTo(-60, -790, 54, -790, 66, -700);
  c.bezierCurveTo(96, -560, 104, -300, 92, 0); c.closePath(); c.fill();
  c.beginPath(); c.arc(0, -820, 64, 0, 7); c.fill();
  c.beginPath(); c.arc(-56, -828, 38, 0, 7); c.fill();
  c.restore();
  // the ground, flat and dark, where the words go
  band(c, 1240, H, '#1f1430');
  // the bride, walking away down the lane, carried on the light
  c.save(); c.fillStyle = '#140d22';
  c.translate(700, 1250); c.scale(.56, .56);
  c.beginPath(); c.moveTo(-100, 0); c.bezierCurveTo(-124, -300, -112, -560, -78, -702);
  c.bezierCurveTo(-62, -792, 56, -792, 70, -702);
  c.bezierCurveTo(100, -560, 110, -300, 96, 0); c.closePath(); c.fill();
  c.beginPath(); c.arc(4, -822, 66, 0, 7); c.fill();
  c.beginPath(); c.moveTo(-40, -760); c.bezierCurveTo(-120, -700, -140, -480, -124, -240);
  c.lineTo(-86, -244); c.bezierCurveTo(-100, -470, -86, -680, -22, -722); c.closePath(); c.fill();
  c.restore();
  // her long shadow, thrown back at the door she came out of
  c.save(); c.globalAlpha = .45; c.fillStyle = '#120b1e';
  c.beginPath(); c.ellipse(700, 1262, 190, 26, 0, 0, 7); c.fill(); c.restore();
  tooth(c, .05, 12);
  vig(c, .5, '14,8,26');
}
const B6 = { cap: ['Just as in our own homes: when the bride', 'goes to her father\u2019s house,'], draw: c => cutLane(c) };

// ══════════════════════════════════════ 7. the son eats. Painted, one lamp, close in.
function theMeal(c) {
  vgrad(c, 0, H, [[0, '#14100c'], [.26, '#2b1f14'], [.6, '#46301b'], [1, '#5a3d22']]);
  softGlow(c, 666, 1030, 700, 'rgb(255,196,110)', .5);
  band(c, 1290, H, '#4d3420');
  // the mat they sit on
  paint(c, k => { k.moveTo(236, 1292); k.lineTo(1030, 1292); k.lineTo(946, 1180); k.lineTo(330, 1180); k.closePath(); },
    '#8a6a38', { lw: 2.4, ink: '#1a1109' });
  for (let i = 1; i < 9; i++) line(c, k => { k.moveTo(330 + i * 68, 1180); k.lineTo(236 + i * 88, 1292); }, 1.6, '#6b5028');

  // Mahaprabhu, seated low and close — the same deity, not a different boy
  jagannath(c, 700, 1180 - 480 * .92, .92);
  // his plate, full
  paint(c, k => { k.ellipse(676, 1214, 206, 58, 0, 0, 7); }, '#a8762e', { lw: 2.8, ink: '#1a1109' });
  paint(c, k => { k.ellipse(676, 1204, 158, 42, 0, 0, 7); }, '#c89a44', { lw: 1.8, ink: '#1a1109' });
  paint(c, k => { k.moveTo(566, 1200); k.bezierCurveTo(584, 1126, 652, 1108, 686, 1136);
    k.bezierCurveTo(722, 1106, 782, 1142, 782, 1200);
    k.quadraticCurveTo(676, 1230, 566, 1200); k.closePath(); }, '#f4ead2', { lw: 2.2, ink: '#1a1109' });
  dots(c, along([592, 1176], [760, 1176], 13), 2.6, '#cdb078');

  // Ma Yashoda beside him, serving — a whole woman, in the same green sari
  yashoda(c, 300, 1292, .86, { hand: [176, -438] });
  // the ladle in her hand, tipped over his plate
  line(c, k => { k.moveTo(458, 918); k.lineTo(620, 1062); }, 12, '#2a1b10');
  line(c, k => { k.moveTo(458, 918); k.lineTo(620, 1062); }, 6, '#c89a44');
  paint(c, k => { k.ellipse(636, 1082, 50, 28, -.72, 0, 7); }, '#c89a44', { lw: 2.6, ink: '#1a1109' });
  paint(c, k => { k.ellipse(640, 1076, 32, 16, -.72, 0, 7); }, '#f4ead2', { lw: 1.4, ink: '#1a1109' });

  // the one lamp
  paint(c, k => { k.moveTo(912, 1212); k.bezierCurveTo(924, 1268, 1026, 1268, 1038, 1212);
    k.closePath(); }, '#a8762e', { lw: 2.4, ink: '#1a1109' });
  paint(c, k => { k.ellipse(975, 1210, 68, 18, 0, 0, 7); }, '#6d4420', { lw: 1.8, ink: '#1a1109' });
  paint(c, k => { k.moveTo(998, 1208); k.bezierCurveTo(1008, 1170, 998, 1140, 976, 1124);
    k.bezierCurveTo(990, 1152, 986, 1186, 968, 1202); k.closePath(); }, '#ffd98a', { lw: 1.6, ink: '#8a5a2a' });
  softGlow(c, 984, 1170, 240, 'rgb(255,200,120)', .5);
  texOver(c, .3);
  vig(c, .6, '0,0,0');
}
const B7 = { cap: ['the son eats his *mother\u2019s* cooking again.'], draw: c => theMeal(c) };

// ══════════════════════════ 8. before the crow calls. Wash and silhouette against the dawn.
function dawnTemple(c) {
  vgrad(c, 0, H, [[0, '#1b2a44'], [.22, '#44496a'], [.40, '#8d6a6a'], [.56, '#d9906a'], [.70, '#f0bb7e'], [1, '#f6d6a2']]);
  softGlow(c, 760, 1040, 760, 'rgb(255,214,150)', .75);
  // the sun, enormous and low
  c.save(); c.fillStyle = '#ffe3a8'; c.beginPath(); c.arc(760, 1040, 250, 0, 7); c.fill(); c.restore();
  // banks of mist, flat and pale — the quiet ground the words sit on
  for (const [y, a, h] of [[1150, .3, 46], [1230, .4, 54], [1316, .55, 70], [1420, .7, 120], [1560, .85, 360]]) {
    c.save(); c.globalAlpha = a; c.fillStyle = '#f7e3c2'; c.fillRect(0, y, W, h); c.restore();
  }
  // the Srimandir against the sun: the rekha deul behind, the pidha halls stepping down in front.
  c.save(); c.fillStyle = '#2b1f2c';
  const DB = 1318, DS = .92, DX = 322;
  // the halls — each one solid, with its courses cut into the silhouette
  [[DX + 262, 150, 108], [DX + 404, 122, 84], [DX + 520, 96, 62]].forEach(([x, w, h0]) => {
    const N = 7, top = h0 + 240;
    c.beginPath(); c.moveTo(x - w, DB); c.lineTo(x - w, DB - h0);
    for (let i = 0; i < N; i++) {
      const w0 = w * (1 - i / N * .76), w1 = w * (1 - (i + 1) / N * .76);
      const y0 = DB - h0 - (top - h0) * i / N, y1 = DB - h0 - (top - h0) * (i + 1) / N;
      c.lineTo(x - w0, y1); c.lineTo(x - w1, y1);
    }
    c.lineTo(x, DB - top - 34);
    for (let i = N - 1; i >= 0; i--) {
      const w0 = w * (1 - i / N * .76), w1 = w * (1 - (i + 1) / N * .76);
      const y1 = DB - h0 - (top - h0) * (i + 1) / N;
      c.lineTo(x + w1, y1); c.lineTo(x + w0, y1);
    }
    c.lineTo(x + w, DB - h0); c.lineTo(x + w, DB); c.closePath(); c.fill();
  });
  // the tower
  c.beginPath();
  c.moveTo(DX - 168 * DS, DB);
  c.bezierCurveTo(DX - 168 * DS, DB - 430 * DS, DX - 142 * DS, DB - 700 * DS, DX - 70 * DS, DB - 866 * DS);
  c.lineTo(DX + 70 * DS, DB - 866 * DS);
  c.bezierCurveTo(DX + 142 * DS, DB - 700 * DS, DX + 168 * DS, DB - 430 * DS, DX + 168 * DS, DB);
  c.closePath(); c.fill();
  c.save(); c.globalAlpha = .16; c.fillStyle = '#f0d4b4';
  c.fillRect(DX - 22 * DS, DB - 830 * DS, 44 * DS, 830 * DS);
  c.fillRect(DX - 118 * DS, DB - 700 * DS, 20 * DS, 700 * DS);
  c.fillRect(DX + 98 * DS, DB - 700 * DS, 20 * DS, 700 * DS); c.restore();
  c.fillStyle = '#2b1f2c';
  c.fillRect(DX - 64 * DS, DB - 908 * DS, 128 * DS, 46 * DS);
  c.beginPath(); c.ellipse(DX, DB - 938 * DS, 118 * DS, 44 * DS, 0, 0, 7); c.fill();
  c.fillRect(DX - 16 * DS, DB - 1046 * DS, 32 * DS, 112 * DS);
  c.beginPath(); c.arc(DX, DB - 1062 * DS, 32 * DS, 0, 7); c.fill();
  c.beginPath(); c.moveTo(DX, DB - 1086 * DS); c.lineTo(DX, DB - 1190 * DS);
  c.lineTo(DX + 148 * DS, DB - 1146 * DS); c.closePath(); c.fill();
  c.restore();

  // the crow, perched on a branch at the top right, its beak still shut
  c.save(); c.fillStyle = '#19141c';
  c.beginPath(); c.moveTo(W, 212); c.bezierCurveTo(W - 150, 228, W - 268, 268, W - 368, 330);
  c.lineTo(W - 358, 354); c.bezierCurveTo(W - 258, 292, W - 144, 252, W, 238); c.closePath(); c.fill();
  c.translate(W - 268, 282);
  c.beginPath(); c.moveTo(-78, 6); c.bezierCurveTo(-62, -44, 20, -62, 60, -34);
  c.bezierCurveTo(96, -6, 82, 28, 38, 34); c.lineTo(-44, 30); c.closePath(); c.fill();
  c.beginPath(); c.moveTo(62, -14); c.lineTo(126, 44); c.lineTo(60, 26); c.closePath(); c.fill();
  c.beginPath(); c.arc(-62, -34, 30, 0, 7); c.fill();
  c.beginPath(); c.moveTo(-86, -42); c.lineTo(-136, -32); c.lineTo(-86, -22); c.closePath(); c.fill();
  c.fillRect(-36, 28, 7, 28); c.fillRect(-4, 28, 7, 28);
  c.restore();
  // the bhoga going up the steps, covered, with the steam of it
  c.save();
  paint(c, k => { k.moveTo(828, 1322); k.lineTo(1002, 1322); k.lineTo(986, 1268); k.lineTo(844, 1268); k.closePath(); },
    '#7a5436', { lw: 2.2, ink: '#241812' });
  paint(c, k => { k.ellipse(914, 1268, 104, 26, 0, 0, 7); }, '#b3823a', { lw: 2.4, ink: '#241812' });
  paint(c, k => { k.moveTo(828, 1264); k.bezierCurveTo(838, 1176, 990, 1176, 1000, 1264);
    k.quadraticCurveTo(914, 1288, 828, 1264); k.closePath(); }, '#c99445', { lw: 2.4, ink: '#241812' });
  paint(c, k => { k.ellipse(914, 1166, 18, 13, 0, 0, 7); }, '#e7c470', { lw: 1.8, ink: '#241812' });
  c.globalAlpha = .5; c.strokeStyle = '#fff3dc'; c.lineWidth = 5; c.lineCap = 'round';
  for (const dx of [-42, 0, 42]) { c.beginPath(); c.moveTo(914 + dx, 1150);
    c.bezierCurveTo(914 + dx - 28, 1090, 914 + dx + 28, 1050, 914 + dx - 10, 990); c.stroke(); }
  c.restore();
  c.save();
  const mg = c.createLinearGradient(0, 1300, 0, 1700);
  mg.addColorStop(0, 'rgba(96,52,30,0)'); mg.addColorStop(1, 'rgba(78,38,22,.62)');
  c.fillStyle = mg; c.fillRect(0, 1300, W, 420); c.restore();
  vig(c, .42, '40,22,30');
}
const B8 = { cap: ['Every dawn this month — before the *crow* calls —', 'a special bhoga is offered.'],
  draw: c => dawnTemple(c) };

// ════════════════════════════ 9. its name. Gold leaf on a dark ground, like a manuscript plate.
function goldPlate(c) {
  vgrad(c, 0, H, [[0, '#0b0906'], [.5, '#16110a'], [1, '#221a10']]);
  // beaten-gold ground, burnished in rings
  c.save();
  for (let i = 0; i < 26; i++) {
    c.globalAlpha = .05 + (i % 3) * .015;
    c.strokeStyle = '#d9b05a'; c.lineWidth = 2 + (i % 4) * 3;
    c.beginPath(); c.ellipse(540, 860, 120 + i * 34, 110 + i * 31, 0, 0, 7); c.stroke();
  }
  c.restore();
  softGlow(c, 540, 870, 560, 'rgb(255,206,110)', .5);
  // the cover, lifted, and the light coming out from under it
  c.save();
  c.globalAlpha = .9;
  paint(c, k => { k.moveTo(236, 742); k.bezierCurveTo(254, 586, 580, 574, 606, 736);
    k.quadraticCurveTo(422, 782, 236, 742); k.closePath(); }, '#c99445', { lw: 3, ink: '#2a1c0c' });
  paint(c, k => { k.ellipse(420, 564, 24, 17, 0, 0, 7); }, '#f0d183', { lw: 2, ink: '#2a1c0c' });
  c.restore();
  // the thali under it, and the rice standing in the light
  paint(c, k => { k.ellipse(600, 1040, 310, 88, 0, 0, 7); }, '#b3823a', { lw: 3.2, ink: '#2a1c0c' });
  paint(c, k => { k.ellipse(600, 1022, 244, 68, 0, 0, 7); }, '#d9b05a', { lw: 2, ink: '#2a1c0c' });
  paint(c, k => { k.moveTo(430, 1016); k.bezierCurveTo(452, 904, 560, 876, 606, 914);
    k.bezierCurveTo(656, 872, 764, 918, 768, 1016);
    k.quadraticCurveTo(600, 1056, 430, 1016); k.closePath(); }, '#f7eed6', { lw: 2.4, ink: '#2a1c0c' });
  softGlow(c, 600, 980, 330, 'rgb(255,232,176)', .6);
  // steam, caught in the light
  c.save(); c.globalAlpha = .4; c.strokeStyle = '#ffeec4'; c.lineWidth = 6; c.lineCap = 'round';
  for (const dx of [-110, -34, 46, 128]) { c.beginPath(); c.moveTo(600 + dx, 900);
    c.bezierCurveTo(600 + dx - 40, 820, 600 + dx + 40, 760, 600 + dx - 16, 668); c.stroke(); }
  c.restore();
  band(c, 1330, H, '#140f09');                       // flat dark, for the words
  c.save(); c.globalAlpha = .5;
  dots(c, along([80, 1352], [W - 80, 1352], 23), 3.6, '#8a6a2a'); c.restore();
  vig(c, .62, '0,0,0');
}
const B9 = { cap: ['Its name — *Pahili Bhoga*.'], draw: c => goldPlate(c) };

// ════════════════════ 10. the three foods, as torn paper laid down one at a time
function foodCollage(c, o = {}) {
  const n = o.n ?? 3;
  vgrad(c, 0, H, [[0, '#2a2118'], [.5, '#3a2d1f'], [1, '#2a2118']]);
  tornRect(c, 44, 150, W - 88, 1140, '#e9ddc0', 3, 9);
  tooth(c, .07, 15);
  // the leaf the food is served on
  c.save();
  paint(c, k => { k.moveTo(130, 740); k.bezierCurveTo(240, 330, 840, 330, 950, 740);
    k.bezierCurveTo(840, 1150, 240, 1150, 130, 740); k.closePath(); }, '#5d7a3c', { lw: 3, ink: '#2d3a1c' });
  line(c, k => { k.moveTo(142, 740); k.lineTo(938, 740); }, 3, '#2d3a1c');
  for (let i = 1; i < 10; i++) {
    line(c, k => { k.moveTo(142 + i * 78, 740); k.lineTo(192 + i * 78, 630 - Math.abs(i - 5) * 22); }, 2, '#3d4f26');
    line(c, k => { k.moveTo(142 + i * 78, 740); k.lineTo(192 + i * 78, 850 + Math.abs(i - 5) * 22); }, 2, '#3d4f26');
  }
  c.restore();
  // 1 — ghee khechudi, a heap with the ghee pooled on it
  if (n >= 1) {
    paint(c, k => { k.moveTo(230, 806); k.bezierCurveTo(248, 652, 400, 614, 452, 668);
      k.bezierCurveTo(508, 616, 606, 680, 598, 806);
      k.quadraticCurveTo(412, 846, 230, 806); k.closePath(); }, '#f0e2b4', { lw: 2.6, ink: '#6b5a2a' });
    for (let i = 0; i < 90; i++) { const a = hh(i * 1.7) * 6.28, r = hh(i * 3.1) * 150;
      dots(c, [[414 + Math.cos(a) * r, 742 + Math.sin(a) * r * .42]], 2.4, '#d6c48c'); }
    paint(c, k => { k.ellipse(430, 690, 44, 20, -.2, 0, 7); }, '#f6cf6a', { lw: 1.6, ink: '#b08a2a' });
  }
  // 2 — hot pitha, two ridged discs
  if (n >= 2) for (const [x, y, r] of [[744, 596, 96], [832, 800, 84]]) {
    paint(c, k => { k.ellipse(x, y, r, r * .82, .2, 0, 7); }, '#f4e9cc', { lw: 2.6, ink: '#8a6a2a' });
    paint(c, k => { k.ellipse(x, y, r * .66, r * .54, .2, 0, 7); }, '#e7d7a8', { lw: 1.8, ink: '#8a6a2a' });
    for (let i = 0; i < 10; i++) { const a = i / 10 * 6.28;
      line(c, k => { k.moveTo(x + Math.cos(a) * r * .62, y + Math.sin(a) * r * .5);
        k.lineTo(x + Math.cos(a) * r * .94, y + Math.sin(a) * r * .76); }, 2.2, '#b79a58'); }
  }
  // 3 — Dhanu Muan, the sesame ball
  if (n >= 3) {
    paint(c, k => { k.ellipse(336, 1004, 118, 112, 0, 0, 7); }, '#c98f45', { lw: 2.8, ink: '#6b4a1a' });
    for (let i = 0; i < 80; i++) { const a = hh(i * 2.3) * 6.28, r = Math.sqrt(hh(i * 5.1)) * 104;
      dots(c, [[336 + Math.cos(a) * r, 1004 + Math.sin(a) * r]], 3.4, '#f4e2bc'); }
    paint(c, k => { k.ellipse(300, 962, 26, 18, -.5, 0, 7); }, '#e3ad63', { lw: 0 });
  }
  band(c, 1330, H, '#241c14');
  vig(c, .5, '0,0,0');
}
const B10 = { cap: ['Ghee *khechudi*, hot *pitha*, and *Dhanu Muan*.'], draw: c => foodCollage(c) };

// ══════════════════════════════════ 11. she comes back. Painted, full daylight, the kitchen door.
function homecoming(c) {
  vgrad(c, 0, H, [[0, '#f0c87e'], [.26, '#e8b464'], [.5, '#cf9f5c'], [1, '#b98b4a']]);
  // the makara sun of Makar Sankranti, high over the roof
  softGlow(c, 540, 258, 360, 'rgb(255,226,150)', .6);
  rosette(c, 540, 258, 96, 16, '#f6d87e', PIG.red, { lw: 2.4 });
  for (let i = 0; i < 20; i++) { const a = i / 20 * 6.28;
    line(c, k => { k.moveTo(540 + Math.cos(a) * 118, 258 + Math.sin(a) * 118);
      k.lineTo(540 + Math.cos(a) * 166, 258 + Math.sin(a) * 166); }, 4, '#c9a44a'); }
  // the wall of the Rosaghara, filling the frame
  paint(c, k => { k.rect(84, 520, 912, 790); }, '#d8b474', { lw: 2.6 });
  [0, 1, 2].forEach(i => paint(c, k => { k.rect(60 + i * 18, 520 - 34 - i * 40, 960 - i * 36, 40); },
    i % 2 ? '#a8702f' : '#c08b33', { lw: 2 }));
  creeper(c, 110, 970, 572, 14);
  band(c, 1310, H, '#a8793f');                        // the swept floor, for the words
  // the arched door, open, dark inside
  const DX = 540, DY = 1310, DR = 206;
  paint(c, k => { k.moveTo(DX - DR, DY); k.lineTo(DX - DR, DY - 300);
    k.bezierCurveTo(DX - DR, DY - 300 - DR, DX + DR, DY - 300 - DR, DX + DR, DY - 300);
    k.lineTo(DX + DR, DY); k.closePath(); }, '#2a1c12', { lw: 3 });
  paint(c, k => { k.moveTo(DX - DR - 26, DY); k.lineTo(DX - DR - 26, DY - 300);
    k.bezierCurveTo(DX - DR - 26, DY - 326 - DR, DX + DR + 26, DY - 326 - DR, DX + DR + 26, DY - 300);
    k.lineTo(DX + DR + 26, DY); k.lineTo(DX + DR, DY); k.lineTo(DX + DR, DY - 300);
    k.bezierCurveTo(DX + DR, DY - 300 - DR, DX - DR, DY - 300 - DR, DX - DR, DY - 300);
    k.lineTo(DX - DR, DY); k.closePath(); }, '#b3762f', { lw: 2.4 });
  // the jhoti and the two lamps that are lit for her
  c.save(); c.globalAlpha = .9;
  for (let i = 0; i < 3; i++) rosette(c, DX - 120 + i * 120, DY - 36, 30, 8, '#f6efdc', '#e3cf9c', { lw: 1.4 });
  c.restore();
  for (const lx of [DX - 300, DX + 300]) {
    paint(c, k => { k.moveTo(lx - 54, DY - 16); k.bezierCurveTo(lx - 42, DY + 44, lx + 42, DY + 44, lx + 54, DY - 16);
      k.closePath(); }, '#b3762f', { lw: 2.4 });
    paint(c, k => { k.moveTo(lx + 22, DY - 20); k.bezierCurveTo(lx + 32, DY - 72, lx + 18, DY - 108, lx - 6, DY - 128);
      k.bezierCurveTo(lx + 10, DY - 92, lx + 6, DY - 52, lx - 14, DY - 26); k.closePath(); }, '#ffd98a', { lw: 1.6 });
    softGlow(c, lx + 6, DY - 70, 230, 'rgb(255,200,120)', .45);
  }
  // and Ma Lakshmi, stepping back in, in the red she left in
  lakshmi(c, DX + 10, DY - 8, .72, { hand: [150, -430] });
  texOver(c, .34);
  vig(c, .36, '70,40,12');
}
const B11 = { cap: ['On Makar Sankranti, Ma Lakshmi *returns*.'], draw: c => homecoming(c) };

// ══════════════════════════ 12. his mother's son. Painted, warm, close — the two of them.
function motherAndSon(c) {
  vgrad(c, 0, H, [[0, '#2a1c12'], [.3, '#4a3119'], [.6, '#6b4722'], [1, '#86592b']]);
  softGlow(c, 620, 900, 720, 'rgb(255,200,124)', .45);
  // a canopy of cloth over them
  paint(c, k => { k.moveTo(0, 330); k.lineTo(W, 300); k.lineTo(W, 392); k.lineTo(0, 418); k.closePath(); },
    '#9e2b25', { lw: 2.4, ink: '#2a1109' });
  for (let i = 0; i < 13; i++) paint(c, k => { const x = 44 + i * 84;
    k.moveTo(x - 32, 400); k.quadraticCurveTo(x, 486, x + 32, 398); k.closePath(); }, '#c08b33', { lw: 1.8, ink: '#2a1109' });
  band(c, 1306, H, '#70491f');                        // the floor, quiet for the words
  // the vedi
  paint(c, k => { k.moveTo(566, 1306); k.lineTo(1020, 1306); k.lineTo(982, 1152); k.lineTo(604, 1152); k.closePath(); },
    '#b3762f', { lw: 2.6, ink: '#2a1109' });
  paint(c, k => { k.rect(548, 1120, 494, 32); }, '#c99445', { lw: 2.2, ink: '#2a1109' });
  dots(c, along([620, 1240], [966, 1240], 11), 4.6, PIG.red);
  // Mahaprabhu on it
  jagannath(c, 790, 1120 - 480 * .86, .86);
  // his plate
  paint(c, k => { k.ellipse(772, 1104, 96, 27, 0, 0, 7); }, '#c08b33', { lw: 2.4, ink: '#2a1109' });
  paint(c, k => { k.moveTo(730, 1096); k.bezierCurveTo(740, 1054, 806, 1054, 816, 1096);
    k.quadraticCurveTo(772, 1114, 730, 1096); k.closePath(); }, '#f4ead2', { lw: 1.8, ink: '#2a1109' });
  // and his mother, standing beside him with her hand on his shoulder
  yashoda(c, 430, 1306, .94, { hand: [196, -470] });
  texOver(c, .3);
  vig(c, .52, '18,8,2');
}
const B12 = { cap: ['Till then the Lord of the Universe', 'is only *his mother\u2019s son*.'], draw: c => motherAndSon(c) };

BEATS.push(B5, B6, B7, B8, B9, B10, B11, B12);
