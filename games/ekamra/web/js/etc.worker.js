// Software ETC2 / EAC decoder for GPUs (mostly desktop) without native support. In: {src,w,h,n,a}  Out: RGBA8.
const MT = [[2, 8], [5, 17], [9, 29], [13, 42], [18, 60], [24, 80], [33, 106], [47, 183]], DT = [3, 6, 11, 16, 23, 32, 41, 64], cl = v => v < 0 ? 0 : v > 255 ? 255 : v;
const ET = [[-3, -6, -9, -15, 2, 5, 8, 14], [-3, -7, -10, -13, 2, 6, 9, 12], [-2, -5, -8, -13, 1, 4, 7, 12], [-2, -4, -6, -13, 1, 3, 5, 12], [-3, -6, -8, -12, 2, 5, 7, 11], [-3, -7, -9, -11, 2, 6, 8, 10], [-4, -7, -8, -11, 3, 6, 7, 10], [-3, -5, -8, -11, 2, 4, 7, 10], [-2, -6, -8, -10, 1, 5, 7, 9], [-2, -5, -8, -10, 1, 4, 7, 9], [-2, -4, -8, -10, 1, 3, 7, 9], [-2, -5, -7, -10, 1, 4, 6, 9], [-3, -4, -7, -10, 2, 3, 6, 9], [-1, -2, -3, -10, 0, 1, 2, 9], [-4, -6, -8, -9, 3, 5, 7, 8], [-3, -5, -7, -9, 2, 4, 6, 8]];
export function decode(s, w, h, n, alpha) {
  const bw = w >> 2, bh = h >> 2, out = new Uint8Array(w * h * 4 * n), P = new Int32Array(12); let p = 0;
  for (let z = 0; z < n; z++) for (let by = 0; by < bh; by++) for (let bx = 0; bx < bw; bx++) {
    const o0 = ((z * h + by * 4) * w + bx * 4) * 4; let ab = 255, am = 0, at = null, ap = 0; if (alpha) { ab = s[p]; am = s[p + 1] >> 4; at = ET[s[p + 1] & 15]; ap = p + 2; p += 8; }
    const b0 = s[p], b1 = s[p + 1], b2 = s[p + 2], b3 = s[p + 3], hi = s[p + 4] << 8 | s[p + 5], lo = s[p + 6] << 8 | s[p + 7], b4 = s[p + 4], b5 = s[p + 5], b6 = s[p + 6], b7 = s[p + 7]; p += 8; let mode = 0, r1, g1, c1, r2, g2, c2;
    if (!(b3 & 2)) { r1 = (b0 >> 4) * 17; r2 = (b0 & 15) * 17; g1 = (b1 >> 4) * 17; g2 = (b1 & 15) * 17; c1 = (b2 >> 4) * 17; c2 = (b2 & 15) * 17; }
    else { const R = b0 >> 3, G = b1 >> 3, B = b2 >> 3, R2 = R + ((b0 & 7) << 29 >> 29), G2 = G + ((b1 & 7) << 29 >> 29), B2 = B + ((b2 & 7) << 29 >> 29), e = v => v << 3 | v >> 2; if (R2 < 0 || R2 > 31) mode = 1; else if (G2 < 0 || G2 > 31) mode = 2; else if (B2 < 0 || B2 > 31) mode = 3; else { r1 = e(R); g1 = e(G); c1 = e(B); r2 = e(R2); g2 = e(G2); c2 = e(B2); } }
    if (mode == 1 || mode == 2) { let a, d; if (mode == 1) { a = [((b0 >> 3 & 3) << 2 | b0 & 3) * 17, (b1 >> 4) * 17, (b1 & 15) * 17, (b2 >> 4) * 17, (b2 & 15) * 17, (b3 >> 4) * 17]; d = DT[(b3 >> 2 & 3) << 1 | b3 & 1]; P.set([a[0], a[1], a[2], cl(a[3] + d), cl(a[4] + d), cl(a[5] + d), a[3], a[4], a[5], cl(a[3] - d), cl(a[4] - d), cl(a[5] - d)]); } else { const q = [b0 >> 3 & 15, (b0 & 7) << 1 | b1 >> 4 & 1, b1 & 8 | (b1 & 3) << 1 | b2 >> 7, b2 >> 3 & 15, (b2 & 7) << 1 | b3 >> 7, b3 >> 3 & 15]; d = DT[b3 & 4 | (b3 & 1) << 1 | ((q[0] << 8 | q[1] << 4 | q[2]) >= (q[3] << 8 | q[4] << 4 | q[5]) ? 1 : 0)]; a = q.map(v => v * 17); for (let i = 0; i < 3; i++) { P[i] = cl(a[i] + d); P[3 + i] = cl(a[i] - d); P[6 + i] = cl(a[3 + i] + d); P[9 + i] = cl(a[3 + i] - d); } } }
    let O, HH, VV; if (mode == 3) { const s6 = v => v << 2 | v >> 4, s7 = v => v << 1 | v >> 6; O = [s6(b0 >> 1 & 63), s7((b0 & 1) << 6 | b1 >> 1 & 63), s6((b1 & 1) << 5 | b2 & 24 | (b2 & 3) << 1 | b3 >> 7)]; HH = [s6((b3 & 124) >> 1 | b3 & 1), s7(b4 >> 1), s6((b4 & 1) << 5 | b5 >> 3)]; VV = [s6((b5 & 7) << 3 | b6 >> 5), s7((b6 & 31) << 2 | b7 >> 6), s6(b7 & 63)]; }
    const t1 = MT[b3 >> 5], t2 = MT[b3 >> 2 & 7], fl = b3 & 1;
    for (let x = 0; x < 4; x++) for (let y = 0; y < 4; y++) {
      const i = x * 4 + y, o = o0 + (y * w + x) * 4; if (mode == 3) for (let k = 0; k < 3; k++) out[o + k] = cl(x * (HH[k] - O[k]) + y * (VV[k] - O[k]) + 4 * O[k] + 2 >> 2);
      else { const ix = (hi >> i & 1) << 1 | lo >> i & 1; if (mode) { out[o] = P[ix * 3]; out[o + 1] = P[ix * 3 + 1]; out[o + 2] = P[ix * 3 + 2]; } else { const sec = fl ? y > 1 : x > 1, t = sec ? t2 : t1, m = (ix & 2 ? -1 : 1) * t[ix & 1]; out[o] = cl((sec ? r2 : r1) + m); out[o + 1] = cl((sec ? g2 : g1) + m); out[o + 2] = cl((sec ? c2 : c1) + m); } }
      if (alpha) { const bit = 45 - i * 3, by_ = bit >> 3, sh = bit & 7, v = (s[ap + 5 - by_] | (by_ < 5 ? s[ap + 4 - by_] << 8 : 0)) >> sh & 7; out[o + 3] = cl(ab + at[v] * am + (am ? 0 : 0)); } else out[o + 3] = 255;
    }
  } return out;
}
export const job = () => (m, post) => { const { id, src, w, h, n, a } = m, out = decode(new Uint8Array(src), w, h, n, a); post({ id, out }, [out.buffer]); };
if (typeof WorkerGlobalScope !== 'undefined') { const f = job(); self.onmessage = e => f(e.data, (d, t) => self.postMessage(d, t)); self.postMessage('up'); }
