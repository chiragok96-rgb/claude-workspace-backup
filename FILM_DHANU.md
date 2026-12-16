# Dhanu / Pahili Bhoga — the film's own plan
Written to disk 2026-12-16 so that a context reset reads THIS, not a recollection of it.
48.17 s, 9:16. Odia VO already recorded (`/home/user/dhanu2/vo.mp3`).

## The conceit (this film's own — not borrowed from any previous film)
**One unbroken ribbon of steam.** It leaves Lakshmi's hearth in the first frame and never breaks
until the last. It becomes, in turn: the road she walks, the thirty nights of the month, the
crow's breath in the cold, the temple finial, the steam off each of the three dishes — and
finally settles back onto the Pahili Bhoga plate, which is where the film began. It loops.

Why this and not something else: the film is about cooking that does not stop when the cook
leaves. A single continuous line of steam IS that idea, and it is also a literal physical
carrier, so every transition is a camera move along one object — never a cut, never a dissolve.

### What is borrowed and what is not
- **Borrowed (legitimately — it is the house craft):** flat colour on warm paper ground, thin
  cream jhoti linework, soft shapes with no hard outline, lamps as the only glowing things,
  muted geru / sand / mustard / olive / indigo palette, camera travel with motion blur.
- **NOT borrowed:** any previous film's conceit. Radha Pada Darshan is feet because *pada
  darshan* is that film's subject. Do not put feet at the centre of this film. Do not reuse
  Manabasa's anything. Boita's woman-at-a-window belongs to Boita.

## Hard rules for this build
- **No drawn figures at small scale either.** Twelve attempts at a distant woman (2026-12-16)
  all read as a cone, a pawn, a bullet or a bollard. A procedural silhouette cannot carry a
  person at 100-160 px. Where a figure is wanted, either give it real size and real cloth
  (large drape, visible folds) or leave it out and let the room, the objects and the light
  carry the person. In B2 the figure was removed for exactly this reason and the frame improved.
- **No drawn faces.** Seven attempts were rejected. Bezier paths have no skull under them, so
  there is no structure and it reads wrong. Carry people by cloth, distance, silhouette,
  shadow, and the objects that belong to them.
- **Jagannath**: flat, frontal, symmetrical icon — that is how he actually is. The ornaments
  above his head are **vertically aligned**, not staggered ranks. No invented garland.
- **Captions**: see `CAPTION_SPEC.md`. Cormorant Garamond at the file's own LIGHT weight
  (declare `300`; `600` faux-bolds it), last baseline y≈1445, leading 61, max width 820,
  centred 540, English only. **y 1320–1480 is a reserved band — stage no artwork inside it.**
- Vary the shot scale beat to beat. Never the same framing twice running.

## The nine moments (rewritten 2026-12-16 to the measured pacing law)
The previous plan had 19 beats in 48.17 s = 24 changes/minute, which is Manabasa's failure
rate, not Radha's or BaliJatra's. See CREATIVE_PREFERENCES.md "The pacing law". Nine moments
is 11.2/minute, matching the two films that worked.

Inside each moment the picture NEVER gets replaced. It develops: the camera travels, the
ribbon of steam becomes the next thing, objects enter and leave frame. Every voiceover phrase
still gets its own visual - it just arrives inside a continuous move.

