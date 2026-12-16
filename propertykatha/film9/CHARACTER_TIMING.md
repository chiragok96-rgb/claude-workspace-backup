# Where your green-screen people go

Five windows. Four are people standing *in* the land, mid-ground. One is the hero talking to camera.
Every number below is in the pixels of the delivered 1080x1920 frame, and `placement_marks.csv` has a
row every half second so you can key the position rather than eyeball it.

**The sizes are not life size, and that is deliberate.** I measured your published four-measures cut:
you pasted a 1.74 m man 460 px tall on a plot that is only 52 px per metre — about five times life size.
It reads as a presenter standing in a model of the land, and it is a large part of why that film worked.
So these marks are built to that scale, not to where a real person would project (about 90 px from this
camera).

Under every slot I have baked a **soft contact pool** sized to the cutout. In your last cut the people
floated a few centimetres off the soil because nothing was under them. Paste the figure with its feet on
the marked point and it will sit on the ground.

| slot | in | out | hold | who it is | size | feet land at | box |
|---|---|---|---|---|---|---|---|
| **A** | 0.40 | 6.90 | 6.5 s | Ram Babu, standing on the land he just bought | 181 x 430 | x 376, y 1170 → 1198 | x 286–467, y 740–1198 |
| **B** | 9.70 | 15.80 | 6.1 s | Ram Babu again, looking at the paper, thinking it is done | 197 x 470 | x 337, y 1311 → 1344 | x 225–450, y 841–1344 |
| **C** | 35.00 | 39.00 | 4.0 s | **the hero, straight to camera** — cropped at the frame bottom | 484 x 795 | bottom-left corner | x 16–500, y 1118–1913 |
| **D** | 47.90 | 51.00 | 3.1 s | a man at the tahasil counter, holding the deed copy | 143 x 340 | x 808, y 1013 | x 736–880, y 673–1018 |
| **E** | 56.90 | 59.20 | 2.3 s | Ram Babu at the payoff, patta in hand | 168 x 400 | x 244, y 1354 | x 156–332, y 954–1374 |

Total 21.9 s of 66.3 — the four-measures film ran 21 s of 73. Its two dead stretches (40–47 s and
62–72 s, where nothing but a caption changed) are gone.

## What I keep clear for you
- Slot **C** is the one that matters. For those four seconds **everything of mine is in the upper right**:
  the patta sits at x 539–985, y 663–1088 and the caption is at y 300–490. The whole lower-left quadrant
  is empty soil. I checked this frame by frame — see `check9.py`.
- For every other slot I ran the same check: **zero** overlay pixels fall inside any cutout box, at any
  sampled moment. If you move a figure from the marked point, keep it inside its box and it stays clear.

## Fade
Each slot fades in over about 0.55 s and out over 0.45 s. If you prefer a cut, cut on the slot's in and
out times above — the camera is moving continuously, so neither reads as an edit.
