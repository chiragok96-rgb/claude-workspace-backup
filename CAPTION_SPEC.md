# Caption spec — taken from the CODE of the most recent film, not measured off old video

## THE AUTHORITY IS `projects/dalma/common.js`
Dalma is the most recent film. Its caption function is the house caption:

```js
c.font = 'italic 500 46px "CormorantG"';
c.textAlign = 'center'; c.textBaseline = 'middle';
lines.forEach((ln, i) => {
  const yy = y + (i - (lines.length - 1)) * 56;   // y defaults to 1440
  c.shadowColor = L.halo; c.shadowBlur = 18; c.fillStyle = L.col;
  c.fillText(ln, 540, yy); c.shadowBlur = 0; c.fillText(ln, 540, yy);
});
```

- **ITALIC, all of it.** Not roman. Not "roman with one italic word".
- **46 px.** Smaller than it looks right at first — resist enlarging it.
- Leading **56**. Last baseline **y = 1440**. Centred on **540**.
- **One colour per shot**, picked from LOOK to suit the ground
  (`leaf` / `screen` / `night` are cream on dark; add a dark-on-light look for bright grounds).
- **No gold accent word in the body caption.** That was invented and was wrong twice.
- Drawn twice: halo (blur 18) then crisp. No box, no scrim.
- English. Odia only where an Odia word is itself the subject, via `label()` in Noto Sans Oriya.

## Fonts: register exactly as Dalma does
```html
@font-face{font-family:"CormorantG";src:url(fonts/CormorantGaramond.ttf);font-weight:300 700;font-style:normal}
@font-face{font-family:"CormorantG";src:url(fonts/CormorantGaramond-Italic.ttf);font-weight:300 700;font-style:italic}
```
`await document.fonts.load(...)` for each face before setting `window.READY`, or the first
frames render in a fallback serif.

## Why this file was rewritten (2026-12-16)
It previously recorded "Cormorant 50 px roman, leading 61, baseline 1445, gold accent word",
derived by measuring pixels in RadhaPadaDarshan / Panchuka / BoitaBandana. **Those are older
films with an older caption.** Measuring old output instead of reading the current film's
source produced a caption that was too big, not italic, and carried an invented gold word.

**Rule: read the most recent film's code. Do not re-derive what already exists in the repo.**

## Layout rule that still holds
Keep the artwork out of roughly **y 1320-1480**. Compose above 1300 or below 1500.
