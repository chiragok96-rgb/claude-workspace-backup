// A background worker that quietly does the same work in the page if the phone refuses to start workers.
const make = { city: () => new Worker(new URL('./city.worker.js', import.meta.url), { type: 'module' }), temple: () => new Worker(new URL('./temple.worker.js', import.meta.url), { type: 'module' }), etc: () => new Worker(new URL('./etc.worker.js', import.meta.url), { type: 'module' }) };
const load = { city: () => import('./city.worker.js'), temple: () => import('./temple.worker.js'), etc: () => import('./etc.worker.js') };
let chain = Promise.resolve();
export class Job {
  constructor(kind) {
    this.kind = kind; this.sent = []; this.ok = false; if (globalThis.NOWORKER) return this.page();
    try { const w = this.w = make[kind](); w.onmessage = e => { if (e.data === 'up') { this.ok = true; for (const [d, t] of this.sent) w.postMessage(d, t); this.sent = []; } else this.onmessage?.(e); }; w.onerror = e => { if (this.ok) console.error(kind, e.message, e.lineno); else { e.preventDefault?.(); this.page(); } }; } catch { this.page(); }
  }
  page() { if (this.run) return; this.w?.terminate?.(); this.w = null; this.run = load[this.kind]().then(m => m.job()); const q = this.sent; this.sent = []; for (const [d] of q) this.post(d); }
  post(d) { chain = chain.then(async () => { const f = await this.run; await new Promise(r => setTimeout(r, 4)); f(d, r => this.onmessage?.({ data: r })); }).catch(e => console.error(this.kind, e)); }
  postMessage(d, t = []) { if (this.run) this.post(d); else if (this.ok) this.w.postMessage(d, t); else this.sent.push([d, t]); }
}
