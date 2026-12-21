import { W, H, grain, caption } from './kit.js';
import * as F1 from './frames.js'; import * as F2 from './frames2.js'; const F = { ...F1, ...F2 };
const CAP = {
  1: ['A minister said *Jay Jagannath* —', 'and was fined for it.'],
  2: ['*Seventy lakh* gold mohurs!'],
  3: ['In his court, the name of *Krishna*', 'may not be spoken.'],
  4: ['For eleven days, the whole town', 'becomes *Mathura*.'],
  5: ['The Jira becomes the *Yamuna*.', 'Amapali becomes *Gopapura*.'],
  6: ['Even the *Chief Minister*', 'has had to appear.'],
  7: ['But why did this *yatra* begin?'],
  8: ['*1948*. India had been free', 'only a few months.'],
  9: ['The wound of British rule', 'was still *fresh*.'],
  10: ['Bargarh saw its own story', 'in *Krishna Leela*.'],
  11: ['In cruel Kansa,', 'they saw *British rule*.'],
  12: ['And in Krishna —', 'the dream of a *free India*.'],
  13: ['On the last day,', 'Krishna slays *Kansa*.'],
  14: ['Not just a play —', 'a festival of *freedom*.'],
  15: ['In Bargarh, before *Jay Jagannath* —', 'look around a little!'],
};
const cv = document.getElementById('c'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
(async () => {
  for (const f of ['600 50px "CormorantG"', 'italic 600 56px "CormorantG"', '600 74px "Odia"', '400 40px "Odia4"']) await document.fonts.load(f);
  window.render = t => {
    const n = Math.max(1, Math.min(15, Math.round(t)));
    c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.filter = 'none'; c.globalCompositeOperation = 'source-over';
    c.fillStyle = '#000'; c.fillRect(0, 0, W, H);
    try { F['F' + n](c); } catch (e) { console.error('BOARD F' + n + ' ' + e.stack); throw e; }
    c.setTransform(1, 0, 0, 1, 0, 0); c.filter = 'none'; c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
    grain(c, .05); caption(c, CAP[n]);
  };
  window.DUR = 16; window.READY = true;
})();
