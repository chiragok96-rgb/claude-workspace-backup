// PRATHAMASHTAMI v4 — "the bhara". VO 70.6 s, loops. Paper-cut doorway → stained glass → watercolour house → notebook → night city → doorway → golden hour.
// One object leads each handoff: pole → eye → eye → bearer's pole → pole on its pegs → ridge beam → sari → notebook cover → page → plane → home's window → doorway → brass weight → sun → pole.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import * as V3 from './sc_v3.js';
import { loadHouse, sceneH } from './sc_house.js';
import { sceneN, tearPage, sceneC2, planePath, drawPlane, sceneK, sunDisc, sceneF } from './sc_rest.js';
import { CAPS } from './caps.js';
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d'); V3.bindCtx(ctx);
const Q = new URLSearchParams(location.search), DUR = 70.7, FROM = +(Q.get('from') || 0); window.DUR = (+(Q.get('to') || DUR)) - FROM;
function vignette(c, a = .55) { const g = c.createRadialGradient(540, 820, 400, 540, 900, 1250); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(8,3,1,${a})`); c.fillStyle = g; c.fillRect(0, 0, W, H); }
const layer = (a, fn) => { if (a <= 0) return; ctx.save(); ctx.globalAlpha *= a; fn(); ctx.restore(); };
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
let GRAIN; function grain(c, t) {
  if (!GRAIN) { GRAIN = mk(512, 512); const g = GRAIN.getContext('2d'), d = g.createImageData(512, 512); for (let i = 0; i < d.data.length; i += 4) { const v = 128 + (hh(i * .25 + .5) - .5) * 120; d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); }
  const f = Math.floor(t * 30), ox = (f * 197) % 512, oy = (f * 311) % 512; c.save(); c.globalCompositeOperation = 'overlay'; c.globalAlpha = .06; c.fillStyle = c.createPattern(GRAIN, 'repeat'); c.translate(-ox, -oy); c.fillRect(ox, oy, W, H); c.restore();
}
window.render = t0 => {
  const t = t0 + FROM; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  try {
    ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
    if (t < 16.6) { V3.sceneA(ctx, t); vignette(ctx, .35); }
    if (t >= 16.42 && t < 21.7) layer(ss(seg(t, 16.42, 16.6)), () => V3.sceneB(ctx, t));
    if (t >= 21.1 && t < 36.7) layer(ss(seg(t, 21.12, 21.5)), () => sceneH(ctx, t));
    if (t >= 36.2 && t < 41.5) layer(ss(seg(t, 36.2, 36.6)), () => sceneN(ctx, t));
    if (t >= 39.95 && t < 41.2) tearPage(ctx, t);
    if (t >= 40.7 && t < 46.9) layer(ss(seg(t, 40.7, 41.2)), () => sceneC2(ctx, t));
    if (t >= 40.85 && t < 45.4) { const p = planePath(t); if (p) drawPlane(ctx, p.x, p.y, p.s, p.rot, p.a * ss(seg(t, 40.85, 41.05))); }
    if (t >= 46.4 && t < 60.6) layer(ss(seg(t, 46.4, 46.95)), () => sceneK(ctx, t));
    if (t >= 58.8) layer(ss(seg(t, 58.8, 60.0)), () => sceneF(ctx, t));
    if (t >= 58.5 && t < 60.7) sunDisc(ctx, t);
    if (t >= 70.2) layer(ss(seg(t, 70.2, 70.7)), () => { V3.sceneA(ctx, 0); vignette(ctx, .35); });
    const sh = ss(seg(t, 15.0, 15.4)) * (1 - ss(seg(t, 18.0, 18.5)));   // the eye push: the cheek and the glass eye's rim fall into soft shade under the caption
    if (sh > 0) { const g = ctx.createLinearGradient(0, 1080, 0, 1920); g.addColorStop(0, 'rgba(10,4,2,0)'); g.addColorStop(.35, `rgba(10,4,2,${.72 * sh})`); g.addColorStop(1, `rgba(10,4,2,${.85 * sh})`); ctx.fillStyle = g; ctx.fillRect(0, 1080, W, 840); }
    grain(ctx, t); captions(ctx, t);
  } catch (e) { console.error('RENDER ' + e.stack); throw e; }
};
(async () => {
  for (const f of ['italic 600 56px "CormorantG"', '600 50px "CormorantG"']) await document.fonts.load(f, 'Prathamashtami');
  await loadHouse();
  for (const tw of [0.6, 18.0, 25.0, 34.0, 38.5, 43.0, 50.0, 66.0]) window.render(tw);
  if (Q.get('t')) window.render(+Q.get('t'));
  window.READY = true;
})();
