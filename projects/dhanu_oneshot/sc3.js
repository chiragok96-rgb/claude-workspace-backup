// ── 3. ଧନୁ → ମକର — the month, on a palm-leaf panji.  (8.63 – 10.81)
// The almanac the month is actually measured in: an incised, soot-filled palm leaf. The carrier
// stands up off the ground and becomes THE BOW OF DHANU; the arrow it looses flies the month and
// lands in the Makara. The two Odia words are cut into the leaf, not typed on it.
import { W, H, clamp, lerp, seg, ss, eo, ei, hh, mk } from './common.js';
import * as K from './arc.js';

let LEAF;
function leaf() {
  if (LEAF) return LEAF;
  LEAF = mk(1080, 1920); const c = LEAF.getContext('2d');
  const g = c.createLinearGradient(0, 0, 0, 1920);
  g.addColorStop(0, '#c9ab6e'); g.addColorStop(.3, '#dcc289'); g.addColorStop(.62, '#d3b67c'); g.addColorStop(1, '#bb9a5f');
  c.fillStyle = g; c.fillRect(0, 0, 1080, 1920);
  for (let i = 0; i < 1500; i++) {                                        // the fibre runs the length of the leaf
    const y = hh(i * 3.1) * 1920, w = .5 + hh(i * 7.7) * 1.9, v = hh(i * 1.9);
    c.strokeStyle = v > .5 ? `rgba(240,224,180,${.05 + .12 * v})` : `rgba(118,88,44,${.04 + .12 * v})`;
    c.lineWidth = w; c.beginPath(); c.moveTo(-10, y); c.bezierCurveTo(300, y + (hh(i) - .5) * 5, 760, y + (hh(i + 3) - .5) * 5, 1090, y); c.stroke();
  }
  for (let i = 0; i < 90; i++) {                                           // age blotches
    const x = hh(i * 2.3) * 1080, y = hh(i * 5.1) * 1920, r = 20 + 90 * hh(i * 1.7);
    const b = c.createRadialGradient(x, y, 0, x, y, r);
    b.addColorStop(0, `rgba(104,74,32,${.05 + .07 * hh(i)})`); b.addColorStop(1, 'rgba(104,74,32,0)');
    c.fillStyle = b; c.fillRect(x - r, y - r, r * 2, r * 2);
  }
  // the ruled bands and the two cord holes of a real pothi
  c.strokeStyle = 'rgba(86,58,22,.3)'; c.lineWidth = 2;
  for (const y of [250, 1540]) { c.beginPath(); c.moveTo(40, y); c.lineTo(1040, y); c.stroke(); }
  for (const x of [300, 780]) { c.fillStyle = '#3a2810'; c.beginPath(); c.ellipse(x, 1690, 19, 19, 0, 0, 7); c.fill();
    c.fillStyle = 'rgba(255,240,206,.35)'; c.beginPath(); c.ellipse(x - 3, 1686, 19, 19, 0, 0, 7); c.fill();
    c.fillStyle = '#3a2810'; c.beginPath(); c.ellipse(x, 1690, 15, 15, 0, 0, 7); c.fill(); }
  return LEAF;
}
// an incised line: the stylus cuts, the soot settles in the cut, the edge of the cut catches light
function incise(c, build, w = 7, amt = 1) {
  c.save(); c.lineCap = 'round'; c.lineJoin = 'round';
  c.globalAlpha = .5 * amt; c.strokeStyle = 'rgba(255,242,208,.9)'; c.lineWidth = w + 3.4; c.translate(-1.6, -1.6); build(c); c.stroke(); c.setTransform(1, 0, 0, 1, 0, 0);
  c.globalAlpha = .9 * amt; c.strokeStyle = '#22170a'; c.lineWidth = w; build(c); c.stroke();
  c.globalAlpha = .34 * amt; c.strokeStyle = '#5c431f'; c.lineWidth = w * 2.3; c.filter = 'blur(3px)'; build(c); c.stroke(); c.filter = 'none';
  c.restore();
}
function odia(c, s, x, y, px, amt, align = 'center') {
  c.save(); c.textAlign = align; c.textBaseline = 'alphabetic'; c.font = `600 ${px}px "Odia"`;
  c.globalAlpha = .45 * amt; c.fillStyle = 'rgba(255,244,214,.95)'; c.fillText(s, x - 2, y - 2);
  c.globalAlpha = .95 * amt; c.fillStyle = '#20150a'; c.fillText(s, x, y);
  c.restore();
}
// the sea-beast at the end of the month: a Makara, cut the way a scribe cuts one
function makara(c, x, y, s, amt) {
  const B = cc => { cc.beginPath();
    cc.moveTo(x - 150 * s, y + 10 * s);
    cc.bezierCurveTo(x - 90 * s, y - 58 * s, x + 10 * s, y - 70 * s, x + 74 * s, y - 34 * s);   // snout and brow
    cc.bezierCurveTo(x + 116 * s, y - 8 * s, x + 128 * s, y + 36 * s, x + 96 * s, y + 70 * s);
    cc.bezierCurveTo(x + 52 * s, y + 108 * s, x - 34 * s, y + 104 * s, x - 86 * s, y + 66 * s); // belly
    cc.bezierCurveTo(x - 124 * s, y + 38 * s, x - 150 * s, y + 26 * s, x - 150 * s, y + 10 * s);
  };
  incise(c, B, 6, amt);
  const T = cc => { cc.beginPath(); cc.moveTo(x + 96 * s, y + 56 * s);                          // the curling tail — the carrier's next job
    cc.bezierCurveTo(x + 176 * s, y + 70 * s, x + 214 * s, y + 6 * s, x + 178 * s, y - 40 * s);
    cc.bezierCurveTo(x + 150 * s, y - 74 * s, x + 110 * s, y - 60 * s, x + 118 * s, y - 24 * s); };
  incise(c, T, 5, amt);
  const J = cc => { cc.beginPath(); cc.moveTo(x - 146 * s, y + 16 * s);                          // the open jaw
    cc.bezierCurveTo(x - 110 * s, y + 44 * s, x - 56 * s, y + 52 * s, x - 14 * s, y + 42 * s); };
  incise(c, J, 4, amt);
  for (let k = 0; k < 6; k++) { const u = k / 5, jx = lerp(x - 132 * s, x - 26 * s, u), jy = lerp(y + 24 * s, y + 42 * s, u);
    incise(c, cc => { cc.beginPath(); cc.moveTo(jx, jy); cc.lineTo(jx + 3 * s, jy - 17 * s); }, 3, amt); }
  incise(c, cc => { cc.beginPath(); cc.ellipse(x + 18 * s, y - 24 * s, 9 * s, 9 * s, 0, 0, 7); }, 4, amt);
  for (let k = 0; k < 7; k++) { const u = k / 6;                                                 // scales along the back
    incise(c, cc => { cc.beginPath(); cc.arc(lerp(x - 56 * s, x + 84 * s, u), lerp(y - 48 * s, y + 14 * s, u), 15 * s, Math.PI * .9, Math.PI * 2.05); }, 3, amt); }
}
export function sc3(c, t, a) {
  const draw = ss(seg(t, 8.55, 9.55));                                    // the bow is cut
  const fly  = ss(seg(t, 9.55, 10.75));                                   // the arrow crosses the month
  const mk2  = ss(seg(t, 9.95, 10.80));                                   // the Makara is cut
  c.drawImage(leaf(), 0, 0);
  for (let r = 0; r < 4; r++) incise(c, cc => { cc.beginPath();   // the scribe's text above the band
    cc.moveTo(132, 206 + r * 44); cc.lineTo(132 + 540 + (r % 2) * 150, 206 + r * 44); }, 9, .13);
  // the month as a ruled band of 30 marks — the distance the arrow has to cross
  for (let k = 0; k <= 30; k++) {
    const u = k / 30, x = lerp(150, 930, u), y = 1186 + Math.sin(u * 3.1) * 5, big = k % 10 === 0;
    const vis = clamp((draw * 1.3) - u * .3);
    if (vis <= .02) continue;
    incise(c, cc => { cc.beginPath(); cc.moveTo(x, y); cc.lineTo(x, y - (big ? 40 : 20)); }, big ? 5 : 3, vis * .8);
  }
  incise(c, cc => { cc.beginPath(); cc.moveTo(150, 1190); cc.lineTo(930, 1190); }, 4, draw * .8);
  // ── THE BOW. the carrier, stood up and strung
  const bw = { ...a };
  incise(c, cc => { const q = K.pts(bw, 90); cc.beginPath(); q.forEach((p, i) => i ? cc.lineTo(p[0], p[1]) : cc.moveTo(p[0], p[1])); }, 13, draw);
  const [e0x, e0y] = K.at(bw, 0), [e1x, e1y] = K.at(bw, 1);
  const pull = (1 - fly) * .22 * draw;                                     // the string, drawn back then released
  const mx = (e0x + e1x) / 2 + (bw.cx - (e0x + e1x) / 2) * -pull, my = (e0y + e1y) / 2 + (bw.cy - (e0y + e1y) / 2) * -pull;
  incise(c, cc => { cc.beginPath(); cc.moveTo(e0x, e0y); cc.quadraticCurveTo(mx, my, e1x, e1y); }, 4, draw);
  // the arrow: nocked on the string, then across the leaf
  if (draw > .5) {
    const ax = lerp(mx, 980, ei(fly)), ay = lerp(my, 1030, ei(fly)) - Math.sin(Math.PI * fly) * 330;
    const an = Math.atan2((1030 - my) - Math.cos(Math.PI * fly) * 330 * Math.PI, 980 - mx);
    incise(c, cc => { cc.beginPath(); cc.moveTo(ax - Math.cos(an) * 150, ay - Math.sin(an) * 150); cc.lineTo(ax, ay); }, 4, draw);
    incise(c, cc => { cc.beginPath(); cc.moveTo(ax, ay); cc.lineTo(ax - Math.cos(an - .38) * 34, ay - Math.sin(an - .38) * 34);
      cc.moveTo(ax, ay); cc.lineTo(ax - Math.cos(an + .38) * 34, ay - Math.sin(an + .38) * 34); }, 4, draw);
    if (fly > .04) {                                                       // the track it leaves: the sun's own path this month
      incise(c, cc => { cc.beginPath();
        for (let i = 0; i <= 40; i++) { const u = (i / 40) * fly, x = lerp(mx, 980, ei(u)), y = lerp(my, 1030, ei(u)) - Math.sin(Math.PI * u) * 330;
          i ? cc.lineTo(x, y) : cc.moveTo(x, y); } }, 2.4, .5);
    }
  }
  // the sun at each end of the band: where it stands on Dhanu Sankranti, and where it will
  // stand on Makar Sankranti. The month is the distance between them. A drawn Makara was tried
  // here and never read as anything but a fish, so it is gone.
  for (const [sx, sy, al] of [[150, 1052, draw], [930, 1052, mk2]]) {
    if (al <= .02) continue;
    incise(c, cc => { cc.beginPath(); cc.arc(sx, sy, 44, 0, 7); }, 5, al);
    incise(c, cc => { cc.beginPath(); for (let k = 0; k < 14; k++) { const g2 = k / 14 * 6.283 + .1;
      cc.moveTo(sx + Math.cos(g2) * 56, sy + Math.sin(g2) * 56);
      cc.lineTo(sx + Math.cos(g2) * (k % 2 ? 74 : 90), sy + Math.sin(g2) * (k % 2 ? 74 : 90)); } }, 3, al * .85);
    incise(c, cc => { cc.beginPath(); cc.moveTo(sx, sy + 92); cc.lineTo(sx, sy + 128); }, 4, al * .7);
  }
  // red pothi cord, and the leaf's edge shadow

  const e = c.createLinearGradient(0, 0, 0, H); e.addColorStop(0, 'rgba(70,48,18,.5)'); e.addColorStop(.12, 'rgba(70,48,18,0)');
  e.addColorStop(.88, 'rgba(70,48,18,0)'); e.addColorStop(1, 'rgba(70,48,18,.5)'); c.fillStyle = e; c.fillRect(0, 0, W, H);
}
