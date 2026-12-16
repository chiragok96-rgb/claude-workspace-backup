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

## The seventeen beats
| # | t | caption (English, accent word italic gold) | picture | the steam is… |
|---|---|---|---|---|
| B1 | 0.00 | From today — for *Mahaprabhu*. | the shrine, small and far, lamps at its feet | rising off the plate set before him |
| B2 | 2.09 | From today, *Ma Lakshmi* will not cook. | her kitchen: hearth, vessels, niche lamp | lifting off the hearth as it dies |
| B3 | 3.99 | She is going to *her father's house*. | the lane out of the village at dusk | the road itself, winding away |
| B4 | 6.76 | For one *whole month*. | a field of nights | coiled into thirty small moons |
| B5 | 8.63 | From Dhanu Sankranti to *Makar Sankranti*. | palm-leaf almanac, camera travelling down | the line between the two marks |
| B6 | 11.51 | Then — *who will cook*? | the cold hearth, the empty leaf plate | thinning, almost gone |
| B7 | 14.52 | Tradition says — *Ma Yashoda*. | a second kitchen waking, lamp lit | thickening again, from a new fire |
| B8 | 17.07 | Just as in our own homes — | a row of village doorways, lamps in each | passing door to door |
| B9 | 18.59 | when the daughter-in-law goes to her mother's, | one doorway, a threshold, cloth at the edge of frame | crossing the threshold |
| B10 | 20.16 | the son eats his *mother's* cooking again. | two vessels, one old one new, side by side | joining the two |
| B11 | 22.80 | And a mother is always a *mother*. | hands-free: a lamp sheltered from wind | steady, unbent |
| B12 | 24.23 | Before the son ever feels *hunger* — | an empty plate, waiting, lit | reaching toward the plate |
| B13 | 27.42 | so all month long, | the month as a band of small marks | a long horizontal run |
| B14 | 29.35 | every day before *dawn*, | the sky before light, one star | a pale vertical column |
| B15 | 30.91 | before even the *crow* calls, | the crow on a bare branch, dark | its breath in the cold |
| B16 | 32.36 | a special bhoga is offered. Its name — *Pahili Bhoga*. | the temple finial against the sky | becoming the finial |
| B17a| 37.26 | Ghia khechudi. Garam pitha. And Dhanu *muan*. | the three dishes, each on leaf | three ribbons braiding into one |
| B17b| 41.51 | On Makar Sankranti, *Ma Lakshmi* returns. | the lane again, now at sunrise, coming back | the road, reversed |
| B18 | 45.25 | Until then, the Lord of the universe | the shrine again, as in B1 | settling back onto the plate |
| B19 | 46.70 | is only *his mother's son*. | the plate, full, steam rising — loops to B1 | begins again |

(The VO has 28 phrases; several beats above cover two. Timings are the ASR phrase starts.)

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
