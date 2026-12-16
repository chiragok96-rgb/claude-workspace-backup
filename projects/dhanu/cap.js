// ── cap.js — the caption, ported from projects/dalma/common.js unchanged.
// This is the house caption. It is italic, 46 px, one colour, leading 56, baseline 1440.
// Do not re-derive it and do not invent a gold accent word: Dalma is the authority and the
// owner has corrected this twice. Measurements taken off older films (Radha/Panchuka/Boita)
// describe an OLDER caption and must not be used.
export const LOOK = {
  paper:  { col: '#4a3523', halo: 'rgba(255,248,232,.85)' },  // dark ink on a bright ground
  leaf:   { col: '#f3e3c2', halo: 'rgba(30,6,4,.85)' },
  screen: { col: '#f6e4c4', halo: 'rgba(10,4,2,.95)' },
  night:  { col: '#f3e7cf', halo: 'rgba(10,6,20,.9)' },
};
export function caption(c, lines, look = 'night', a = 1, y = 1440) {
  if (a <= 0) return;
  const L = LOOK[look] || LOOK.night;
  c.save(); c.globalAlpha = a;
  c.font = 'italic 500 46px "CormorantG"';
  c.textAlign = 'center'; c.textBaseline = 'middle';
  lines.forEach((ln, i) => {
    const yy = y + (i - (lines.length - 1)) * 56;
    c.shadowColor = L.halo; c.shadowBlur = 18; c.fillStyle = L.col;
    c.fillText(ln, 540, yy); c.shadowBlur = 0; c.fillText(ln, 540, yy);
  });
  c.restore();
}
// an in-picture Odia word, only where an Odia word is itself the subject
export function label(c, txt, x, y, size, col, halo, a = 1, w = 600) {
  if (a <= 0) return; c.save(); c.globalAlpha = a;
  c.font = `${w} ${size}px "OdiaSans"`; c.textAlign = 'center'; c.textBaseline = 'middle';
  c.shadowColor = halo || 'rgba(10,4,2,.9)'; c.shadowBlur = 16; c.fillStyle = col || '#f3e7cf';
  c.fillText(txt, x, y); c.shadowBlur = 0; c.fillText(txt, x, y); c.restore();
}
