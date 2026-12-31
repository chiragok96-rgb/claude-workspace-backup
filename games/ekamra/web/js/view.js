// The picture is always wide (16:9 and wider). Held upright, the whole game turns itself sideways.
export const VP = { w: 844, h: 390, rot: false };
export function fit() { const w = innerWidth, h = innerHeight, r = h > w; VP.rot = r; VP.w = r ? h : w; VP.h = r ? w : h; const b = document.body.style, d = document.documentElement; Object.assign(b, r ? { position: 'fixed', left: 0, top: 0, width: h + 'px', height: w + 'px', transformOrigin: '0 0', transform: `translate(${w}px,0) rotate(90deg)` } : { position: '', width: '', height: '', transform: '' }); d.classList.toggle('rot', r); d.classList.toggle('low', VP.h <= 480); d.style.setProperty('--vw', VP.w / 100 + 'px'); return VP; }
export const px = e => VP.rot ? e.clientY : e.clientX, py = e => VP.rot ? innerWidth - e.clientX : e.clientY;
/** full screen and turned: Android does it for us, an iPhone page falls back to the turned layout */
export async function wide() { const d = document.documentElement; try { await (d.requestFullscreen?.({ navigationUI: 'hide' }) || d.webkitRequestFullscreen?.()); } catch { } try { await screen.orientation?.lock?.('landscape'); } catch { } }
