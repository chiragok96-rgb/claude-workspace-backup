// ── 8. ପ୍ରତି ଭୋର — every dawn this month, before the crow calls.  (27.42 – 34.64)
// Paper-cut, backlit: flat sheets stacked with warm light coming through from behind, the way
// a lightbox throws a halo at every cut edge. Pre-dawn, so the sky is the brightest thing and
// everything in front of it is a silhouette. THE ARC IS THE SAG OF THE WIRE the crow sits on.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import * as K from './arc.js';

let PAPER;
function paper() {
  if (PAPER) return PAPER;
  PAPER = mk(W, H); const c = PAPER.getContext('2d');
  for (let i = 0; i < 14000; i++) {                       // the fibre in handmade sheet
    const x = hh(i * 1.3) * W, y = hh(i * 2.7) * H, v = hh(i * 5.1);
    c.fillStyle = `rgba(${v > .5 ? '255,248,232' : '40,28,18'},${.012 + .05 * v})`;
    c.fillRect(x, y, 2.2, 1.4);
  }
  return PAPER;
}
// one cut sheet: a filled silhouette with a warm halo leaking round its cut edge
function cut(c, path, o = {}) {
  const { col = '#140d08', halo = '255,186,96', ha = .5, blur = 16 } = o;
  c.save();
  c.shadowColor = `rgba(${halo},${ha})`; c.shadowBlur = blur; c.shadowOffsetY = 0;
  c.fillStyle = col; c.beginPath(); path(c); c.fill();
  c.shadowBlur = blur * .4; c.fill();
  c.restore();
}

