// ── ONE WORLD, ONE SHOT. Everything from the sanctum to the sky is painted in a single set of
// world coordinates. The camera moves through it and never cuts. The *material* changes along the
// way — temple pigment outside the door becomes pen on paper, and paper becomes night — but it
// changes by degree, under a moving camera, so it reads as light and time, never as a new scene.
import { W, H, clamp, lerp, hh, rnd } from './common.js';
import { PIG, texOver, paint, line, dots, rosette, creeper, along, bez, petal } from './patta.js';
import { lakshmi, jagannath } from './pfig.js';
import { drawNight } from './night.js';

export const GY = 1300;

// the same monotone cubic the camera uses. Eased per segment she halted at every waypoint,
// which is what read as lagging; this keeps one speed curve across the whole walk.
function pchip(xs, ys) {
  const n = xs.length, h = [], d = [], m = new Array(n);
  for (let i = 0; i < n - 1; i++) { h[i] = xs[i + 1] - xs[i]; d[i] = (ys[i + 1] - ys[i]) / h[i]; }
  m[0] = d[0]; m[n - 1] = d[n - 2];
  for (let i = 1; i < n - 1; i++) {
    if (d[i - 1] * d[i] <= 0) m[i] = 0;
    else { const w1 = 2 * h[i] + h[i - 1], w2 = h[i] + 2 * h[i - 1]; m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i]); }
  }
  return t => {
    let i = 0; while (i < n - 2 && t > xs[i + 1]) i++;
    const hh = h[i], a = (t - xs[i]) / hh, a2 = a * a, a3 = a2 * a;
    return (2 * a3 - 3 * a2 + 1) * ys[i] + (a3 - 2 * a2 + a) * hh * m[i]
         + (-2 * a3 + 3 * a2) * ys[i + 1] + (a3 - a2) * hh * m[i + 1];
  };
}
// her walk, out of the sanctum and away up the road
// She sets the ladle down and stands. She does not take a step until the voice reaches
// "ଯାଉଛନ୍ତି" — she is going — at 4.88 s. Everything after that is one unbroken walk.
const WT = [0, 4.88, 5.60, 6.30, 7.00, 7.70, 8.40, 9.10, 9.80, 10.60, 11.60, 12.60, 13.60, 14.80, 16.00];
const WX = pchip(WT, [150, 150, 330, 620, 960, 1340, 1740, 2130, 2500, 2860, 3200, 3560, 3850, 4200, 4560]);
// past the crest she keeps on up the road, smaller and smaller, and walks out of the frame
const WY = pchip(WT, [GY, GY, GY, GY, GY, GY, GY + 130, GY - 57, GY - 246, GY - 427, GY - 588, GY - 700, GY - 762, GY - 826, GY - 884]);
// her size follows the road's own width, so she never outgrows the road she is standing on
const WS = pchip(WT, [1, 1, 1, 1, 1, .99, .915, .758, .639, .540, .459, .430, .385, .330, .275]);                              // the ground, the same line everywhere

// mixc gets nested (paper, then night), so it has to read back its own 'rgb(...)' output too
const hex = h => h[0] === '#'
  ? [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]
  : h.slice(h.indexOf('(') + 1, h.indexOf(')')).split(',').map(Number);
const rgb = a => `rgb(${a[0] | 0},${a[1] | 0},${a[2] | 0})`;
export const mixc = (a, b, u) => { const x = hex(a), y = hex(b); return rgb([0, 1, 2].map(i => lerp(x[i], y[i], u))); };
const ss = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const span = (v, a, b) => ss((v - a) / (b - a));

// the palette slides from temple pigment (0) to pen-on-paper (1), then to night (n)
export function pal(mat, night) {
  const P = (p, q) => mixc(p, q, mat);
  const N = (c, k) => mixc(c, k, night);
  // the sky and the land go day -> dusk -> night, so the light never passes through grey
  const N3 = (c, dusk, k) => night < .5 ? mixc(c, dusk, night * 2) : mixc(dusk, k, (night - .5) * 2);
  return {
    ink:   N(P('#2a1109', '#54402a'), '#9fb0d8'),
    line:  N(P('#2a1109', '#54402a'), '#9fb0d8'),
    sky1:  N3(P('#8e5d2c', '#efe6cc'), '#6a4a6e', '#0d1430'),
    sky2:  N3(P('#b4813f', '#e3d6b4'), '#c87a52', '#1b2748'),
    sky3:  N3(P('#c29553', '#d6c59a'), '#e8a060', '#2b3a56'),
    land:  N3(P('#8a5c2e', '#c6ab76'), '#8a5a4a', '#1a2238'),
    road:  N3(P('#9e6a33', '#b99a62'), '#7d5444', '#232e48'),
    stone: N(P('#b3762f', '#cdbb92'), '#2a3550'),
    stoneD:N(P('#7a4a22', '#ab9468'), '#1e2740'),
    red:   N(P('#9e2b25', '#a8402f'), '#3a2c48'),
    gold:  N(P('#c99445', '#c9a44a'), '#5b618a'),
    leaf:  N(P('#5d7a3c', '#7d8a4e'), '#2f4536'),
    cloth: N(P('#f4ead2', '#efe6cc'), '#8e9bc0'),
  };
}

