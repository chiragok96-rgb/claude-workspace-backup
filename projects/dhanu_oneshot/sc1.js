// ── 1. ରୋଷଘର — the Srimandir kitchen, the night she stops.  (0.00 – 3.42)
// The pot and its lid are real brass (three.js PBR); the woman is only her shadow thrown on the
// laterite by the dying chulha — dignified, and no anatomy to get wrong. THE ARC IS THE LID'S RIM.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow, vignette } from './common.js';
import { motherKneeling, setLook } from './sc_people.js';
import * as B3 from './brass3d.js';
import * as K from './arc.js';

let WALL, SHA, sx;
function wall() {
  if (WALL) return WALL;
  WALL = mk(1120, 1240); const c = WALL.getContext('2d');
  c.fillStyle = '#2a150b'; c.fillRect(0, 0, 1120, 1240);
  for (let r = 0; r < 11; r++) for (let q = -1; q < 7; q++) {
    const bw = 196, bh = 118, x = q * bw + (r % 2 ? bw / 2 : 0) + 4, y = r * bh + 4, n = hh(r * 7.3 + q * 3.1);
    const g = c.createLinearGradient(x, y, x + bw * .3, y + bh);
    g.addColorStop(0, `rgb(${70 + n * 20},${38 + n * 13},${24 + n * 9})`);
    g.addColorStop(1, `rgb(${40 + n * 14},${21 + n * 8},${13 + n * 5})`);
    c.fillStyle = g; c.fillRect(x, y, bw - 7, bh - 7);
    c.fillStyle = `rgba(18,7,3,${.14 + .18 * hh(q * 9 + r)})`;
    for (let i = 0; i < 26; i++) c.fillRect(x + hh(i * 3.7 + r * 11 + q * 5) * bw, y + hh(i * 5.1 + q) * bh, 2 + 7 * hh(i * 2.2 + r), 2 + 5 * hh(i * 1.9));
  }
  return WALL;
}
// her shadow on the wall: the figure engine, flattened to one dark shape and blurred
function shadow(c, t, seat, a) {
  if (!SHA) { SHA = mk(1080, 1400); sx = SHA.getContext('2d'); }
  sx.setTransform(1, 0, 0, 1, 0, 0); sx.globalCompositeOperation = 'source-over'; sx.globalAlpha = 1; sx.filter = 'none'; sx.clearRect(0, 0, 1080, 1400);
  setLook({ saree: '#000', sareeD: '#000', border: '#000', crown: true, skin: '#000' });
  const hy = lerp(-548, -388, seat), hx = lerp(188, 300, seat);
  motherKneeling(sx, 250, 1350, 1.18, { hands: [[hx, hy], [hx + 24, hy + 9]], lean: .2 + .4 * seat, rim: 0, shade: 0 });
  sx.globalCompositeOperation = 'source-in'; sx.fillStyle = '#000'; sx.fillRect(0, 0, 1080, 1400);
  c.save(); c.globalAlpha = .82 - .08 * seat; c.filter = 'blur(13px)';
  c.setTransform(1, 0, 0, 1, 0, 0); c.translate(-186, -150); c.scale(1.16, 1.12); c.drawImage(SHA, 0, 0);
  c.restore(); c.filter = 'none';
}
export function sc1(c, t, a) {
  const seat = ss(seg(t, 1.25, 2.95));
  const live = 1 - .9 * ss(seg(t, 2.5, 3.45));        // the fire going out: "from today"
  const lay  = ss(seg(t, 1.60, 3.10));                // her hand lays the ladle down
  c.fillStyle = '#0a0402'; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .95; c.drawImage(wall(), -20, 60, 1120, 1240); c.restore();
  const dk = c.createLinearGradient(0, 0, 0, H);
  dk.addColorStop(0, 'rgba(7,3,1,.95)'); dk.addColorStop(.46, 'rgba(7,3,1,.6)'); dk.addColorStop(1, 'rgba(7,3,1,.3)');
  c.fillStyle = dk; c.fillRect(0, 0, W, H);

  // ── THE KITCHEN. A ledge of cooking pots along the back wall, so the room is the Rosaghara
  // and not one object on a table.
  for (let k = 0; k < 4; k++) {
    const px = 410 + k * 148, py = 596, s2 = .64 + hh(k * 3.1) * .12;
    c.save(); c.globalAlpha = .40 + .22 * live;
    const pg = c.createLinearGradient(px - 90 * s2, py - 90 * s2, px + 90 * s2, py + 90 * s2);
    pg.addColorStop(0, '#120a05'); pg.addColorStop(.52, '#4a2c13'); pg.addColorStop(1, '#170d06');
    c.fillStyle = pg; c.beginPath();
    c.moveTo(px - 44 * s2, py - 76 * s2);
    c.bezierCurveTo(px - 112 * s2, py - 30 * s2, px - 106 * s2, py + 62 * s2, px - 52 * s2, py + 92 * s2);
    c.bezierCurveTo(px - 18 * s2, py + 110 * s2, px + 18 * s2, py + 110 * s2, px + 52 * s2, py + 92 * s2);
    c.bezierCurveTo(px + 106 * s2, py + 62 * s2, px + 112 * s2, py - 30 * s2, px + 44 * s2, py - 76 * s2);
    c.closePath(); c.fill();
    c.strokeStyle = `rgba(255,164,74,${.20 + .20 * live})`; c.lineWidth = 3; c.stroke();
    c.beginPath(); c.ellipse(px, py - 76 * s2, 46 * s2, 15 * s2, 0, 0, 7);
    c.fillStyle = '#0a0503'; c.fill(); c.stroke();
    c.restore();
  }
  c.save(); c.globalAlpha = .5; c.fillStyle = '#1b0f07'; c.fillRect(380, 688, 740, 22); c.restore();

  glow(c, 236, 1000, 820, 1.05 * live, '255,146,56');
  glow(c, 300, 1220, 520, .55 * live, '255,176,86');

  // ── MA LAKSHMI. Never a figure, only the shadow the dying fire throws on the laterite —
  // and her arm runs all the way down to the ladle, because putting it down is the whole line.
  {
    const rise = 1 - eo(ss(seg(t, 1.5, 3.0)));                  // the arm comes down with it
    glow(c, 226, 700, 620, .5 * live, '255,156,62');            // the wall she is thrown on
    c.save(); c.globalAlpha = .80; c.filter = 'blur(7px)'; c.fillStyle = 'rgba(8,3,1,.97)';
    c.beginPath();
    c.moveTo(26, 1300);
    c.bezierCurveTo(10, 1000, 42, 760, 104, 660);               // her back
    c.bezierCurveTo(80, 596, 100, 508, 170, 486);               // neck
    c.bezierCurveTo(246, 464, 300, 518, 290, 590);              // head
    c.bezierCurveTo(286, 632, 262, 656, 234, 668);
    c.bezierCurveTo(312, 692, 352, 742, 368, 798);              // shoulder
    c.bezierCurveTo(400, 782 - rise * 150, 452, 742 - rise * 190, 500, 722 - rise * 200);  // the arm, reaching the ladle
    c.bezierCurveTo(534, 712 - rise * 202, 556, 740 - rise * 196, 534, 770 - rise * 186);
    c.bezierCurveTo(498, 808 - rise * 172, 428, 846 - rise * 120, 386, 886);
    c.bezierCurveTo(356, 1060, 320, 1200, 306, 1300);
    c.closePath(); c.fill();
    c.restore(); c.filter = 'none';
  }

  const plate = B3.render({ t, lift: (1 - seat) * 1.25, live, cam: [-3.1, 3.9, 19.4], look: [-.35, -.6, 0], fov: 26 });
  c.drawImage(plate, 0, 0, W, H);

  // ── MAHAPRABHU. He is in the room the way he is in every Odia kitchen: the patta of him on
  // the wall, with a garland on it, lit by the same fire she cooks by. Not a figure standing
  // beside her, not a face painted on her pot — the picture the cooking is done for.
  {
    const px = 862, py = 396, pw = 190, ph2 = 244, al = .46 + .46 * live;
    c.save(); c.globalAlpha = al;
    c.fillStyle = '#201007'; c.fillRect(px - pw / 2 - 13, py - ph2 / 2 - 13, pw + 26, ph2 + 26);
    const bgp = c.createLinearGradient(px - pw / 2, py - ph2 / 2, px + pw / 2, py + ph2 / 2);
    bgp.addColorStop(0, '#caa36a'); bgp.addColorStop(.5, '#e0c08a'); bgp.addColorStop(1, '#a87f4e');
    c.fillStyle = bgp; c.fillRect(px - pw / 2, py - ph2 / 2, pw, ph2);
    c.strokeStyle = '#8c2a16'; c.lineWidth = 6; c.strokeRect(px - pw / 2 + 8, py - ph2 / 2 + 8, pw - 16, ph2 - 16);
    c.save(); c.translate(px, py + 4); c.scale(.30, .30);
    c.fillStyle = '#17110c';                                       // body, arms kept short and thick
    c.beginPath(); c.moveTo(-132, 112); c.bezierCurveTo(-150, 220, -142, 304, -122, 352);
    c.lineTo(122, 352); c.bezierCurveTo(142, 304, 150, 220, 132, 112); c.closePath(); c.fill();
    for (const d of [-1, 1]) { c.beginPath();
      c.moveTo(d * 118, 136); c.bezierCurveTo(d * 162, 124, d * 192, 110, d * 212, 94);
      c.bezierCurveTo(d * 232, 124, d * 224, 158, d * 200, 170);
      c.bezierCurveTo(d * 172, 186, d * 142, 198, d * 112, 206); c.closePath(); c.fill(); }
    c.fillStyle = '#9c2416';
    c.beginPath(); c.moveTo(-126, 252); c.bezierCurveTo(-62, 278, 62, 278, 126, 252);
    c.lineTo(132, 352); c.lineTo(-132, 352); c.closePath(); c.fill();
    c.fillStyle = '#17110c'; c.beginPath(); c.ellipse(0, 0, 152, 162, 0, 0, 7); c.fill();
    for (const d of [-1, 1]) {
      c.fillStyle = '#f6efdc'; c.beginPath(); c.ellipse(d * 60, -16, 40, 40, 0, 0, 7); c.fill();
      c.fillStyle = '#17110c'; c.beginPath(); c.ellipse(d * 60, -16, 20, 20, 0, 0, 7); c.fill(); }
    c.fillStyle = '#f6efdc'; c.beginPath(); c.moveTo(0, -102); c.lineTo(13, -16); c.lineTo(-13, -16); c.closePath(); c.fill();
    c.strokeStyle = '#9c2416'; c.lineWidth = 8; c.lineCap = 'round';
    c.beginPath(); c.moveTo(-58, 68); c.bezierCurveTo(-19, 92, 19, 92, 58, 68); c.stroke();
    c.restore();
    // the garland hung over the frame
    for (let k = 0; k <= 16; k++) {
      const u = k / 16, gx = px - pw / 2 - 14 + u * (pw + 28);
      const gy = py - ph2 / 2 - 18 + Math.sin(u * Math.PI) * 44;
      c.fillStyle = k % 3 ? '#e8a52c' : '#d8611c';
      c.beginPath(); c.arc(gx, gy, 8.5, 0, 7); c.fill();
    }
    c.restore();
    glow(c, px, py, 300, .20 * live, '255,176,88');
  }

  // the last steam, thinning as she stops
  const sm = (1 - .7 * lay) * (1 - ss(seg(t, 3.05, 3.5)));
  if (sm > .01) {
    c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
    for (let i = 0; i < 7; i++) {
      const ph = i * 1.9 + t * .5, x0 = 612 + (i - 3) * 26;
      c.beginPath();
      for (let k = 0; k <= 26; k++) {
        const u = k / 26, y = 700 - u * 620, x = x0 + Math.sin(ph + u * 3.4) * (10 + u * 74) + Math.sin(ph * 2.1 + u * 7) * u * 22;
        k ? c.lineTo(x, y) : c.moveTo(x, y);
      }
      c.strokeStyle = `rgba(255,224,182,${.055 * sm})`; c.lineWidth = 16; c.stroke();
      c.strokeStyle = `rgba(255,236,206,${.05 * sm})`; c.lineWidth = 5; c.stroke();
    }
    c.restore();
  }

  // ── THE LADLE — the hata. It is the one object this whole film is about: she puts it down
  // here, nobody holds it for a month, Yashoda picks it up, and she takes it back on Makar
  // Sankranti. THE ARC IS ITS HANDLE, so the camera leaves this scene holding it.
  ladle(c, a, lay, live);

  glow(c, 540, 1360, 520, .26 * live, '255,132,44');
  // the chulha mouth below, going out — this is "from today"
  { const e = live;
    c.save(); c.globalAlpha = .9;
    const eg = c.createRadialGradient(628, 1306, 4, 628, 1306, 210);
    eg.addColorStop(0, `rgba(255,${120 + 90 * e | 0},40,${.55 * (.25 + .75 * e)})`);
    eg.addColorStop(.5, `rgba(214,70,16,${.26 * (.2 + .8 * e)})`);
    eg.addColorStop(1, 'rgba(120,30,6,0)');
    c.fillStyle = eg; c.beginPath(); c.ellipse(628, 1306, 210, 74, 0, 0, 7); c.fill();
    for (let k = 0; k < 16; k++) {                                   // the embers, dying
      const u = hh(k * 3.7);
      c.globalAlpha = (.2 + .7 * hh(k * 5.1)) * (.18 + .82 * e);
      c.fillStyle = hh(k * 2.3) > .5 ? '#ff9b30' : '#c0400f';
      c.beginPath(); c.ellipse(500 + u * 262, 1292 + hh(k * 6.1) * 34, 4 + hh(k) * 9, 3 + hh(k * 2) * 5, 0, 0, 7); c.fill();
    }
    c.restore(); }
  vignette(c, .84, true);
}

