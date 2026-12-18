// ── THE NIGHT HALF OF THE WORLD, x 3700 … 9400.
// The same unbroken shot carries on. The camera comes down the far side of the hill she climbed,
// goes in at the temple door to the plate nobody has filled, finds Ma Yashoda when the voice
// names her, and then the film steps out of the temple altogether into "our own homes" — a
// village cut from paper, where the bride leaves up a lane and the son eats his mother's cooking.
// The register changes at the courtyard gate: painted pigment outside it, cut paper inside.
import { clamp, lerp, hh } from './common.js';
import { PIG, paint, line, dots, rosette, along, bez, petal } from './patta.js';
import { mixc } from './world.js';
import { lakshmi, jagannath, child } from './pfig.js';

const ss = x => { const u = clamp(x, 0, 1); return u * u * (3 - 2 * u); };
const span = (v, a, b) => ss((v - a) / (b - a));

// a pool of lamplight. Everything warm in this half of the film comes from a flame.
function warm(c, x, y, r, a, col = '247,182,92') {
  if (a < .004) return;
  const g = c.createRadialGradient(x, y, r * .06, x, y, r);
  g.addColorStop(0, `rgba(${col},${(a).toFixed(3)})`);
  g.addColorStop(.45, `rgba(${col},${(a * .42).toFixed(3)})`);
  g.addColorStop(1, `rgba(${col},0)`);
  c.save(); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); c.restore();
}
// a standing flame, drawn at (x,y) with height h
function flame(c, x, y, h, t, seed = 0) {
  const sw = Math.sin(t * 6.4 + seed) * h * .05;
  paint(c, k => { k.moveTo(x - h * .17, y);
    k.quadraticCurveTo(x - h * .21 + sw, y - h * .6, x + sw, y - h);
    k.quadraticCurveTo(x + h * .21 + sw, y - h * .6, x + h * .17, y);
    k.closePath(); }, '#e8902f', { lw: 1.2, ink: '#9c3f16' });
  paint(c, k => { k.moveTo(x - h * .08, y);
    k.quadraticCurveTo(x - h * .10 + sw, y - h * .34, x + sw * .6, y - h * .58);
    k.quadraticCurveTo(x + h * .10 + sw, y - h * .34, x + h * .08, y);
    k.closePath(); }, '#f7d774', { line: false });
}
// a brass diya on a short stand
function diya(c, x, y, s, t, lit = 1) {
  c.save(); c.translate(x, y); c.scale(s, s);
  paint(c, k => { k.ellipse(0, 0, 46, 13, 0, 0, 7); }, '#6d5a33', { lw: 1.8, ink: '#1a1222' });
  paint(c, k => { k.rect(-9, -74, 18, 74); }, '#7d6836', { lw: 1.6, ink: '#1a1222' });
  paint(c, k => { k.moveTo(-54, -74); k.quadraticCurveTo(0, -50, 54, -74);
    k.quadraticCurveTo(0, -100, -54, -74); k.closePath(); }, '#b08b42', { lw: 2, ink: '#1a1222' });
  if (lit > .01) { c.save(); c.globalAlpha *= lit; flame(c, 30, -86, 56, t, 1.4); c.restore(); }
  c.restore();
  if (lit > .01) warm(c, x + 30 * s, y - 110 * s, 620 * s, .30 * lit);
}

// ─────────────────────────────────────────────────────────── the cut-paper mark, for the village
function cut(c, build, fill, o = {}) {
  const d = o.d === undefined ? 13 : o.d;
  if (d) { c.save(); c.globalAlpha *= .30; c.translate(d, d * 1.25);
    c.beginPath(); build(c); c.fillStyle = '#080d1c'; c.fill(); c.restore(); }
  c.beginPath(); build(c); c.fillStyle = fill; c.fill();
  if (o.lw !== 0) { c.strokeStyle = o.ink || 'rgba(12,18,38,.8)'; c.lineWidth = o.lw || 2; c.stroke(); }
}
const PAP = { wall: '#33405e', wall2: '#2a3552', roof: '#212c47', dark: '#131a30',
              lit: '#6d5f55', leaf: '#2f4a44', ink: '#0c1226', cloth: '#7f8fb4' };

