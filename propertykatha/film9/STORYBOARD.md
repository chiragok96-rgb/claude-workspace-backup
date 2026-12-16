# PropertyKatha — Mutation / Patta / Bhulekh
**One shot, no cut. 66.30 s. Blender / Cycles on the same laterite land as the four-measures film.**

## The decision behind it
I pulled your published four-measures cut from Drive and measured it against our clean plate rather than
reading our own source. It is frame-for-frame the same render with your people composited on, so a pixel
diff shows exactly what you pasted and where. The findings are in `ANALYSIS.md`. The short version:

> The thing that made it work is not the land. It is that **the camera never leaves one place, and the
> story arrives on top of that place.** The plot is a stage — lines draw themselves on it, slabs lift out
> of it, a paper rises over it — and the camera just keeps arcing.

So this film is one plot of Ram Babu's land for 66 seconds, and the registry, the bank, Form 3, the case
file, the stalled months and the new patta all arrive on it. No second location, no cut, no fake whip.

## Camera
A single unbroken arc: 24 m up, 32 mm, riding 22.2–25.4 m out, always looking at the plot centre. The
azimuth swings either side of straight-on and the aim height breathes between 2.2 m and 3.2 m. It never
stops, never cuts, never changes focal length.

**Nothing is ever truncated.** Every corner of every object that is on screen is projected every 0.1 s
and tested against a safe box of x 60–1020, y 520–1840. The result is **0 violations across all 66.3 s**
(`FIT=1 python anim9.py`). I am not asking you to take that on trust — run it.

## Six movements

| act | time | what happens |
|---|---|---|
| **1 — the shock** | 0.1–9.2 | he buys, he registers, the bank says no, and the patta still carries the old owner's name |
| **2 — the misunderstanding** | 9.6–22.1 | he thought registry changed the patta. It does not. Registry is slab one of three, and the sub-registrar sends Form 3 on to the tahasil |
| **3 — the case, and why it stalls** | 22.4–35.1 | a mutation case opens; an error and an objection land on it; the months run; it can be rejected |
| **4 — the second cost** | 35.4–40.3 | with no name on the patta he cannot sell either — **this is where the hero talks to camera** |
| **5 — the three steps** | 40.6–55.1 | Bhulekh status, the deed copy at the tahasil, the new patta with his own name |
| **6 — payoff** | 55.3–66.0 | check the patta after registry, not at loan time — then save and follow |

`BEATS.md` has all 37 beats with in/out times taken off the voiceover, and a metaphor for every one.

## One line in the voiceover that is not in the script you sent
At **18.02–22.09** you say *"ତା ପରେ Sub-Registrar Office ତହସିଲକୁ Form 3 ପଠାଏ"*. It is the hinge of the
whole explanation — it is why a case exists at all — so it has its own beat and its own metaphor instead
of passing under a held shot.

## What I changed from the four-measures film

| | four measures | here |
|---|---|---|
| caption reveal | soft wipe over 1 s+ — 4 of 12 sampled moments caught a half-written word | same wipe, **0.35 s**, starting 0.25 s before the voice, so the line is whole while it is spoken |
| Odia glyphs | — | the font I had was silently dropping conjuncts (ମଧ୍ୟ → ମଧ, ଆପତ୍ତି → ଆପତି). Switched to a face that carries them |
| your cutouts | floated — nothing under them | a **soft contact pool** baked under every slot, sized to the cutout |
| empty time | 17 s of 73 with no new object, person or camera event | no stretch longer than 2.8 s without something arriving |
| overlap | — | every overlay element tested against every cutout box: **0 collisions** |

## Documents on screen — only where you say one
Sale Deed · loan slip · **patta / Record of Rights** · **Form 3** · mutation case folder · objection slip ·
a phone showing case status. Nothing else. All generic and fictional — no emblem, no department name,
no URL, no real case number.

## Files
- `anim9.py` — the Cycles scene and the one camera arc. `FIT=1` proves the framing, `ANCH=1` writes anchors only.
- `ov9.py` — everything 2D: captions, patta, Form 3, folder, phone, stamps, end card, contact pools.
- `check9.py` — proves no overlay pixel ever enters a cutout box.
- `marks9.py` → `placement_marks.csv` — where every figure goes, every half second.
- `sheet9.py` → `storyboard.jpg` — this storyboard.
- `BEATS.md`, `CHARACTER_TIMING.md`, `ANALYSIS.md`.
