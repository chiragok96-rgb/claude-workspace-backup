// ── 6. ଠିକ୍ ଆମ ଘର ପରି — the same thing, in an ordinary Puri lane.  (17.07 – 21.81)
// Limewash, red-oxide plinth, wooden doors. Two doors, one lane: the bride leaves the first,
// and the mother is already standing in the second. THE ARC IS THE DOORWAY ARCH she stands in.
import { W, H, clamp, lerp, seg, ss, eo, hh, mk, glow } from './common.js';
import { wall, WALL } from './sc_lane.js';
import { motherStanding, setLook } from './sc_people.js';
import * as K from './arc.js';

export function sc6(c, t, a) {
  const pan = 620 - 540 + 160 + lerp(-70, 70, ss(seg(t, 17.0, 22.9)));   // one slow drift; door 1 stays near centre
  wall(c, t, { pan, shut: i => (i === 0 ? ss(seg(t, 19.0, 20.4)) : 0), dusk: .1, openDoor: 1, lit: ss(seg(t, 19.6, 21.6)) });
  const g = WALL.gap, st = WALL.street;
  // the bride, leaving the first door with her bundle — small, already at the lane's edge
  const walk = ss(seg(t, 17.3, 21.5)), bx = lerp(452, 206, walk);
  setLook({ saree: '#b4302a', sareeD: '#86201b', border: '#dcb158', crown: false, skin: '#ad7149' });
  c.save(); c.globalAlpha = .95 - .35 * walk;
  motherStanding(c, bx, st + 6, .50 - .06 * walk, { t, wind: .8 });
  c.restore();
  // ── THE ARCH of the second door, and the mother waiting inside it
  const dx = 1 * g - pan + 160, dy = st - WALL.doorH;
  const lit = ss(seg(t, 19.6, 21.6));
  c.save();
  c.beginPath(); c.rect(dx, dy - 90, WALL.doorW, WALL.doorH + 90); c.clip();
  const gg = c.createLinearGradient(0, dy, 0, st);
  gg.addColorStop(0, `rgba(78,40,18,${.9})`); gg.addColorStop(1, `rgba(150,86,34,${.55 + .4 * lit})`);
  c.fillStyle = gg; c.fillRect(dx, dy, WALL.doorW, WALL.doorH);
  setLook({ saree: '#9d2b1f', sareeD: '#73190f', border: '#e0b85c', crown: false, skin: '#b07a52' });
  motherStanding(c, dx + WALL.doorW * .60, st - 2, .62, { t, wind: .25 });
  c.restore();
  // the arch itself, lime-painted round the opening — the carrier
  const q = K.pts({ ...a, cx: dx + WALL.doorW / 2, cy: dy + 10 }, 90);
  c.save(); c.lineCap = 'round';
  c.strokeStyle = 'rgba(42,22,12,.5)'; c.lineWidth = 26;
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.strokeStyle = 'rgba(250,244,228,.92)'; c.lineWidth = 15;
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.strokeStyle = 'rgba(196,32,26,.9)'; c.lineWidth = 5;
  c.beginPath(); q.forEach((p, i) => i ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1])); c.stroke();
  c.restore();
  glow(c, dx + WALL.doorW / 2, st - 180, 420, .4 * lit, '255,168,74');
  // the lane's own light: a low sun from the left, and the street
  const sg = c.createLinearGradient(0, st, 0, H);
  sg.addColorStop(0, '#9a8468'); sg.addColorStop(.3, '#6d5a42'); sg.addColorStop(1, '#2e2418');
  c.fillStyle = sg; c.fillRect(0, st, W, H - st);
  c.save(); c.globalAlpha = .3; c.fillStyle = '#f6e9cc';
  c.beginPath(); c.ellipse(dx + WALL.doorW / 2, st + 70, 170, 46, 0, 0, 7); c.fill(); c.restore();
  const vg = c.createRadialGradient(540, 940, 480, 540, 940, 1260);
  vg.addColorStop(0, 'rgba(30,18,8,0)'); vg.addColorStop(1, 'rgba(30,18,8,.55)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
}
