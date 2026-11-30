// A camera that tilts between a wall (a vertical image) and the ground in front of it, so a scene can go from wall to floor without a cut.
import { W, H, lerp, seg, ss, eio } from './common.js';
export function pitchView(c, wallImg, groundImg, o) {
  const { th, camY, camZ, f = 1600, d = 1600, wallBase = H, zG = 1200, bg = '#1a100a', wallA = 1, gW = 1080 } = o;
  c.save(); c.fillStyle = bg; c.fillRect(0, 0, W, H); c.imageSmoothingQuality = 'high';
  const cs = Math.cos(th), sn = Math.sin(th), st = 2, wW = wallImg.width;
  for (let y = 0; y < H; y += st) {
    const v = y + st / 2 - 960, dy = -v * cs - f * sn, dz = f * cs - v * sn;
    let sW = Infinity, sG = Infinity, yW = 0, zGh = 0;
    if (dz > 1e-6) { const s = (d - camZ) / dz, yy = camY + s * dy; if (yy >= 0 && yy <= wallBase) { sW = s; yW = yy; } }
    if (dy < -1e-6) { const s = camY / -dy; sG = s; zGh = camZ + s * dz; }
    const groundFirst = sG < sW || wallA < 1;
    if (sG < Infinity && (groundFirst || zGh <= d)) { const row = 960 - (zGh - zG); if (row >= 0 && row < H) { const s = sG; c.globalAlpha = 1; c.drawImage(groundImg, gW / 2 - 540 * s + (groundImg.width - gW) / 2, row, 1080 * s, 1, 0, y, W, st); } }
    if (sW < Infinity && (sW <= sG || zGh > d) && wallA > 0) { const s = sW, row = wallBase - yW; c.globalAlpha = wallA; c.drawImage(wallImg, wW / 2 - 540 * s, row, 1080 * s, 1, 0, y, W, st); }
  }
  c.restore();
}
export const tiltAt = (k, wallBase = H, zG = 1200, f = 1600, d = 1600) => { const e = eio(k); return { th: e * Math.PI / 2, camY: lerp(wallBase - 960, f, e), camZ: lerp(d - f, zG, e), wallA: 1 - ss(seg(e, .55, .98)), wallBase, zG, f, d }; };