export function sc8(c, t, a) {
  const dawn = ss(seg(t, 27.3, 30.4));
  const wire = ss(seg(t, 28.0, 29.8));
  const crow = ss(seg(t, 30.2, 31.6));
  const call = ss(seg(t, 31.3, 32.1)) * (1 - ss(seg(t, 32.9, 33.6)));   // the moment it calls
  const bhog = ss(seg(t, 32.6, 34.4));

  // the sky, lit from behind the sheets
  const sky = c.createLinearGradient(0, 180, 0, 1340);
  sky.addColorStop(0, `rgb(${lerp(26,58,dawn)|0},${lerp(30,62,dawn)|0},${lerp(56,92,dawn)|0})`);
  sky.addColorStop(.52, `rgb(${lerp(58,214,dawn)|0},${lerp(52,150,dawn)|0},${lerp(64,96,dawn)|0})`);
  sky.addColorStop(1, `rgb(${lerp(96,255,dawn)|0},${lerp(72,206,dawn)|0},${lerp(60,136,dawn)|0})`);
  c.fillStyle = sky; c.fillRect(0, 0, W, H);
  glow(c, 540, 1240, 900, .5 * dawn, '255,196,120');      // the light source behind everything

  // the far sheet: the deul and the town roofline, cut from one piece
  cut(c, p => {
    p.moveTo(-20, 1300); p.lineTo(-20, 1120);
    p.lineTo(120, 1120); p.lineTo(140, 1058); p.lineTo(250, 1058); p.lineTo(268, 1116);
    p.lineTo(352, 1116);
    const bx = 540, bb = 1116, bh = 620, wid = v => (bh * .27) * Math.pow(1 - v, .62) + bh * .05;
    p.lineTo(bx - wid(0) - 54, bb); p.lineTo(bx - wid(0) - 54, bb - 60);
    p.lineTo(bx - wid(0), bb - 60);
    for (let i = 1; i <= 26; i++) { const v = i / 26; p.lineTo(bx - wid(v), bb - 60 - bh * v); }
    p.lineTo(bx - 26, bb - 60 - bh - 30); p.lineTo(bx + 26, bb - 60 - bh - 30);
    for (let i = 26; i >= 1; i--) { const v = i / 26; p.lineTo(bx + wid(v), bb - 60 - bh * v); }
    p.lineTo(bx + wid(0), bb - 60); p.lineTo(bx + wid(0) + 54, bb - 60); p.lineTo(bx + wid(0) + 54, bb);
    p.lineTo(760, 1116); p.lineTo(782, 1050); p.lineTo(900, 1050); p.lineTo(918, 1120);
    p.lineTo(1100, 1120); p.lineTo(1100, 1300);
  }, { col: '#2a1a10', halo: '255,176,88', ha: .55 * dawn, blur: 26 });

  // ── THE WIRE: the carrier, a sheet cut as one long sag across the whole frame
  if (wire > .01) {
    const pts = K.pts(a, 140, 0, wire);
    c.save(); c.lineCap = 'round';
    c.shadowColor = `rgba(255,190,110,${.5 * dawn})`; c.shadowBlur = 12;
    c.strokeStyle = '#120b07'; c.lineWidth = 7;
    c.beginPath(); pts.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
    c.restore();
    // the two poles it is strung between, cut from the near sheet
    for (const px of [92, 988]) cut(c, p => {
      p.rect(px - 13, 252, 26, 1068); p.rect(px - 46, 238, 92, 15);
    }, { col: '#0e0906', halo: '255,176,88', ha: .4 * dawn, blur: 14 });
  }

  // the crow, cut and sitting on the wire where the sag is lowest
  if (crow > .01) {
    const [cx, cy] = K.at(a, .5);
    const hop = Math.sin(t * 1.3) * 3;
    c.save(); c.translate(cx, cy - 4 + hop); c.globalAlpha = Math.min(1, crow * 1.5);
    const beak = call * 1;                                 // the beak opens on the call
    cut(c, p => {
      p.moveTo(-6, 0);                                     // feet on the wire
      p.bezierCurveTo(-52, -6, -74, -44, -62, -74);        // the back
      p.bezierCurveTo(-52, -100, -20, -112, 6, -104);      // the shoulders
      p.bezierCurveTo(26, -98, 36, -112, 44, -120);        // the head
      p.bezierCurveTo(58, -132, 74, -130, 80, -120);
      p.lineTo(126, -112 - beak * 11);                     // the beak, upper
      p.lineTo(80, -104 + beak * 9);                       // and lower
      p.bezierCurveTo(70, -94, 54, -88, 44, -88);
      p.bezierCurveTo(40, -62, 30, -34, 14, -16);          // the breast
      p.bezierCurveTo(44, -40, 76, -54, 104, -50);         // the tail, out behind
      p.bezierCurveTo(74, -34, 44, -14, 18, -2);
      p.closePath();
    }, { col: '#0a0605', halo: '255,196,120', ha: .62 * dawn, blur: 18 });
    c.restore();
    // the call itself: three rings of air going out, and the sky brightens a step
    if (call > .01) {
      c.save(); c.globalAlpha = call * .5;
      for (let k = 0; k < 3; k++) {
        const r = 70 + k * 72 + (1 - call) * 50;
        c.strokeStyle = `rgba(255,224,170,${(.5 - k * .13) * call})`; c.lineWidth = 4 - k;
        c.beginPath(); c.arc(cx + 150, cy - 108, r, -.95, .95); c.stroke();
      }
      c.restore();
    }
  }

  // the offering, below: a covered plate carried out in two hands while it is still dark
  if (bhog > .01) {
    c.save(); c.globalAlpha = Math.min(1, bhog * 1.4);
    cut(c, p => {
      p.moveTo(300, 1300);
      p.bezierCurveTo(330, 1232, 404, 1200, 452, 1198);    // the left arm and hand
      p.lineTo(628, 1198);
      p.bezierCurveTo(676, 1200, 750, 1232, 780, 1300);    // the right
      p.closePath();
      p.moveTo(386, 1196); p.lineTo(694, 1196);            // the plate
      p.bezierCurveTo(694, 1180, 686, 1174, 668, 1174);
      p.lineTo(412, 1174); p.bezierCurveTo(394, 1174, 386, 1180, 386, 1196);
      p.moveTo(430, 1172);                                 // the cover, domed
      p.bezierCurveTo(432, 1096, 478, 1058, 540, 1058);
      p.bezierCurveTo(602, 1058, 648, 1096, 650, 1172);
      p.closePath();
    }, { col: '#100a06', halo: '255,206,132', ha: .7 * dawn, blur: 22 });
    c.restore();
  }
  // ── THE NEAREST SHEET: the ground the viewer stands on, cut last and nearly black, so the
  // light stays where it belongs — behind the temple — and the words sit on dark paper.
  cut(c, p => { p.moveTo(-20, 1920); p.lineTo(-20, 1322);
    p.bezierCurveTo(240, 1300, 420, 1318, 560, 1308);
    p.bezierCurveTo(760, 1296, 940, 1320, 1100, 1310);
    p.lineTo(1100, 1920); p.closePath();
  }, { col: '#0b0705', halo: '255,186,100', ha: .72 * dawn, blur: 26 });
  c.save(); c.globalAlpha = .5; c.drawImage(paper(), 0, 0); c.restore();
  vignette(c, .86, true);
}
