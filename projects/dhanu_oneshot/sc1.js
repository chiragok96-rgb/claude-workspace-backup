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
  const live = 1 - .9 * ss(seg(t, 2.5, 3.45));
  c.fillStyle = '#0a0402'; c.fillRect(0, 0, W, H);
  c.save(); c.globalAlpha = .95; c.drawImage(wall(), -20, 60, 1120, 1240); c.restore();
  const dk = c.createLinearGradient(0, 0, 0, H);
  dk.addColorStop(0, 'rgba(7,3,1,.95)'); dk.addColorStop(.46, 'rgba(7,3,1,.6)'); dk.addColorStop(1, 'rgba(7,3,1,.3)');
  c.fillStyle = dk; c.fillRect(0, 0, W, H);
  glow(c, 236, 1000, 820, 1.05 * live, '255,146,56');
  glow(c, 300, 1220, 520, .55 * live, '255,176,86');
  const plate = B3.render({ t, lift: (1 - seat) * 1.25, live, cam: [-3.1, 3.9, 19.4], look: [-.35, -.6, 0], fov: 26 });
  c.drawImage(plate, 0, 0, W, H);
  // the last steam, thinning as the lid seats
  const sm = (1 - seat) * (1 - ss(seg(t, 2.85, 3.4)));
  if (sm > .01) {
    c.save(); c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
    for (let i = 0; i < 7; i++) {
      const ph = i * 1.9 + t * .5, x0 = 612 + (i - 3) * 26;
      c.beginPath();
      for (let k = 0; k <= 26; k++) {
        const u = k / 26, y = 980 - u * 760, x = x0 + Math.sin(ph + u * 3.4) * (10 + u * 74) + Math.sin(ph * 2.1 + u * 7) * u * 22;
        k ? c.lineTo(x, y) : c.moveTo(x, y);
      }
      c.strokeStyle = `rgba(255,224,182,${.055 * sm})`; c.lineWidth = 16; c.stroke();
      c.strokeStyle = `rgba(255,236,206,${.05 * sm})`; c.lineWidth = 5; c.stroke();
    }
    c.restore();
  }
  // the rim catches the last of the fire — this is the carrier, lit
  K.stroke(c, a, { col: 'rgba(255,236,196,.55)', w: 4, taper: 0, u0: .52, u1: .96, alpha: .8 * (1 - .4 * (1 - live)) });
  glow(c, 540, 1360, 520, .26 * live, '255,132,44');
  vignette(c, .84, true);
}
