import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk, grain } from './common.js';
import { dark, glow, lamp } from './sc_temple.js';
import { jag } from './jag.js';
import { goddess } from './fig.js';
import { ribbon } from './steam.js';
import { caption } from './cap.js';

const cv = document.getElementById('c'); cv.width = W; cv.height = H;
const ctx = cv.getContext('2d');
export const DUR = 48.17; window.DUR = DUR;

// ── M1 · 0.00–6.27 · ONE continuous move: the sanctum → her kitchen → the lane.
// The whole moment lives in ONE world, 3000 px wide. The camera travels across it. There is
// no second scene to cut to, so no cut can exist. The steam is a single curve drawn across
// the entire world, which is what physically ties the two ends together.
const WORLD = 3000, WEND = 3600;   // fills past the world so no edge can show

// A brass diya: a shallow bowl, a lip, a wick over the rim and the flame sitting low in it.
// sc_temple's lamp() is a tall taper, which reads as a candle at this scale.
function diya(c, t, x, y, s, seed) {
  const f = .84 + Math.sin(t * 5.1 + seed * 2.3) * .10 + Math.sin(t * 11.7 + seed) * .04;
  c.save();
  const g = c.createRadialGradient(x, y - 26 * s, 3, x, y - 26 * s, 170 * s);
  g.addColorStop(0, `rgba(255,198,120,${.40 * f})`);
  g.addColorStop(.40, `rgba(255,158,74,${.15 * f})`);
  g.addColorStop(1, 'rgba(255,150,70,0)');
  c.fillStyle = g; c.beginPath(); c.arc(x, y - 26 * s, 170 * s, 0, 7); c.fill();
  c.fillStyle = '#6b4a1e';
  c.beginPath(); c.ellipse(x, y + 8 * s, 17 * s, 5 * s, 0, 0, 7); c.fill();       // the foot
  const bg = c.createLinearGradient(x - 30 * s, 0, x + 30 * s, 0);
  bg.addColorStop(0, '#5d3f16'); bg.addColorStop(.36, '#c08a3a');
  bg.addColorStop(.64, '#8a5f22'); bg.addColorStop(1, '#4a3011');
  c.fillStyle = bg;
  c.beginPath(); c.ellipse(x, y - 6 * s, 31 * s, 16 * s, 0, 0, Math.PI); c.fill(); // the bowl
  c.fillStyle = '#d3a04a'; c.beginPath(); c.ellipse(x, y - 6 * s, 31 * s, 8 * s, 0, 0, 7); c.fill();
  c.fillStyle = '#3a2208'; c.beginPath(); c.ellipse(x, y - 6 * s, 24 * s, 5 * s, 0, 0, 7); c.fill();
  c.fillStyle = '#9d7a36';
  c.beginPath(); c.ellipse(x - 23 * s, y - 9 * s, 8 * s, 3 * s, -.3, 0, 7); c.fill(); // the wick
  const fl = c.createRadialGradient(x - 23 * s, y - 25 * s, 1, x - 23 * s, y - 21 * s, 21 * s);
  fl.addColorStop(0, '#fffdf2'); fl.addColorStop(.28, '#ffe9a8');
  fl.addColorStop(.66, 'rgba(255,170,54,.78)'); fl.addColorStop(1, 'rgba(255,120,30,0)');
  c.fillStyle = fl; c.beginPath();
  c.ellipse(x - 23 * s, y - 23 * s, 10 * s * f, 20 * s * f, .05, 0, 7); c.fill();
  c.restore();
}

// the one curve of steam, in WORLD coordinates, from the bhoga plate to over her hearth
function spine(t) {
  const P = [];
  for (let i = 0; i < 80; i++) {
    const u = i / 79;
    // it climbs out of the sanctum, runs right along the top of the frame, then falls
    const x = lerp(890, 2290, ss(u));
    const arc = Math.sin(u * Math.PI) * 560;
    const y = lerp(1302, 1012, u) - arc;
    P.push([x + Math.sin(u * 6.1 + t * .8) * 26, y + Math.cos(u * 4.3 + t * .6) * 16]);
  }
  return P;
}