// ══════════════════════════════════════════════════════════════════════════════════════════════
export function drawNight(c, t, cam, P, night, qf) {
  if (cam.x < 3200) return;
  const GY = 1300;

  // ── the far face of the hill she walked up. She goes over the crest; the camera crests behind
  // her and looks down the other side, where the ground comes back to GY and the sanctum stands.
  {
    c.beginPath();
    c.moveTo(3500, GY - 720);
    c.bezierCurveTo(3620, GY - 640, 3760, GY - 300, 3900, GY);
    c.lineTo(9900, GY); c.lineTo(9900, GY + 1500); c.lineTo(3500, GY + 1500); c.closePath();
    c.fillStyle = P.land; c.fill();
    // a few terrace lines down the face, so the fall reads as ground and not as a wall
    c.save(); c.globalAlpha = .22; c.strokeStyle = P.line; c.lineWidth = 2.4;
    for (let i = 1; i < 5; i++) {
      const u = i / 5;
      c.beginPath();
      c.moveTo(3500 + 400 * u * .5, GY - 720 + 720 * u * u);
      c.quadraticCurveTo(3760 + 300 * u, GY - 700 + 740 * u * u, 4260 + 600 * u, GY - 640 + 660 * u * u);
      c.stroke();
    }
    c.restore();
  }

  // ── the temple she left is behind us; this is the one she was cooking in, come round again.
  // the facade, with one lit door
  const FX0 = 3860, FX1 = 4400, DX0 = 3990, DX1 = 4300, DT = 480;
  {
    // warm light standing in the doorway
    c.save();
    c.beginPath(); c.moveTo(DX0, GY); c.lineTo(DX0, DT);
    c.bezierCurveTo(DX0, DT - 120, DX1, DT - 120, DX1, DT);
    c.lineTo(DX1, GY); c.closePath();
    const dg = c.createLinearGradient(0, DT, 0, GY);
    dg.addColorStop(0, '#5d4428'); dg.addColorStop(1, '#8a6436');
    c.fillStyle = dg; c.fill(); c.restore();
    // the wall itself, its foot running off frame so no edge lands on the words
    c.beginPath();
    c.moveTo(FX0, -40); c.lineTo(FX1, -40); c.lineTo(FX1, GY + 1600); c.lineTo(FX0, GY + 1600); c.closePath();
    c.moveTo(DX0, GY); c.lineTo(DX0, DT);
    c.bezierCurveTo(DX0, DT - 120, DX1, DT - 120, DX1, DT);
    c.lineTo(DX1, GY); c.closePath();
    c.fillStyle = P.stone; c.fill('evenodd');
    c.strokeStyle = P.line; c.lineWidth = 3.2; c.stroke();
    // the pidha roof over the porch: stacked courses and a kalasa, so this is a temple front
    // and not two lit slabs standing in the dark
    {
      const TS = mixc(P.stone, P.stoneD, .7);
      for (let i = 0; i < 6; i++) {
        const in2 = 18 + i * 28, hh2 = 42 - i * 2.2;
        paint(c, k => { k.rect(FX0 - 34 + in2, -40 - (i + 1) * 52, FX1 - FX0 + 68 - in2 * 2, hh2); },
          i % 2 ? P.stoneD : TS, { lw: 2, ink: P.line });
      }
      paint(c, k => { k.ellipse((FX0 + FX1) / 2, -336, 104, 38, 0, 0, 7); }, TS, { lw: 2.2, ink: P.line });
      paint(c, k => { k.moveTo((FX0 + FX1) / 2 - 26, -358); k.lineTo((FX0 + FX1) / 2 + 26, -358);
        k.lineTo((FX0 + FX1) / 2 + 15, -424); k.lineTo((FX0 + FX1) / 2 - 15, -424); k.closePath(); },
        P.gold, { lw: 2, ink: P.line });
    }
    for (const px of [FX0 + 46, FX1 - 46])
      paint(c, k => { k.rect(px - 24, 34, 48, GY - 34); }, mixc(P.stoneD, P.line, .3), { lw: 2, ink: P.line });
    c.save(); c.strokeStyle = P.line; c.lineWidth = 3; c.beginPath();
    c.moveTo(DX0 - 20, GY); c.lineTo(DX0 - 20, DT);
    c.bezierCurveTo(DX0 - 20, DT - 142, DX1 + 20, DT - 142, DX1 + 20, DT);
    c.lineTo(DX1 + 20, GY); c.stroke(); c.restore();
    // the floor in front of it
    c.fillStyle = P.land; c.fillRect(FX0 - 700, GY, FX1 - FX0 + 1600, 1500);
    diya(c, FX0 - 86, GY - 6, .9, t);
  }

  // ── inside: the ratnavedi, Mahaprabhu, and the plate nobody has filled
  const VX = 4680, VT = 1168;
  {
    c.save(); c.globalAlpha = span(cam.x, 3700, 4000);
    // the inner floor and the red dado, warmer than the night outside
    const fade = (col, y0, h) => {
      const g = c.createLinearGradient(FX1, 0, 5980, 0);
      g.addColorStop(0, col); g.addColorStop(.74, col); g.addColorStop(1, 'rgba(0,0,0,0)');
      c.fillStyle = g; c.fillRect(FX1, y0, 5980 - FX1, h);
    };
    fade('#2a2033', -700, GY + 700);
    fade('#1d1726', -700, 420);
    fade(mixHex('#3a2a30', P.land, .35), GY, 1500);
    { const fg = c.createLinearGradient(0, GY, 0, GY + 700);
      fg.addColorStop(0, 'rgba(146,106,58,.40)'); fg.addColorStop(1, 'rgba(146,106,58,0)');
      c.fillStyle = fg; c.fillRect(FX1, GY, 5980 - FX1, 700); }
    fade('#4a2430', 1168, 132);
    dots(c, along([FX1 + 60, 1286], [5700, 1286], 22), 4, '#8d7c56');
    c.save(); c.globalAlpha *= .5; c.strokeStyle = P.line; c.lineWidth = 3;
    for (let i = 0; i < 3; i++) { c.beginPath(); c.moveTo(FX1, -260 + i * 120); c.lineTo(5820, -260 + i * 120); c.stroke(); }
    c.restore();
    // the vedi
    paint(c, k => { k.moveTo(VX - 190, VT); k.lineTo(VX + 206, VT);
      k.lineTo(VX + 182, VT + 128); k.lineTo(VX - 166, VT + 128); k.closePath(); }, P.stone, { lw: 2.4, ink: P.line });
    paint(c, k => { k.rect(VX - 208, VT - 26, 436, 26); }, P.gold, { lw: 2, ink: P.line });
    jagannath(c, VX, VT - 480 * .92, .92);
    // the plate: empty, and lit, because that is the question
    warm(c, VX - 20, VT + 34, 560, .44);
    paint(c, k => { k.ellipse(VX - 20, VT + 30, 144, 42, 0, 0, 7); }, P.gold, { lw: 3, ink: P.line });
    paint(c, k => { k.ellipse(VX - 20, VT + 22, 104, 27, 0, 0, 7); }, mixc(P.gold, P.line, .42), { lw: 2.2, ink: P.line });
    dots(c, along([VX - 150, VT + 30], [VX + 110, VT + 30], 11), 3.2, P.red);
    diya(c, VX - 332, VT + 128, 1.05, t);
    c.restore();
  }

  // ── Ma Yashoda. She is not there until the voice names her: the lamp finds her.
  {
    const a = span(t, 15.46, 16.10);
    if (a > .01) {
      c.save(); c.globalAlpha = a;
      warm(c, 5250, 900, 760, .30 * a);
      lakshmi(c, 5250, GY, .98, { crown: false, lotus: false, cloth: '#2f6b5c', hand: [196, -452] });
      // the butter pot she has carried in
      paint(c, k => { k.ellipse(5484, GY - 92, 92, 84, 0, 0, 7); }, '#8a6a3e', { lw: 2.6, ink: P.line });
      paint(c, k => { k.ellipse(5484, GY - 160, 60, 19, 0, 0, 7); }, '#c0a46a', { lw: 2.2, ink: P.line });
      c.restore();
    }
  }

  // ════════════════════════ "just as in our own homes" — the village, seen as light and shadow.
  // The register changes here and it changes by degree, not by a cut: outside the gate everything
  // is painted pigment; past it the only things drawn in full are lamps and lit doorways, and the
  // people in them are shapes against that light. Nothing of a person is invented that could be
  // got wrong, and the warmth does the work the drawing would have done.
  const vp = span(cam.x, 5620, 6160);
  if (vp > .004) {
    c.save(); c.globalAlpha = vp;
    const V = { wall: '#232c47', wall2: '#1b2239', roof: '#161d33', dark: '#0a0f1e',
                leaf: '#24413c', ink: '#070b16' };
    const sil = (build, a = 1) => { c.save(); c.globalAlpha *= a; c.beginPath(); build(c);
      c.fillStyle = '#070b16'; c.fill(); c.restore(); };

    // the ground of the village, and the small amount of light the lamps throw on it
    c.fillStyle = V.wall2; c.fillRect(5620, GY, 4300, 1500);
    { const lg = c.createLinearGradient(0, GY, 0, GY + 760);
      lg.addColorStop(0, 'rgba(126,96,56,.34)'); lg.addColorStop(1, 'rgba(126,96,56,0)');
      c.fillStyle = lg; c.fillRect(5620, GY, 4300, 760); }

    // ── the courtyard gateway we come out through
    { const GX0 = 5720, GX1 = 6300, OT = 560;
      { const g0 = c.createLinearGradient(0, OT, 0, GY);
        g0.addColorStop(0, '#4d3a22'); g0.addColorStop(.6, '#8a6230'); g0.addColorStop(1, '#5e4526');
        c.fillStyle = g0; c.fillRect(GX0 + 100, OT, GX1 - GX0 - 200, GY - OT); }
      c.beginPath();
      c.moveTo(GX0, 300); c.lineTo(GX1, 300); c.lineTo(GX1, GY + 900); c.lineTo(GX0, GY + 900); c.closePath();
      c.moveTo(GX0 + 100, GY); c.lineTo(GX0 + 100, OT); c.lineTo(GX1 - 100, OT); c.lineTo(GX1 - 100, GY); c.closePath();
      c.fillStyle = V.wall; c.fill('evenodd');
      c.strokeStyle = V.ink; c.lineWidth = 3; c.stroke();
      // a stepped coping, so it is a gateway and not a slot cut in a board
      for (let i = 0; i < 3; i++)
        paint(c, k => { k.rect(GX0 - 26 + i * 14, 300 - (i + 1) * 54, GX1 - GX0 + 52 - i * 28, 54); },
          i === 2 ? V.wall : V.roof, { lw: 2, ink: V.ink });
      warm(c, (GX0 + GX1) / 2, 940, 760, .22);
    }

    // the houses further back, smaller and higher, so the place has depth
    for (const [x0, x1, g2, lit] of [[6240, 6980, GY - 210, 0], [7380, 8060, GY - 250, 1],
                                     [8900, 9520, GY - 290, 0]]) {
      const wt = g2 - 620, rt = g2 - 940;
      cutRoof(c, x0 - 60, x1 + 60, wt, rt, '#121829', '#070b16');
      paint(c, k => { k.rect(x0, wt, x1 - x0, g2 - wt); }, '#1a2238', { lw: 2, ink: '#070b16' });
      if (lit) { paint(c, k => { k.rect(x0 + 250, g2 - 300, 110, 130); }, '#8a5e2c', { lw: 2, ink: '#070b16' });
        warm(c, x0 + 305, g2 - 235, 420, .18); }
    }

    // ── the first house: a lit doorway, and a woman at her own hearth inside it
    { const HX0 = 6420, HX1 = 7560, DX = 6900, DW = 300, DT = 600;
      cutRoof(c, HX0 - 110, HX1 + 110, 250, -250, V.roof, V.ink);
      paint(c, k => { k.rect(HX0, 250, HX1 - HX0, GY - 250); }, V.wall, { lw: 2.6, ink: V.ink });
      // the doorway: the light inside it is the brightest thing in the frame
      { const g = c.createLinearGradient(0, DT, 0, GY);
        g.addColorStop(0, '#6d4a24'); g.addColorStop(.55, '#b5793a'); g.addColorStop(1, '#8a5a2c');
        c.fillStyle = g; c.fillRect(DX, DT, DW, GY - DT); }
      paint(c, k => { k.rect(DX - 26, DT - 26, DW + 52, 26); }, V.roof, { lw: 2, ink: V.ink });
      line(c, k => { k.rect(DX, DT, DW, GY - DT); }, 3, V.ink);
      // her shape in the doorway, bent to the fire: this is the home the line is about
      silWoman(c, DX + 180, GY - 10, .56, { lean: .07, hand: [138, -446] });
      sil(k => { k.ellipse(DX + 56, GY - 30, 40, 29, 0, 0, 7); });            // her pot on the fire
      warm(c, DX + DW / 2, GY - 300, 1000, .32);
      // a window, and a lamp in it
      paint(c, k => { k.rect(7230, 560, 180, 220); }, '#8a5a2c', { lw: 3, ink: V.ink });
      line(c, k => { k.moveTo(7320, 560); k.lineTo(7320, 780); }, 3, V.ink);
      warm(c, 7320, 670, 520, .20);
      diya(c, HX0 - 118, GY - 6, .78, t);
      // tulsi, by the door
      paint(c, k => { k.rect(6560, GY - 150, 100, 150); }, V.wall, { lw: 2.4, ink: V.ink });
      paint(c, k => { k.rect(6548, GY - 172, 124, 26); }, V.roof, { lw: 2.2, ink: V.ink });
      for (let i = 0; i < 7; i++)
        petal(c, 6610 + Math.cos(i / 7 * 6.28) * 36, GY - 222 + Math.sin(i / 7 * 6.28) * 26,
          46, 27, i / 7 * 6.28, V.leaf, { lw: 1.6, ink: V.ink });
    }

    // ── the lane out of the village, the same shape as the road she took, smaller and darker
    { const LP = bez([7620, GY + 80], [7820, GY - 10], [7950, GY - 100], [8080, GY - 166], 48);
      const lw2 = i => lerp(104, 34, Math.pow(i / (LP.length - 1), .8));
      const lo = [], ro = [];
      LP.forEach((p, i) => {
        const a2 = LP[Math.max(0, i - 1)], b2 = LP[Math.min(LP.length - 1, i + 1)];
        const vx = b2[0] - a2[0], vy = b2[1] - a2[1], m = Math.hypot(vx, vy) || 1;
        lo.push([p[0] + vy / m * lw2(i), p[1] - vx / m * lw2(i)]);
        ro.push([p[0] - vy / m * lw2(i), p[1] + vx / m * lw2(i)]);
      });
      // the hillside the lane is cut into, so the ground behind it is ground
      c.beginPath(); lo.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]));
      for (let i = ro.length - 1; i >= 0; i--) c.lineTo(ro[i][0], ro[i][1]);
      c.closePath(); c.fillStyle = 'rgba(146,116,74,.13)'; c.fill();
      c.save(); c.globalAlpha *= .3; c.strokeStyle = V.ink; c.lineWidth = 2.2;
      for (const edge of [lo, ro]) { c.beginPath();
        edge.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke(); }
      c.restore();
      for (const [x, y, s2] of [[7740, GY - 140, .30], [7990, GY - 236, .21]]) {
        paint(c, k => { k.rect(x - 16 * s2 * 2, y - 320 * s2, 32 * s2 * 2, 320 * s2); }, V.roof, { lw: 2, ink: V.ink });
        for (let i = 0; i < 8; i++)
          petal(c, x + Math.cos(i / 8 * 6.28) * 112 * s2, y - 390 * s2 + Math.sin(i / 8 * 6.28) * 78 * s2,
            126 * s2, 80 * s2, i / 8 * 6.28, V.leaf, { lw: 1.8, ink: V.ink });
      }
      // ── the bride. She waits at the foot of the lane, and when the voice says she goes to her
      // father's house she goes up it — the same walk, the same road-shape, in a smaller life.
      const ba = span(t, 18.52, 19.16);
      if (ba > .01) {
        const u = span(t, 20.17, 22.70);
        const bx = lerp(7620, 8010, u), by = lerp(GY + 64, GY - 156, u), bs = lerp(.44, .30, u);
        silWoman(c, bx, by, bs, { step: (bx - 7620) * .026, hand: [78, -520] }, ba * vp);
      }
    }

    // ── the far house: the fire is lit here, and the son is eating his mother's cooking
    { const HX0 = 8050, HX1 = 9110, DX = 8360, DW = 380, DT = 520;
      cutRoof(c, HX0 - 120, HX1 + 120, 200, -320, V.roof, V.ink);
      paint(c, k => { k.rect(HX0, 200, HX1 - HX0, GY - 200); }, V.wall, { lw: 2.6, ink: V.ink });
      { const g = c.createLinearGradient(0, DT, 0, GY);
        g.addColorStop(0, '#70491f'); g.addColorStop(.5, '#c98437'); g.addColorStop(1, '#935f2a');
        c.fillStyle = g; c.fillRect(DX, DT, DW, GY - DT); }
      paint(c, k => { k.rect(DX - 30, DT - 30, DW + 60, 30); }, V.roof, { lw: 2, ink: V.ink });
      // the fire on the floor of the room, and everything in there seen against it
      for (let i = 0; i < 3; i++) flame(c, DX + 196 + (i - 1) * 17, GY - 14, 62 + i * 15, t, i * 2.1);
      // the mother, bent to the pot; at "ମାଆ ହାତ ରାନ୍ଧଣା" her arm comes up with the ladle
      { const mu = span(t, 24.18, 25.50);
        silWoman(c, DX + 104, GY - 8, .58, { lean: .13, flip: true,
          hand: [lerp(134, 178, mu), lerp(-402, -520, mu)] }); }
      sil(k => { k.ellipse(DX + 196, GY - 46, 46, 34, 0, 0, 7); });            // the pot over the fire
      // the son, sitting on the floor with his plate in front of him
      { const sa = span(t, 22.76, 23.40);
        if (sa > .01) silChild(c, DX + 300, GY - 4, .46, sa * vp,
          Math.max(0, Math.sin((t - 24.70) * 2.0)));   // he lifts his hand to his mouth, and again
      }
      line(c, k => { k.rect(DX, DT, DW, GY - DT); }, 3, V.ink);
      warm(c, DX + DW / 2, GY - 260, 1240, .38);
      diya(c, HX0 - 130, GY - 6, .80, t);
    }
    c.restore();
  }
}

