// ── the storyboard driver. Integer t = beat index. No animation here: each t is the beat at
// the moment the line lands, drawn full-bleed, so the framing can be judged before anything moves.
import { W, H, grain } from './common.js';
import { initPatta } from './patta.js';
import { BEATS, STAGE } from './beats.js';
import { BASE1, BASE2 } from './kit.js';

const cv = document.getElementById('c');
cv.width = W; cv.height = H;
const ctx = cv.getContext('2d');

// ── the caption. It lives in the clean band at the bottom of the frame, clear of Instagram's
// own buttons, and nothing in the picture is allowed under it.
function capLine(c, ln, y) {
  const parts = ln.split('*');
  const fnt = j => j % 2 ? 'italic 600 56px "CormorantG"' : '600 50px "CormorantG"';
  c.letterSpacing = '0.4px';
  const ws = parts.map((p, j) => { c.font = fnt(j); return c.measureText(p).width; });
  let x = W / 2 - ws.reduce((m, n) => m + n, 0) / 2;
  parts.forEach((p, j) => {
    if (!p) return;
    c.font = fnt(j); c.fillStyle = j % 2 ? '#f0c672' : '#f6ecdc';
    c.shadowColor = 'rgba(8,3,2,.80)'; c.shadowBlur = 12; c.shadowOffsetY = 1.5;
    c.fillText(p, x, y); c.shadowBlur = 2; c.shadowOffsetY = 0; c.fillText(p, x, y);
    x += ws[j];
  });
}
function caption(c, lines, dark) {
  if (!lines || !lines.length) return;
  c.save(); c.textAlign = 'left'; c.textBaseline = 'alphabetic';
  if (dark) {                                   // on a pale picture the words need a floor
    const g = c.createLinearGradient(0, 1330, 0, 1560);
    g.addColorStop(0, 'rgba(26,16,8,0)'); g.addColorStop(1, 'rgba(26,16,8,.30)');
    c.fillStyle = g; c.fillRect(0, 1330, W, 230);
  }
  lines.forEach((ln, i) => capLine(c, ln, lines.length === 1 ? BASE1 : (i ? BASE1 : BASE2)));
  c.restore();
}

const img = src => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = src; });
(async () => {
  try { await document.fonts.load('600 50px "CormorantG"'); await document.fonts.ready; } catch (e) {}
  const pt = await img('assets/patta.png'); initPatta(pt);
  window.render = t0 => {
    const i = Math.round(t0);
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.filter = 'none';
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = '#0a0503'; ctx.fillRect(0, 0, W, H);
    try {
      const b = i >= 20 ? STAGE[i - 20] : BEATS[i];
      if (!b) { ctx.fillStyle = '#300'; ctx.fillRect(0, 0, W, H); return; }
      b.draw(ctx);
      grain(ctx, i, .04);
      caption(ctx, b.cap, b.pale);
    } catch (e) { console.error('BOARD ' + e.stack); throw e; }
  };
  window.READY = true;
})();