function world(c, t) {
  // ── the sanctum, world x 0…1080
  c.save(); c.translate(0, 0);
  dark(c, t, { cx: 540, cy: 1060, warm: 1.05 });
  c.restore();
  // the corridor that joins sanctum to house. It must have things in it: the camera spends
  // two seconds crossing it, and an empty wall for two seconds is a dead film.
  const wg = c.createLinearGradient(980, 0, WEND, 0);
  wg.addColorStop(0, '#090502');      // starts at the sanctum's own darkness, so the join
  wg.addColorStop(.10, '#140c05');    // is a gradient, never an edge the pan can sweep past
  wg.addColorStop(.34, '#2b1a09'); wg.addColorStop(.70, '#452a10');
  wg.addColorStop(1, '#5c3917');
  c.fillStyle = wg; c.fillRect(980, 0, WEND - 980, H);
  // one floor across the WHOLE world so it never appears from nowhere. A temple floor is
  // lit only where a lamp reaches it; the rest falls to shadow, which also clears the caption.
  const fg = c.createLinearGradient(0, 1400, 0, 1880);
  fg.addColorStop(0, '#3a2110'); fg.addColorStop(.09, '#4a2814');
  fg.addColorStop(.26, '#2a1409');
  fg.addColorStop(.5, '#150a04'); fg.addColorStop(1, '#060301');
  c.fillStyle = fg; c.fillRect(0, 1400, WEND, H - 1400);
  const seam = c.createLinearGradient(0, 1310, 0, 1402);   // wall falls into floor
  seam.addColorStop(0, 'rgba(6,3,1,0)'); seam.addColorStop(1, 'rgba(6,3,1,.55)');
  c.fillStyle = seam; c.fillRect(0, 1310, WEND, 92);
  // A bandanwar: mango leaves hung point-down on a sagging cord, the thing that is actually
  // strung up for a festival. The scalloped wire that was here read as a washing line.
  c.save();
  for (let g = 0; g < 4; g++) {
    const x0 = 1140 + g * 290, x1 = x0 + 290, sag = 54;
    c.strokeStyle = 'rgba(122,92,46,.85)'; c.lineWidth = 3;
    c.beginPath(); c.moveTo(x0, 332);
    c.quadraticCurveTo((x0 + x1) / 2, 332 + sag * 2, x1, 332); c.stroke();
    for (let k = 1; k < 12; k++) {
      const u = k / 12, mx = x0 + (x1 - x0) * u;
      const my = 332 + sag * 2 * 2 * u * (1 - u);          // the cord's own curve
      const len = 30 + (k % 3) * 11, tilt = (u - .5) * .5;
      c.save(); c.translate(mx, my); c.rotate(tilt);
      const lg = c.createLinearGradient(0, 0, 0, len);
      lg.addColorStop(0, '#5f6b32'); lg.addColorStop(.55, '#3f4d20'); lg.addColorStop(1, '#2a3516');
      c.fillStyle = lg; c.beginPath();
      c.moveTo(0, 0); c.quadraticCurveTo(10, len * .5, 0, len);
      c.quadraticCurveTo(-10, len * .5, 0, 0); c.fill();
      c.strokeStyle = 'rgba(150,164,96,.4)'; c.lineWidth = 1;
      c.beginPath(); c.moveTo(0, 2); c.lineTo(0, len - 2); c.stroke();
      c.restore();
    }
  }
  c.restore();
  // pillars. Identical repeats read as a tiled background when the camera tracks past,
  // so each differs in height, width and tone - a rhythm, not a loop.
  const PJ = [0, 34, -22, 48, -12];
  for (let i = 0; i < 4; i++) {
    const px = 1230 + i * 290 + PJ[i];
    const pw = 40 + (i % 3) * 5, top = 408 + (i % 2) * 34;
    const warm = i % 2 ? '#7a5226' : '#6b4620';
    const pg = c.createLinearGradient(px - pw, 0, px + pw, 0);
    pg.addColorStop(0, '#2a1a0c'); pg.addColorStop(.40, warm); pg.addColorStop(1, '#201206');
    c.fillStyle = pg; c.fillRect(px - pw, top, pw * 2, 1400 - top);
    c.fillStyle = i % 2 ? '#8a5e2a' : '#7d5324';
    c.fillRect(px - pw - 15, top, pw * 2 + 30, 26);
    c.fillRect(px - pw - 11, 1360, pw * 2 + 22, 30);
    c.save(); c.globalAlpha = .32; c.strokeStyle = '#d8b472'; c.lineWidth = 2;
    c.beginPath(); c.moveTo(px - pw + 9, top + 40); c.lineTo(px - pw + 9, 1356);
    c.moveTo(px + pw - 9, top + 40); c.lineTo(px + pw - 9, 1356); c.stroke(); c.restore();
    if (i < 3) {                                              // a brass diya on a chain
      const lx = px + 145, ly = 648 + (i % 2) * 26;
      c.save(); c.strokeStyle = '#5e4220'; c.lineWidth = 3;
      c.beginPath(); c.moveTo(lx, 300); c.lineTo(lx, ly - 34); c.stroke();
      c.fillStyle = '#7d5a2a';
      c.beginPath(); c.ellipse(lx, ly - 30, 30, 13, 0, 0, Math.PI); c.fill();
      const wl = c.createRadialGradient(lx, ly - 20, 6, lx, ly - 20, 300);
      wl.addColorStop(0, 'rgba(255,186,104,.17)'); wl.addColorStop(1, 'rgba(255,186,104,0)');
      c.fillStyle = wl; c.fillRect(lx - 300, ly - 320, 600, 600);
      diya(c, t, lx, ly, .62, 10 + i); c.restore(); }
  }
  // the arch of the sanctum
  c.save();
  const ng = c.createLinearGradient(0, 380, 0, 1300);
  ng.addColorStop(0, 'rgba(96,62,30,.30)'); ng.addColorStop(1, 'rgba(34,20,10,.12)');
  c.fillStyle = ng;
  c.beginPath(); c.moveTo(214, 1300); c.lineTo(214, 700);
  c.quadraticCurveTo(214, 420, 540, 404); c.quadraticCurveTo(866, 420, 866, 700);
  c.lineTo(866, 1300); c.closePath(); c.fill();
  c.strokeStyle = 'rgba(214,166,94,.26)'; c.lineWidth = 7; c.stroke(); c.restore();
  glow(c, 540, 980, 340, .26, '255,182,98');    // light on him, not on the room
  glow(c, 890, 1340, 215, .30, '255,186,104');  // the one real source: the bhoga
  jag(c, 540, 880, .55, { a: 1, lit: 1, t });
  diya(c, t, 248, 1384, 1.2, 1);
  diya(c, t, 832, 1384, 1.2, 2);
  // the bhoga, set clear of his arms (they reach x 868) so the steam rises in open air
  c.save();
  const sh = c.createRadialGradient(890, 1378, 4, 890, 1378, 160);
  sh.addColorStop(0, 'rgba(255,184,100,.26)'); sh.addColorStop(1, 'rgba(255,184,100,0)');
  c.fillStyle = sh; c.fillRect(730, 1300, 320, 160);          // its light pooled on the floor
  c.fillStyle = '#2a2010'; c.beginPath(); c.ellipse(890, 1372, 118, 31, 0, 0, 7); c.fill();
  c.fillStyle = '#8c7634'; c.beginPath(); c.ellipse(890, 1362, 112, 28, 0, 0, 7); c.fill();
  c.fillStyle = '#a89046'; c.beginPath(); c.ellipse(890, 1358, 96, 22, 0, 0, 7); c.fill();
  c.fillStyle = '#efd484';                                    // ghia khechudi, a real heap
  c.beginPath(); c.ellipse(882, 1344, 62, 34, 0, Math.PI, 0); c.fill();
  c.fillStyle = '#e2c168'; c.beginPath(); c.ellipse(882, 1346, 62, 15, 0, 0, 7); c.fill();
  c.save(); c.globalAlpha = .5; c.fillStyle = '#fff2c4';      // ghee catching the lamplight
  c.beginPath(); c.ellipse(864, 1326, 20, 8, -.4, 0, 7); c.fill(); c.restore();
  c.fillStyle = '#c98f3e';                                    // pitha, stacked
  c.beginPath(); c.ellipse(952, 1348, 30, 12, -.08, 0, 7); c.fill();
  c.fillStyle = '#d79c48';
  c.beginPath(); c.ellipse(956, 1336, 28, 11, -.12, 0, 7); c.fill();
  c.fillStyle = '#b8762c'; c.beginPath(); c.arc(816, 1340, 17, 0, 7); c.fill();   // a muan
  c.fillStyle = '#a2651f'; c.beginPath(); c.arc(822, 1322, 13, 0, 7); c.fill();
  c.fillStyle = '#2f5a24';                                    // tulsi on top, as it must be
  c.beginPath(); c.ellipse(882, 1318, 9, 5, .5, 0, 7); c.fill();
  c.restore();
  // ── her kitchen, past the last pillar, and the open door she is already through
  c.save();
  const KX = 2320, FL = 1400;
  const dying = 1 - ss(seg(t, 2.1, 5.4)) * .72;
  // the chulha: a clay horseshoe open at the front, not a box
  c.fillStyle = '#3a1d0c';
  c.beginPath(); c.moveTo(KX - 128, FL); c.lineTo(KX - 112, 1200);
  c.quadraticCurveTo(KX, 1172, KX + 112, 1200); c.lineTo(KX + 128, FL); c.closePath(); c.fill();
  c.fillStyle = '#51281199'; c.fillStyle = '#512811';
  c.beginPath(); c.moveTo(KX - 112, FL); c.lineTo(KX - 98, 1210);
  c.quadraticCurveTo(KX, 1186, KX + 98, 1210); c.lineTo(KX + 112, FL); c.closePath(); c.fill();
  c.fillStyle = '#0d0501';                                   // its mouth
  c.beginPath(); c.ellipse(KX, FL - 12, 56, 50, 0, Math.PI, 0); c.fill();
  if (dying > .04) {
    const eg = c.createRadialGradient(KX, FL - 26, 2, KX, FL - 26, 150);
    eg.addColorStop(0, `rgba(255,222,156,${dying})`);
    eg.addColorStop(.34, `rgba(255,138,40,${.72 * dying})`);
    eg.addColorStop(1, 'rgba(120,36,8,0)');
    c.fillStyle = eg; c.fillRect(KX - 160, FL - 180, 320, 190);
    c.fillStyle = `rgba(214,70,16,${.7 * dying})`;            // the last embers in the ash
    for (let k = 0; k < 5; k++) {
      c.beginPath(); c.ellipse(KX - 34 + k * 17, FL - 20 + (k % 2) * 6, 9, 5, 0, 0, 7); c.fill(); }
  }
  // her pot, sitting IN the hearth mouth, not floating over it
  const pg2 = c.createLinearGradient(KX - 64, 0, KX + 64, 0);
  pg2.addColorStop(0, '#2e2414'); pg2.addColorStop(.42, '#6e5a30'); pg2.addColorStop(1, '#241a0c');
  c.fillStyle = pg2;
  c.beginPath(); c.moveTo(KX - 44, 1198);
  c.bezierCurveTo(KX - 76, 1230, KX - 70, 1288, KX, 1292);
  c.bezierCurveTo(KX + 70, 1288, KX + 76, 1230, KX + 44, 1198); c.closePath(); c.fill();
  c.fillStyle = '#80693a';
  c.beginPath(); c.ellipse(KX, 1196, 48, 12, 0, 0, 7); c.fill();
  c.fillStyle = '#1a1208'; c.beginPath(); c.ellipse(KX, 1194, 38, 8, 0, 0, 7); c.fill();
  c.restore();

  // The open door. It is the carrier out of this moment: the camera keeps pushing into it
  // until its light is the whole frame, and the next ground arrives as that light.
  const DX = 2560, DY = 300, DW = 420, DH = 1100;
  c.save();
  const dg = c.createLinearGradient(DX, DY, DX, DY + DH);
  dg.addColorStop(0, '#bcd0dc'); dg.addColorStop(.34, '#f1dfae');
  dg.addColorStop(.72, '#e2c184'); dg.addColorStop(1, '#b08440');
  c.fillStyle = dg; c.fillRect(DX, DY, DW, DH);
  c.save(); c.beginPath(); c.rect(DX, DY, DW, DH); c.clip();
  c.fillStyle = 'rgba(150,108,54,.30)';                      // the lane's far wall
  c.fillRect(DX, DY + DH * .52, DW, DH);
  // She is not drawn here either. The door stands open on the lane and her shadow is still
  // across the threshold - she has just stepped out of frame. A figure I keep failing is
  // worse than the empty doorway, and the empty doorway is the stronger image anyway.
  c.save(); c.globalAlpha = .30; c.fillStyle = '#4a3418';
  c.beginPath(); c.moveTo(DX + DW * .30, DY + DH);
  c.bezierCurveTo(DX + DW * .40, DY + DH * .70, DX + DW * .52, DY + DH * .62,
                  DX + DW * .58, DY + DH * .50);
  c.bezierCurveTo(DX + DW * .70, DY + DH * .60, DX + DW * .76, DY + DH * .80,
                  DX + DW * .80, DY + DH);
  c.closePath(); c.fill(); c.restore();
  c.restore();
  c.strokeStyle = '#d8c69e'; c.lineWidth = 22; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(DX - 11, DY + DH); c.lineTo(DX - 11, DY - 11);
  c.lineTo(DX + DW + 11, DY - 11); c.lineTo(DX + DW + 11, DY + DH); c.stroke();
  const spill = c.createRadialGradient(DX + 20, DY + DH * .62, 20, DX + 20, DY + DH * .62, 620);
  spill.addColorStop(0, 'rgba(242,214,154,.20)'); spill.addColorStop(.5, 'rgba(242,214,154,.07)');
  spill.addColorStop(1, 'rgba(242,214,154,0)');
  c.fillStyle = spill; c.beginPath(); c.arc(DX + 20, DY + DH * .62, 620, 0, 7); c.fill();
  c.restore();
}

