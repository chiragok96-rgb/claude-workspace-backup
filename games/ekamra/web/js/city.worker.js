import { Builder } from './citybuild.js';
export const job = () => { let B = null; return (m, post) => {
  if (m.init) { const W = m.init; W.nopier = (x, z) => { let d = 1e9; for (const r of W.noPier) { for (let i = 0; i < r.length - 1; i++) { const a = r[i], b = r[i + 1], dx = b[0] - a[0], dz = b[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz || 1))); d = Math.min(d, Math.hypot(a[0] + dx * t - x, a[1] + dz * t - z)); } } return d < 9; }; B = new Builder(W); return; }
  const t = performance.now(), r = B.tile(m.ci, m.lod), tr = []; for (const k of ['S', 'C', 'G']) if (r[k]) for (const q of ['p', 'n', 'u', 'c', 'i']) tr.push(r[k][q].buffer); post({ ci: m.ci, lod: m.lod, r, ms: performance.now() - t }, tr);
}; };
if (typeof WorkerGlobalScope !== 'undefined') { const f = job(); self.onmessage = e => f(e.data, (d, t) => self.postMessage(d, t)); self.postMessage('up'); }
