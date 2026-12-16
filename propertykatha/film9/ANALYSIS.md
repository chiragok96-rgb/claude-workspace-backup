# What the viral cut actually does — measured, not remembered

Source: the owner's published cut (`lv_0_20261208210749.mp4`, 90,078,202 bytes) pulled from Drive.
It is **1080x1920, 30 fps, 2207 frames, 73.58 s** — frame-for-frame identical in length to our delivered
plate `PropertyKatha_FourMeasures.mp4`. So his edit is a pure composite on top of our render: nothing was
re-timed, re-cropped or re-cut. That means a pixel diff of the two files isolates **exactly** what he
pasted, where, and how big. Everything below is from that diff and from direct measurement of the frames,
not from our source code.

## 1. Where his green-screen humans actually go

| when | who | x range | y range | size on screen |
|---|---|---|---|---|
| 0.0–13.5 s | up to **4** villagers at once, entering one at a time | 90–860 | 360–1560 | w 150–250, **h 350–610** |
| 35.5–39.5 s | **1 hero presenter**, talking to camera | **16–500** | **1118–1913** | w ~415, **h ~790** |
| 58.0–61.5 s | 1 surveyor, squatting over the ground | 717–909 | 736–1054 | w ~175, h ~300 |

Three facts fall out of that, and they are the whole brief for a placement sheet:

- **Mid-ground people are small.** 350–610 px tall in a 1920 frame — 18–32 % of frame height. They read as
  people standing *in* the land, not as stickers on it. They grow as the camera pushes in (415 px at t=0
  becomes 611 px at t=13 for the same man).
- **The hero is big, bottom-left, and cropped by the bottom edge.** 790 px tall, feet below frame, head at
  y=1118. He occupies the **left 46 % of the width and the bottom 41 % of the height**, and in that shot
  every piece of our 3D content sits in the upper-right. The empty lower-left quadrant is not an accident:
  it is the hole we must leave him.
- **A full-screen document and a human never share a frame.** The patta paper at 56 s spans x 90–990,
  y 525–1725 — it would sit straight on top of a hero figure, so there is no figure in that shot at all.

## 2. The caption system (this is ours, and it works)

- Odia hero line, white, one **gold accent word** per line, baseline band **y 311–397**.
- English translation under it, small, light grey, wide letterspacing, all caps, **y 420–490**.
- Lines stay inside **x 67–1014** — a 66 px side margin, never touching the frame edge.
- The whole caption block lives in the **top quarter**, far above both the mid-ground people and the hero.
- Floating cream info card (big number, gold rule, tiny caps label) at **y 540–765**, centred, ~550 wide.
  Used only for a hard fact, never for narration.
- The patta/Record-of-Rights paper is generic and bilingual — Odia field name large, English small-caps
  under it, dashes for empty values, and **one row highlighted in pale yellow with a gold border**. No
  government logo, no real URL. That design is exactly right for this script and I am reusing it.
- End card: cream panel, Odisha map inside a gold ring, serif wordmark, FOLLOW button with a cursor.

## 3. What NOT to repeat

1. **The caption wipe is too slow.** Sampling 12 moments, **4 of them caught a line mid-reveal** with the
   last word half-drawn (t=0 "ମାଣରେ", t=24 "କରିବାକୁ", t=28 "ଗୁଣ୍ଠ", t=68 "ଜିଲ୍ଲା"). It is a soft gradient
   wipe and it looks premium — it is just over a second long, so each line is unreadable for its first
   second. On a reel that is read at a glance that is real lost comprehension.
   **Fix: same wipe, ~0.35 s, starting 0.25 s before the voice reaches the line.**
2. **The pasted people cast no shadow,** so they float a few centimetres off the soil. Our own render has
   a `SHADOW` switch that was left off. **Fix: bake a soft contact shadow under every placement slot** so
   his cutouts sit on the ground instead of hovering.
3. **Long dead stretches.** 40–47 s and 62–72 s are the same plot with only a caption changing — about
   **17 s of the 73 with no new object, no person and no camera event.** That is where viewers leave.
4. **One colour for 73 s.** It is beautiful and it suited a film whose subject *was* a field. This script
   is not about a field — it moves between a registry office, a bank, a tahasil and a phone screen. Keeping
   one unbroken world is right; keeping one unbroken *empty plot* is not.

## 4. The rule I am taking from it

The thing that made it viral is not the land. It is that **the camera never leaves one place, and the story
is told by things arriving on and above that one place.** The plot is a stage. Survey lines draw themselves
on it, slabs lift out of it, a paper rises over it, a house grows out of it — and the camera just keeps
arcing. That is the formula, and it transfers to this script exactly: one plot of Ram Babu's land, and the
registry, the bank, the Form 3, the case file, the stalled months and the new patta all arrive on it.

## 5. One thing in the voiceover that is not in the script you sent

At **18.02–22.09 s** you say a line that is not in the pasted text:

> ତା ପରେ Sub-Registrar Office ତହସିଲକୁ Form 3 ପଠାଏ।
> (*after that the Sub-Registrar office sends Form 3 to the Tahasil*)

It sits between "Registry ତ କେବଳ ଆରମ୍ଭ" and "ସେଠି Mutation Case ଖୋଲେ", and it is the hinge of the whole
explanation — it is the reason a case exists at all. I have given it its own beat and its own metaphor
rather than letting it pass under a held shot.
