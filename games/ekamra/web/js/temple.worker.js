import { buildTemple } from './temple.js';
export const job = () => (m, post) => { const { id, lod, T } = m; if (T.hg) { const g = T.hg; T.H = (x, z) => { const i = Math.max(0, Math.min(g.n - 1, Math.round((x - g.x) / g.s))), j = Math.max(0, Math.min(g.m - 1, Math.round((z - g.z) / g.s))); return g.h[j * g.n + i]; }; } const r = buildTemple(T, lod); post({ id, lod, r }, [r.p.buffer, r.n.buffer, r.u.buffer, r.c.buffer, r.i.buffer]); };

if (typeof WorkerGlobalScope !== 'undefined') { const f = job(); self.onmessage = e => f(e.data, (d, t) => self.postMessage(d, t)); self.postMessage('up'); }