// a village roof: one long pitch with its eaves, the shape every house in Odisha has
function cutRoof(c, x0, x1, y0, y1, fill, ink) {
  paint(c, k => { k.moveTo(x0, y0); k.lineTo(x1, y0);
    k.lineTo(x1 - (x1 - x0) * .17, y1); k.lineTo(x0 + (x1 - x0) * .17, y1); k.closePath(); },
    fill, { lw: 2.6, ink: ink });
  const n = Math.round((x1 - x0) / 150);
  for (let i = 1; i < n; i++) {
    const u = i / n;
    line(c, k => { k.moveTo(lerp(x0, x1, u), y0);
      k.lineTo(lerp(x0 + (x1 - x0) * .17, x1 - (x1 - x0) * .17, u), y1); }, 1.8, 'rgba(10,14,28,.5)');
  }
}

// ── the people of the village are shapes against lamplight: a woman, and a child sitting down.
// No face and no ornament is invented here, because nothing invented can then be got wrong.
function silWoman(c, x, y, s, o = {}, a = 1) {
  c.save(); c.globalAlpha *= a;
  c.translate(x, y); c.scale(o.flip ? -s : s, s);
  if (o.lean) { c.translate(0, -560); c.rotate(o.lean); c.translate(0, 560); }
  const h = o.hand || [104, -520], sw = Math.sin(o.step || 0) * 18;
  c.beginPath();
  c.moveTo(-104 - sw * .35, 0);
  c.bezierCurveTo(-100, -240, -82, -430, -60, -556);         // the sari, falling to the floor
  c.bezierCurveTo(-72, -652, -78, -742, -70, -798);          // the pallu over her left side
  c.quadraticCurveTo(-62, -828, -32, -840);                  // her shoulder
  c.lineTo(-26, -864);
  c.bezierCurveTo(-58, -874, -72, -902, -62, -928);          // the bun at the back of her head
  c.bezierCurveTo(-54, -950, -32, -952, -23, -940);
  c.bezierCurveTo(-27, -978, 6, -1000, 34, -986);            // her head
  c.bezierCurveTo(57, -972, 59, -926, 51, -890);
  c.bezierCurveTo(47, -872, 37, -862, 24, -858);
  c.lineTo(22, -840);
  c.quadraticCurveTo(54, -828, 62, -794);                    // her far shoulder
  c.bezierCurveTo(94, -758, h[0] - 14, h[1] + 42, h[0], h[1]);   // her arm, out to her hand
  c.lineTo(h[0] - 32, h[1] - 22);
  c.bezierCurveTo(h[0] - 42, h[1] - 8, 74, -746, 40, -742);      // and back in
  c.bezierCurveTo(52, -662, 56, -608, 60, -556);
  c.bezierCurveTo(82, -430, 100, -240, 104 + sw * .35, 0);
  c.closePath();
  c.fillStyle = '#070b16'; c.fill();
  c.restore();
}
function silChild(c, x, y, s, a = 1, e = 0) {
  c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(-s, s);
  const hp = [lerp(130, 48, e), lerp(-52, -258, e)];          // from the plate to his mouth
  c.beginPath();
  c.moveTo(-128, 0);
  c.quadraticCurveTo(-146, -94, -106, -166);                 // his back, rounded over the plate
  c.quadraticCurveTo(-84, -208, -54, -222);
  c.bezierCurveTo(-74, -250, -70, -304, -30, -324);          // the back of his head
  c.bezierCurveTo(12, -336, 36, -302, 32, -266);
  c.bezierCurveTo(30, -246, 22, -236, 10, -230);
  c.lineTo(14, -208);
  c.bezierCurveTo(62, -196, hp[0] - 8, hp[1] - 54, hp[0], hp[1]);
  c.lineTo(hp[0] - 30, hp[1] + 14);
  c.bezierCurveTo(hp[0] - 38, hp[1] - 34, 54, -160, 18, -176);
  c.bezierCurveTo(58, -150, 86, -96, 90, 0);                 // his knees, drawn up
  c.closePath();
  c.fillStyle = '#070b16'; c.fill();
  c.beginPath(); c.ellipse(146, -12, 68, 19, 0, 0, 7);       // the leaf plate on the floor
  c.fillStyle = '#070b16'; c.globalAlpha *= .9; c.fill();
  c.restore();
}

function mixHex(a, b, u) {
  const h = s => s[0] === '#' ? [parseInt(s.slice(1, 3), 16), parseInt(s.slice(3, 5), 16), parseInt(s.slice(5, 7), 16)]
    : s.slice(s.indexOf('(') + 1, s.indexOf(')')).split(',').map(Number);
  const x = h(a), y = h(b);
  return `rgb(${[0, 1, 2].map(i => lerp(x[i], y[i], u) | 0).join(',')})`;
}
