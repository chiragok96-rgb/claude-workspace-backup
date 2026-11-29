// The last act: a macro strip that follows the eldest's hand (open, receiving) up his arm to the shoulder and along the bhara pole, where three words are inlaid in gold;
// the night courtyard, where the baskets turn to lamps; and the floor seen from above, where the light now holds both.
import { W, H, clamp, lerp, seg, ss, eo, eio, hh, mk } from './common.js';
import { dressFolded } from './sc_court.js';
const SK = '#a8694a';
function bokeh(c, t, camX, o = {}) {   // warm dark ground with out-of-focus lamps: the depth of field of a macro lens
  let g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#1a0e07'); g.addColorStop(.5, '#2c180b'); g.addColorStop(1, '#0e0804'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(10px)';
  for (let i = 0; i < 16; i++) { const x = ((hh(i * 3.7) * 2400 - camX * .25) % 1500 + 1500) % 1500 - 200, y = 200 + hh(i * 5.1) * 1300, r = 40 + 90 * hh(i * 7.3); const gg = c.createRadialGradient(x, y, 0, x, y, r); gg.addColorStop(0, `rgba(255,190,100,${.10 + .12 * hh(i)})`); gg.addColorStop(1, 'rgba(255,170,80,0)'); c.fillStyle = gg; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
  c.restore();
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(1000, 1100, 0, 1000, 1100, 1100); g.addColorStop(0, `rgba(255,170,80,${o.lamp ?? .32})`); g.addColorStop(1, 'rgba(255,140,50,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
}
function palmHand(c, x, y, s, rot = 0) {   // an open hand, palm up, fingers a little curled, lit from the lower right
  c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.4)'; c.save(); c.filter = 'blur(14px)'; c.translate(18, 26); c.beginPath(); c.ellipse(0, 40, 130, 190, 0, 0, 7); c.fill(); c.restore();
  const skin = (x0, y0, x1, y1) => { const g = c.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, '#7a4630'); g.addColorStop(.55, '#b87850'); g.addColorStop(1, '#d89c6c'); return g; };
  const finger = (fx, ang, L, w) => { c.save(); c.translate(fx, 0); c.rotate(ang); c.fillStyle = skin(-w, 0, w, -L); c.beginPath(); c.moveTo(-w / 2, 20); c.lineTo(-w / 2 + 2, -L + w / 2); c.arc(0, -L + w / 2, w / 2, Math.PI, 0); c.lineTo(w / 2 - 2, 20); c.closePath(); c.fill();
    c.strokeStyle = 'rgba(70,30,16,.4)'; c.lineWidth = 2; for (const k of [.35, .66]) { c.beginPath(); c.moveTo(-w / 2 + 6, -L * k); c.quadraticCurveTo(0, -L * k + 4, w / 2 - 6, -L * k); c.stroke(); } c.restore(); };
  finger(-60, -.1, 150, 38); finger(-20, -.03, 168, 40); finger(22, .05, 154, 38); finger(62, .13, 122, 34);
  c.fillStyle = skin(-90, 0, 90, 160); c.beginPath(); c.moveTo(-82, 10); c.quadraticCurveTo(-92, 120, -58, 176); c.lineTo(58, 176); c.quadraticCurveTo(96, 120, 84, 10); c.closePath(); c.fill();   // the palm
  c.save(); c.translate(-80, 100); c.rotate(-1.05); c.fillStyle = skin(-30, 0, 30, -80); c.beginPath(); c.moveTo(-24, 30); c.quadraticCurveTo(-30, -44, -22, -80); c.arc(0, -80, 22, Math.PI, 0); c.quadraticCurveTo(26, -40, 24, 30); c.closePath(); c.fill(); c.restore();   // the thumb
  c.strokeStyle = 'rgba(70,30,16,.45)'; c.lineWidth = 3; c.lineCap = 'round'; c.beginPath(); c.moveTo(-60, 70); c.quadraticCurveTo(-10, 112, 62, 70); c.stroke(); c.beginPath(); c.moveTo(-70, 118); c.quadraticCurveTo(-10, 150, 54, 108); c.stroke(); c.beginPath(); c.moveTo(-6, 30); c.quadraticCurveTo(-24, 80, 0, 150); c.stroke();   // the lines of the palm
  const rg = c.createRadialGradient(0, 80, 20, 0, 80, 140); rg.addColorStop(0, 'rgba(60,24,12,.32)'); rg.addColorStop(1, 'rgba(60,24,12,0)'); c.fillStyle = rg; c.fillRect(-120, -20, 240, 220);   // the hollow
  c.fillStyle = skin(-60, 160, 60, 300); c.beginPath(); c.moveTo(-58, 170); c.lineTo(58, 170); c.lineTo(66, 560); c.lineTo(-66, 560); c.closePath(); c.fill();   // the wrist and forearm
  
  c.restore();
}
function parcel(c, x, y, s, rot, a = 1) {   // one enduri pitha in its turmeric leaf, tied with thread
  if (a <= 0) return; c.save(); c.globalAlpha *= a; c.translate(x, y); c.rotate(rot); c.scale(s, s);
  c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(6, 16, 62, 12, 0, 0, 7); c.fill();
  let g = c.createLinearGradient(0, -22, 0, 22); g.addColorStop(0, '#c8c450'); g.addColorStop(1, '#7c8c2c'); c.fillStyle = g; c.beginPath(); c.moveTo(-56, 0); c.quadraticCurveTo(-32, -28, 0, -26); c.quadraticCurveTo(36, -28, 58, 0); c.quadraticCurveTo(36, 24, 0, 26); c.quadraticCurveTo(-32, 24, -56, 0); c.fill();
  c.strokeStyle = 'rgba(50,60,10,.5)'; c.lineWidth = 2; c.beginPath(); c.moveTo(-54, 0); c.quadraticCurveTo(0, -6, 56, 0); c.stroke(); for (let q = -3; q <= 3; q++) { c.beginPath(); c.moveTo(q * 14, -3); c.lineTo(q * 14 + 8, -19 + Math.abs(q) * 2); c.moveTo(q * 14, -3); c.lineTo(q * 14 + 8, 15 - Math.abs(q) * 2); c.stroke(); }
  c.strokeStyle = '#e8d8a0'; c.lineWidth = 2.8; c.beginPath(); c.moveTo(-12, -26); c.lineTo(-12, 26); c.stroke(); c.restore();
}
function steam(c, t, x, y, a) {
  if (a <= 0) return; c.save(); c.globalCompositeOperation = 'lighter'; c.filter = 'blur(8px)'; c.lineCap = 'round';
  for (let k = 0; k < 4; k++) { const ph = t * .9 + k * 1.9; c.strokeStyle = `rgba(255,238,200,${.12 * a})`; c.lineWidth = 30; c.beginPath(); for (let j = 0; j <= 14; j++) { const u = j / 14; const xx = x - 40 + k * 30 + Math.sin(u * 5 + ph) * (12 + 30 * u), yy = y - u * 360; j ? c.lineTo(xx, yy) : c.moveTo(xx, yy); } c.stroke(); }
  c.restore();
}
const WORDS = [['ଜନ୍ମ', 3500, 55.25], ['ଦାୟିତ୍ୱ', 4300, 56.57], ['ତ୍ୟାଗ', 5100, 57.88]];
export function macroStrip(c, t, camX, o = {}) {
  const X = wx => 540 + wx - camX; bokeh(c, t, camX, { lamp: o.lamp ?? .3 });
  const PY = 520;   // the pole's axis
  // the pole: bamboo, from the shoulder to far right; nodes, fibres, a bright streak, three inlaid words
  { const x0 = X(2900), x1 = X(6200); if (x1 > -50 && x0 < W + 50) { c.save(); c.beginPath(); c.rect(Math.max(0, x0), 0, W, H); c.clip();
      let g = c.createLinearGradient(0, PY - 105, 0, PY + 105); g.addColorStop(0, '#e4cc78'); g.addColorStop(.2, '#c8a444'); g.addColorStop(.62, '#98741e'); g.addColorStop(1, '#4a3208'); c.fillStyle = g; c.fillRect(x0, PY - 105, x1 - x0, 210);
      c.strokeStyle = 'rgba(60,38,8,.22)'; c.lineWidth = 1.6; for (let i = 0; i < 70; i++) { const y = PY - 100 + hh(i * 3.1) * 200; c.beginPath(); c.moveTo(x0, y); c.lineTo(x1, y + (hh(i) - .5) * 6); c.stroke(); }
      for (const nx of [3100, 3900, 4700, 5500, 6100]) { const sx = X(nx); g = c.createLinearGradient(sx - 30, 0, sx + 30, 0); g.addColorStop(0, 'rgba(60,34,6,0)'); g.addColorStop(.5, 'rgba(60,34,6,.62)'); g.addColorStop(1, 'rgba(60,34,6,0)'); c.fillStyle = g; c.fillRect(sx - 30, PY - 108, 60, 216); c.fillStyle = 'rgba(255,236,160,.28)'; c.fillRect(sx - 3, PY - 104, 4, 208); }
      c.fillStyle = 'rgba(255,248,210,.26)'; c.fillRect(x0, PY - 92, x1 - x0, 12);
      for (const [word, wx, tw] of WORDS) { const lit = ss(seg(t, tw - .12, tw + .3)), sx = X(wx); if (sx < -300 || sx > W + 300) continue;
        c.save(); c.translate(sx, PY + 6); c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '800 124px "OdiaSerif"';
        c.strokeStyle = 'rgba(30,14,2,.8)'; c.lineWidth = 7; c.strokeText(word, 0, 3);   // the cut of the chisel
        const gg = c.createLinearGradient(0, -60, 0, 60); gg.addColorStop(0, lit > .01 ? '#fff4c8' : '#6a4a14'); gg.addColorStop(.5, lit > .01 ? '#f6c85a' : '#4e340c'); gg.addColorStop(1, lit > .01 ? '#c58a24' : '#3a2606'); c.fillStyle = gg; c.fillText(word, 0, 0);
        if (lit > .01) { c.save(); c.globalCompositeOperation = 'lighter'; c.globalAlpha = lit; c.shadowColor = 'rgba(255,190,80,.95)'; c.shadowBlur = 46; c.fillStyle = 'rgba(255,210,110,.55)'; c.fillText(word, 0, 0); c.restore(); } c.restore(); }
      c.restore(); } }
  // the forearm (part of the hand, running right), the rolled cuff, the sleeve, the shoulder with a folded gamchha beneath the pole
  { const cx0 = X(1700); if (cx0 < W + 1400 && cx0 > -1800) {
      let g = c.createLinearGradient(0, 520, 0, 900); g.addColorStop(0, '#f8efdc'); g.addColorStop(.6, '#e6d8b8'); g.addColorStop(1, '#b8a47c');
      c.fillStyle = g; c.beginPath(); c.moveTo(cx0 - 20, 640); c.bezierCurveTo(cx0 - 30, 590, cx0 + 20, 560, cx0 + 90, 556); c.bezierCurveTo(cx0 + 400, 520, cx0 + 700, 470, cx0 + 1000, 470); c.lineTo(cx0 + 1350, 480); c.bezierCurveTo(cx0 + 1400, 620, cx0 + 1400, 800, cx0 + 1300, 1000); c.lineTo(cx0 + 1000, 1010); c.bezierCurveTo(cx0 + 700, 920, cx0 + 400, 880, cx0 + 90, 850); c.bezierCurveTo(cx0 + 20, 840, cx0 - 30, 800, cx0 - 20, 740); c.closePath(); c.fill();
      c.fillStyle = '#efe3c6'; c.beginPath(); c.roundRect(cx0 - 30, 560, 120, 290, 40); c.fill(); c.strokeStyle = 'rgba(110,86,50,.4)'; c.lineWidth = 3; for (const dx of [8, 34, 60]) { c.beginPath(); c.moveTo(cx0 + dx, 566); c.lineTo(cx0 + dx, 846); c.stroke(); }   // the rolled cuff
      c.strokeStyle = 'rgba(110,86,50,.3)'; c.lineWidth = 4; c.lineCap = 'round'; for (let k = 0; k < 7; k++) { c.beginPath(); c.moveTo(cx0 + 150 + k * 160, 540 + k * 14); c.quadraticCurveTo(cx0 + 210 + k * 160, 700, cx0 + 120 + k * 168, 880 + k * 16); c.stroke(); }
      const gx = cx0 + 1000; c.fillStyle = '#f2e8d4'; c.beginPath(); c.roundRect(gx - 150, 470, 460, 130, 50); c.fill(); c.fillStyle = '#b8221a'; c.fillRect(gx - 140, 500, 440, 14); c.fillRect(gx - 140, 540, 440, 8); c.strokeStyle = 'rgba(110,86,50,.3)'; c.lineWidth = 3; c.beginPath(); c.moveTo(gx - 100, 480); c.quadraticCurveTo(gx + 60, 530, gx + 250, 480); c.stroke(); } }
  { const fx = X(490); if (fx > -900 && fx < W + 1500) palmHand(c, fx, 690, 2.2, -Math.PI / 2); }
  // the gifts, on the palm: the one new dress, two enduri
  const px = X(666);
  dressFolded(c, px, 770 + (1 - eo(o.dress ?? 1)) * -520, 1.0, o.dress ?? 1);
  parcel(c, px - 40, 660 + (1 - eo(o.p1 ?? 1)) * -520, 1.1, -.18, o.p1 ?? 1); parcel(c, px + 56, 676 + (1 - eo(o.p2 ?? 1)) * -520, 1.1, .22, o.p2 ?? 1); steam(c, t, px, 600, Math.min(o.p1 ?? 1, 1) * (o.steam ?? 1));
  // the rope and the basket at the pole's end: the lamp inside it glows through
  { const rx = X(6080); if (rx > -400 && rx < W + 500) { c.strokeStyle = '#6a4a1e'; c.lineWidth = 26; c.beginPath(); c.moveTo(rx, PY + 80); c.lineTo(rx - 40, 1500); c.stroke(); c.strokeStyle = 'rgba(255,220,150,.4)'; c.lineWidth = 6; for (let k = 0; k < 8; k++) { c.beginPath(); c.moveTo(rx - 10, PY + 90 + k * 90); c.lineTo(rx + 10, PY + 130 + k * 90); c.stroke(); }
      c.save(); c.translate(rx - 40, 1560); c.fillStyle = '#2a1608'; c.beginPath(); c.ellipse(0, 0, 440, 100, 0, 0, 7); c.fill(); c.save(); c.globalCompositeOperation = 'lighter'; const gg = c.createRadialGradient(0, -20, 0, 0, -20, 520); gg.addColorStop(0, 'rgba(255,214,130,.95)'); gg.addColorStop(.3, 'rgba(255,176,80,.5)'); gg.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = gg; c.fillRect(-600, -520, 1200, 800); c.restore();
      c.strokeStyle = '#5a3a14'; c.lineWidth = 34; c.beginPath(); c.ellipse(0, 0, 440, 100, 0, 0, Math.PI); c.stroke(); c.restore(); } }
}
import { courtWorld, worldT, castShadow, FLOOR_Y } from './sc_court.js';
import { manWalking } from './sc_fig2.js';
import { motherStanding, setLook, setHair } from './sc_fig.js';
import { diyaTop, handTop } from './sc_jhoti.js';
// —— the night courtyard: the covered wish-lamp glows in his back basket; she stands where she once knelt; at the end both baskets are lamps and the light reaches her ——
export const NIGHT_MAN = { x: 430, y: 1338, s: 1.25 };
export function nightCourt(c, t, o = {}) {
  const { k = 0, zoom = 1, zc = [800, 1016], lit = 0 } = o, { x: mx, y: my, s: ms } = NIGHT_MAN;
  c.save(); c.translate(zc[0], zc[1]); c.scale(zoom, zoom); c.translate(-zc[0], -zc[1]);
  c.save(); worldT(c, { x: 540, y: 960, z: 1 }); courtWorld(c, t, { night: 1, motes: 0 }); c.restore();
  // the pool of light on the floor: small (the covered lamp) → wide (two lamps) → it takes in the doorway
  const pr = lerp(.5, 1, k), pa = .2 + .8 * k;
  c.save(); c.globalCompositeOperation = 'lighter'; c.save(); c.translate(mx + 60 + 330 * k, 1380); c.scale(1, .2); let g = c.createRadialGradient(0, 0, 0, 0, 0, 760 * pr); g.addColorStop(0, `rgba(255,206,130,${.75 * pa})`); g.addColorStop(.5, `rgba(255,180,90,${.35 * pa})`); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.beginPath(); c.arc(0, 0, 760 * pr, 0, 7); c.fill(); c.restore(); c.restore();
  if (k > 0) { c.save(); c.globalCompositeOperation = 'lighter'; for (const [lx, ly] of [[mx - 262 * ms, 1016], [mx + 300 * ms, 1016]]) { const lg = c.createRadialGradient(lx, ly, 0, lx, ly, 420); lg.addColorStop(0, `rgba(255,206,130,${.5 * k})`); lg.addColorStop(1, 'rgba(255,160,70,0)'); c.fillStyle = lg; c.fillRect(lx - 430, ly - 430, 860, 860); } c.restore(); }
  // her, in the doorway where the younger once knelt: marigold silk, standing now
  setLook({ saree: '#d8921c', sareeD: '#a86a12', border: '#8a1a12', skin: '#a8694a', skinD: '#7a4630', crown: false }); setHair('#16100c');
  motherStanding(c, 930, 1348, 1.1, { flip: true, t, rimCol: '255,206,140', rim: .3 + .7 * k, shade: .72 - .3 * k, glow: .1 + .6 * k, glowCol: '255,190,110', glowAt: [-120, -420] });
  // him: the pole on his shoulder; the baskets become lamps on the words "bharasa thila"
  const lamp = ss(seg(k, .0, 1)), sari = 1 - lamp, books = 1 - lamp, wishC = lamp > .01 ? -1 : 1;
  castShadow(c, mx, my, x => manWalking(x, mx, my, ms, { ph: 0, step: .02, load: 1, drop: 220, rim: 0, shade: 0, items: { front: { sari, books }, back: { wish: 1 } } }), .4, { dir: 1, skew: .5, sq: .2 });
  manWalking(c, mx, my, ms, { ph: 0, step: .02, load: 1 - .25 * lamp, bow: .1 - .06 * lamp, drop: 220, hands: [150, -470], rimCol: '255,200,130', rim: .9, shade: .6 - .2 * k, items: { front: { sari, books, lamp }, back: { wish: wishC < 0 ? -1 : 1, lamp } } });
  // the gifts rise as motes
  if (k > .02 && k < 1) { c.save(); c.globalCompositeOperation = 'lighter'; for (const bx of [mx + 300 * ms, mx - 262 * ms]) for (let i = 0; i < 26; i++) { const u = (k * 1.3 + hh(i * 3.7)) % 1, px = bx + (hh(i * 5.1) - .5) * 120 * ms, py = 1020 * (1) - u * 360; c.fillStyle = `rgba(255,214,130,${Math.sin(u * Math.PI) * .85})`; c.beginPath(); c.arc(px, py, 2 + 3 * hh(i), 0, 7); c.fill(); } c.restore(); }
  c.restore();
}
// —— the floor from above: the pool of light now holds both; two hands, two enduri ——
export function floorTop(c, t, o = {}) {
  let g = c.createRadialGradient(540, 940, 60, 540, 940, 1100); g.addColorStop(0, '#9a6a3a'); g.addColorStop(.45, '#5a3820'); g.addColorStop(1, '#150a05'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  c.fillStyle = 'rgba(0,0,0,.2)'; for (let i = 0; i < 1400; i++) { c.fillRect(hh(i * 1.7) * W, hh(i * 2.3) * H, 1.8, 1.8); } c.fillStyle = 'rgba(255,226,170,.12)'; for (let i = 0; i < 900; i++) c.fillRect(hh(i * 3.1) * W, hh(i * 4.7) * H, 1.8, 1.8);
  c.save(); c.translate(540, 940); c.strokeStyle = 'rgba(252,246,234,.85)'; c.lineWidth = 5; c.lineCap = 'round';
  for (const r of [190, 270]) { c.beginPath(); c.arc(0, 0, r, 0, 7); c.stroke(); } c.setLineDash([2, 16]); c.beginPath(); c.arc(0, 0, 350, 0, 7); c.stroke(); c.setLineDash([]);
  for (let k = 0; k < 16; k++) { c.save(); c.rotate(k / 16 * 6.283); c.translate(0, -312); c.beginPath(); c.moveTo(0, 0); c.bezierCurveTo(-34, -30, -22, -86, 0, -110); c.bezierCurveTo(22, -86, 34, -30, 0, 0); c.stroke(); c.restore(); } c.restore();
  c.save(); c.globalCompositeOperation = 'lighter'; g = c.createRadialGradient(540, 940, 0, 540, 940, 760); g.addColorStop(0, 'rgba(255,214,140,.5)'); g.addColorStop(.6, 'rgba(255,180,90,.18)'); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H); c.restore();
  diyaTop(c, t, 150, 940, 2.1, 1); c.save(); c.translate(1080, 0); c.scale(-1, 1); diyaTop(c, t, 150, 940, 2.1, 1); c.restore();
  // the leaf, and on it the two pieces
  c.save(); c.translate(540, 950); c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(10, 20, 250, 130, 0, 0, 7); c.fill(); g = c.createLinearGradient(-200, -100, 200, 100); g.addColorStop(0, '#6a8a28'); g.addColorStop(1, '#3a5a18'); c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 240, 120, -.1, 0, 7); c.fill(); c.strokeStyle = 'rgba(20,40,6,.5)'; c.lineWidth = 3; c.beginPath(); c.moveTo(-230, 8); c.lineTo(230, -8); c.stroke(); for (let q = -4; q <= 4; q++) { c.beginPath(); c.moveTo(q * 46, -2); c.lineTo(q * 46 + 30, -90 + Math.abs(q) * 6); c.moveTo(q * 46, -2); c.lineTo(q * 46 + 30, 80 - Math.abs(q) * 6); c.stroke(); } c.restore();
  const pc = (x, y, rot) => { c.save(); c.translate(x, y); c.rotate(rot); c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(8, 16, 70, 18, 0, 0, 7); c.fill(); let gg = c.createLinearGradient(0, -26, 0, 26); gg.addColorStop(0, '#d2cc58'); gg.addColorStop(1, '#8a9a30'); c.fillStyle = gg; c.beginPath(); c.moveTo(-64, 0); c.quadraticCurveTo(-36, -30, 0, -28); c.quadraticCurveTo(40, -30, 66, 0); c.quadraticCurveTo(40, 26, 0, 28); c.quadraticCurveTo(-36, 26, -64, 0); c.fill(); c.strokeStyle = 'rgba(50,60,10,.5)'; c.lineWidth = 2; c.beginPath(); c.moveTo(-62, 0); c.quadraticCurveTo(0, -6, 64, 0); c.stroke(); c.strokeStyle = '#e8d8a0'; c.lineWidth = 3; c.beginPath(); c.moveTo(-14, -28); c.lineTo(-14, 28); c.stroke(); c.restore(); };
  pc(470, 944, -.2); pc(626, 962, .16);
  handTop(c, 700, 1040, .18, 1.0, { skin: '#c08868', bangles: ['#b8201a', '#d8a838', '#1e6a3a', '#b8201a'] });   // hers, with bangles, from the right
  c.save(); c.translate(1080, 0); c.scale(-1, 1); handTop(c, 1080 - 400, 870, -.12, 1.25, { skin: '#9a6040', bangles: [] }); c.restore();   // his, larger, from the left
}
