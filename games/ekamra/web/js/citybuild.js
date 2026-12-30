// Builds the geometry of one 100 m map tile from real footprints: houses, shops, lanes, compound walls, ghats, flyovers.
// Used inside city.worker.js. World frame: x east, y up, z south (metres).
import earcut from './earcut.js';
export const LAY = { plaster:0,dirty:1,algae:2,peel:3,mould:4,drip:5,cement:6,brick:7,laterite:8,mud:9,tileroof:10,thatch:11,tinrust:12,tin:13,roof:14,wood:15,shutter:16,gate:17,sandstone:18,darkstone:19,tiles:20,bark:21,palmbark:22,smooth:23,stone:24,greenmetal:25,stain:26,brickpatch:27,
  win_wood:32,win_shut:33,win_open:34,win_alu:35,win_grill:36,jali:37,doors:38,gateF:39,collapse:40,grille_a:41,rail_a:42,rail_b:43,shop_med:44,shop_kirana:45,shop_sweet:46,shop_cloth:47,shop_mobile:48,shop_hard:49,shop_books:50,shop_salon:51,shop_hotel:52,goods:53,ac:54,clothes:55,far:56,chita:57, signs:62, tube:63 };
const L = LAY;
const rngOf = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const PAL = [[238,226,194],[240,216,150],[234,190,176],[164,198,214],[174,208,182],[234,232,224],[238,196,156],[200,186,210],[218,168,86],[188,104,76],[200,210,148],[118,182,178],[184,180,172],[216,138,134],[112,154,196],[242,234,210],[226,204,160],[208,222,214]];
const ACC = [[122,42,36],[108,70,50],[236,232,222],[48,70,112],[52,100,74],[238,220,170],[150,60,44],[90,88,86]];
const WOOD = [[84,126,100],[126,88,64],[78,124,164],[226,224,216],[120,46,40],[120,120,118],[60,92,120],[160,120,80]];
const SHUT = [[92,122,158],[118,140,120],[150,152,154],[128,92,72],[70,106,92],[160,60,48],[176,164,130]];
const LIME = [[238,234,222],[226,214,184],[150,186,208],[214,160,96],[232,206,150],[196,120,92],[186,208,190]];
const WHITE = [255,255,255];
export class Mesh {
  constructor(max = 260000) { this.p = new Int16Array(max * 4); this.n = new Int8Array(max * 4); this.u = new Int16Array(max * 2); this.c = new Uint8Array(max * 4); this.i = new Uint32Array(max * 2); this.max = max; this.reset(0, 0); }
  reset(ox, oz) { this.v = 0; this.t = 0; this.ox = ox; this.oz = oz; this.ymin = 1e9; this.ymax = -1e9; }
  vert(x, y, z, nx, ny, nz, u, v, col, lay, ao = 1, top = 100) {
    const k = this.v++, a = k * 4, p = this.p, n = this.n, c = this.c; p[a] = (x - this.ox) * 256; p[a + 1] = y * 256; p[a + 2] = (z - this.oz) * 256; p[a + 3] = Math.min(127, top) * 256;
    n[a] = nx * 127; n[a + 1] = ny * 127; n[a + 2] = nz * 127; n[a + 3] = ao * 127; this.u[k * 2] = u * 256; this.u[k * 2 + 1] = v * 256; c[a] = col[0]; c[a + 1] = col[1]; c[a + 2] = col[2]; c[a + 3] = lay;
    if (y < this.ymin) this.ymin = y; if (y > this.ymax) this.ymax = y; return k;
  }
  tri(a, b, c) { this.i[this.t++] = a; this.i[this.t++] = b; this.i[this.t++] = c; }
  quad(a, b, c, d) { this.tri(a, b, c); this.tri(a, c, d); }
  out() { const i = this.v < 65536 ? new Uint16Array(this.i.subarray(0, this.t)) : this.i.slice(0, this.t); return { p: this.p.slice(0, this.v * 4), n: this.n.slice(0, this.v * 4), u: this.u.slice(0, this.v * 2), c: this.c.slice(0, this.v * 4), i, y0: this.ymin, y1: this.ymax, ox: this.ox, oz: this.oz }; }
}
// local frame of a wall seen from outside: X to the viewer's right, O outwards
class Frame {
  constructor(ax, az, bx, bz, base, top) { const dx = bx - ax, dz = bz - az, l = Math.hypot(dx, dz) || 1e-6; this.L = l; this.x0 = bx; this.z0 = bz; this.rx = -dx / l; this.rz = -dz / l; this.nx = dz / l; this.nz = -dx / l; this.base = base; this.top = top; }
  X(x, o) { return this.x0 + this.rx * x + this.nx * o; }
  Z(x, o) { return this.z0 + this.rz * x + this.nz * o; }
}
export class Builder {
  constructor(W) { this.W = W; this.S = new Mesh(); this.C = new Mesh(60000); this.G = new Mesh(60000); this.lamps = []; }
  H(x, z) { const g = this.W.hgt, u = (x - g[0]) / g[2], v = (z - g[1]) / g[2], i = Math.max(0, Math.min(g[3] - 2, Math.floor(u))), j = Math.max(0, Math.min(g[4] - 2, Math.floor(v))), fx = Math.max(0, Math.min(1, u - i)), fz = Math.max(0, Math.min(1, v - j)), h = this.W.a.hgt, k = j * g[3] + i, a = h[k], b = h[k + 1], c = h[k + g[3]], d = h[k + g[3] + 1]; return (fx + fz < 1 ? a + (b - a) * fx + (c - a) * fz : d + (c - d) * (1 - fx) + (b - d) * (1 - fz)) * .02; }
  // ---- primitives in a wall frame
  panel(M, f, x0, x1, y0, y1, o, col, lay, ao = 1, uv = 0, ao2 = ao) {   // uv: 0 metres, else [u0,vBottom,u1,vTop]
    if (x1 - x0 < .004 || y1 - y0 < .004) return; const n = [f.nx, 0, f.nz], b = f.base, t = f.top;
    const q = (x, y, k) => M.vert(f.X(x, o), y, f.Z(x, o), n[0], n[1], n[2], uv ? (k == 0 || k == 3 ? uv[0] : uv[2]) : x, uv ? (k < 2 ? uv[1] : uv[3]) : y - b, col, lay, k < 2 ? ao : ao2, t - y);
    const a = q(x0, y0, 0), c = q(x1, y0, 1), d = q(x1, y1, 2), e = q(x0, y1, 3); M.quad(a, c, d, e);
  }
  flat(M, f, x0, x1, o0, o1, y, up, col, lay, ao = 1, uv = 0) {
    const s = up ? 1 : -1, q = (x, o, k) => M.vert(f.X(x, o), y, f.Z(x, o), 0, s, 0, uv ? (k == 0 || k == 3 ? uv[0] : uv[2]) : x, uv ? (k < 2 ? uv[1] : uv[3]) : o, col, lay, ao, up ? 100 : 3); const a = q(x0, o1, 0), b = q(x1, o1, 1), c = q(x1, o0, 2), d = q(x0, o0, 3); up ? M.quad(a, b, c, d) : M.quad(a, d, c, b);
  }
  side(M, f, x, o0, o1, y0, y1, dir, col, lay, ao = 1, uv = 0) {   // dir +1 faces the viewer's right
    const nx = f.rx * dir, nz = f.rz * dir, b = f.base, q = (o, y, k) => M.vert(f.X(x, o), y, f.Z(x, o), nx, 0, nz, uv ? (k == 0 || k == 3 ? uv[0] : uv[2]) : o, uv ? (k < 2 ? uv[1] : uv[3]) : y - b, col, lay, ao, f.top - y); const A = dir > 0 ? o1 : o0, B = dir > 0 ? o0 : o1; M.quad(q(A, y0, 0), q(B, y0, 1), q(B, y1, 2), q(A, y1, 3));
  }
  box(M, f, x0, x1, y0, y1, o0, o1, col, lay, ao = 1, bot = true, top = true) {
    this.panel(M, f, x0, x1, y0, y1, o1, col, lay, ao); this.side(M, f, x0, o0, o1, y0, y1, -1, col, lay, ao * .9); this.side(M, f, x1, o0, o1, y0, y1, 1, col, lay, ao * .9); if (top) this.flat(M, f, x0, x1, o0, o1, y1, 1, col, lay, ao); if (bot) this.flat(M, f, x0, x1, o0, o1, y0, 0, col, lay, ao * .5);
  }
  // free box / cylinder in world space
  wbox(M, cx, cz, y0, y1, sx, sz, rot, col, lay, ao = 1, top = true) {
    const c = Math.cos(rot), s = Math.sin(rot), P = [[-sx, -sz], [sx, -sz], [sx, sz], [-sx, sz]].map(([a, b]) => [cx + a * c + b * s, cz - a * s + b * c]);
    for (let i = 0; i < 4; i++) { const a = P[(i + 1) % 4], b = P[i], f = new Frame(a[0], a[1], b[0], b[1], y0, y1); f.nx = -f.nx; f.nz = -f.nz; const g = new Frame(b[0], b[1], a[0], a[1], y0, y1); this.panel(M, g, 0, g.L, y0, y1, 0, col, lay, ao); }
    if (top) { const q = P.map(p => M.vert(p[0], y1, p[1], 0, 1, 0, p[0] - cx, p[1] - cz, col, lay, ao)); M.quad(q[3], q[2], q[1], q[0]); }
  }
  cyl(M, cx, cz, y0, y1, r0, r1, n, col, lay, ao = 1, cap = true) {
    const a = []; for (let i = 0; i <= n; i++) { const t = i / n * 6.28319, c = Math.cos(t), s = Math.sin(t); a.push(M.vert(cx + c * r0, y0, cz + s * r0, c, 0, s, i / n * 6.28 * r0, 0, col, lay, ao * .8, y1 - y0), M.vert(cx + c * r1, y1, cz + s * r1, c, .15, s, i / n * 6.28 * r0, y1 - y0, col, lay, ao, 0)); }
    for (let i = 0; i < n; i++) M.quad(a[2 * i], a[2 * i + 1], a[2 * i + 3], a[2 * i + 2]);
    if (cap) { const m = M.vert(cx, y1, cz, 0, 1, 0, 0, 0, col, lay, ao); let p = -1; for (let i = 0; i <= n; i++) { const t = i / n * 6.28319, k = M.vert(cx + Math.cos(t) * r1, y1, cz + Math.sin(t) * r1, 0, 1, 0, Math.cos(t) * r1, Math.sin(t) * r1, col, lay, ao); if (i) M.tri(m, k, p); p = k; } }
  }
  // ---- wall with openings. ops: [{x0,x1,y0,y1}] sorted by x, one per column per floor
  wallBand(f, x0, x1, y0, y1, ops, col, lay, ao0 = 1, ao1 = 1) {
    let x = x0; const M = this.S; for (const o of ops) { this.panel(M, f, x, o.x0, y0, y1, 0, col, lay, ao0, 0, ao1); this.panel(M, f, o.x0, o.x1, y0, o.y0, 0, col, lay, ao0, 0, ao1); this.panel(M, f, o.x0, o.x1, o.y1, y1, 0, col, lay, ao0, 0, ao1 * .8); x = o.x1; } this.panel(M, f, x, x1, y0, y1, 0, col, lay, ao0, 0, ao1);
  }
  reveal(f, o, d, col, lay) { const M = this.S; this.side(M, f, o.x0, -d, 0, o.y0, o.y1, 1, col, lay, .72); this.side(M, f, o.x1, -d, 0, o.y0, o.y1, -1, col, lay, .72); this.flat(M, f, o.x0, o.x1, -d, 0, o.y0, 1, col, lay, .85); this.flat(M, f, o.x0, o.x1, -d, 0, o.y1, 0, col, lay, .45); }
  door(f, o, tint, old, d = .14) { this.panel(this.S, f, o.x0, o.x1, o.y0, o.y1, -d, tint, L.doors, .7, old ? [.5, 1, 1, 0] : [0, 1, .5, 0]); }
  chajja(f, o, out, col, st) { const x0 = o.x0 - .16, x1 = o.x1 + .16, y = o.y1 + .06, M = this.S; this.box(M, f, x0, x1, y, y + .075, 0, out, col, L.dirty, 1); if (st == 1) { this.box(M, f, x0, x0 + .08, o.y0 - .08, y, 0, out * .7, col, L.dirty, .95); this.box(M, f, x1 - .08, x1, o.y0 - .08, y, 0, out * .7, col, L.dirty, .95); this.box(M, f, x0, x1, o.y0 - .14, o.y0 - .08, 0, out * .7, col, L.dirty, .95); } else this.box(M, f, x0 + .08, x1 - .08, o.y0 - .07, o.y0 - .01, 0, .09, col, L.dirty, 1, true, true); }
  poly(M, P, y, col, lay, ao, flip = false) {
    const fl = []; for (const p of P) fl.push(p[0], p[1]); const T = earcut(fl), k0 = M.v; for (const p of P) M.vert(p[0], y, p[1], 0, flip ? -1 : 1, 0, p[0] - M.ox, p[1] - M.oz, col, lay, ao, 60);
    for (let i = 0; i < T.length; i += 3) { const [a, b, c] = [T[i], T[i + 1], T[i + 2]], cr = (P[b][0] - P[a][0]) * (P[c][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[c][0] - P[a][0]); (cr > 0) != flip ? M.tri(k0 + a, k0 + c, k0 + b) : M.tri(k0 + a, k0 + b, k0 + c); }
  }
  // ---- one building
  building(k, near) {
    const a = this.W.a, h8 = a.bHead, q = k * 8, n = h8[q], ty = h8[q + 1], H = h8[q + 2] / 4, front = h8[q + 3], seed = h8[q + 4] | h8[q + 5] << 8, fl = h8[q + 6], shop = h8[q + 7], o = a.bVo[k], P = [], E = [];
    for (let i = 0; i < n; i++) { P.push([a.bVert[(o + i) * 2] / 16, a.bVert[(o + i) * 2 + 1] / 16]); E.push(a.bEdge[o + i]); }
    let g = 1e9, gm = -1e9; for (const p of P) { const y = this.H(p[0], p[1]); g = Math.min(g, y); gm = Math.max(gm, y); }
    const b = { P, E, n, ty, H, front, seed, main: fl & 1, old: fl >> 1 & 1, shop, g, gm, r: rngOf(seed * 7919 + k * 31 + 17), k };
    if (ty == 7) return this.kiosk(b, near); if (ty == 0 && H < 7.5) return this.oldHouse(b, near); this.rcc(b, near);
  }
  edges(b, fn) { const { P, n } = b; for (let i = 0; i < n; i++) { const p = P[i], q = P[(i + 1) % n]; if (Math.hypot(p[0] - q[0], p[1] - q[1]) > .12) fn(i, p, q); } }
  rcc(b, near) {
    const { r, P, E, ty } = b, S = this.S, plinth = b.gm + (ty == 2 || ty == 4 ? .22 : .42), par = .85, body = Math.max(2.6, b.H - par), n = Math.max(1, Math.round(body / 3.1)), fh = Math.min(3.7, body / n), roofY = plinth + n * fh, top = roofY + par;
    let col = PAL[Math.floor(r() * PAL.length)], acc = ACC[Math.floor(r() * ACC.length)], wood = WOOD[Math.floor(r() * WOOD.length)]; const st = r(); let lay = st < .52 ? L.plaster : st < .72 ? L.dirty : st < .80 ? L.peel : st < .87 ? L.mould : L.cement; if (lay == L.cement) col = WHITE;
    if (ty == 5) { col = [226, 180, 98]; acc = [128, 48, 38]; lay = r() < .6 ? L.dirty : L.plaster; wood = [96, 120, 96]; } if (ty == 8) { col = r() < .5 ? [234, 214, 170] : [224, 150, 116]; acc = [134, 50, 40]; lay = L.plaster; } if (ty == 4 && r() < .5) { col = [214, 214, 212]; lay = L.tiles; }
    const sl = r(), sideLay = lay == L.cement ? (r() < .5 ? L.brick : L.cement) : sl < .22 ? L.brick : sl < .42 ? L.cement : lay == L.tiles ? L.dirty : lay, sideCol = sideLay == L.brick || sideLay == L.cement ? WHITE : col, band = r() < .65, chSt = r() < .22 ? 1 : 0, chOut = .42 + r() * .22, winT = [L.win_wood, L.win_wood, L.win_alu, L.win_grill, L.win_shut, L.win_open][Math.floor(r() * 6)], railT = [L.rail_a, L.rail_a, L.rail_b, -1, L.grille_a][Math.floor(r() * 5)], unfinished = r() < .24 && n < 4;
    this.edges(b, (i, p, q) => {
      const f = new Frame(p[0], p[1], q[0], q[1], plinth, top), e = E[i], open = e & 1, rd = e >> 1, isF = i == b.front, w = f.L, cl = isF || (rd >= 3 && w > 4) ? col : sideCol, ly = isF || (rd >= 3 && w > 4) ? lay : sideLay;
      this.panel(S, f, 0, w, b.g - .5, plinth, .04, isF ? acc : [150, 146, 140], L.dirty, .7, 0, .9);
      if (!open || w < 1.5) { this.panel(S, f, 0, w, plinth, top, 0, cl, ly, open ? .92 : .7, 0, 1); }
      else if (!near) { const nb = Math.max(1, Math.round(w / 3.1)), fr = Math.floor(b.seed % 4); this.panel(S, f, 0, w, plinth, roofY, 0, cl == WHITE ? [196, 190, 182] : cl, L.far, .95, [fr / 4, 1, fr / 4 + nb / 4, 1 - n / 4]); this.panel(S, f, 0, w, roofY, top, 0, cl, ly, 1); if (isF && (ty == 2 || ty == 4)) this.sign(f, .1, w - .1, plinth + fh - .75, plinth + fh, .1, b, 0); }
      else for (let j = 0; j < n; j++) this.floor(b, f, j, plinth + j * fh, fh, cl, ly, { acc, wood, isF, rd, chSt, chOut, winT, railT, band, n, i });
      if (near && open) { this.panel(S, f, 0, w, roofY, top - .06, 0, cl, ly, 1, 0, 1); this.box(S, f, -.04, w + .04, top - .06, top + .02, -.16, .05, band ? acc : [206, 202, 194], L.dirty, 1); if (w > 3) { if (r() < .5) { const x = r() < .5 ? .18 : w - .3; this.box(S, f, x, x + .09, b.g, roofY + .1, 0, .1, [186, 184, 178], L.plaster, .9, false, false); } } }
      const inn = new Frame(q[0], q[1], p[0], p[1], roofY, top); this.panel(S, inn, 0, inn.L, roofY, top, .14, cl == WHITE ? [170, 166, 160] : cl, L.dirty, .75, 0, 1);
    });
    this.poly(S, P, roofY, [246, 242, 232], L.stain, 1); if (near) this.roof(b, roofY, top, col, unfinished, n); else if (b.H > 5) { const c = this.cen(P), a = Math.atan2(-(P[1][1] - P[0][1]), P[1][0] - P[0][0]); this.wbox(S, c[0], c[1], roofY, roofY + 2.4, 1.3, 1.6, a, col, L.dirty); }
  }
  cen(P) { let x = 0, z = 0, A = 0; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length], c = p[0] * q[1] - q[0] * p[1]; A += c; x += (p[0] + q[0]) * c; z += (p[1] + q[1]) * c; } return Math.abs(A) < 1e-3 ? P[0] : [x / (3 * A), z / (3 * A)]; }
  inside(P, x, z) { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > z) != (P[j][1] > z) && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; }
  roof(b, y, top, col, unfinished, n) {
    const { P, r } = b, S = this.S, c = this.cen(P), a = Math.atan2(-(P[1][1] - P[0][1]), P[1][0] - P[0][0]), ok = (x, z, m) => [[m, m], [-m, m], [m, -m], [-m, -m]].every(d => this.inside(P, x + d[0], z + d[1]));
    let mum = false; if (ok(c[0], c[1], 1.9) && r() < .75) { mum = true; this.wbox(S, c[0], c[1], y, y + 2.35, 1.35, 1.7, a, col, L.dirty, .95); this.wbox(S, c[0], c[1], y + 2.35, y + 2.45, 1.5, 1.85, a, [190, 186, 178], L.stain); }
    const tk = r(); for (let t = 0; t < 5 && tk < .8; t++) { const p = P[Math.floor(r() * P.length)], x = p[0] + (c[0] - p[0]) * (.3 + r() * .25), z = p[1] + (c[1] - p[1]) * (.3 + r() * .25); if (!ok(x, z, .7) || (mum && Math.hypot(x - c[0], z - c[1]) < 2.8)) continue; this.wbox(S, x, z, y, y + .35, .65, .65, a, [170, 166, 158], L.brick, .8); const rr = .5 + r() * .15, cc = tk < .62 ? [34, 34, 36] : [214, 214, 208]; this.cyl(S, x, z, y + .35, y + 1.5, rr, rr, 12, cc, L.tin, 1, false); this.cyl(S, x, z, y + 1.5, y + 1.68, rr, rr * .45, 12, cc, L.plaster, 1); break; }
    if (unfinished) for (const p of P) { const x = p[0] + (c[0] - p[0]) * .07, z = p[1] + (c[1] - p[1]) * .07; if (!this.inside(P, x, z)) continue; this.wbox(S, x, z, y, top + .5, .13, .13, a, WHITE, L.cement); for (const d of [[-.08, -.08], [.08, -.08], [.08, .08], [-.08, .08]]) this.wbox(S, x + d[0], z + d[1], top + .5, top + 1.15 + r() * .3, .008, .008, a, [128, 70, 46], L.tinrust, 1, false); }
    if (r() < .3 && P.length >= 4) { const p = P[0], q = P[1], w = Math.hypot(p[0] - q[0], p[1] - q[1]); if (w > 4.5) { const f = new Frame(p[0], p[1], q[0], q[1], y, top), x = 1 + r() * (w - 4.2); this.panel(this.C, f, x, x + 3, y + .3, y + 1.8, -1.2, WHITE, L.clothes, 1, [0, 1, 1, 0]); } }
    if (r() < .28) { const p = P[Math.floor(r() * P.length)], x = p[0] + (c[0] - p[0]) * .2, z = p[1] + (c[1] - p[1]) * .2; this.wbox(S, x, z, y, y + 1.3, .025, .025, 0, [150, 150, 150], L.tin); const m = S.v, t = 10; S.vert(x, y + 1.35, z, .4, .5, .77, 0, 0, [200, 200, 200], L.plaster, .8); for (let i = 0; i <= t; i++) { const q = i / t * 6.283; S.vert(x + Math.cos(q) * .36, y + 1.45 + Math.sin(q) * .3, z + .12 + Math.sin(q) * -.14, .4, .5, .77, 0, 0, [214, 214, 212], L.plaster); if (i) S.tri(m, m + i, m + i + 1); } }
  }
  sign(f, x0, x1, y0, y1, o, b, j) {   // shop board; keeps the 4:1 artwork undistorted
    const R0 = [[0, 1, 2, 3, 33, 37, 38, 39], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14], [15, 16, 17, 18], [19, 20, 21], [22, 23], [24, 25], [26, 27], [28, 29, 30], [31, 32]][b.shop % 11], id = R0[(b.seed + j * 5) % R0.length], u = (id % 4) / 4, v = Math.floor(id / 4) / 16, w = x1 - x0, h = y1 - y0, nm = Math.max(1, Math.round(w / (h * 4.6))), S = this.S;
    this.box(S, f, x0, x1, y0, y1, 0, o - .012, [70, 70, 72], L.plaster, .9); const sw = Math.min(w / nm, h * 5.2); for (let i = 0; i < nm; i++) { const c = x0 + (i + .5) * w / nm; const id2 = R0[(b.seed + j * 5 + i) % R0.length], u2 = (id2 % 4) / 4, v2 = Math.floor(id2 / 4) / 16; this.panel(S, f, c - sw / 2 + .02, c + sw / 2 - .02, y0 + .02, y1 - .02, o, WHITE, L.signs, 1, [u2, v2 + 1 / 16, u2 + .25, v2]); }
  }
  floor(b, f, j, y, fh, col, lay, o) {
    const { r, ty } = b, S = this.S, w = f.L, shopF = j == 0 && o.isF && (ty == 2 || ty == 4) && w > 2.2;
    if (shopF) return this.shops(b, f, y, fh, col, lay, o);
    const nb = Math.max(1, Math.round(w / 3.05)), bw = w / nb, ops = [], yt = y + fh; let bal = null;
    if (j > 0 && o.isF && o.rd < 4 && w > 3 && r() < (ty == 3 ? .95 : .62)) { const nn = r() < .55 ? nb : Math.max(1, Math.floor(nb / 2)), s = r() < .5 ? 0 : nb - nn; bal = [s, s + nn]; }
    const ver = j == 0 && o.isF && ty != 5 && w > 3.4 && r() < .5;   // grilled veranda
    if (ver) {
      const x0 = .28, x1 = w - .28, y1 = yt - .5, d = 1.15, op = { x0, x1, y0: y + .02, y1 }; this.wallBand(f, 0, w, y, yt, [op], col, lay, .85, 1); this.side(S, f, x0, -d, 0, op.y0, y1, 1, col, L.dirty, .5); this.side(S, f, x1, -d, 0, op.y0, y1, -1, col, L.dirty, .5); this.flat(S, f, x0, x1, -d, 0, op.y0, 1, [150, 84, 66], L.tiles, .6); this.flat(S, f, x0, x1, -d, 0, y1, 0, [200, 200, 196], L.dirty, .35); this.panel(S, f, x0, x1, op.y0, y1, -d, col, lay, .45, 0, .5);
      const dx = x0 + .4 + r() * Math.max(.1, x1 - x0 - 2); this.panel(S, f, dx, dx + 1.02, op.y0, op.y0 + 2.1, -d + .03, o.wood, L.doors, .5, [.5, 1, 1, 0]); if (x1 - dx > 2.9) this.panel(S, f, dx + 1.5, dx + 2.8, op.y0 + .85, op.y0 + 2.1, -d + .03, o.wood, o.winT, .5, [0, 1, 1, 0]);
      const gt = r() < .5 ? L.grille_a : L.collapse, reps = Math.max(1, Math.round((x1 - x0) / (gt == L.collapse ? 2.4 : 1.2))), ry = gt == L.collapse ? 1 : Math.max(1, Math.round((y1 - y - .02) / 1.2)); if (r() < .4) this.panel(S, f, x0, x1, op.y0, op.y0 + .75, -.05, col, lay, .9); this.panel(this.C, f, x0, x1, op.y0, y1, -.06, o.wood, gt, .85, [0, ry, reps, 0]); this.box(S, f, x0 - .2, x1 + .2, y1 + .1, y1 + .18, 0, .55, o.band ? o.acc : [206, 202, 194], L.dirty); this.steps(f, dx + .5, y, 1.5, o.acc); return;
    }
    for (let i = 0; i < nb; i++) {
      const x = i * bw, c = x + bw / 2 + (r() - .5) * Math.min(.5, bw * .12), q = r(), dens = o.isF ? .92 : ty == 3 ? .85 : .58; if (bw < 1.7) continue; const onB = bal && i >= bal[0] && i < bal[1];
      if (j == 0 && o.isF && i == Math.floor(nb / 2) || (onB && i == bal[0])) { const dw = Math.min(1.05, bw - .5); ops.push({ x0: c - dw / 2, x1: c + dw / 2, y0: y + .02, y1: y + 2.12, t: 'd' }); continue; }
      if (q > dens) { if (q > .97 && bw > 1.2) ops.push({ x0: c - .3, x1: c + .3, y0: y + 1.85, y1: y + 2.35, t: 'v' }); continue; }
      const ww = Math.min(bw - .6, o.winT == L.win_alu ? 1.7 : 1.4) * (o.isF ? 1 : .85), hh = Math.min(1.35, fh - 1.4); ops.push({ x0: c - ww / 2, x1: c + ww / 2, y0: y + .88, y1: y + .88 + hh, t: 'w' });
    }
    this.wallBand(f, 0, w, y, yt, ops, col, lay, j == 0 ? .82 : .95, 1);
    if (o.band && o.isF) this.box(S, f, -.03, w + .03, yt - .12, yt + .05, 0, .07, o.acc, L.dirty, 1);
    for (const p of ops) {
      if (p.t == 'd') { this.reveal(f, p, .14, col, lay); this.door(f, p, o.wood, b.old || r() < .4); if (j == 0) { this.chajja(f, p, o.chOut + .15, o.band ? o.acc : [206, 202, 194], 0); this.steps(f, (p.x0 + p.x1) / 2, y, 1.4, o.acc); } }
      else if (p.t == 'v') { this.reveal(f, p, .1, col, lay); this.panel(S, f, p.x0, p.x1, p.y0, p.y1, -.1, WHITE, L.jali, .6, [0, .5, .75, 0]); }
      else { this.reveal(f, p, .13, col, lay); this.panel(S, f, p.x0, p.x1, p.y0, p.y1, -.13, o.wood, o.winT, .72, [0, 1, 1, 0]); this.chajja(f, p, o.chOut, o.band ? o.acc : [206, 202, 194], o.chSt); if (r() < (ty == 3 || ty == 4 ? .3 : .09) && p.x1 + 1.1 < w) { const x = p.x1 + .15; this.box(S, f, x, x + .82, p.y0 - .1, p.y0 + .5, .06, .4, [214, 212, 204], L.plaster, .9); this.panel(S, f, x + .02, x + .8, p.y0 - .08, p.y0 + .48, .402, WHITE, L.ac, 1, [0, .62, 1, 0]); } }
    }
    if (bal) {
      const x0 = bal[0] * bw + .05, x1 = bal[1] * bw - .05, d = Math.min(1.15, .8 + r() * .3), bc = o.band ? o.acc : [206, 202, 194]; this.box(S, f, x0, x1, y - .13, y, 0, d, bc, L.dirty, 1);
      if (o.railT < 0) { this.box(S, f, x0, x1, y, y + .95, d - .1, d, col, lay, 1, false); this.side(S, f, x0, 0, d, y, y + .95, -1, col, lay); this.side(S, f, x1, 0, d, y, y + .95, 1, col, lay); this.panel(S, new Frame(f.X(x0, d - .1), f.Z(x0, d - .1), f.X(x1, d - .1), f.Z(x1, d - .1), y, y + 1), 0, x1 - x0, y, y + .95, 0, col, lay, .7); }
      else { const uw = o.railT == L.grille_a ? 4.8 : 1.2, rp = Math.max(1, Math.round((x1 - x0) / 1.2)), t = o.railT == L.grille_a ? [0, .8, rp, 0] : [0, 1, rp, 0], dr = d < 1 ? .8 : 1; for (const m of [0]) { this.panel(this.C, f, x0, x1, y, y + .98, d - .04, o.railT == L.rail_b ? bc : o.wood, o.railT, .95, t); this.side(this.C, f, x0, 0, d, y, y + .98, -1, o.wood, o.railT, .9, [0, t[1], dr, 0]); this.side(this.C, f, x1, 0, d, y, y + .98, 1, o.wood, o.railT, .9, [0, t[1], dr, 0]); } }
      if (ty == 3 || r() < .35) { this.box(S, f, x0, x0 + .2, y, yt - .13, d - .2, d, col, lay, .95, false, false); this.box(S, f, x1 - .2, x1, y, yt - .13, d - .2, d, col, lay, .95, false, false); } if (j == o.n - 1) this.box(S, f, x0 - .1, x1 + .1, yt - .06, yt + .06, 0, d + .1, bc, L.dirty, 1);
      if (r() < .3 && x1 - x0 > 2.6) this.panel(this.C, f, x0 + .3, x0 + 2.5, y + .75, y + 1.85, d - .12, WHITE, L.clothes, .9, [0, 1, 1, 0]);
    }
  }
  steps(f, x, y, w, col) { const g = this.H(f.X(x, .8), f.Z(x, .8)), n = Math.min(5, Math.ceil((y - g) / .17)); for (let i = 0; i < n; i++) this.box(this.S, f, x - w / 2, x + w / 2, g - .1, y - .02 - i * .17, 0, .28 + i * .28, i == 0 ? col : [176, 170, 160], L.stain, .9, false); }
  shops(b, f, y, fh, col, lay, o) {
    const { r } = b, S = this.S, w = f.L, nb = Math.max(1, Math.round(w / 3.1)), bw = w / nb, yt = y + fh, dy = Math.min(2.35, fh - .75), ops = [], hasA = r() < .5, out = o.rd >= 4 ? .35 : .85;
    for (let i = 0; i < nb; i++) ops.push({ x0: i * bw + .14, x1: (i + 1) * bw - .14, y0: y + .01, y1: y + dy }); this.wallBand(f, 0, w, y, yt, ops, col, lay, .9, 1);
    const g = this.H(f.X(w / 2, .5), f.Z(w / 2, .5)); this.box(S, f, 0, w, g - .3, y, 0, out, [178, 172, 162], L.stain, .92, false); if (y - g > .3) this.box(S, f, .2, w - .2, g - .3, (y + g) / 2, out, out + .3, [170, 165, 155], L.stain, .9, false);
    const kinds = [[L.shop_kirana, L.shop_kirana, L.shop_books, L.shop_hard], [L.shop_sweet], [L.shop_hotel, L.shop_sweet], [L.shop_med], [L.shop_cloth], [L.shop_mobile], [L.shop_mobile], [L.shop_books], [L.shop_salon], [L.shop_hard], [L.shop_books]][b.shop % 11];
    ops.forEach((p, i) => {
      const closed = r() < .27, wd = p.x1 - p.x0; if (closed) { this.reveal(f, p, .1, col, lay); this.panel(S, f, p.x0, p.x1, p.y0, p.y1, -.1, SHUT[Math.floor(r() * SHUT.length)], L.shutter, .8); }
      else {
        const d = 2.1, k = kinds[Math.floor(r() * kinds.length)], ic = [226, 222, 208]; this.side(S, f, p.x0, -d, 0, p.y0, p.y1, 1, ic, L.plaster, .62); this.side(S, f, p.x1, -d, 0, p.y0, p.y1, -1, ic, L.plaster, .62); this.flat(S, f, p.x0, p.x1, -d, 0, p.y0, 1, [190, 180, 166], L.tiles, .6); this.flat(S, f, p.x0, p.x1, -d, 0, p.y1, 0, ic, L.plaster, .5); this.panel(S, f, p.x0, p.x1, p.y0, p.y1, -d, WHITE, k, .7, [0, 1, wd / 3, 0]);
        this.box(S, f, p.x0 + wd * .3, p.x1 - wd * .3, p.y1 - .09, p.y1 - .045, -d * .5 - .03, -d * .5 + .03, WHITE, L.tube, 1, true, false); const cs = r(); if (cs < .8) { const cx1 = p.x1 - (cs < .4 ? .75 : 0), sw = b.shop == 1 ? L.shop_sweet : L.tiles; this.box(S, f, p.x0, cx1, p.y0, p.y0 + .92, -.75, -.3, [196, 160, 120], L.wood, .8, false); this.panel(S, f, p.x0 + .02, cx1 - .02, p.y0 + .04, p.y0 + .88, -.295, b.shop == 1 ? WHITE : SHUT[(b.seed + i) % 7], sw, .85, b.shop == 1 ? [0, 1, (cx1 - p.x0) / 3, .45] : 0); }
        if ((k == L.shop_kirana || r() < .25) && r() < .75) this.panel(this.C, f, p.x0 + .1, p.x0 + Math.min(1.7, wd - .1), p.y1 - 1.15, p.y1, -.16, WHITE, L.goods, .85, [0, .75, 1, 0]); this.box(S, f, p.x0, p.x1, p.y1 - .02, p.y1 + .2, -.02, .16, SHUT[(b.seed + i) % 7], L.shutter, .8);
      }
    });
    this.sign(f, .06, w - .06, y + dy + .08, yt - .04, .14, b, 0);
    if (hasA && o.rd < 4) { const y1 = y + dy + .02, a = 1.25, dr = .42, cc = r() < .4 ? WHITE : [[60, 96, 150], [196, 70, 40], [60, 120, 80], [220, 170, 50]][Math.floor(r() * 4)], ly = cc == WHITE ? L.tinrust : L.tin, M = S, nx = f.nx * .32, nz = f.nz * .32, q = (x, oo, yy, u, s) => M.vert(f.X(x, oo), yy, f.Z(x, oo), nx * s, .95 * s, nz * s, x, u, cc, ly, s > 0 ? 1 : .45), A = [q(.05, a, y1 - dr, 0, 1), q(w - .05, a, y1 - dr, 0, 1), q(w - .05, .1, y1, a, 1), q(.05, .1, y1, a, 1)]; M.quad(...A); const B = [q(.05, a, y1 - dr - .012, 0, -1), q(.05, .1, y1 - .012, a, -1), q(w - .05, .1, y1 - .012, a, -1), q(w - .05, a, y1 - dr - .012, 0, -1)]; M.quad(...B); for (const x of [.1, w - .14]) this.box(S, f, x, x + .04, g, y1 - dr, a - .08, a - .04, [90, 90, 92], L.plaster, .9, false, false); }
  }
  // ---- old Odia house: lime-washed walls, jhoti-chita, pitched roof, raised pinda with posts
  rect(P) { let best = null; for (let i = 0; i < P.length; i++) { const p = P[i], q = P[(i + 1) % P.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 1.2) continue; const c = (q[0] - p[0]) / l, s = (q[1] - p[1]) / l; let a0 = 1e9, a1 = -1e9, b0 = 1e9, b1 = -1e9; for (const t of P) { const u = t[0] * c + t[1] * s, v = -t[0] * s + t[1] * c; a0 = Math.min(a0, u); a1 = Math.max(a1, u); b0 = Math.min(b0, v); b1 = Math.max(b1, v); } const A = (a1 - a0) * (b1 - b0); if (!best || A < best.A) best = { A, c, s, a0, a1, b0, b1 }; } return best; }
  oldHouse(b, near) {
    const { r, P, E } = b, S = this.S, A = Math.abs(P.reduce((t, p, i) => { const q = P[(i + 1) % P.length]; return t + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2, R = this.rect(P), pitched = R && A / R.A > .72 && Math.min(R.a1 - R.a0, R.b1 - R.b0) < 11; if (!pitched) return this.rcc({ ...b, ty: 1, H: Math.max(3.6, b.H) }, near);
    const s0 = r(), lay = s0 < .46 ? L.dirty : s0 < .62 ? L.mould : s0 < .74 ? L.laterite : s0 < .86 ? L.mud : L.plaster, col = lay == L.laterite || lay == L.mud ? WHITE : LIME[Math.floor(r() * LIME.length)], wood = WOOD[Math.floor(r() * WOOD.length)], pl = b.gm + .5, eave = pl + 2.45 + r() * .35, rt = r(), rl = rt < .52 ? L.tileroof : rt < .64 ? L.thatch : rt < .84 ? L.tinrust : L.tin, ov = rl == L.thatch ? .6 : .42, base = lay == L.mud ? [130, 62, 44] : [120, 44, 38];
    this.edges(b, (i, p, q) => {
      const f = new Frame(p[0], p[1], q[0], q[1], pl, eave), open = E[i] & 1, w = f.L, isF = i == b.front, ops = []; this.panel(S, f, 0, w, b.g - .5, pl, .05, base, L.dirty, .75, 0, .95); if (!open || !near || w < 1.8) { this.panel(S, f, 0, w, pl, eave + .15, 0, col, lay, open ? .95 : .7); return; }
      const nb = Math.max(1, Math.round(w / 2.7)), bw = w / nb; for (let k = 0; k < nb; k++) { const c = (k + .5) * bw; if (isF && k == Math.floor(nb / 2)) ops.push({ x0: c - .5, x1: c + .5, y0: pl + .02, y1: pl + 1.95, t: 'd' }); else if (r() < (isF ? .8 : .4) && bw > 1.6) ops.push({ x0: c - .42, x1: c + .42, y0: pl + .8, y1: pl + 1.7, t: 'w' }); }
      this.wallBand(f, 0, w, pl, eave + .1, ops, col, lay, .82, .85); this.box(S, f, 0, w, pl, pl + .3, 0, .025, base, L.dirty, .8, false);
      for (const o of ops) { this.reveal(f, o, .16, col, lay); o.t == 'd' ? this.door(f, o, wood, true, .16) : this.panel(S, f, o.x0, o.x1, o.y0, o.y1, -.16, wood, r() < .6 ? L.win_shut : L.win_open, .7, [0, 1, 1, 0]); }
      if (isF && w > 3 && (lay == L.mud || r() < .4)) for (let k = 0; k < ops.length - 1; k++) { const x0 = ops[k].x1 + .1, x1 = ops[k + 1].x0 - .1; if (x1 - x0 > .9) { const m = (x0 + x1) / 2, h = Math.min(.8, (x1 - x0) / 2); this.panel(this.C, f, m - h, m + h, pl + .4, pl + .4 + h * 2, .012, WHITE, L.chita, .95, [0, 1, 1, 0]); } }
      if (isF && w > 2.6 && (E[i] >> 1) < 4) {   // pinda (raised veranda)
        const d = (E[i] >> 1) == 3 ? .9 : 1.35, g = this.H(f.X(w / 2, d), f.Z(w / 2, d)); this.box(S, f, 0, w, g - .3, pl - .06, 0, d, base, L.dirty, .85, false); this.flat(S, f, 0, w, 0, d, pl - .055, 1, [186, 150, 122], L.mud, .7); const np = Math.max(2, Math.round(w / 2.4) + 1), yo = eave - .42; for (let k = 0; k < np; k++) { const x = .12 + k * (w - .24) / (np - 1); this.box(S, f, x - .065, x + .065, pl - .06, yo, d - .2, d - .07, wood, L.wood, .9, false, false); } this.box(S, f, 0, w, yo, yo + .1, d - .2, d - .06, wood, L.wood, .8); this.slope(f, -.25, w + .25, d + .32, yo + .02, -.1, eave + .08, rl); this.steps(f, w / 2 + (r() - .5), pl - .06, 1.2, base);
      }
    });
    // gable roof along the longer side
    const lw = R.a1 - R.a0 >= R.b1 - R.b0, c = R.c, s = R.s, a0 = (lw ? R.a0 : R.b0) - ov, a1 = (lw ? R.a1 : R.b1) + ov, m0 = lw ? R.b0 : R.a0, m1 = lw ? R.b1 : R.a1, hw = (m1 - m0) / 2 + ov, mid = (m0 + m1) / 2, W = (u, v) => lw ? [u * c - v * s, u * s + v * c] : [v * c - u * s, v * s + u * c], rise = Math.min(2.6, hw * (rl == L.thatch ? .75 : rl == L.tileroof ? .58 : .42)), y0 = eave - .1, y1 = y0 + rise;
    for (const sd of [-1, 1]) { const p = [W(a0, mid + sd * hw), W(a1, mid + sd * hw), W(a1, mid), W(a0, mid)], v = W(0, sd), o = W(0, 0), nx = (v[0] - o[0]) * rise, nz = (v[1] - o[1]) * rise, nl = Math.hypot(rise, hw), sl = nl; for (const up of [1, -1]) { const q = p.map((t, i) => S.vert(t[0], (i < 2 ? y0 : y1) - (up < 0 ? .09 : 0), t[1], nx / nl * up, hw / nl * up, nz / nl * up, (i == 0 || i == 3) ? 0 : a1 - a0, i < 2 ? 0 : sl, WHITE, rl, up > 0 ? 1 : .4)); this.face(S, q, p.map((t, i) => [t[0], i < 2 ? y0 : y1, t[1]]), nx * up, hw * up, nz * up); } }
    for (const e of [a0 + ov, a1 - ov]) { const p = [W(e, mid - hw + ov), W(e, mid + hw - ov), W(e, mid)], g = (W(1, 0)[0] - W(0, 0)[0]) * (e < (a0 + a1) / 2 ? -1 : 1), h = (W(1, 0)[1] - W(0, 0)[1]) * (e < (a0 + a1) / 2 ? -1 : 1), q = p.map((t, i) => S.vert(t[0], i < 2 ? eave - .05 : y1 - .1, t[1], g, 0, h, i, i < 2 ? 2.4 : 2.4 + rise, col, lay, .85)); this.face(S, q, p.map((t, i) => [t[0], i < 2 ? eave : y1, t[1]]), g, 0, h); }
    if (rl != L.tin && rl != L.tinrust) { const p = W(a0, mid), q = W(a1, mid); this.beam(p[0], y1 + .02, p[1], q[0], y1 + .02, q[1], .1, rl == L.thatch ? [150, 128, 96] : [176, 96, 66], rl == L.thatch ? L.thatch : L.dirty); }
  }
  face(M, q, P, nx, ny, nz) { const a = P[0], b = P[1], c = P[2], ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2], d = (uy * vz - uz * vy) * nx + (uz * vx - ux * vz) * ny + (ux * vy - uy * vx) * nz, k = d > 0 ? q : [...q].reverse(); k.length == 3 ? M.tri(...k) : M.quad(...k); }
  slope(f, x0, x1, o1, y0, o0, y1, lay, col = WHITE) { const S = this.S, l = Math.hypot(o1 - o0, y1 - y0), ny = (o1 - o0) / l, no = (y1 - y0) / l; for (const up of [1, -1]) { const q = (x, o, y, v) => S.vert(f.X(x, o), y - (up < 0 ? .06 : 0), f.Z(x, o), f.nx * no * up, ny * up, f.nz * no * up, x, v, col, lay, up > 0 ? 1 : .4), k = [q(x0, o1, y0, 0), q(x1, o1, y0, 0), q(x1, o0, y1, l), q(x0, o0, y1, l)]; up > 0 ? S.quad(...k) : S.quad(k[0], k[3], k[2], k[1]); } }
  beam(x0, y0, z0, x1, y1, z1, t, col, lay, M = this.S) { const dx = x1 - x0, dz = z1 - z0, l = Math.hypot(dx, dz) || 1e-6, px = -dz / l * t, pz = dx / l * t; const v = [[px, 0], [0, t], [-px, 0], [0, -t]], L3 = Math.hypot(l, y1 - y0); for (let i = 0; i < 4; i++) { const a = v[i], b = v[(i + 1) % 4], ax = i % 2 ? 0 : a[0], bx = (i + 1) % 2 ? 0 : b[0], ay = i % 2 ? a[1] : 0, by = (i + 1) % 2 ? b[1] : 0, az = i % 2 ? 0 : (i == 0 ? pz : -pz), bz = (i + 1) % 2 ? 0 : ((i + 1) % 4 == 0 ? pz : -pz), nx = (ax + bx) / t / 1.41, ny = (ay + by) / t / 1.41, nz = (az + bz) / t / 1.41, P = [[x0 + ax, y0 + ay, z0 + az], [x1 + ax, y1 + ay, z1 + az], [x1 + bx, y1 + by, z1 + bz], [x0 + bx, y0 + by, z0 + bz]], q = P.map((p, k) => M.vert(p[0], p[1], p[2], nx, ny, nz, k == 0 || k == 3 ? 0 : L3, k < 2 ? 0 : t * 1.4, col, lay)); this.face(M, q, P, nx, ny, nz); } }
  kiosk(b, near) {
    const { r, P, E } = b, S = this.S, y = b.gm + .15, H = Math.min(2.7, Math.max(2.2, b.H)), tin = r() < .5, col = [[74, 124, 170], [70, 130, 96], [196, 80, 50], [220, 176, 70], [150, 150, 150], [160, 110, 76]][Math.floor(r() * 6)], lay = tin ? L.gate : r() < .5 ? L.wood : L.dirty;
    this.edges(b, (i, p, q) => { const f = new Frame(p[0], p[1], q[0], q[1], y, y + H), w = f.L; if (i == b.front && w > 1.4 && near) { const o = { x0: .12, x1: w - .12, y0: y + .85, y1: y + 1.95 }; this.wallBand(f, 0, w, b.g - .3, y + H, [o], col, lay); this.side(S, f, o.x0, -.9, 0, o.y0, o.y1, 1, col, lay, .5); this.side(S, f, o.x1, -.9, 0, o.y0, o.y1, -1, col, lay, .5); this.flat(S, f, o.x0, o.x1, -.9, .35, o.y0, 1, [160, 120, 86], L.wood, .8); this.panel(S, f, o.x0, o.x1, o.y0, o.y1, -.9, WHITE, [L.shop_kirana, L.shop_kirana, L.shop_books, L.shop_mobile][b.seed % 4], .6, [0, .8, w / 3, 0]); this.panel(this.C, f, o.x0, Math.min(o.x1, o.x0 + 1.5), y + 1.15, y + 1.95, -.05, WHITE, L.goods, .8, [0, .6, 1, 0]); this.slope(f, -.1, w + .1, 1.0, y + 1.98, 0, y + 2.25, L.tinrust); if (H > 2.5 || r() < .8) this.sign(f, .05, w - .05, y + H - .1, y + H + .45, .1, { ...b, shop: 0, seed: b.seed }, 0); } else this.panel(S, f, 0, w, b.g - .3, y + H, 0, col, lay, E[i] & 1 ? .95 : .7); });
    this.poly(S, P, y + H, WHITE, r() < .6 ? L.tinrust : L.tin, 1);
  }
  wall(k, near) {
    const a = this.W.a, o0 = a.wVo[k], o1 = a.wVo[k + 1], sd = a.wHead[k * 2], hh = (a.wHead[k * 2 + 1] & 1023) / 100, r = rngOf(sd * 131 + k), s = r(), lay = s < .34 ? L.dirty : s < .5 ? L.mould : s < .62 ? L.cement : s < .74 ? L.laterite : s < .86 ? L.brick : s < .93 ? L.brickpatch : L.algae, col = lay == L.dirty || lay == L.mould || lay == L.algae ? [...PAL, ...LIME][Math.floor(r() * 25)] : WHITE, S = this.S, t = .075;
    for (let i = o0; i < o1 - 1; i++) {
      const x0 = a.wVert[i * 2] / 16, z0 = a.wVert[i * 2 + 1] / 16, x1 = a.wVert[i * 2 + 2] / 16, z1 = a.wVert[i * 2 + 3] / 16, l = Math.hypot(x1 - x0, z1 - z0); if (l < .3) continue; const seg = Math.max(1, Math.round(l / 9));
      for (let j = 0; j < seg; j++) { const p = [x0 + (x1 - x0) * j / seg, z0 + (z1 - z0) * j / seg], q = [x0 + (x1 - x0) * (j + 1) / seg, z0 + (z1 - z0) * (j + 1) / seg], g = Math.max(this.H(...p), this.H(...q)), gl = Math.min(this.H(...p), this.H(...q)), y = g + hh; for (const [A, B] of [[p, q], [q, p]]) { const f = new Frame(A[0], A[1], B[0], B[1], g, y); this.panel(S, f, 0, f.L, gl - .3, y, t, col, lay, .85, 0, 1); if (A == p) { this.flat(S, f, 0, f.L, -t - .02, t + .02, y, 1, [196, 190, 180], L.stain, 1); if (near) { this.side(S, f, 0, -t, t, gl - .3, y, -1, col, lay); this.side(S, f, f.L, -t, t, gl - .3, y, 1, col, lay); } } } }
    }
  }
  // ---- terrain grid + raised paving. G vertex colour alpha = kind: 0 terrain, 1 footpath, 2 median, 3 temple plaza, 4 ring path, 5 kerb, 6 deck, 7 concrete, 8 ghat stone
  ground(ci, step) {
    const W = this.W, [CX, CZ, NX, , CS] = W.chunk, x0 = CX + ci % NX * CS, z0 = CZ + Math.floor(ci / NX) * CS, n = CS / step, G = this.G, W0 = WHITE, k0 = G.v, HH = (x, z) => this.H(x, z);
    for (let j = 0; j <= n; j++) for (let i = 0; i <= n; i++) { const x = x0 + i * step, z = z0 + j * step, e = 4, nx = HH(x - e, z) - HH(x + e, z), nz = HH(x, z - e) - HH(x, z + e), l = Math.hypot(nx, 2 * e, nz); G.vert(x, HH(x, z), z, nx / l, 2 * e / l, nz / l, 0, 0, W0, 0); }
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const a = k0 + j * (n + 1) + i, b = a + 1, c = a + n + 1, d = c + 1; G.tri(a, c, b); G.tri(b, c, d); }
    const sk = []; for (let i = 0; i <= n; i++) sk.push([i, 0]); for (let j = 1; j <= n; j++) sk.push([n, j]); for (let i = n - 1; i >= 0; i--) sk.push([i, n]); for (let j = n - 1; j >= 0; j--) sk.push([0, j]); let pr = -1; for (const [i, j] of sk) { const x = x0 + i * step, z = z0 + j * step, y = HH(x, z), a = G.vert(x, y, z, 0, 1, 0, 0, 0, W0, 0), b = G.vert(x, y - 1.6, z, 0, 1, 0, 0, 0, W0, 0); if (pr >= 0) { G.quad(pr, a, b, pr + 1); } pr = a; }
  }
  slabs(ci, near) {
    const a = this.W.a, G = this.G, HT = [.16, .24, .10, .12], v0 = a.gVo[ci], k0 = G.v; for (let i = v0; i < a.gVo[ci + 1]; i++) { const x = a.gV[i * 2] / 16, z = a.gV[i * 2 + 1] / 16, k = a.gVk[i]; G.vert(x, this.H(x, z) + HT[k], z, 0, 1, 0, 0, 0, WHITE, k + 1); } for (let t = a.gTo[ci]; t < a.gTo[ci + 1]; t++) G.tri(k0 + a.gT[t * 3], k0 + a.gT[t * 3 + 1], k0 + a.gT[t * 3 + 2]);
    if (near) for (let i = a.gKo[ci]; i < a.gKo[ci + 1]; i++) { const x0 = a.gK[i * 4] / 16, z0 = a.gK[i * 4 + 1] / 16, x1 = a.gK[i * 4 + 2] / 16, z1 = a.gK[i * 4 + 3] / 16, k = a.gKk[i], l = Math.hypot(x1 - x0, z1 - z0), n = Math.max(1, Math.round(l / 6)), nx = (z1 - z0) / l, nz = -(x1 - x0) / l; for (let j = 0; j < n; j++) { const q = [j / n, (j + 1) / n].map(t => [x0 + (x1 - x0) * t, z0 + (z1 - z0) * t, t * l]), P = [], V = []; for (const [p, up] of [[q[0], 0], [q[1], 0], [q[1], 1], [q[0], 1]]) { const y = this.H(p[0], p[1]) + (up ? HT[k] : -.25); P.push([p[0], y, p[1]]); V.push(G.vert(p[0], y, p[1], nx, 0, nz, p[2], up, k == 1 ? [255, 214, 60] : k == 0 ? [236, 234, 226] : [180, 172, 160], k > 1 ? 7 : 5, .85)); } this.face(G, V, P, nx, 0, nz); } }
  }
  ghats(ci) {   // stone steps down to the water
    const W = this.W, [CX, CZ, NX, , CS] = W.chunk, x0 = CX + ci % NX * CS, z0 = CZ + Math.floor(ci / NX) * CS, G = this.G;
    for (const w of W.water) { const bs = /Bindu/.test(w.n || ''); for (const [ring, isl] of [[w.p, 0], ...w.h.map(h => [h, 1])]) { const n = ring.length; let A = 0; for (let i = 0; i < n; i++) { const p = ring[i], q = ring[(i + 1) % n]; A += p[0] * q[1] - q[0] * p[1]; } const sg = (A > 0 ? 1 : -1) * (isl ? -1 : 1), nor = i => { const p = ring[(i + n) % n], q = ring[(i + 1 + n) % n], l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; return [-(q[1] - p[1]) / l * sg, (q[0] - p[0]) / l * sg]; }, mit = i => { const a = nor(i - 1), b = nor(i), d = Math.max(.35, 1 + a[0] * b[0] + a[1] * b[1]); return [(a[0] + b[0]) / d, (a[1] + b[1]) / d]; };
      for (let i = 0; i < n; i++) { const p = ring[i], q = ring[(i + 1) % n], mx = (p[0] + q[0]) / 2, mz = (p[1] + q[1]) / 2; if (mx < x0 || mx >= x0 + CS || mz < z0 || mz >= z0 + CS) continue; const ma = mit(i), mb = mit(i + 1), ta = Math.max(this.H(p[0] - ma[0] * 2.5, p[1] - ma[1] * 2.5), w.l + .5) + (bs ? .1 : .05), tb = Math.max(this.H(q[0] - mb[0] * 2.5, q[1] - mb[1] * 2.5), w.l + .5) + (bs ? .1 : .05), ns = bs ? 9 : 5, tr = .36, l = Math.hypot(q[0] - p[0], q[1] - p[1]), nn = nor(i), at = (m, b, d) => [b[0] + m[0] * d, b[1] + m[1] * d];
        for (let s = -1; s < ns; s++) { const d0 = s < 0 ? -2.2 : s * tr, d1 = s < 0 ? 0 : (s + 1) * tr, ya = ta + (w.l - .35 - ta) * Math.max(0, s + (s < 0 ? 0 : 1)) / ns, yb = tb + (w.l - .35 - tb) * Math.max(0, s + (s < 0 ? 0 : 1)) / ns, P = [at(ma, p, d0), at(mb, q, d0), at(mb, q, d1), at(ma, p, d1)], Y = [ya, yb, yb, ya], V = P.map((t, k) => G.vert(t[0], Y[k], t[1], 0, 1, 0, k == 0 || k == 3 ? 0 : l, k < 2 ? d0 : d1, [214, 206, 192], 8, 1)); this.face(G, V, P.map((t, k) => [t[0], Y[k], t[1]]), 0, 1, 0);
          if (s < ns) { const yA = ta + (w.l - .35 - ta) * (s + 2) / ns, yB = tb + (w.l - .35 - tb) * (s + 2) / ns, Q = [[P[3], ya], [P[2], yb], [P[2], s == ns - 1 ? w.l - 2.6 : yB], [P[3], s == ns - 1 ? w.l - 2.6 : yA]], U = Q.map(([t, y], k) => G.vert(t[0], y, t[1], nn[0], 0, nn[1], k == 0 || k == 3 ? 0 : l, y, [190, 180, 164], 8, .75)); this.face(G, U, Q.map(([t, y]) => [t[0], y, t[1]]), nn[0], 0, nn[1]); } }
      } } }
  }
  decks(ci, near) {
    const W = this.W, [CX, CZ, NX, , CS] = W.chunk, x0 = CX + ci % NX * CS, z0 = CZ + Math.floor(ci / NX) * CS, G = this.G, S = this.S;
    W.decks.forEach((D, di) => { const P = D.p, hw = D.w / 2 + .1, N = P.length, nm = i => { const a = P[Math.max(0, i - 1)], b = P[Math.min(N - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [-(b[1] - a[1]) / l, (b[0] - a[0]) / l]; };
      for (let i = 0; i < N - 1; i++) { const p = P[i], q = P[i + 1], mx = (p[0] + q[0]) / 2, mz = (p[1] + q[1]) / 2; if (mx < x0 || mx >= x0 + CS || mz < z0 || mz >= z0 + CS) continue; const n0 = nm(i), n1 = nm(i + 1), s = i * 4, hA = p[2] - p[3], hB = q[2] - q[3], e = .02 + Math.min(.03, 1), c = (t, m, o) => [t[0] + m[0] * o, t[1] + m[1] * o], a = c(p, n0, -hw), b = c(p, n0, hw), d = c(q, n1, hw), g = c(q, n1, -hw), Y = [p[2] + e, p[2] + e, q[2] + e, q[2] + e], K = [a, b, d, g];
        const V = K.map((t, k) => G.vert(t[0], Y[k], t[1], 0, 1, 0, k < 2 ? s : s + 4, (k == 0 || k == 3 ? -hw : hw), WHITE, 6)); this.face(G, V, K.map((t, k) => [t[0], Y[k], t[1]]), 0, 1, 0); if (Math.max(hA, hB) < .12) continue; const low = Math.max(hA, hB) < 3.1, th = 1.15;
        for (const sd of [-1, 1]) {   // crash barrier + fascia or retaining wall
          const A = c(p, n0, sd * hw), B = c(q, n1, sd * hw), out = [n0[0] * sd, n0[1] * sd], strip = (o0, y0a, y0b, o1, y1a, y1b, nx, ny, nz, col, lay, ao) => { const A0 = c(p, n0, sd * (hw + o0)), B0 = c(q, n1, sd * (hw + o0)), A1 = c(p, n0, sd * (hw + o1)), B1 = c(q, n1, sd * (hw + o1)), Q = [[A0[0], y0a, A0[1]], [B0[0], y0b, B0[1]], [B1[0], y1b, B1[1]], [A1[0], y1a, A1[1]]], U = Q.map((t, k) => S.vert(t[0], t[1], t[2], nx, ny, nz, k == 0 || k == 3 ? s : s + 4, k < 2 ? 0 : 1, col, lay, ao, k < 2 ? 1.5 : .1)); this.face(S, U, Q, nx, ny, nz); }, cc = [214, 210, 202];
          strip(-.02, p[2], q[2], .12, p[2] + .85, q[2] + .85, -out[0], .1, -out[1], cc, L.stain, .95); strip(.12, p[2] + .85, q[2] + .85, .34, p[2] + .85, q[2] + .85, 0, 1, 0, i % 2 ? [240, 200, 40] : [40, 40, 42], L.plaster, 1); strip(.34, low ? p[3] - .4 : p[2] - th, low ? q[3] - .4 : q[2] - th, .34, p[2] + .85, q[2] + .85, out[0], 0, out[1], cc, L.drip, .95); strip(.34, low ? p[3] - .4 : p[2] - th, low ? q[3] - .4 : q[2] - th, .345, p[2] - .1, q[2] - .1, out[0], 0, out[1], [206, 200, 190], L.cement, .85);
        }
        if (!low) { const Q = [[a, p[2] - th], [b, p[2] - th], [d, q[2] - th], [g, q[2] - th]], U = Q.map(([t, y], k) => S.vert(t[0], y, t[1], 0, -1, 0, k < 2 ? s : s + 4, k == 0 || k == 3 ? 0 : hw * 2, [190, 186, 178], L.cement, .5)); this.face(S, U, Q.map(([t, y]) => [t[0], y, t[1]]), 0, -1, 0); if (i % 6 == 3) { const an = Math.atan2(-(q[1] - p[1]), q[0] - p[0]); if (!W.nopier(p[0], p[1])) { for (const o of [-hw * .48, hw * .48]) { const t = c(p, n0, o); this.cyl(S, t[0], t[1], p[3] - .5, p[2] - th - .7, .62, .62, 14, [196, 192, 184], L.drip, .8, false); } this.wbox(S, p[0], p[1], p[2] - th - .75, p[2] - th, .7, hw * .92, an, [196, 192, 184], L.cement, .7); } } }
      } });
  }
  tile(ci, lod) {   // lod 0 near, 1 far
    const W = this.W, a = W.a, [CX, CZ, NX, , CS] = W.chunk, ox = CX + (ci % NX + .5) * CS, oz = CZ + (Math.floor(ci / NX) + .5) * CS, near = lod == 0; this.S.reset(ox, oz); this.C.reset(ox, oz); this.G.reset(ox, oz);
    for (let k = a.bOff[ci]; k < a.bOff[ci + 1]; k++) this.building(k, near); for (let k = a.wOff[ci]; k < a.wOff[ci + 1]; k++) this.wall(k, near);
    this.ground(ci, near ? 4 : 20); this.slabs(ci, near); this.ghats(ci); this.decks(ci, near); return { S: this.S.out(), C: this.C.v ? this.C.out() : null, G: this.G.out() };
  }
}