// a brass serving ladle: a deep round bowl and a long handle, laid down across the pot's mouth
function ladle(c, a, lay, live) {
  const q = K.pts(a, 90);
  const drop = (1 - eo(lay)) * -150;                     // it comes down into place
  c.save(); c.translate(0, drop); c.lineCap = 'round'; c.lineJoin = 'round';
  c.globalAlpha = .55 + .45 * lay;
  // the handle, on the arc
  c.strokeStyle = 'rgba(28,14,6,.85)'; c.lineWidth = 21;
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  const hg = c.createLinearGradient(q[0][0], q[0][1], q[q.length - 1][0], q[q.length - 1][1]);
  hg.addColorStop(0, '#services'.replace('services', 'c98a36')); hg.addColorStop(.42, '#f6dc9a');
  hg.addColorStop(.72, '#b9792b'); hg.addColorStop(1, '#8a561b');
  c.strokeStyle = hg; c.lineWidth = 14;
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.strokeStyle = `rgba(255,242,206,${.5 + .3 * live})`; c.lineWidth = 3.4;
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  // the ring at the end of the handle, the way a kitchen ladle is hung
  const [ex, ey] = q[q.length - 1];
  c.strokeStyle = '#c98a36'; c.lineWidth = 8;
  c.beginPath(); c.ellipse(ex + 14, ey - 16, 22, 22, 0, 0, 7); c.stroke();
  // the bowl, at the other end, resting on the rim
  const [bx, by] = q[0];
  c.translate(bx, by); c.rotate(.46);
  c.fillStyle = 'rgba(24,12,5,.9)';
  c.beginPath(); c.ellipse(-4, 7, 84, 46, 0, 0, 7); c.fill();
  const bgd = c.createLinearGradient(-84, -42, 84, 48);
  bgd.addColorStop(0, '#8a561b'); bgd.addColorStop(.34, '#f3d793');
  bgd.addColorStop(.6, '#c08130'); bgd.addColorStop(1, '#6e4215');
  c.fillStyle = bgd; c.beginPath(); c.ellipse(0, 0, 80, 44, 0, 0, 7); c.fill();
  c.fillStyle = 'rgba(32,16,6,.75)'; c.beginPath(); c.ellipse(0, -2, 62, 31, 0, 0, 7); c.fill();
  c.strokeStyle = `rgba(255,244,210,${.55 + .3 * live})`; c.lineWidth = 4;
  c.beginPath(); c.ellipse(0, 0, 80, 44, 0, 0, 7); c.stroke();
  c.restore();
}
