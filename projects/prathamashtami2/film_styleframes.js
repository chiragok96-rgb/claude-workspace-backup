import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import * as S3 from './s3d.js';
import * as SIL from './sil.js';
import * as B from './body.js';
import { sunsetWalk, applique } from './sc2d.js';
const Q = new URLSearchParams(location.search), cv = document.getElementById('c'); cv.width = W; cv.height = H; const ctx = cv.getContext('2d');
window.DUR = 70.7;
function beams(c, t, a = 1) {   // the window's light in the air, and dust in it
  c.save(); c.globalCompositeOperation = 'screen';
  for (let k = 0; k < 3; k++) { const g = c.createLinearGradient(-200 + k * 90, 0, 700 + k * 120, 1500); g.addColorStop(0, `rgba(255,214,150,${.16 * a})`); g.addColorStop(1, 'rgba(255,200,130,0)'); c.fillStyle = g; c.beginPath(); c.moveTo(-300 + k * 140, -100); c.lineTo(-120 + k * 170, -100); c.lineTo(820 + k * 120, 1500); c.lineTo(560 + k * 100, 1500); c.closePath(); c.fill(); }
  for (let i = 0; i < 90; i++) { const u = (hh(i * 3.1) + t * .01 * (1 + hh(i))) % 1, y = u * 1500, x = -200 + y * .62 + hh(i * 1.7) * 420 + Math.sin(t * .7 + i) * 12; c.fillStyle = `rgba(255,236,196,${a * (.1 + .35 * hh(i * 7))})`; c.beginPath(); c.arc(x, y, 1 + 1.8 * hh(i * 9), 0, 7); c.fill(); }
  c.restore();
}
function sf1(c, t) {
  const im = S3.render({ tilt: +(Q.get('tilt') || .22), gifts: { weight: 1, dress: 1, basket: 1, enduri: 1 }, t });
  c.fillStyle = '#120a05'; c.fillRect(0, 0, W, H); c.drawImage(im, 0, 0); beams(c, t);
  const vg = c.createRadialGradient(540, 820, 300, 540, 900, 1250); vg.addColorStop(0, 'rgba(8,4,2,0)'); vg.addColorStop(1, 'rgba(8,4,2,.7)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
function silTest(c, t) { c.fillStyle = '#f2d8a8'; c.fillRect(0, 0, W, H); c.fillStyle = '#1a0e08'; c.strokeStyle = '#1a0e08';
  const at = (x, y, s, fn) => { c.save(); c.translate(x, y); c.scale(s, s); fn(); c.restore(); };
  at(330, 900, .66, () => { B.person(c, 'man', B.walk(.8)); B.pole(c, { x: 30, y: -880 }); });
  at(820, 900, .66, () => B.person(c, 'aai', { lean: .12, bow: .3, legs: [[.02, 0], [-.02, 0]], arms: [[1.0, .5], [.1, .2]] }));
  at(160, 1820, .8, () => B.person(c, 'boy', { bow: -.1, legs: [[.03, 0], [-.03, 0]], arms: [[.05, .1], [-.05, .1]] }));
  at(420, 1820, .8, () => B.person(c, 'girl', { bow: -.25, legs: [[.03, 0], [-.03, 0]], arms: [[.4, 1.0], [.3, 1.1]] }));
  at(800, 1820, .8, () => B.person(c, 'woman', { bow: -.05, legs: [[.02, 0], [-.02, 0]], arms: [[.1, .2], [-.05, .2]] })); }
function sf2(c, t) {   // night: Aai's story; the diya on the floor throws their shadows up the wall
  const im = S3.render({ tilt: .0, gifts: {}, keyI: .04, win: 0, sib: { elder: [.12, .3, .75, .75], younger: null, aai: [-.16, .34, .7, .82] }, diya: { x: .02, y: 0, z: 1.35, i: 7 }, cam: { y: .9, z: 4.0 }, t });
  c.fillStyle = '#070302'; c.fillRect(0, 0, W, H); c.drawImage(im, 0, 0);
  const vg = c.createRadialGradient(540, 1100, 200, 540, 900, 1250); vg.addColorStop(0, 'rgba(6,3,1,0)'); vg.addColorStop(1, 'rgba(6,3,1,.8)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
window.render = t0 => { const t = t0; ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  try { const sf = Q.get('sf') || '1'; if (sf === '1') sf1(ctx, t); else if (sf === 'sil') silTest(ctx, t); else if (sf === '2') sf2(ctx, t); else if (sf === '3') sunsetWalk(ctx, t, { sari: 1, books: 1, kite: 0, dusk: .2 }); else if (sf === '4') applique(ctx, t, { march: .6 }); } catch (e) { console.error('RENDER ' + e.stack); throw e; } };
(async () => { for (const f of ['italic 600 56px "CormorantG"', '600 50px "CormorantG"', '700 52px "OdiaSans"']) await document.fonts.load(f, f.includes('Odia') ? 'ପ୍ରଥମାଷ୍ଟମୀ' : 'Ab');
  if (Q.get('t')) window.render(+Q.get('t')); window.READY = true; })();
