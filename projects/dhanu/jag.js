// ── Mahaprabhu.
// Built as ONE silhouette, not five shapes. Every path that makes the body goes into a mask
// buffer first; the paint is composited through that mask. Nothing meets anything on the
// canvas, so no join, no seam, no construction line can exist. Features (eyes, chita, mouth,
// crown, garland) are laid on top, where they belong.
// He is daru — neem wood, painted, lit from the lamps at his feet. Arms end in stumps.
import { W, H, clamp, lerp, hh, mk, bez } from './common.js';
import { gold } from './gold.js';

const RED = '#b0211a', CREAM = '#f8f2df';

// ── the silhouette: head, torso, two arms, all filled source-over into one alpha
function silhouette(gx, s) {
  const P = (f) => { gx.beginPath(); f(); gx.closePath(); gx.fill(); };

  // The torso. It was as tall and as wide as the head, which made the whole figure read as
  // two stacked rectangles. The daru's body is NARROWER than the head and shorter: it draws
  // in below the shoulders and flares again at the seat.
  P(() => {
    gx.moveTo(-300 * s, 120 * s);
    gx.bezierCurveTo(-286 * s, 240 * s, -262 * s, 300 * s, -258 * s, 360 * s);
    gx.bezierCurveTo(-254 * s, 450 * s, -278 * s, 520 * s, -296 * s, 566 * s);
    gx.lineTo(296 * s, 566 * s);
    gx.bezierCurveTo(278 * s, 520 * s, 254 * s, 450 * s, 258 * s, 360 * s);
    gx.bezierCurveTo(262 * s, 300 * s, 286 * s, 240 * s, 300 * s, 120 * s);
  });

  // The arms. They were two blunt horizontal bars standing off the body. A daru's arms rise
  // from the shoulder, lift as they go out, and are thick where they leave the body so the
  // silhouette stays ONE mass instead of a trunk with sticks attached.
  for (const d of [-1, 1]) P(() => {
    const o = d * 1;
    gx.moveTo(o * 250 * s, 196 * s);
    gx.bezierCurveTo(o * 352 * s, 168 * s, o * 452 * s, 140 * s, o * 528 * s, 112 * s);
    gx.bezierCurveTo(o * 572 * s, 96 * s, o * 600 * s, 150 * s, o * 586 * s, 186 * s);
    gx.bezierCurveTo(o * 576 * s, 214 * s, o * 540 * s, 222 * s, o * 512 * s, 220 * s);
    gx.bezierCurveTo(o * 430 * s, 238 * s, o * 340 * s, 268 * s, o * 254 * s, 300 * s);
  });

  // the head: wide, almost square, domed. No neck — the daru has none.
  P(() => {
    gx.moveTo(-300 * s, 210 * s);
    gx.lineTo(-300 * s, -190 * s);
    gx.bezierCurveTo(-300 * s, -300 * s, -212 * s, -348 * s, 0, -348 * s);
    gx.bezierCurveTo(212 * s, -348 * s, 300 * s, -300 * s, 300 * s, -190 * s);
    gx.lineTo(300 * s, 210 * s);
  });
}

// ── a marigold: a ring of petal lobes, then a crowded centre. Each one reads on its own.
function bloom(c, x, y, r, warm, seedn) {
  const n = 9, rot = hh(seedn) * 6.28;
  for (let i = 0; i < n; i++) {
    const a = rot + i / n * 6.28, rr = r * (.86 + .22 * hh(seedn + i));
    const g = c.createRadialGradient(x + Math.cos(a) * rr * .5, y + Math.sin(a) * rr * .5, r * .08,
      x + Math.cos(a) * rr * .55, y + Math.sin(a) * rr * .55, rr * .72);
    g.addColorStop(0, warm[0]); g.addColorStop(1, warm[1]);
    c.fillStyle = g;
    c.beginPath(); c.ellipse(x + Math.cos(a) * rr * .52, y + Math.sin(a) * rr * .52,
      rr * .52, rr * .40, a, 0, 7); c.fill();
  }
  const gc = c.createRadialGradient(x - r * .16, y - r * .2, r * .05, x, y, r * .62);
  gc.addColorStop(0, '#fff6d4'); gc.addColorStop(.6, warm[0]); gc.addColorStop(1, warm[1]);
  c.fillStyle = gc; c.beginPath(); c.arc(x, y, r * .56, 0, 7); c.fill();
  c.globalAlpha *= .5; c.strokeStyle = 'rgba(126,62,6,.8)'; c.lineWidth = Math.max(1, r * .05);
  c.beginPath(); c.arc(x, y, r * .56, 0, 7); c.stroke(); c.globalAlpha /= .5;
}

