# Konark — plan v2 (one shot, no cuts) · 2026-12-21

Replaces the style mix in PLAN.md (v1 kept next to it). Line timings in PLAN.md §4 still hold.

## Decision
- **One continuous 3D world, one camera, no 2D at all.** v1 dropped 2D inserts (map, blueprint sheet, paper cut-out)
  into a one-shot film; every insert would read as a cut and break the spell. Dropped.
- **Look:** the "Stylized 3D Civil Engineering" (Hoog) way of explaining — the temple builds itself on the spoken word,
  gold build-lines, one small label with a leader pin per part — plus the "Heritage Architecture Walk" rulers that
  measure in the scene (230 ft, 35 ft).
- **Engine: Blender Cycles (the Srimandir pipeline), not the Three.js template renderer.** The templates show the
  explaining grammar; the first 40 s need real sunrise light, mist, water and sand, and only Cycles gives that.
  Reuses anim.py-style camera keys, the render fleet, finish.py, assemble, popscan and gate. The cost is more render
  hours and more tokens than Three.js.

## The 2D ideas, rebuilt inside the 3D world
| v1 (2D insert) | v2 (same shot, in 3D) |
|---|---|
| River map (line 4) | Camera rises high over the real 3D coast and river; boats carry stone downstream; camera rides one back down to the site |
| Blueprint section (5, 6, 15, 16) | Architectural-model cut: the sand / roof is sliced by a clipping plane, so we see the block sinking, the foundation below, the beams inside |
| Red/gold arrows | Glowing emissive lines in the world (red = problem, gold = solution) |
| Black Pagoda at sea (12) | Camera flies out over the sea at sunset and turns back: the dark spire on the horizon |
| Paper-cut legend (18) | Night falls on the same temple; Dharmapada and the 1,200 artisans as silhouettes in torch and moon light; he becomes a light over the sea, no fall shown |

## First 40 s, shot by shot (VO seconds)
- **0.25–3.46** Blue hour, low over the Chandrabhaga where it meets the sea, mist on the water. On "ସୂର୍ଯ୍ୟଦେବଙ୍କ"
  the sun breaks the horizon and light rays cut through the mist. Camera glides up the river to an empty sand bank.
- **3.92–5.06** "ସାଧାରଣ ଦେଉଳ?" A plain temple rises from the sand… and on "କାହିଁକି" it pours back into sand.
- **5.72–7.59** "ସୂର୍ଯ୍ୟଦେବ ତ ରଥରେ" The low sun's rays turn into spokes: the sun becomes a giant chariot wheel
  of light rolling along the horizon.
- **8.09–11.43** "ପଥରର ରଥ" The wheel's light falls on the sand and draws the temple-chariot footprint in gold.
- **11.81–15.05** "ପଥର ନାହିଁ, ଖାଲି ବାଲି" Wind sweeps sand over the gold lines; they flicker red. Camera lifts.
- **15.52–18.37** High above the coast: stone-laden boats come down the river; we ride with one to the site.
- **18.77–21.43** "ବସିଯିବ" The first block is set and sinks; the sand is sliced open and we follow it down.
- **21.80–25.17** Under the sand, foundation layers stack; we rise with the tall platform up into sunlight.
- **25.51–29.81** Skimming the platform, the 24 wheels appear one by one (24 ticks), the 7 horses rise in front.
- **30.17–40.60** One wheel fills the frame; "ନା" = everything stops; the sun swings and the spoke shadow ticks the
  hours on "ସମୟ"; then red emptiness where the sanctum should be, and a gold beam shoots upward → the spire (line 11).

## Risks (honest)
- The **7 stone horses** are the hardest model; there is no free horse model on the hosts we can reach, so they are
  modelled by code. The storyboard will show whether they are good enough; if not, they stay as a few strong
  carved silhouettes rather than cheap-looking full horses.
- Cycles render time: about the Srimandir scale (≈2,000 frames, render fleet). Stills first keep that cost low.

## Next
Storyboard stills (about 14 key moments, line by line) → owner approves → full render.
