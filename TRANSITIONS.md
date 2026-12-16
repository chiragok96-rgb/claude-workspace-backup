# TRANSITIONS.md — the house grammar, measured off the owner's five reference films
Measured 2026-12-16 from the owner's Drive folder. Method: per-frame RGB difference at 96×171,
9-frame smoothing, runs above 2.6× median = a move. Validated against `radha-pada-darshan/film.js`
(detector found 6.43–7.23 s; the code says 6.4–7.25 s).

## The one measurement that matters
**In 8,910 frames across five films there is not one hard cut.** Every "cut candidate" above 9× median
turned out to be a consecutive ramp inside a sustained move. The films are 100 % one-take.

| Film | frames | median diff | major moves | move length |
|---|---|---|---|---|
| Radha Pada Darshan | 2220 | 0.99 | 8 | 0.60–1.30 s |
| Panchuka | 1665 | 0.31 | 6 | 0.77–1.40 s |
| Boita Bandhana | 1609 | 0.76 | 8 | 0.47–1.57 s |
| Bali Jatra v1 | 1910 | 0.79 | 8 | 0.57–1.63 s |
| Bali Jatra v2 | 1506 | 1.64 | 6 | 0.80–2.60 s |

**Median move ≈ 0.9 s.** Anything longer than ~1.3 s reads as a slow effect, not a camera.

## The four legal moves (nothing else is allowed)

### 1. Camera travel through one continuous space
Two scenes painted live into offscreen buffers, laid side by side, camera slides across.
```js
ctx.drawImage(OA, -W * e, 0);        // A leaves
ctx.drawImage(OB,  W * (1 - e), 0);  // B arrives — ONE space
thread(ctx, a);                       // the carrier drawn across BOTH
```
Radha T1 (6.43–7.23, pan) and T2 (12.00–12.77, crane). **Heavy motion blur on the moving frames** —
at 6.72 s and 12.30 s the image is genuinely smeared. Without the blur it is a slide, not a camera.

### 2. The object moves, the camera holds
Panchuka: the palm-leaf slats of the panji physically scroll (14.27–15.07, 33.67–34.43), motion-blurred
to streaks at the midpoint, then settle. The information changes because the *object* moved.

### 3. Motivated light bloom
Boita: the moon's disc blows out to white and becomes a window blind (25.53–26.43); the sunrise blooms
and becomes a map of India (48.80–50.37). Legal **only** because the bright thing exists in both scenes.
Radha T6 (64.73–65.70): her feet bloom and the drawn world returns. This is not a dissolve — a real
light source in frame overexposes and the next scene is already inside that light.

### 4. Match-on-shape, drawn → real
Radha T4 (49.70–50.53): the white rice-paste outline of the ghagra becomes woven red cloth, hems aligned,
while the camera cranes down. Same silhouette, new material.

## The carrier must live in the whole film, not just at the seam
- **Radha** — one red thread. Present in every scene; at a seam it spans both frames at once.
- **Bali Jatra v2** — one gold-and-red ribbon. The lit torana assembles around it; at 43.55 s scissors cut it.
- **Panchuka** — the palm leaves themselves.
- **Boita** — the four letters କା ଆ ମା ବୈ, which survive the crane at 5.27–5.93 while the boats slide away.

A line that only appears during the transition is a transition effect. That is the failure mode.

## Captions
Lower third, centred, one or two lines, Cormorant Garamond with one italic accent. They **never** travel
with the camera — they hold position and cross-fade on their own clock. Clear space above them in every
frame checked. No caption ever sits on top of picture detail.

## Banned, confirmed by the owner 2026-12-16
Swipe. Sweep. Masked wipe along a path (including a wipe disguised as a curve). Zoom in / zoom out as a
transition. Plain cross-dissolve with nothing physical carrying across.