// the crown mounds above him — three staggered ranks, spaced so each flower is its own thing
function crown(c, x, y, s, a) {
  if (a <= .01) return;
  const W1 = [['#f6b52a', '#8f4a06'], ['#f2d774', '#a66a0d'], ['#fbe6bb', '#b07c2a'],
              ['#ef8f16', '#7a3a04'], ['#f8cf58', '#99560a']];
  c.save(); c.globalAlpha *= a;
  const ranks = [{ n: 7, ry: -352, rr: 42, sp: 86, lift: 46 },
                 { n: 8, ry: -408, rr: 37, sp: 78, lift: 62 },
                 { n: 6, ry: -462, rr: 31, sp: 74, lift: 54 }];
  ranks.forEach((rk, ri) => {
    for (let i = 0; i < rk.n; i++) {
      const u = rk.n === 1 ? .5 : i / (rk.n - 1), k = (u - .5) * 2;
      const bx = x + k * rk.sp * (rk.n - 1) / 2 * s;
      const by = y + (rk.ry - rk.lift * (1 - k * k)) * s;
      bloom(c, bx, by, rk.rr * s * (.9 + .2 * hh(ri * 7 + i)), W1[(i + ri * 3) % 5], ri * 31 + i * 5);
    }
  });
  c.restore();
}

// ── the garland: three strands of tulasi and marigold, hung off the shoulders
function garland(c, x, y, s, a) {
  c.save(); c.globalAlpha *= a;
  for (let st = 0; st < 3; st++) {
    const dip = (212 + st * 54) * s, sx = (258 - st * 12) * s, sy = (196 + st * 10) * s;
    const n = 34 + st * 4;
    for (let i = 0; i <= n; i++) {
      const u = i / n, px = x + lerp(-sx, sx, u);
      const py = y + sy + Math.sin(u * Math.PI) * dip;
      const r = (12 - st * 1.4) * s * (.82 + .3 * hh(st * 19 + i));
      const leaf = (i + st) % 4 === 3;
      const g = c.createRadialGradient(px - r * .3, py - r * .35, r * .1, px, py, r);
      if (leaf) { g.addColorStop(0, '#5f7a35'); g.addColorStop(1, '#27371a'); }
      else { g.addColorStop(0, '#ffe39a'); g.addColorStop(.5, '#e8a327'); g.addColorStop(1, '#8c4e07'); }
      c.fillStyle = g; c.beginPath(); c.arc(px, py, r, 0, 7); c.fill();
    }
  }
  c.restore();
}