// ════════════════════════════════════════════════════════════ the world, drawn in world space
export function drawWorld(c, t, cam) {
  const mat = span(cam.x, 980, 1760);                // pigment → paper, as the camera leaves
  const night = nightAt(t);                          // paper → night, by the clock
  const P = pal(mat, night);
  // screen y 1360 carried back into the world: nothing drawn below this line may be
  // loud, because that is where the words are.
  const yCut = cam.y + 400 / cam.k, qf = y => 1 - span(y, yCut - 200, yCut);

  // ── the sky / the wall behind everything. Inside it is the sanctum wall; outside it is air.
  const g = c.createLinearGradient(0, -1400, 0, GY);
  g.addColorStop(0, P.sky1); g.addColorStop(.52, P.sky2); g.addColorStop(1, P.sky3);
  c.fillStyle = g; c.fillRect(-1200, -2600, 11600, GY + 2600);
  // ── ପ୍ରତିଦିନ ଭୋରରୁ — the first light, low behind the crest, coming up the way it does
  { const d = span(t, 28.40, 32.40);
    if (d > .005) { c.save(); c.globalAlpha *= d;
      const g = c.createLinearGradient(0, -900, 0, 900);
      g.addColorStop(0, 'rgba(230,146,68,0)'); g.addColorStop(.34, 'rgba(236,160,78,.34)');
      g.addColorStop(.62, 'rgba(248,206,132,.56)'); g.addColorStop(.86, 'rgba(248,212,146,.22)');
      g.addColorStop(1, 'rgba(248,212,146,0)');
      c.fillStyle = g; c.fillRect(-1200, -900, 11600, 1800);
      c.restore(); } }
  // the ground, from here to the end of the world
  c.fillStyle = P.land; c.fillRect(-1200, GY, 11600, 1400);
  // the ground nearest us falls off a shade, so the floor the words sit on has depth and is
  // not a dead slab of one colour
  { const lg = c.createLinearGradient(0, GY, 0, GY + 900);
    lg.addColorStop(0, mixc(P.land, P.sky3, .10));
    lg.addColorStop(.45, P.land);
    lg.addColorStop(1, mixc(P.land, P.line, .26));
    c.fillStyle = lg; c.fillRect(-1200, GY, 11600, 1400); }

  // ── the stars, only once the camera is high enough to be looking at sky
  if (night > .02) {
    const r = rnd(17); c.save();
    for (let i = 0; i < 620; i++) {
      const x = -400 + r() * 10400, y = -2400 + r() * 2900, s = r();
      c.globalAlpha = night * (.2 + s * .8);
      c.fillStyle = '#eef3ff'; c.beginPath(); c.arc(x, y, .9 + s * 2.2, 0, 7); c.fill();
    }
    c.restore();
  }

  // ── the far shore: a treeline and a few roofs on the horizon, so the sky has a floor and
  // the distance is a distance, not a blank wash. Air-coloured, the way far things go.
  {
    const a = span(cam.x, 980, 1500);
    if (a > .01) {
      c.save(); c.globalAlpha = a;
      const far = mixc(P.leaf, P.sky3, .62), farR = mixc(P.stoneD, P.sky3, .55);
      // roofs, low and small, gathered where the road runs away
      for (let i = 0; i < 7; i++) {
        const x = 3320 + i * 142 + hh(i * 3) * 56, w = 38 + hh(i + 11) * 18, h2 = 22 + hh(i + 5) * 12;
        c.fillStyle = farR; c.beginPath();
        const by = GY - 782;
        c.moveTo(x - w, by); c.lineTo(x - w * .72, by - h2); c.lineTo(x + w * .72, by - h2);
        c.lineTo(x + w, by); c.closePath(); c.fill();
      }
      // the treeline behind them
      const TLY = GY - 772;
      c.fillStyle = far; c.beginPath(); c.moveTo(3220, TLY);
      for (let x = 3220; x <= 4700; x += 44) {
        const h2 = 26 + hh(x * .013) * 34 + Math.sin(x * .004) * 12;
        c.quadraticCurveTo(x + 11, TLY - h2 * 1.25, x + 22, TLY - h2);
        c.quadraticCurveTo(x + 33, TLY - h2 * .7, x + 44, TLY - h2 * .9);
      }
      c.lineTo(4700, TLY); c.closePath(); c.fill();
      c.restore();
    }
  }

  // ── birds, far up in the daylight. They are the only thing moving in that big sky,
  // and they leave it as the light goes.
  {
    const a = span(cam.x, 1100, 1600) * (1 - span(night, .18, .55));
    if (a > .01) {
      c.save(); c.globalAlpha = a * .85; c.strokeStyle = P.line; c.lineCap = 'round';
      for (let i = 0; i < 9; i++) {
        const bx = 1900 + i * 190 + hh(i * 7) * 120 + t * 17;
        const by = -300 - hh(i * 2 + 1) * 540 + Math.sin(t * 1.1 + i) * 7;
        const s2 = 11 + hh(i + 3) * 7, fl = Math.sin(t * 3.1 + i * 1.7) * .34;
        c.lineWidth = 2.6; c.beginPath();
        c.moveTo(bx - s2, by + s2 * (.42 + fl));
        c.quadraticCurveTo(bx - s2 * .4, by - s2 * .22, bx, by);
        c.quadraticCurveTo(bx + s2 * .4, by - s2 * .22, bx + s2, by + s2 * (.42 - fl));
        c.stroke();
      }
      c.restore();
    }
  }

  // ════════════════════════════════════════ the sanctum, x -300 … 1240
  c.save();
  c.globalAlpha = 1 - span(cam.x, 1500, 2300);       // it is behind us by the time it fades
  // the courses along the ceiling
  for (let i = 0; i < 3; i++) { c.fillStyle = [P.stoneD, P.stone, P.stoneD][i];
    c.fillRect(-300, 96 + i * 34, 1540, 22); }
  dots(c, along([-260, 206], [1200, 206], 22), 5, P.gold);
  // the torana over the sanctum
  for (const [px, m] of [[-110, 1], [1090, -1]]) {
    paint(c, k => { k.rect(px - 34, 236, 68, 760); }, P.stone, { lw: 2.4, ink: P.line });
    for (let i = 0; i < 6; i++) paint(c, k => { k.rect(px - 46, 268 + i * 118, 92, 22); }, P.stoneD, { lw: 1.8, ink: P.line });
    paint(c, k => { k.moveTo(px + m * 34, 300);
      k.bezierCurveTo(px + m * 180, 286, px + m * 340, 318, px + m * 470, 404);
      k.lineTo(px + m * 462, 470); k.bezierCurveTo(px + m * 332, 386, px + m * 180, 352, px + m * 34, 366);
      k.closePath(); }, P.stone, { lw: 2.2, ink: P.line });
  }
  rosette(c, 490, 430, 56, 10, P.gold, P.red, { lw: 2 });
  // the red dado and the jhoti on the floor line
  c.fillStyle = P.red; c.fillRect(-300, 1168, 1540, 132);
  creeper(c, -260, 1200, 1238, 16, P.cloth, P.cloth);
  // the jhoti stays ON the dado, not on the floor: from y 1360 down the picture has to stay
  // quiet or the words sit on top of it, which is the one thing that must never happen
  c.save(); c.globalAlpha = .5;
  for (let i = 0; i < 6; i++) rosette(c, -180 + i * 250, 1286, 26, 8, P.cloth, P.gold, { lw: 1.4 });
  c.restore();

  // the hearth: the fire is out, the lid is on, the ladle is laid down
  const HX = 300, HY = 1168;
  paint(c, k => { k.moveTo(HX - 136, HY); k.lineTo(HX + 136, HY);
    k.lineTo(HX + 118, HY - 230); k.lineTo(HX - 118, HY - 230); k.closePath(); }, P.stoneD, { lw: 2.6, ink: P.line });
  paint(c, k => { k.moveTo(HX - 62, HY); k.lineTo(HX + 62, HY);
    k.lineTo(HX + 46, HY - 92); k.lineTo(HX - 46, HY - 92); k.closePath(); }, '#241610', { lw: 2.2, ink: P.line });
  paint(c, k => { k.moveTo(HX - 44, HY - 6); k.quadraticCurveTo(HX, HY - 54, HX + 44, HY - 6);
    k.closePath(); }, mixc('#c4562a', '#8d8578', span(t, .20, 1.80)), { lw: 1.6, ink: P.line });
  // The fire is still alight on the first frame and is grey ash by 1.7 s. The room says
  // "she will not cook" before the words do, and the held opening has a real change in it.
  {
    // It is a live fire until 2.10 and grey ash by 3.45: it dies ON ମା ଲକ୍ଷ୍ମୀ ରାନ୍ଧିବେ ନାହିଁ,
    // not before it. A fire gutters up once before it goes — that flare at 1.95 s is the beat
    // that holds the first seconds, and it is the line, not an effect laid over it.
    // It burns, it gutters up once at 2.18, and at 2.5 it is simply out — a quarter of a second.
    // Not a slow dying: the line says she will not cook, and the kitchen shuts.
    const flare = Math.exp(-Math.pow((t - 2.18) / .20, 2));
    const fl = Math.max((1 - span(t, 2.44, 2.64)) * (1 + .55 * flare), span(t, 29.80, 31.60));
    if (fl > .01) {
      c.save();
      const br = 1 + Math.sin(t * 7.1) * .07 + Math.sin(t * 11.7) * .035;   // it breathes
      const gl = c.createRadialGradient(HX, HY - 90, 10, HX, HY - 90, 560 * Math.min(1.25, fl));
      gl.addColorStop(0, 'rgba(240,164,72,' + (.40 * Math.min(1.25, fl) * br).toFixed(3) + ')');
      gl.addColorStop(.5, 'rgba(230,140,56,' + (.15 * Math.min(1.25, fl) * br).toFixed(3) + ')');
      gl.addColorStop(1, 'rgba(230,140,56,0)');
      c.fillStyle = gl; c.fillRect(HX - 600, HY - 700, 1200, 1200);
      for (let i = 0; i < 5; i++) {
        const o2 = (i - 2) * 19, h2 = (150 + (i === 2 ? 92 : i % 2 ? 54 : 10)) * fl * br;
        const sw = Math.sin(t * 6.5 + i * 2.1) * 9 + Math.sin(t * 13.3 + i) * 4;
        paint(c, k => { k.moveTo(HX + o2 - 17, HY - 12);
          k.quadraticCurveTo(HX + o2 - 21 + sw, HY - 12 - h2 * .6, HX + o2 + sw, HY - 12 - h2);
          k.quadraticCurveTo(HX + o2 + 21 + sw, HY - 12 - h2 * .6, HX + o2 + 17, HY - 12);
          k.closePath(); }, i === 2 ? '#f6d26a' : i % 2 ? '#f2a63a' : '#e07a2c',
          { lw: 1.3, ink: '#9c3f16' });
      }
      // embers going up off it while it still has life
      if (fl > .25) { c.save(); c.globalAlpha *= Math.min(1, (fl - .25) * 1.6) * .8;
        for (let i = 0; i < 7; i++) {
          const u = ((t * .42 + i * .1429) % 1);
          const ex = HX + Math.sin(i * 2.3 + t * .9) * 54 * u, ey = HY - 40 - u * 520;
          paint(c, k => { k.ellipse(ex, ey, 4.4 * (1 - u * .7), 4.4 * (1 - u * .7), 0, 0, 7); },
            '#f6c868', { line: false });
        }
        c.restore(); }
      c.restore();
    }
  }
  paint(c, k => { k.ellipse(HX, HY - 300, 122, 108, 0, 0, 7); }, mixc('#8a5a2a', P.stone, .3), { lw: 2.8, ink: P.line });
  paint(c, k => { k.ellipse(HX, HY - 376, 80, 25, 0, 0, 7); }, P.stoneD, { lw: 2.2, ink: P.line });
  paint(c, k => { k.moveTo(HX - 98, HY - 386); k.quadraticCurveTo(HX, HY - 460, HX + 98, HY - 386);
    k.quadraticCurveTo(HX, HY - 362, HX - 98, HY - 386); k.closePath(); }, P.stone, { lw: 2.4, ink: P.line });
  paint(c, k => { k.ellipse(HX, HY - 456, 18, 13, 0, 0, 7); }, P.gold, { lw: 1.8, ink: P.line });
  line(c, k => { k.moveTo(HX - 154, HY - 362); k.lineTo(HX + 130, HY - 420); }, 11, P.line);
  line(c, k => { k.moveTo(HX - 154, HY - 362); k.lineTo(HX + 130, HY - 420); }, 5, P.gold);
  paint(c, k => { k.ellipse(HX - 176, HY - 356, 42, 24, -.2, 0, 7); }, P.gold, { lw: 2.4, ink: P.line });
  // the last of the smoke, leaving. The fire went out a moment ago and by the end of the first
  // line there is nothing coming off the ash at all — the room says "will not cook" before the
  // words do, and the still opening has something alive in it.
  {
    // She is still cooking on the first frame, so it billows. As the fire gutters the column
    // thins, shortens, and the top of it goes first — the smoke stops at the source. By the end
    // of the line there is nothing coming off the ash. That is the kitchen closing.
    // Full while she is still cooking. At 2.52 the column lets go of the hearth — it lifts off
    // the ash in one piece, thins, and is gone. Nothing is cooking here any more.
    const det = span(t, 2.52, 4.60);
    const sm = (.34 - .07 * span(t, 1.60, 2.30)) * (1 - span(t, 2.80, 4.50));
    if (sm > .004) {
      c.save(); c.globalAlpha = sm; c.strokeStyle = mixc(P.cloth, P.stone, .34);
      c.lineCap = 'round';
      for (let i = 0; i < 3; i++) {
        const ph = t * .78 + i * 2.1, rise = (196 + i * 62) * (.62 + sm * 1.1), lift = det * 980;
        c.lineWidth = 26 - i * 7;
        c.beginPath();
        c.moveTo(HX + 70 + i * 13, HY - 30 - lift);
        c.bezierCurveTo(HX + 116 + i * 8 + Math.sin(ph) * 52,       HY - 30 - lift - rise,
                        HX + 58 + i * 18 + Math.sin(ph + 1.5) * 70, HY - 30 - lift - rise * 2.05,
                        HX + 134 + i * 14 + Math.sin(ph + 2.7) * 48, HY - 30 - lift - rise * 3.25);
        c.stroke();
        c.lineWidth = (26 - i * 7) * .42; c.globalAlpha = sm * .62;
        c.beginPath();
        c.moveTo(HX + 134 + i * 14 + Math.sin(ph + 2.7) * 48, HY - 30 - lift - rise * 3.25);
        c.bezierCurveTo(HX + 186 + i * 11 + Math.sin(ph + 3.3) * 60, HY - 30 - lift - rise * 4.1,
                        HX + 104 + i * 20 + Math.sin(ph + 4.1) * 76, HY - 30 - lift - rise * 4.9,
                        HX + 178 + i * 15 + Math.sin(ph + 5.0) * 52, HY - 30 - lift - rise * 5.7);
        c.stroke(); c.globalAlpha = sm;
      }
      c.restore();
    }
  }


  // the ratnavedi, and Mahaprabhu on it
  const VX = 700, VT = 1168;
  const vdiya = (dx, ds) => {
    const fy = VT - 118 * ds;
    paint(c, k => { k.moveTo(dx - 13 * ds, VT); k.lineTo(dx + 13 * ds, VT);
      k.lineTo(dx + 7 * ds, VT - 76 * ds); k.lineTo(dx - 7 * ds, VT - 76 * ds); k.closePath(); },
      P.stoneD, { lw: 1.8, ink: P.line });
    paint(c, k => { k.ellipse(dx, VT - 82 * ds, 34 * ds, 15 * ds, 0, 0, 7); },
      P.gold, { lw: 1.8, ink: P.line });
    const sw = Math.sin(t * 5.4 + dx) * 5 * ds + Math.sin(t * 9.1 + dx) * 2.4 * ds;
    const hh = (56 + Math.sin(t * 7.7 + dx * .3) * 7) * ds;
    c.save();
    const g3 = c.createRadialGradient(dx, fy, 2, dx, fy, 150 * ds);
    g3.addColorStop(0, 'rgba(246,196,96,.34)'); g3.addColorStop(1, 'rgba(246,196,96,0)');
    c.fillStyle = g3; c.fillRect(dx - 150 * ds, fy - 150 * ds, 300 * ds, 300 * ds);
    c.restore();
    paint(c, k => { k.moveTo(dx - 11 * ds, VT - 90 * ds);
      k.quadraticCurveTo(dx - 13 * ds + sw, VT - 90 * ds - hh * .6, dx + sw, VT - 90 * ds - hh);
      k.quadraticCurveTo(dx + 13 * ds + sw, VT - 90 * ds - hh * .6, dx + 11 * ds, VT - 90 * ds);
      k.closePath(); }, '#eb9a2e', { lw: 1.2, ink: '#9c3f16' });
    paint(c, k => { k.moveTo(dx - 5 * ds, VT - 94 * ds);
      k.quadraticCurveTo(dx - 6 * ds + sw, VT - 94 * ds - hh * .5, dx + sw * .8, VT - 94 * ds - hh * .66);
      k.quadraticCurveTo(dx + 6 * ds + sw, VT - 94 * ds - hh * .5, dx + 5 * ds, VT - 94 * ds);
      k.closePath(); }, '#f8e08c', { line: false });
  };
  paint(c, k => { k.moveTo(VX - 190, VT); k.lineTo(VX + 206, VT);
    k.lineTo(VX + 182, VT + 128); k.lineTo(VX - 166, VT + 128); k.closePath(); }, P.stone, { lw: 2.4, ink: P.line });
  paint(c, k => { k.rect(VX - 208, VT - 26, 436, 26); }, P.gold, { lw: 2, ink: P.line });
  dots(c, along([VX - 150, VT + 64], [VX + 158, VT + 64], 11), 4.2, P.red);
  jagannath(c, VX, VT - 480 * .92, .92);
  rosette(c, VX, 320, 44, 8, P.gold, P.red, { lw: 2 });
  line(c, k => { k.moveTo(VX, 276); k.lineTo(VX, 158); }, 6, P.line);
  paint(c, k => { k.moveTo(VX, 160); k.lineTo(VX + 104, 188); k.lineTo(VX, 216); k.closePath(); }, P.red, { lw: 2, ink: P.line });
  vdiya(470, .92); vdiya(930, .92);
  const PX = VX - 30, PY = VT - 8;
  paint(c, k => { k.ellipse(PX, PY, 148, 42, 0, 0, 7); }, P.gold, { lw: 2.8, ink: P.line });
  paint(c, k => { k.ellipse(PX, PY - 8, 112, 29, 0, 0, 7); }, P.cloth, { lw: 1.9, ink: P.line });
  dots(c, along([PX - 156, PY], [PX + 156, PY], 13), 3.2, P.red);
  // ଘିଅ ଖେଚୁଡ଼ି · ଗରମ ପିଠା · ଧନୁ ମୁଆଁ — each arrives on the word that names it
  const put = t0 => { const u = span(t, t0, t0 + .16); return { u, dy: (1 - u) * -54 }; };
  { const g = put(37.26);
    if (g.u > .01) { c.save(); c.globalAlpha *= Math.min(1, g.u * 3); c.translate(0, g.dy);
      paint(c, k => { k.ellipse(PX - 74, PY - 22, 54, 30, 0, 0, 7); }, '#e3b84e', { lw: 2, ink: P.line });
      paint(c, k => { k.ellipse(PX - 74, PY - 38, 34, 17, 0, 0, 7); }, '#f3d684', { lw: 1.5, ink: P.line });
      dots(c, [[PX - 92, PY - 42], [PX - 62, PY - 48], [PX - 76, PY - 30]], 3.4, '#8c5a1c');
      c.restore(); } }
  { const g = put(39.13);
    if (g.u > .01) { c.save(); c.globalAlpha *= Math.min(1, g.u * 3); c.translate(0, g.dy);
      for (let i = 0; i < 3; i++)
        paint(c, k => { k.ellipse(PX + 8 + i * 13, PY - 20 - i * 13, 40, 16, 0, 0, 7); },
          i === 2 ? '#f0e2c0' : '#e2cfa4', { lw: 1.8, ink: P.line });
      c.restore(); } }
  { const g = put(40.23);
    if (g.u > .01) { c.save(); c.globalAlpha *= Math.min(1, g.u * 3); c.translate(0, g.dy);
      for (const [ox, oy] of [[88, -20], [116, -30], [100, -46]])
        paint(c, k => { k.ellipse(PX + ox, PY + oy, 24, 22, 0, 0, 7); }, '#c08a3e', { lw: 1.8, ink: P.line });
      c.restore(); } }
  // the steam off hot food, once there is any
  { const sm = span(t, 37.40, 38.20) * .34;
    if (sm > .005) { c.save(); c.globalAlpha *= sm; c.strokeStyle = mixc(P.cloth, P.stone, .4);
      c.lineCap = 'round';
      for (let i = 0; i < 2; i++) { const ph = t * .9 + i * 2.4;
        c.lineWidth = 15 - i * 5; c.beginPath(); c.moveTo(PX - 50 + i * 90, PY - 46);
        c.bezierCurveTo(PX - 10 + i * 80 + Math.sin(ph) * 40, PY - 170,
                        PX - 60 + i * 96 + Math.sin(ph + 1.4) * 56, PY - 286,
                        PX - 4 + i * 84 + Math.sin(ph + 2.6) * 34, PY - 400);
        c.stroke(); }
      c.restore(); } }
  c.restore();

  // ════════════════════════════ the right wall of the sanctum, and the door she goes out through
  c.save();
  c.globalAlpha = 1 - span(cam.x, 2000, 2700);
  const WX0 = 1060, WX1 = 1700, OX0 = 1222, OX1 = 1530, OT = 240;   // the opening is door-high: she has to fit through it
  // daylight standing in the opening, so the doorway reads as a way out
  const outP = pal(1, night);
  const og = c.createLinearGradient(0, OT - 120, 0, GY);
  og.addColorStop(0, outP.sky2); og.addColorStop(1, outP.sky3);
  c.save(); c.beginPath();
  c.moveTo(OX0, GY); c.lineTo(OX0, OT);
  c.bezierCurveTo(OX0, OT - 120, OX1, OT - 120, OX1, OT);
  c.lineTo(OX1, GY); c.closePath();
  c.fillStyle = og; c.fill();
  c.fillStyle = outP.land; c.fillRect(OX0, GY - 90, OX1 - OX0, 90);
  c.restore();
  c.beginPath();
  c.moveTo(WX0, 96); c.lineTo(WX1, 96); c.lineTo(WX1, GY + 1600); c.lineTo(WX0, GY + 1600); c.closePath();   // its foot runs off frame, so no hard line lands on the words
  c.moveTo(OX0, GY); c.lineTo(OX0, OT);
  c.bezierCurveTo(OX0, OT - 120, OX1, OT - 120, OX1, OT);
  c.lineTo(OX1, GY); c.closePath();
  c.fillStyle = P.stone; c.fill('evenodd');
  c.strokeStyle = P.line; c.lineWidth = 3.4; c.stroke();
  // the courses of the wall, and the pilasters either side, so it is masonry and not a slab
  c.save(); c.globalAlpha = .26;
  for (let i = 0; i < 5; i++) {
    line(c, k => { k.moveTo(WX0 + 86, 300 + i * 230); k.lineTo(OX0 - 40, 300 + i * 230); }, 2, P.line);
    line(c, k => { k.moveTo(OX1 + 40, 300 + i * 230); k.lineTo(WX1 - 86, 300 + i * 230); }, 2, P.line);
  }
  c.restore();
  for (const px of [WX0 + 52, WX1 - 52]) {
    paint(c, k => { k.rect(px - 28, 150, 56, GY - 150); }, P.stone, { lw: 2.2, ink: P.line });
  }
  // the moulding that runs round the opening
  c.save(); c.strokeStyle = P.line; c.lineWidth = 3;
  c.beginPath();
  c.moveTo(OX0 - 20, GY); c.lineTo(OX0 - 20, OT);
  c.bezierCurveTo(OX0 - 20, OT - 142, OX1 + 20, OT - 142, OX1 + 20, OT);
  c.lineTo(OX1 + 20, GY); c.stroke();
  c.restore();
  c.restore();
  // the floor in front of the wall. The wall's own foot runs off frame; the ground it stands on
  // is what we see, so no edge of masonry ever lands where the words are.
  c.fillStyle = P.land; c.fillRect(WX0 - 620, GY, WX1 - WX0 + 1500, 1500);

  // ════════════════════════════════════════ outside: the temple she is leaving, the road, the trees
  // the deul, standing just beyond the door, so the building we were inside is behind her
  const vis = 1;
  if (vis > .01) {
    c.save(); c.globalAlpha = vis;
    const TX = 2180, TB = GY + 40, S = 1.0;
    const TS = mixc(P.stone, P.stoneD, .72), TD = mixc(P.stoneD, P.line, .34);
    // the pidha hall in front, stepping down to the right
    const HXx = TX + 246 * S, HW = 184 * S;
    c.beginPath(); c.moveTo(HXx - HW, TB); c.lineTo(HXx - HW, TB - 150 * S);
    for (let i = 0; i < 6; i++) { const w = HW * (1 - i * .14), y = TB - (150 + 40 + i * 44) * S;
      c.lineTo(HXx - w, y + 36 * S); c.lineTo(HXx - w * .9, y); }
    c.lineTo(HXx, TB - 470 * S);
    for (let i = 5; i >= 0; i--) { const w = HW * (1 - i * .14), y = TB - (150 + 40 + i * 44) * S;
      c.lineTo(HXx + w * .9, y); c.lineTo(HXx + w, y + 36 * S); }
    c.lineTo(HXx + HW, TB - 150 * S); c.lineTo(HXx + HW, TB); c.closePath();
    c.fillStyle = TS; c.fill(); c.strokeStyle = P.line; c.lineWidth = 2.6; c.stroke();
    // the tower, one unbroken curve from the ground
    c.beginPath();
    c.moveTo(TX - 214 * S, TB);
    c.bezierCurveTo(TX - 214 * S, TB - 480 * S, TX - 176 * S, TB - 690 * S, TX - 84 * S, TB - 812 * S);
    c.lineTo(TX + 84 * S, TB - 812 * S);
    c.bezierCurveTo(TX + 176 * S, TB - 690 * S, TX + 214 * S, TB - 480 * S, TX + 214 * S, TB);
    c.closePath(); c.fillStyle = TS; c.fill(); c.strokeStyle = P.line; c.lineWidth = 3; c.stroke();
    paint(c, k => { k.rect(TX - 34 * S, TB - 800 * S, 68 * S, 800 * S); }, P.stoneD, { lw: 2, ink: P.line });
    for (const m of [-1, 1]) paint(c, k => { k.rect(TX + m * 142 * S - 18 * S, TB - 620 * S, 36 * S, 620 * S); },
      TD, { lw: 1.6, ink: P.line });
    paint(c, k => { k.rect(TX - 68 * S, TB - 852 * S, 136 * S, 42 * S); }, TD, { lw: 2.2, ink: P.line });
    paint(c, k => { k.ellipse(TX, TB - 878 * S, 120 * S, 40 * S, 0, 0, 7); }, TS, { lw: 2.6, ink: P.line });
    paint(c, k => { k.rect(TX - 14 * S, TB - 964 * S, 28 * S, 86 * S); }, TD, { lw: 2, ink: P.line });
    paint(c, k => { k.ellipse(TX, TB - 976 * S, 28 * S, 25 * S, 0, 0, 7); }, P.gold, { lw: 2, ink: P.line });
    rosette(c, TX, TB - 1002 * S, 34 * S, 8, P.gold, P.red, { lw: 1.8 });
    line(c, k => { k.moveTo(TX, TB - 1030 * S); k.lineTo(TX, TB - 1146 * S); }, 5, P.line);
    paint(c, k => { k.moveTo(TX, TB - 1144 * S); k.lineTo(TX + 142 * S, TB - 1104 * S);
      k.lineTo(TX, TB - 1064 * S); k.closePath(); }, P.red, { lw: 2, ink: P.line });
    c.restore();
  }

  // the road, running away to the right and up into the distance
  const RP = bez([1600, GY + 190], [2160, GY - 40], [2760, GY - 420], [3600, GY - 760], 90);
  const wid = i => lerp(230, 86, Math.pow(i / (RP.length - 1), .8));
  const lo = [], ro = [];
  RP.forEach((p, i) => {
    const a = RP[Math.max(0, i - 1)], b = RP[Math.min(RP.length - 1, i + 1)];
    const vx = b[0] - a[0], vy = b[1] - a[1], m = Math.hypot(vx, vy) || 1;
    lo.push([p[0] + vy / m * wid(i), p[1] - vx / m * wid(i)]);
    ro.push([p[0] - vy / m * wid(i), p[1] + vx / m * wid(i)]);
  });
  c.save(); c.globalAlpha = span(cam.x, 1000, 1500);
  c.beginPath(); lo.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
  for (let i = ro.length - 1; i >= 0; i--) c.lineTo(ro[i][0], ro[i][1]);
  c.closePath(); c.fillStyle = P.road; c.fill();
  // the ground the road is cut into: everything below its near edge is hillside, not sky
  c.beginPath(); c.moveTo(-1200, GY);
  ro.forEach(p => c.lineTo(p[0], p[1]));
  c.lineTo(ro[ro.length - 1][0] + 1400, ro[ro.length - 1][1]);
  c.lineTo(ro[ro.length - 1][0] + 1400, GY + 1500); c.lineTo(-1200, GY + 1500); c.closePath();
  c.fillStyle = mixc(P.land, P.line, .07); c.fill();
  c.strokeStyle = P.line; c.lineWidth = 3;
  const ra = c.globalAlpha * .8;
  for (const edge of [lo, ro]) for (let i = 1; i < edge.length; i++) {
    const q = qf((edge[i][1] + edge[i - 1][1]) / 2); if (q < .02) continue;
    c.globalAlpha = ra * q; c.beginPath();
    c.moveTo(edge[i - 1][0], edge[i - 1][1]); c.lineTo(edge[i][0], edge[i][1]); c.stroke();
  }
  c.restore();

  // the ruts in the road, and tufts of grass along its edge — quiet, but not a blank floor
  c.save(); c.globalAlpha = span(cam.x, 1000, 1500) * .55;
  const base = c.globalAlpha;
  for (const d of [-.34, .34]) {
    const pts = RP.map((p, i) => { const a2 = RP[Math.max(0, i - 1)], b2 = RP[Math.min(RP.length - 1, i + 1)];
      const vx = b2[0] - a2[0], vy = b2[1] - a2[1], m = Math.hypot(vx, vy) || 1;
      return [p[0] + vy / m * wid(i) * d, p[1] - vx / m * wid(i) * d]; });
    c.strokeStyle = P.line; c.lineWidth = 3;
    for (let i = 1; i < pts.length; i++) {
      const q = qf((pts[i][1] + pts[i - 1][1]) / 2); if (q < .02) continue;
      c.globalAlpha = base * q; c.beginPath();
      c.moveTo(pts[i - 1][0], pts[i - 1][1]); c.lineTo(pts[i][0], pts[i][1]); c.stroke();
    }
  }
  c.restore();
  c.save(); c.globalAlpha = span(cam.x, 1050, 1550) * .8;
  for (let i = 0; i < 26; i++) {
    const u = (i % 13) / 13, side = i < 13 ? 1 : -1, j = Math.round(u * (RP.length - 1));
    const p = RP[j], a2 = RP[Math.max(0, j - 1)], b2 = RP[Math.min(RP.length - 1, j + 1)];
    const vx = b2[0] - a2[0], vy = b2[1] - a2[1], m = Math.hypot(vx, vy) || 1;
    const gx = p[0] + vy / m * wid(j) * side * 1.22 + hh(i) * 46;
    const gy = p[1] - vx / m * wid(j) * side * 1.22;
    const sc = lerp(1, .34, u), gq = qf(gy); if (gq < .03) continue;
    c.globalAlpha = span(cam.x, 1050, 1550) * .8 * gq;
    for (const b3 of [-1, 0, 1]) line(c, k => { k.moveTo(gx, gy);
      k.quadraticCurveTo(gx + b3 * 16 * sc, gy - 34 * sc, gx + b3 * 30 * sc, gy - 54 * sc); }, 3 * sc, P.leaf);
  }
  c.restore();

  // the trees, each one reached by the camera rather than dropped in
  for (const [x, y, s, sd, at] of [[2470, GY - 430, .60, 3, 1960], [3340, GY - 800, .42, 8, 2520]]) {
    const a = span(cam.x, at, at + 420); if (a < .01) continue;
    c.save(); c.globalAlpha = a;
    const bark = mixc(mixc(P.leaf, '#3a2512', .62), P.line, .18);
    line(c, k => { k.moveTo(x, y); k.bezierCurveTo(x - 14 * s, y - 160 * s, x + 10 * s, y - 250 * s, x + 4 * s, y - 330 * s); }, 26 * s, bark);
    for (const m of [-1, 1]) line(c, k => { k.moveTo(x + 2 * s, y - 230 * s); k.lineTo(x + m * 70 * s, y - 310 * s); }, 11 * s, bark);
    for (let ring = 0; ring < 2; ring++) for (let k2 = 0; k2 < 9; k2++) {
      const an = (k2 + ring * .5) / 9 * Math.PI * 2, rr = (ring ? 78 : 136) * s * (1 + hh(k2 + sd + ring) * .14);
      petal(c, x + 4 * s + Math.cos(an) * rr * .80, y - 352 * s + Math.sin(an) * rr * .62,
        (ring ? 92 : 112) * s, (ring ? 58 : 70) * s, an, P.leaf, { lw: 2.2, ink: P.line });
    }
    rosette(c, x + 4 * s, y - 354 * s, 50 * s, 8, P.leaf, P.gold, { lw: 1.8 });
    c.restore();
  }

  // ── the moons: the month, counted out across the sky as the camera rises to it
  for (let i = 0; i < 8; i++) {
    const x = 1860 + i * 250, y = -180 - Math.sin(i / 7 * Math.PI) * 170;
    // They are not up there waiting. Each is drawn on the sky in turn while she walks, the month
    // counted out across ଧନୁ ସଂକ୍ରାନ୍ତିରୁ ମକର ସଂକ୍ରାନ୍ତି ଯାଏ — a stroke closing round, not a fade.
    const t0 = 8.30 + i * 0.34;
    const dr = span(t, t0, t0 + .36);
    const gone = 1 - span(t, 21.0, 25.0);
    if (dr < .004 || gone < .01) continue;
    const f = i / 7, r = 66;
    c.save(); c.globalAlpha = gone;
    if (dr < .999) { c.beginPath(); c.moveTo(x, y);
      c.arc(x, y, r + 4, -Math.PI / 2, -Math.PI / 2 + dr * Math.PI * 2);
      c.closePath(); c.clip(); }
    c.beginPath(); c.arc(x, y, r, 0, 7); c.fillStyle = mixc('#cfc09a', '#2a3550', night); c.fill();
    c.strokeStyle = P.line; c.lineWidth = 2.4; c.stroke();
    c.beginPath();
    if (f <= .5) { c.arc(x, y, r, -Math.PI / 2, Math.PI / 2);
      c.ellipse(x, y, r * Math.abs(1 - f * 4), r, 0, Math.PI / 2, -Math.PI / 2, f * 4 < 1); }
    else { c.arc(x, y, r, Math.PI / 2, -Math.PI / 2);
      c.ellipse(x, y, r * Math.abs(3 - f * 4), r, 0, -Math.PI / 2, Math.PI / 2, f * 4 < 3); }
    c.fillStyle = mixc('#f6edd4', '#e8eeff', night); c.fill();
    c.restore();
  }

  // ════════════════════════════════════════════════════ Ma Lakshmi, through all of it
  // She stands at the hearth, sets the ladle down, walks out of the door and away up the road.
  // She is never re-drawn somewhere else: this is one continuous walk in one space.
  const px = WX(clamp(t, 0, 16.0)), py = WY(clamp(t, 0, 16.0)), ps = WS(clamp(t, 0, 16.0));
  const phase = (px - 150) * 0.0115;                  // one stride every ~300 units of road
  // She lays the ladle down during "କାରଣ" — the beat before she steps — so the still opening
  // has an action in it and the first step is motivated rather than sudden.
  const hx = lerp(240, 128, span(t, 1.70, 2.60));
  const hy = lerp(-470, -300, span(t, 1.70, 2.60));
  const bow = .152 * span(t, 2.62, 3.46) * (1 - span(t, 4.40, 4.88));
  lakshmi(c, px, py - Math.abs(Math.sin(phase)) * 5 * ps, ps,
    { hand: [hx, hy], step: phase, bow: bow });

  // ── ସେଥିପାଇଁ ଏ ମାସ ସାରା — the month, running over the valley as well. They are simply
  // up there; the camera finds them when it climbs back out of the village. Nothing fades in.
  for (let i = 0; i < 9; i++) {
    const mx = 5700 - i * 232, my = 560 - i * 118;
    const f = i / 8, r = 30 + Math.sin(i / 8 * Math.PI) * 10;
    paint(c, k => { k.ellipse(mx, my, r, r, 0, 0, 7); }, mixc(P.sky1, '#e8eefc', .55),
      { lw: 1.6, ink: P.line });
    if (f < .94) { c.save(); c.beginPath(); c.ellipse(mx, my, r, r, 0, 0, 7); c.clip();
      c.beginPath();
      c.ellipse(mx - r * (1 - f * 2), my, r * Math.abs(1 - f * 2) + r * .03, r, 0, 0, 7);
      c.fillStyle = mixc(P.sky2, P.sky3, .5); c.fill(); c.restore(); }
  }
  // ── କୁଆ ରାବିବା ଆଗରୁ — the crow goes over, before ever it has called
  { const u = span(t, 30.40, 34.40);
    if (u > .002) {   // it does not stop existing: it goes on over and out of the top of the frame
      const cx = lerp(4180, 1760, u), cy = lerp(-40, -1120, u) + Math.sin(u * 7.4) * 40;
      const w = Math.sin(t * 11.5) * 27, BK = '#15131a';
      c.save(); c.translate(cx, cy); c.scale(1.9, 1.9);
      paint(c, k => { k.ellipse(0, 0, 35, 13, -.12, 0, 7); }, BK, { lw: 1.4, ink: BK });
      paint(c, k => { k.moveTo(-4, -4); k.quadraticCurveTo(-30, -22 - w, -64, -10 - w * 1.4);
        k.quadraticCurveTo(-32, 3, -6, 6); k.closePath(); }, BK, { lw: 1.2, ink: BK });
      paint(c, k => { k.moveTo(4, -4); k.quadraticCurveTo(30, -22 - w, 64, -10 - w * 1.4);
        k.quadraticCurveTo(32, 3, 6, 6); k.closePath(); }, BK, { lw: 1.2, ink: BK });
      paint(c, k => { k.moveTo(-30, -3); k.lineTo(-52, -7); k.lineTo(-50, 4); k.closePath(); },
        BK, { lw: 1, ink: BK });
      c.restore();
    } }

  // ── ମା ଯଶୋଦା. She came down the road while we were in the village, and she is here when we
  // come back: at the vedi, with the bhoga she has cooked. She lifts the lamp at ପହିଲି ଭୋଗ.
  if (t > 25.0) {
    const la = span(t, 36.06, 36.70) * (1 - span(t, 37.10, 37.50));
    const serve = span(t, 37.10, 37.30) * (1 - span(t, 40.60, 41.20));
    const rest = span(t, 41.00, 42.20);        // once it is all laid out her hands come down
    lakshmi(c, 1060, GY, .96, { crown: false, lotus: false, flip: true, cloth: '#2f6b5c',
      // କେବଳ ମାଙ୍କ ପୁଅ — and his mother raises her hand to him. That is the whole film.
      hand: [lerp(lerp(lerp(lerp(214, 150, la), 268, serve), 104, rest), 206, span(t, 46.70, 47.74)),
             lerp(lerp(lerp(lerp(-404, -612, la), -300, serve), -236, rest), -564, span(t, 46.70, 47.74))] });
    if (la > .02) { c.save(); c.globalAlpha = la;
      paint(c, k => { k.ellipse(1060 - 150 * .96, GY - 612 * .96, 44, 15, 0, 0, 7); },
        P.gold, { lw: 2, ink: P.line });
      softFlame(c, 1060 - 162 * .96, GY - 626 * .96, 46, t, P);
      c.restore(); }
  }

  // ── ମକର ସଂକ୍ରାନ୍ତିରେ ମା ଲକ୍ଷ୍ମୀ ଫେରିବେ — she comes back in through the door she went out of.
  if (t > 40.90) {
    // She comes back in by the same opening she walked out of at 7.7 s. She is not faded in and
    // she does not appear: the wall hides her, and she walks out from behind its edge, so the
    // doorway reveals her exactly the way a doorway does.
    const u = span(t, 40.90, 46.40);
    const rx = lerp(1700, 1306, u), rs = lerp(.86, .97, u), ph = (1700 - rx) * 0.022;
    c.save(); c.beginPath(); c.rect(-9000, -9000, 10530, 20000); c.clip();
    // her hand comes down as she arrives, so her arm does not cross Ma Yashoda's
    const dn = span(t, 44.00, 45.60);
    // ଜଗତର ନାଥ — her hand comes up in an offering towards him. One small movement, held.
    const up = span(t, 45.30, 46.45);
    lakshmi(c, rx, GY - 6, rs,
      { flip: true, step: ph,
        hand: [lerp(lerp(236, 142, dn), 198, up), lerp(lerp(-466, -318, dn), -566, up)] });
    c.restore();
  }

  // ── and the shot carries on over the crest into the second half of the world
  drawNight(c, t, cam, P, night);
}
export const matAt = cam => span(cam.x, 980, 1760);
// The light is driven by the clock, not by the camera: it has to arrive evenly, and the
// camera's own rise is not even. Dusk opens at 7.3 s and is full night by 10.85 s.
export const nightAt = t => span(t, 7.30, 10.85) * (1 - span(t, 27.60, 31.40));

// a small steady flame for the arati lamp
function softFlame(c, x, y, h, t, P) {
  const sw = Math.sin(t * 6.2) * h * .06;
  paint(c, k => { k.moveTo(x - h * .18, y);
    k.quadraticCurveTo(x - h * .22 + sw, y - h * .6, x + sw, y - h);
    k.quadraticCurveTo(x + h * .22 + sw, y - h * .6, x + h * .18, y); k.closePath(); },
    '#e8902f', { lw: 1.2, ink: '#9c3f16' });
}
