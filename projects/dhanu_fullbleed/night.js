// ── THE SECOND HALF OF THE WORLD. One road, two women.
// Ma Lakshmi walks up the road and sinks behind the far ridge. Over that same ridge, on that
// same road, Ma Yashoda comes the other way and walks down it towards the temple. Then the
// camera goes on over the crest and down into the village she came from — ଠିକ ଆମ ଘର ପରି.
// Nothing in here fades in. Everything is revealed by the camera arriving or by the hill.
import { clamp, lerp } from './common.js';
import { PIG, paint, line, dots, along, bez, petal, face } from './patta.js';
import { lakshmi } from './pfig.js';
import { mixc } from './world.js';

const ss = x => { const u = clamp(x, 0, 1); return u * u * (3 - 2 * u); };
const span = (v, a, b) => ss((v - a) / (b - a));
const GY = 1300;

// the skyline of the far ridge: y at any x, and the hill that hangs below it

function warm(c, x, y, r, a, col = '247,182,92') {
  if (a < .004) return;
  const g = c.createRadialGradient(x, y, r * .06, x, y, r);
  g.addColorStop(0, `rgba(${col},${a.toFixed(3)})`);
  g.addColorStop(.45, `rgba(${col},${(a * .42).toFixed(3)})`);
  g.addColorStop(1, `rgba(${col},0)`);
  c.save(); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
function flame(c, x, y, h, t, seed = 0) {
  const sw = Math.sin(t * 6.4 + seed) * h * .05;
  paint(c, k => { k.moveTo(x - h * .17, y);
    k.quadraticCurveTo(x - h * .21 + sw, y - h * .6, x + sw, y - h);
    k.quadraticCurveTo(x + h * .21 + sw, y - h * .6, x + h * .17, y); k.closePath(); },
    '#e8902f', { lw: 1.2, ink: '#9c3f16' });
  paint(c, k => { k.moveTo(x - h * .08, y);
    k.quadraticCurveTo(x - h * .10 + sw, y - h * .34, x + sw * .6, y - h * .58);
    k.quadraticCurveTo(x + h * .10 + sw, y - h * .34, x + h * .08, y); k.closePath(); },
    '#f7d774', { line: false });
}
function diya(c, x, y, s, t) {
  c.save(); c.translate(x, y); c.scale(s, s);
  paint(c, k => { k.ellipse(0, 0, 44, 12, 0, 0, 7); }, '#6d5a33', { lw: 1.8, ink: '#1a1222' });
  paint(c, k => { k.rect(-8, -70, 16, 70); }, '#7d6836', { lw: 1.6, ink: '#1a1222' });
  paint(c, k => { k.moveTo(-52, -70); k.quadraticCurveTo(0, -47, 52, -70);
    k.quadraticCurveTo(0, -95, -52, -70); k.closePath(); }, '#b08b42', { lw: 2, ink: '#1a1222' });
  flame(c, 28, -82, 54, t, 1.4);
  c.restore();
  warm(c, x + 28 * s, y - 104 * s, 600 * s, .28);
}

// ══════════════════════════════════════════════════════════════════════════════════════════════
export function drawNight(c, t, cam, P, night) {
  if (cam.x < 2300) return;

  // ── ମା ଯଶୋଦା, coming the other way down the same road. She is not faded in: the crest of
  // the road hides her, and she rises over it the way anyone walking up the far side would.
  if (t > 12.60 && t < 20.00) {
    const u = span(t, 13.30, 16.80);
    const yx = lerp(3560, 2980, u), yy = lerp(566, 946, u), ysc = lerp(.13, .45, u);
    const rise = span(t, 12.60, 13.30);
    const fy = yy + (1 - rise) * 150;              // she is still below the crest while she climbs
    c.save();
    if (rise < 1) { c.beginPath(); c.rect(-2000, -6000, 14000, 6572); c.clip(); }   // the hill cuts her
    const ph = (3560 - yx) * 0.0125;
    lakshmi(c, yx, fy - Math.abs(Math.sin(ph)) * 5 * ysc, ysc,
      { crown: false, lotus: false, flip: true, cloth: '#2f6b5c', step: ph, hand: [188, -432] });
    paint(c, k => { k.ellipse(yx - 228 * ysc, fy - 298 * ysc, 84 * ysc, 76 * ysc, 0, 0, 7); },
      '#8a6a3e', { lw: 2.2 * ysc + .6, ink: P.line });
    paint(c, k => { k.ellipse(yx - 228 * ysc, fy - 358 * ysc, 54 * ysc, 17 * ysc, 0, 0, 7); },
      '#c0a46a', { lw: 1.8 * ysc + .5, ink: P.line });
    c.restore();
  }

  if (cam.x < 2400) return;

  // ── the valley floor, and the road coming down off the crest into it. The road is the carrier:
  // it never breaks, it just comes down the far side and runs along in front of the houses.
    // the far side of the crest: the ground comes down off the road into the valley the village
  // stands in. Short, so there is never a wide empty slope — the houses start almost at once.
  c.beginPath();
  c.moveTo(3480, 600); c.bezierCurveTo(3660, 690, 3760, 1010, 3820, GY);
  c.lineTo(9800, GY); c.lineTo(9800, GY + 1600); c.lineTo(3480, GY + 1600); c.closePath();
  c.fillStyle = P.land; c.fill();
  c.save(); c.globalAlpha *= .22; c.strokeStyle = P.line; c.lineWidth = 2.4;
  for (let i = 1; i < 4; i++) { const d = i * 88;
    c.beginPath(); c.moveTo(3480 + d * .7, 600 + d);
    c.bezierCurveTo(3700 + d, 700 + d, 3860 + d * 1.4, 1020 + d * .6, 4000 + d * 2, GY + d * .3); c.stroke(); }
  c.restore();
  { const lg = c.createLinearGradient(0, GY, 0, GY + 400);
    lg.addColorStop(0, 'rgba(132,100,58,.26)'); lg.addColorStop(1, 'rgba(132,100,58,0)');
    c.fillStyle = lg; c.fillRect(3400, GY, 6400, 400); }
  {
    const RP = bez([3560, 560], [3720, 810], [3820, 1140], [4140, GY + 40], 60)
      .concat(bez([4140, GY + 40], [4900, GY + 58], [5700, GY + 62], [6500, GY + 54], 40));
    const wid = i => lerp(46, 196, Math.pow(i / (RP.length - 1), .5));
    const lo = [], ro = [];
    RP.forEach((p, i) => {
      const a = RP[Math.max(0, i - 1)], b = RP[Math.min(RP.length - 1, i + 1)];
      const vx = b[0] - a[0], vy = b[1] - a[1], m = Math.hypot(vx, vy) || 1;
      lo.push([p[0] + vy / m * wid(i), p[1] - vx / m * wid(i)]);
      ro.push([p[0] - vy / m * wid(i), p[1] + vx / m * wid(i)]);
    });
    c.beginPath(); lo.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
    for (let i = ro.length - 1; i >= 0; i--) c.lineTo(ro[i][0], ro[i][1]);
    c.closePath(); c.fillStyle = mixc(P.road, P.land, .25); c.fill();
    c.save(); c.globalAlpha *= .45; c.strokeStyle = P.line; c.lineWidth = 2.6;
    for (const edge of [lo, ro]) { c.beginPath();
      edge.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke(); }
    c.restore();
  }

  // ── the village. Houses the road runs past, each with a lit door, drawn as houses and not as
  // boards: wall, pitched roof, eaves, threshold. The people in them are drawn people with faces.
  const V = { wall: '#3b4257', wall2: '#2d3348', roof: '#222838', ink: '#10141f', leaf: '#2f4a44' };
  const house = (x0, x1, dx0, dx1, dt, lit) => {
    // roof first, then wall, so the eaves sit over it
    paint(c, k => { k.moveTo(x0 - 96, 350); k.lineTo(x1 + 96, 350);
      k.lineTo(x1 - (x1 - x0) * .16, -140); k.lineTo(x0 + (x1 - x0) * .16, -140); k.closePath(); },
      V.roof, { lw: 2.6, ink: V.ink });
    const n = Math.round((x1 - x0) / 170);
    for (let i = 1; i < n; i++) { const u = i / n;
      line(c, k => { k.moveTo(lerp(x0 - 96, x1 + 96, u), 346);
        k.lineTo(lerp(x0 + (x1 - x0) * .16, x1 - (x1 - x0) * .16, u), -136); }, 1.8, 'rgba(16,20,31,.5)'); }
    paint(c, k => { k.rect(x0, 350, x1 - x0, GY - 350); }, V.wall, { lw: 2.6, ink: V.ink });
    // the doorway, and the light standing in it
    const g = c.createLinearGradient(0, dt, 0, GY);
    g.addColorStop(0, '#6d4a24'); g.addColorStop(.5, lit); g.addColorStop(1, '#8a5a2c');
    c.fillStyle = g; c.fillRect(dx0, dt, dx1 - dx0, GY - dt);
    paint(c, k => { k.rect(dx0 - 26, dt - 28, dx1 - dx0 + 52, 28); }, V.roof, { lw: 2, ink: V.ink });
    line(c, k => { k.rect(dx0, dt, dx1 - dx0, GY - dt); }, 3, V.ink);
    paint(c, k => { k.rect(x0 - 16, GY - 96, x1 - x0 + 32, 96); }, V.wall2, { lw: 2.2, ink: V.ink });
    if (dx0 - x0 > 300) {
      paint(c, k => { k.rect(x0 + 96, 560, 168, 196); }, '#8a5a2c', { lw: 2.6, ink: V.ink });
      line(c, k => { k.moveTo(x0 + 180, 560); k.lineTo(x0 + 180, 756); }, 2.4, V.ink);
      warm(c, x0 + 180, 660, 440, .20);
    }
    warm(c, (dx0 + dx1) / 2, GY - 330, (dx1 - dx0) * 3.2, .34);
  };

  // the back row, higher up the hillside, so the place is a village and not two buildings
  for (const [x0, x1, g2, d] of [[3900, 4400, GY - 250, 1], [5900, 6480, GY - 318, 0],
                                 [6700, 7180, GY - 368, 1]]) {
    const wt = g2 - 560, rt = g2 - 860;
    paint(c, k => { k.moveTo(x0 - 54, wt); k.lineTo(x1 + 54, wt);
      k.lineTo(x1 - 90, rt); k.lineTo(x0 + 90, rt); k.closePath(); }, '#1b2030', { lw: 2, ink: V.ink });
    paint(c, k => { k.rect(x0, wt, x1 - x0, g2 - wt); }, '#242a3c', { lw: 2, ink: V.ink });
    if (d) { paint(c, k => { k.rect(x0 + 190, g2 - 250, 96, 250); }, '#a8742f', { lw: 2, ink: V.ink });
      warm(c, x0 + 238, g2 - 150, 460, .26); }
  }

  // ── ବୋହୂ ବାପଘର ଗଲେ — the first house. She is standing in her door, and at 18.59, on the word,
  // she steps down and goes away up the road. The same walk Ma Lakshmi took, in a smaller life.
  house(3860, 4660, 4100, 4420, 600, '#b5793a');
  diya(c, 3812, GY - 6, .80, t);
  paint(c, k => { k.rect(4716, GY - 150, 96, 150); }, V.wall, { lw: 2.4, ink: V.ink });
  paint(c, k => { k.rect(4704, GY - 172, 120, 26); }, V.roof, { lw: 2.2, ink: V.ink });
  for (let i = 0; i < 7; i++)
    petal(c, 4764 + Math.cos(i / 7 * 6.28) * 36, GY - 222 + Math.sin(i / 7 * 6.28) * 26,
      46, 27, i / 7 * 6.28, V.leaf, { lw: 1.6, ink: V.ink });
  (() => {
    const u = span(t, 18.59, 22.20);                     // she goes ON the word, not after it
    if (t > 22.30) return;                               // and by then the next house has her
    const bx = lerp(4404, 5980, u), bs = lerp(.54, .34, u), by = GY - u * 64;
    const ph = (bx - 4404) * 0.013;
    lakshmi(c, bx, by - Math.abs(Math.sin(ph)) * 5 * bs, bs,
      { crown: false, lotus: false, cloth: '#8e2230', step: ph, hand: [176, -430] });
  })();

  // ── ପୁଅ ପୁଣି ମାଙ୍କ ହାତରନ୍ଧା ଖାଏ — the second house. Through the door: the fire, the mother
  // over it, and her son on the floor with his plate. Lamplight, and faces you can read.
  house(4860, 5800, 4980, 5480, 540, '#c98437');
  diya(c, 5744, GY - 6, .82, t);
  {
    for (let i = 0; i < 3; i++) flame(c, 5230 + (i - 1) * 20, GY - 16, 76 + i * 18, t, i * 2.1);
    paint(c, k => { k.ellipse(5230, GY - 112, 74, 60, 0, 0, 7); }, '#7c5c34', { lw: 2.4, ink: P.line });
    paint(c, k => { k.ellipse(5230, GY - 160, 50, 15, 0, 0, 7); }, '#5d4526', { lw: 2, ink: P.line });
    warm(c, 5214, GY - 220, 940, .34);

    // ଆଉ ମା ତ ମା — ପୁଅକୁ ଭୋକ ଲାଗିବା ଆଗରୁ ଖାଇବା ତିଆରି କରିଦିଅନ୍ତି.
    // She is over the fire; at ମା ତ ମା she straightens and takes the bowl off it; at ଭୋକ ଲାଗିବା
    // ଆଗରୁ she carries it the few steps to her son and puts it down in front of him, and only
    // then does he reach for it. The whole line is one errand, not a pose.
    const a1 = span(t, 22.80, 23.90);        // straightens off the fire, bowl in hand
    const a2 = span(t, 24.30, 25.40);        // walks it across to him
    const a3 = span(t, 25.40, 26.10);        // bends and sets it down
    const a4 = span(t, 26.40, 27.40);        // and straightens again
    const mx = lerp(lerp(5112, 5112, a1), 5252, a2);
    const stir = Math.sin(t * 2.6) * 14 * (1 - a1);
    const mhx = lerp(lerp(lerp(166 + stir * .5, 184, a1), 150, a2), 122, a3);
    const mhy = lerp(lerp(lerp(-470 + stir, -636, a1), -612, a2), -432, a3) + a4 * 150;
    const step = (mx - 5112) * 0.030;
    lakshmi(c, mx, GY - Math.abs(Math.sin(step)) * 4, .56,
      { crown: false, lotus: false, cloth: '#30436e', step, bow: (a3 - a4) * .17,
        hand: [mhx, mhy] });
    // the bowl she is carrying, in her hand, until she puts it down
    if (a1 > .02 && a3 < .98) {
      const bx2 = mx + mhx * .56, by2 = GY + (mhy + 44) * .56;
      c.save(); c.globalAlpha *= Math.min(1, a1 * 5) * (1 - a3 * .96);
      paint(c, k => { k.ellipse(bx2, by2, 40, 30, 0, 0, 7); }, '#7c5c34', { lw: 2, ink: P.line });
      paint(c, k => { k.ellipse(bx2, by2 - 22, 40, 13, 0, 0, 7); }, '#e3b84e', { lw: 1.6, ink: P.line });
      c.restore();
    }
    // his leaf plate, and what she puts on it
    paint(c, k => { k.ellipse(5330, GY - 8, 62, 18, 0, 0, 7); }, '#7a5c30', { lw: 2.2, ink: P.line });
    // ଖାଇବା ତିଆରି କରିଦିଅନ୍ତି — set down on the word. Placed, not faded up.
    { const f = span(t, 25.94, 26.12);
      if (f > .01) { c.save(); c.globalAlpha *= Math.min(1, f * 4); c.translate(0, (1 - f) * -44);
        paint(c, k => { k.ellipse(5330, GY - 28, 44, 21, 0, 0, 7); }, '#e3b84e', { lw: 1.8, ink: P.line });
        paint(c, k => { k.ellipse(5330, GY - 39, 26, 11, 0, 0, 7); }, '#f3d684', { lw: 1.3, ink: P.line });
        c.restore(); } }
    boy(c, 5412, GY, .52, t, P);
  }
}

// ── her son, sitting on the floor with his knees up and his plate in front of him. He is a boy
// of the village, so he is drawn like one: no crown, no feather, a face you can read.
function boy(c, x, y, s, t, P) {
  const SK = '#a9714a', CL = '#6f4624', INK = P.line;
  c.save(); c.translate(x, y); c.scale(-s, s);
  // the dhoti over his drawn-up knees
  paint(c, k => { k.moveTo(-138, 0); k.quadraticCurveTo(-154, -96, -116, -176);
    k.quadraticCurveTo(-78, -248, 6, -256); k.quadraticCurveTo(96, -244, 122, -142);
    k.quadraticCurveTo(136, -56, 108, 0); k.closePath(); }, CL, { lw: 2.4, ink: INK });
  for (let i = 0; i < 4; i++)
    line(c, k => { k.moveTo(-104 + i * 56, -14); k.lineTo(-80 + i * 50, -188); }, 1.4, INK);
  // his back and chest
  paint(c, k => { k.moveTo(-96, -232); k.bezierCurveTo(-116, -300, -104, -374, -72, -404);
    k.lineTo(44, -404); k.bezierCurveTo(70, -370, 76, -300, 60, -232); k.closePath(); },
    SK, { lw: 2.2, ink: INK });
  // the arm, from the plate to his mouth and back
  const e = t < 26.25 ? 0 : Math.max(0, Math.sin((t - 26.25) * 2.2));
  const h = [lerp(136, 46, e), lerp(-258, -468, e)];
  paint(c, k => { k.moveTo(34, -386); k.bezierCurveTo(88, -368, h[0] - 10, h[1] - 48, h[0], h[1]);
    k.lineTo(h[0] - 34, h[1] + 16);
    k.bezierCurveTo(h[0] - 44, h[1] - 28, 62, -330, 10, -342); k.closePath(); }, SK, { lw: 2, ink: INK });
  // neck, head, and the hair of a village boy
  paint(c, k => { k.rect(-24, -440, 44, 46); }, SK, { lw: 1.8, ink: INK });
  c.save(); c.translate(-2, -492); c.scale(.78, .78); face(c, { skin: SK, tilak: SK }); c.restore();
  paint(c, k => { k.moveTo(-52, -520); k.bezierCurveTo(-64, -572, -24, -604, 18, -596);
    k.bezierCurveTo(50, -588, 58, -556, 52, -524);
    k.quadraticCurveTo(10, -552, -52, -520); k.closePath(); }, '#241a16', { lw: 1.6, ink: INK });
  c.restore();
}