export function jag(c, x, y, s, o = {}) {
  const a = o.a == null ? 1 : o.a, lit = o.lit == null ? 1 : o.lit, t = o.t || 0;
  if (a <= .005) return;

  // ─ 1. the mask. One buffer, the union of everything that is body.
  const BW = Math.ceil(1500 * s), BH = Math.ceil(1400 * s), CX = BW / 2, CY = BH * .52;
  const mask = mk(BW, BH), mx = mask.getContext('2d');
  mx.translate(CX, CY); mx.fillStyle = '#000'; silhouette(mx, s);

  // ─ 2. the paint. Full-bleed, then cut to the mask — so interior edges simply do not exist.
  const pnt = mk(BW, BH), px = pnt.getContext('2d');
  px.save(); px.translate(CX, CY);
  const bg = px.createLinearGradient(0, -420 * s, 0, 660 * s);        // lamplight comes from below
  bg.addColorStop(0, '#1a1016'); bg.addColorStop(.42, '#2e1f26');
  bg.addColorStop(.78, '#4a2d2a'); bg.addColorStop(1, '#6b4030');
  px.fillStyle = bg; px.fillRect(-CX, -CY, BW, BH);
  const rim = px.createRadialGradient(0, 120 * s, 60 * s, 0, 120 * s, 820 * s);
  rim.addColorStop(0, 'rgba(255,170,80,0)'); rim.addColorStop(.72, 'rgba(255,150,60,0)');
  rim.addColorStop(1, 'rgba(255,186,104,.30)');
  px.fillStyle = rim; px.fillRect(-CX, -CY, BW, BH);
  px.globalAlpha = .13; px.strokeStyle = '#000'; px.lineWidth = 1.5 * s;   // the grain of the wood
  for (let i = -16; i < 34; i++) {
    px.beginPath();
    for (let k = 0; k <= 10; k++) {
      const yy = -460 * s + i * 34 * s + Math.sin(k * .7 + i) * 7 * s, xx = -CX + k / 10 * BW;
      k ? px.lineTo(xx, yy) : px.moveTo(xx, yy);
    }
    px.stroke();
  }
  px.globalAlpha = .22;                                                  // the pata at the hem
  const hem = px.createLinearGradient(0, 520 * s, 0, 640 * s);
  hem.addColorStop(0, 'rgba(214,160,62,0)'); hem.addColorStop(1, 'rgba(232,186,96,.85)');
  px.fillStyle = hem; px.fillRect(-CX, 520 * s, BW, 130 * s);
  px.restore();
  px.globalCompositeOperation = 'destination-in'; px.drawImage(mask, 0, 0);

  c.save(); c.globalAlpha *= a;

  // ─ 3. a rim of lamplight all round the union — the only outline in the picture
  { const r2 = mk(BW, BH), rx = r2.getContext('2d');
    rx.fillStyle = 'rgba(255,196,118,1)';
    for (let k = 0; k < 20; k++) { const an = k / 20 * 6.283, d = 5 * s;
      rx.save(); rx.translate(Math.cos(an) * d, Math.sin(an) * d); rx.drawImage(mask, 0, 0); rx.restore(); }
    rx.globalCompositeOperation = 'destination-out'; rx.drawImage(mask, 0, 0);
    c.save(); c.globalAlpha *= .5 * lit; c.drawImage(r2, x - CX, y - CY); c.restore(); }

  c.drawImage(pnt, x - CX, y - CY);

  // ─ 4. crown, above and behind the band
  crown(c, x, y, s, lit);

  // ─ 5. the mukuta band
  { const b = new Path2D();
    b.moveTo(x - 300 * s, y - 236 * s);
    b.bezierCurveTo(x - 120 * s, y - 262 * s, x + 120 * s, y - 262 * s, x + 300 * s, y - 236 * s);
    b.lineTo(x + 298 * s, y - 302 * s);
    b.bezierCurveTo(x + 150 * s, y - 342 * s, x - 150 * s, y - 342 * s, x - 298 * s, y - 302 * s);
    b.closePath();
    gold(c, b, { a: lit, box: [x - 300 * s, y - 342 * s, x + 300 * s, y - 226 * s] });
    c.save(); c.globalAlpha *= lit * .8;                       // bosses hammered along the fillet
    for (let i = 0; i < 11; i++) { const u = i / 10, bx = x + lerp(-262, 262, u) * s;
      const by = y + lerp(-252, -288, Math.sin(u * Math.PI) * .5 + .3) * s;
      const bg2 = c.createRadialGradient(bx - 3 * s, by - 3 * s, 1, bx, by, 11 * s);
      bg2.addColorStop(0, '#fff2cd'); bg2.addColorStop(.6, '#d2a03c'); bg2.addColorStop(1, '#7a5214');
      c.fillStyle = bg2; c.beginPath(); c.arc(bx, by, 10 * s, 0, 7); c.fill(); }
    c.restore(); }

  // ─ 6. the chita — the white mark, hand-painted, not a vector triangle
  c.save(); c.globalAlpha *= lit;
  const ch = c.createLinearGradient(x, y - 192 * s, x, y - 62 * s);
  ch.addColorStop(0, '#fffdf4'); ch.addColorStop(1, '#ded0ab');
  c.fillStyle = ch; c.beginPath();
  c.moveTo(x, y - 192 * s);
  c.bezierCurveTo(x + 14 * s, y - 140 * s, x + 21 * s, y - 92 * s, x + 17 * s, y - 62 * s);
  c.bezierCurveTo(x + 6 * s, y - 52 * s, x - 6 * s, y - 52 * s, x - 17 * s, y - 62 * s);
  c.bezierCurveTo(x - 21 * s, y - 92 * s, x - 14 * s, y - 140 * s, x, y - 192 * s);
  c.fill(); c.restore();

  // ─ 7. the eyes. Round as the sun, and they hold light.
  const ey = y - 4 * s, ex = 148 * s, er = (o.eye == null ? 1 : o.eye) * 96 * s;
  if (er > 1) for (const d of [-1, 1]) {
    const cx2 = x + d * ex;
    const gl = c.createRadialGradient(cx2, ey, er * .5, cx2, ey, er * 2.4);   // the glow
    gl.addColorStop(0, `rgba(255,214,140,${.30 * lit})`); gl.addColorStop(1, 'rgba(255,190,110,0)');
    c.fillStyle = gl; c.beginPath(); c.arc(cx2, ey, er * 2.4, 0, 7); c.fill();
    const w = c.createRadialGradient(cx2 - er * .2, ey - er * .25, er * .1, cx2, ey, er);
    w.addColorStop(0, '#fffaec'); w.addColorStop(1, '#e8dcbd');
    c.fillStyle = w; c.beginPath(); c.arc(cx2, ey, er, 0, 7); c.fill();
    c.strokeStyle = RED; c.lineWidth = er * .20;
    c.beginPath(); c.arc(cx2, ey, er * .92, 0, 7); c.stroke();
    const pu = c.createRadialGradient(cx2 - er * .12, ey - er * .14, er * .04, cx2, ey, er * .56);
    pu.addColorStop(0, '#30231c'); pu.addColorStop(1, '#0b0705');
    c.fillStyle = pu; c.beginPath(); c.arc(cx2, ey, er * .56, 0, 7); c.fill();
    c.fillStyle = 'rgba(255,241,206,.9)';
    c.beginPath(); c.arc(cx2 - er * .18, ey - er * .20, er * .12, 0, 7); c.fill();
  }

  // ─ 8. the mouth — the faintest lift at the corners. He is pleased; he is not grinning.
  c.save(); c.globalAlpha *= lit;
  c.fillStyle = RED; c.beginPath();
  c.moveTo(x - 128 * s, y + 150 * s);
  c.bezierCurveTo(x - 50 * s, y + 176 * s, x + 50 * s, y + 176 * s, x + 128 * s, y + 150 * s);
  c.bezierCurveTo(x + 50 * s, y + 206 * s, x - 50 * s, y + 206 * s, x - 128 * s, y + 150 * s);
  c.fill(); c.restore();

  garland(c, x, y, s, lit);

  // ─ 9. the pitambara. The lower body was bare wood, which is what made it read as a flat
  // rectangle. He is draped: silk across the seat, a gold border, folds that catch the lamp.
  c.save(); c.globalAlpha *= lit;
  const silk = c.createLinearGradient(x - 300 * s, 0, x + 300 * s, 0);
  silk.addColorStop(0, '#6d1c16'); silk.addColorStop(.34, '#c8352a');
  silk.addColorStop(.62, '#9e2419'); silk.addColorStop(1, '#5e1710');
  c.fillStyle = silk; c.beginPath();
  c.moveTo(x - 272 * s, y + 352 * s);
  c.bezierCurveTo(x - 120 * s, y + 386 * s, x + 120 * s, y + 386 * s, x + 272 * s, y + 352 * s);
  c.lineTo(x + 296 * s, y + 566 * s); c.lineTo(x - 296 * s, y + 566 * s);
  c.closePath(); c.fill();
  c.save(); c.clip();                                   // folds, clipped INTO the silk
  c.strokeStyle = 'rgba(40,8,4,.34)'; c.lineWidth = 3 * s;
  for (let k = -4; k <= 4; k++) {
    c.beginPath(); c.moveTo(x + k * 62 * s, y + 366 * s);
    c.quadraticCurveTo(x + k * 66 * s, y + 470 * s, x + k * 74 * s, y + 570 * s); c.stroke(); }
  c.restore();
  const bord = c.createLinearGradient(0, y + 500 * s, 0, y + 566 * s);
  bord.addColorStop(0, '#f0d78e'); bord.addColorStop(.5, '#c9a243'); bord.addColorStop(1, '#8a6a1e');
  c.fillStyle = bord; c.fillRect(x - 296 * s, y + 506 * s, 592 * s, 60 * s);
  c.fillStyle = 'rgba(60,34,4,.45)';
  for (let k = -7; k <= 7; k++) {
    c.beginPath(); c.arc(x + k * 38 * s, y + 536 * s, 7 * s, 0, 7); c.fill(); }
  c.restore();

  // ─ 10. the simhasana he sits on, so the body ends ON something
  c.save(); c.globalAlpha *= lit;
  const ped = c.createLinearGradient(0, y + 566 * s, 0, y + 700 * s);
  ped.addColorStop(0, '#5f4418'); ped.addColorStop(.42, '#8d6726'); ped.addColorStop(1, '#3a2910');
  c.fillStyle = ped; c.fillRect(x - 340 * s, y + 566 * s, 680 * s, 56 * s);
  c.fillStyle = '#9d7430'; c.fillRect(x - 372 * s, y + 566 * s, 744 * s, 18 * s);
  c.fillStyle = '#563c14'; c.fillRect(x - 318 * s, y + 622 * s, 636 * s, 44 * s);
  c.strokeStyle = 'rgba(226,190,120,.4)'; c.lineWidth = 2.5 * s;
  for (let k = -3; k <= 3; k++) {
    c.beginPath(); c.moveTo(x + k * 92 * s, y + 622 * s);
    c.lineTo(x + k * 92 * s, y + 666 * s); c.stroke(); }
  c.restore();
  c.restore();
}