function m1(c, t) {
  // the camera: one unbroken travel from the sanctum to the lane
  const u = eio(seg(t, .9, 6.1));
  const camX = lerp(540, 2630, u), camY = lerp(1000, 1010, u), z = lerp(1, .96, u);
  c.save();
  c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-camX, -camY);
  world(c, t);
  ribbon(c, spine(t), { a: .3, w: 34, t, strands: 11, taper: .55, swell: 2.2, col: '255,240,212' });
  c.restore();
  // the caption changes with the phrase; the PICTURE never does
  const L = 'night';
  caption(c, ['From today — for Mahaprabhu.'], L, ss(seg(t, .3, .9)) * (1 - ss(seg(t, 1.8, 2.2))));
  caption(c, ['Ma Lakshmi will not cook.'], L, ss(seg(t, 2.25, 2.7)) * (1 - ss(seg(t, 3.7, 4.0))));
  caption(c, ['She is going to her father’s house.'], L, ss(seg(t, 4.05, 4.5)) * (1 - ss(seg(t, 6.0, 6.27))));
}

const BEAT = [[0, m1]];
window.render = t => {
  ctx.setTransform(1,0,0,1,0,0); ctx.globalAlpha = 1; ctx.filter = 'none';
  ctx.fillStyle = '#060402'; ctx.fillRect(0, 0, W, H);
  let f = BEAT[0][1]; for (const [a, fn] of BEAT) if (t >= a) f = fn;
  try { f(ctx, t); } catch (e) { console.error('R ' + e.stack); throw e; }
  grain(ctx, t, .035);
};
(async () => { for (const f of ['italic 500 46px "CormorantG"']) await document.fonts.load(f, 'x');
  window.render(0); window.READY = true; })();