| # | t | VO phrases | one continuous move | what carries into the next |
|---|---|---|---|---|
| M1 | 0.00-6.27 | P1-P3 | the sanctum: Mahaprabhu, lamps, the bhoga plate. Steam lifts; the camera FOLLOWS it out of the sanctum, along the wall, into Lakshmi's kitchen, where her hearth is dying and her door stands open on the lane | the steam itself |
| M2 | 6.27-11.51 | P4-P5 | the steam coils and settles into the ruled lines of a palm-leaf almanac; the camera travels down it from Dhanu to Makar | the ruled line becomes a horizon |
| M3 | 11.51-14.52 | P6-P7 | ink wash: the cold hearth low-left, an empty leaf plate, one vermilion coal. The thread of smoke thins almost to nothing | the thread, about to go out |
| M4 | 14.52-18.10 | P8-P10 | a second fire catches from it. The thread thickens into a new plume. Yashoda's kitchen wakes around it | the plume |
| M5 | 18.10-22.80 | P11-P13 | the plume crosses a threshold; a son's plate fills under it | steam off the full plate |
| M6 | 22.80-27.42 | P14-P15 | a lamp sheltered from the wind; the waiting plate; the steam steady and unbent | the steady column |
| M7 | 27.42-34.64 | P16-P19 | watercolour: the column pales into the sky before dawn, becomes the crow's breath, then rises into the temple finial | the finial's line |
| M8 | 34.64-41.51 | P20-P24 | gold leaf: the name **Pahili Bhoga**; the line unwinds into three ribbons - khechudi, pitha, muan - braiding back into one | the braided ribbon |
| M9 | 41.51-48.17 | P25-P28 | the lane again at sunrise, Lakshmi returning; the camera carries back into the sanctum; the steam settles onto the plate - **the first frame of M1** | loops |

Nine moments, 11.2 changes/minute. Each 3.0-7.2 s long.

## Styles — taken from STYLE_INDEX.md with the owner's verdicts, NOT written from scratch
The regression on 2026-12-16 happened because new engines were written from a blank file
instead of using these. Every one below is already proven and already has a verdict.

| beats | style | engine (under `projects/`) | verdict in the index |
|---|---|---|---|
| B1, B6, B7 | Ink wash + vermilion | `panchuka-reel/sc_ink.js` | **✓✓ most-viewed film** |
| B14, B15, B17b | Watercolour | `balijatra-vo/engine_wc.js` | ✓ used in top films |
| B5, B13 | Palm-leaf manuscript | `panchuka-reel/sc_leaf.js` | ✓ |
| B16 (the name) | Klimt gold leaf | `panchuka-reel/sc_gold.js` | ✓ deity names, grand reveals |
| B2, B3, B9 | Lamplit 2D + the fixed figure | `projects/dhanu/fig.js` | owner: only the arm was wrong — now fixed |
| B1, B18 | Temple idol | `manabasa/sc_temple.js` `idol()` + `projects/dhanu/jag.js` | owner: eyes/smile/crown good — shoulder step now fixed |
| B8, B12 | Paper-cut lightbox | `balijatra-vo/lightbox.js` | ✓ |

**Do NOT use flat Pattachitra.** The index records it as "must move; rejected when flat".
A flat pata Jagannath was attempted on 2026-12-16 and read as a cartoon mascot — i.e. it
reproduced a failure mode already written down in the repo. Read the verdict column first.

## Build state
- `fig.js`, `jag.js` — the owner's own figures, each with its ONE named defect fixed
  (2026-12-16): her arm shortened and bent to the waist; his torso top widened from +-248
  to +-300 to match his head, removing the shoulder ledge. Nothing else was changed.
  **Process rule: when the owner names one defect, fix that defect. Do not rebuild.**
- `cap.js` — a straight port of `projects/dalma/common.js` caption(). See CAPTION_SPEC.md.
- `flat.js` — the craft vocabulary: `geru`, `sand`, `jline`, `jdots`, `dotRun`, `curlBand`,
  `arch`, `rosette`, `saree`, `feet`, `lamp`. Written 2026-12-16, parses.
  (`feet` exists but is NOT the spine of this film — use it at most incidentally, or not at all.)
- `cap.js` — rewritten to CAPTION_SPEC, weight fixed to 300.
- Still to write: the steam ribbon itself (the spine), and beats B1–B19 in the flat register.
- `fig.js`, `jag.js`, `hand.js`, `pata.js`, `people.js` — all rejected approaches. Do not revive.
