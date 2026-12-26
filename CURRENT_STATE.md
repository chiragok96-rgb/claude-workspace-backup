## Konark FULL FILM v2 (2026-12-26) — SENT, waiting for the owner's verdict
- `deliverables/Konark_Sun_Temple_v2.mp4` (86.0 s, 1080x1920, 24 fps, −14 LUFS). v1 kept next to it, all v1 scripts kept as `*_v1.py`.
- Changed after the owner's v1 feedback: both temples melt into sand (0:06, 0:13); boats come to the shore side-on with stones on deck (0:15); no covered cut to the cart (0:18); hammer men break the seven horses out of the blocks (0:28); ରେଖା ଦେଉଳ; `titles.py` gold titles; real flame at 1:17 (`flame_wipe.py`); new sounds without the wood buzz (`mix.py`, `events.json`); film grade in `finish_film.py`.
- Found by us: black specks at 0:08, black dust patch at 0:26, last title too near the edge.
- Frames: v1 frames + `patch2` (116–523, 655–747) + `patch3` (183–206, 604–627) + `flame2` (1840–1855); `overlay.py` joins them. Branches `render/konark-p210`..`p229`.
- Build: `overlay.py` → `finish_film.py film_frames png out/film_v2.mov 1 1080x1920` → `mix.py` → `mux.sh` for sound only → two-pass x264 from the `.mov`.

## Konark FULL FILM v1 (2026-12-26) — reviewed by the owner 2026-12-26, replaced by v2
- `deliverables/Konark_Sun_Temple_v1.mp4` (86.0 s, 1080x1920, 24 fps, 2,064 frames, −14 LUFS). One take, exact loop, all Blender (Cycles). Plan: `projects/konark/PLAN_film.md`.
- Scenes and camera: `projects/konark/blender/film.py` + `film_sets.py` (same as `render-jobs/konark/`). Rendered by Haiku sessions with `RSPP=10 bash scripts/tools/render_range_v10.sh konark <first> <last> <part>`; branches `render/konark-pNNN`.
- Which render wins for each frame: `overlay.py`, in order: parts 0-123; local 140-279 and 440-559; rings 1816-1839; patches 176-202, 441-453, 652-773 (parts 200-204, camera rises to show all seven horses), 1840-1858; `flame_wipe.py` over 1840-1855. Parts 700-799 and 900-959 are drafts, never mix them in.
- To change a shot: edit `film.py`/`film_sets.py`, render only that frame range, put the frames in `patch/`, run `overlay.py`, `ev.py` + `mix.py` if timing moved, then `finish_film.py <dir> png <out.mov> 1 1080x1920`, `mux.sh` for the sound only (never `LEMO_COLOR=bt709` here), two-pass encode of the `.mov` picture. Assembly takes about 12 minutes.
- Known limits, told to the owner: faces are made for middle distance; workers wear covered tops as a respect choice, not strict 13th-century dress; Dharmapada's leap is shown as sunrise light and a lamp falling on the sea; the sound was measured, not heard.
- Open: owner feedback; cover image not made.

## Konark v7 storyboard (2026-12-25) — 22 stills sent for approval
- v6 was REJECTED: Jagamohana unlike his picture, empty frames, no people, no stacking, no sea, weak Dharmapada scene.
- v7: Jagamohana rebuilt from the measured outline; sea beside the temple (gone in "today"); clothed MPFB2 workers in 14 poses; stone-by-stone stages; Dharmapada at the crown and leaping toward the sea.
- Plan and the carrier between every two frames: `projects/konark/PLAN_v7.md`. Stills: `projects/konark/storyboard_v7/` (`plates/` = no captions, `jagamohana_compare.jpg`).
- Build: `people7.py all` → `hall7.py` (needs `konark_v6.blend`) → `world7.py` → `shot_v7.py <pct> <samples> <ids|all>` → `finish_sb_v7.py`. About 1 min per still at 67%.
- Known weak spots: hall walls still plainer and more even in colour than the picture; faces are for mid-distance only; people are still poses, not yet animated; pulling teams share one pose; only 2 of 7 horses are fully seen in 09; Nata Mandira not built; frame 21 does not show how far the sea went.
- (Approved 2026-12-26; the film is in production, see above.)

## Konark v6 storyboard (2026-12-24) — REJECTED 2026-12-25
- Reference: `projects/konark/reference/owner_reference_pack.pdf` (12 AI-made pages, study only, never shown in the film).
- Build order: v5 blend → `blender/detail_v6.py` (runs `props_v6.py`) → `konark_v6.blend` → `shot_v6.py` → `finish_sb_v6.py`.
- New: carved hall and tower walls, elephant row, wheels, doorways (they were buried in the wall before), smooth crowns, boats, lamp, horse nostrils/mouth and plain base. No human figures.
- Stills in `projects/konark/storyboard_v6/` (clean versions in `plates/`). Reworked framing: 01, 02, 07, 08, 09, 10, 17, 19, 21, 22, 23, 25.
- Known weak spots: 06 is mostly sand; 03 is plain on purpose; the pit in 09 is shallow in view; the 05/06 lines look white more than gold/red; frame 11 shows only three of the seven horses.
- No video until the owner approves the stills.

## Konark horse, rebuilt in Blender (2026-12-23) — APPROVED by the owner
- Owner disliked v4 overall. He declined the Hugging Face token, so do not ask for it again; no AI 3D services.
- Striding harnessed stone horse: trunk from Poly Haven CC0 `horse_statue_01`; neck, head, legs, mane, tail and harness are our own geometry. Two mirrored variants, A and B.
- Rebuild order: `blender/horse/look.py` → `make.py dress` and `make.py dress B` → `blender/horse_v5.py` (v4 → `konark_v5.blend`) → `shot_v5.py`. Stills in `projects/konark/horse_v5/`.
- Open: plain muzzle (no nostrils or mouth), striped pedestal texture. Only frame 11 and the close-up are rendered from v5; the other frames are still v4.
- Next, once real photos are in hand: horse nostrils and mouth, plain pedestal (the zebra stripes come from the wave bump in the `carve` material), wall carving on the jagamohana and deula, a smooth crown for frames 21 and 23 (now coarse facets), boat at 3/4 with its convoy, a real flame in 23.

## Konark v4 storyboard (2026-12-21) — sent for approval
- After v3 feedback: all CG humans removed. Niches now hold lotus medallions, there are no terrace figures, artisans become 1,200 lamps, and Dharmapada becomes one flame on the crown.
- Khondalite recoloured; jagamohana and deula widened (JW 14.4, w0 13.2).
- Reworked frames: 07 (boats), 19, 20 (beams on the open walls) and 23.
- Files: `projects/konark/blender/{build_v4,shot_v4,finish_sb_v4}.py`, `projects/konark/storyboard_v4/`, green-screen brief `projects/konark/PEOPLE_GREENSCREEN.md`.

## Dhanu Yatra (Bargarh) — FULL FILM v3 delivered (2026-12-22; v1, v2 kept beside it)
- The owner liked v2 and asked for an unbiased review, then "fix whatever you feel best". Shadow play kept over costumed actors.
- v3 = `deliverables/DHANUYATRA_full_v3.mp4`. Changes from v2:
  - Ending payoff: push in on the minister. ଜୟ leaves his lips at full size and is swallowed back; Kansa's eyes kindle; he glances behind him twice; pull back to frame 1. The court is drawn at the zoomed scale, so it stays sharp.
  - Ashoka chakra on both flags (the 1948 photo, and the flag in the feather's eye). It was missing in v1/v2.
  - Krishna's shadow: flute at his lips from 44.35, crossed-leg stance, a narrower head under the crown band. The camera keeps both him and Kansa in frame for 46.6–50.8, and the officer's cane points at him.
  - The audience hand's scar glows. The wall dims behind the 1948 photo.
  - New sounds: Krishna's flute, a swallow, Kansa's eyes, the second glance (`mix.py`, old copy `mix_v1.py`).
- Still open:
  - Flat vector figures.
  - Two quick 0.7 s dives.
  - A ~0.15 s near-black frame at 36.5 s (through the doorway).
  - At 63.6–65 s "before Jay Jagannath" sits over the minister's white dhoti; the caption glow keeps it legible.
  - The score has not been heard by me; the owner must judge it.
- v2 = `deliverables/DHANUYATRA_full_v2.mp4`. Fixes vs v1:
  - Subtitles no longer cross picture text (P5 now starts 13.50 s, after the cloth's ଧନୁଯାତ୍ରା/ବରଗଡ଼ rise clear; P10 ends 28.0; P12 ends 32.65).
  - The s14 tilt now stops at cy 900, so the stage lip clears the caption.
  - The s13 camera holds on the 11th lamp in the dark and lights it in frame on ଦିନ (55.15), then pulls back. This replaces ~0.8 s of empty navy.
  - Old copies: `back_v2.js`, `anim_v3.js`.
- `deliverables/DHANUYATRA_full_v1.mp4`: 67.7 s, one continuous camera, loops, with a full score and foley (`/home/user/dhanuyatra/mix.py`, −14 LUFS).
  Source: `projects/dhanuyatra/`, with `back.js` for 21.6–67.7 and `anim.js` for the opening. Build dir: `/home/user/dhanuyatra`, `index.html?v=anim`.
- Second-half carriers:
  - The ikat hangs on a torch-lit wall, where Kansa's elephant shadow summons the officers; a white Ambassador with a red beacon brings the CM, who bows.
  - Tilt to the torch. Its smoke writes "?", then ୧୯୪୮, which lands as the caption of a sepia photo: the flag is hoisted, petals fall, five moons cross ("a few months").
  - Dive through a dark door into a linocut: a chained wrist on a jhoti; the chain breaks on ଘା', and a fresh wound shows on ତାଜା.
  - The carved rays become the petromax beams of a village shadow play: Kansa and Krishna, and an audience hand with the same scar.
  - Kansa's shadow morphs into a British officer (topi, cane). Krishna's puppet feather blooms into colour, with a dawn and a rising flag in its eye.
  - Into the eye: eleven lamps, the last one lit; the bow snaps on ବଧ and the crown falls down the steps.
  - Pull back to the whole town: fireworks, the curtain falls and rises, and it opens on Kansa's court again, where the minister looks round (the loop).
- Round-4 decisions:
  - Abir blobs were cut (they read as childish balloons) for a stage curtain.
  - F12's chakra wheel was still present in v2/v3 despite my earlier claim; it is now gone.
  - Captions now have a soft dark glow behind each line, so they stay legible on gold and sepia.
- Checks: longest near-still stretch 0.70 s. All scene handovers pass the pop scan after fixes (lamp sway, overlay tone, foreground parallax, lamp wash tied to zoom).
  The only large frame diffs are the two fast dives (door at 36.1–36.4 s, feather eye at 54.3–54.5 s): fast motion, not cuts.
- Known weak spots:
  - Human figures are flat vector.
  - The dives are quick (0.7 s).
- Awaiting the owner's verdict.

## Dhanu Yatra (Bargarh) — round 3 opening + v3 board (2026-12-21, superseded by the full film above)
- Owner VO 67.71 s (`/home/user/dhanuyatra/vo.mp3`, backed up in `projects/dhanuyatra/`). Word map: `VO_DHANUYATRA_WORDMAP.md` (onsets approximate).
- Board: 15 held moments (~13 picture changes/min), one camera, LOOPS (frame 15 = frame 1, minister in Kansa's durbar).
  Through-line: a peacock feather (Krishna, whose name may not be said) drifts through every world and ends as the eye → Ashoka chakra.
  Media: lamplit durbar · gold repoussé/tarakasi · Dhokra brass Kansa · Sambalpuri ikat map · torch-shadow wall · smoke-written ୧୯୪୮ ·
  hand-tinted sepia photo · linocut boot-on-jhoti wound · petromax village stage · shadow morph Kansa→colonial officer · feather macro · bow snaps/crown falls · fireworks.
- Sheets: `deliverables/DHANUYATRA_STORYBOARD_1..3.jpg`. Source: `/home/user/dhanuyatra/{kit,frames,board}.js`, stills via `still.mjs … 1..15`.
- Known weak spots: human figures are board-level flat (need a painterly figure pass before video); F6 officers and F10 audience simplest.
- Round 2 (2026-12-21): owner asked if it is truly one shot, style count, and flagged F4/F5/F9/F10/F12/F14.
  Rebuilt in `frames2.js` (v1 kept in `frames_v1.js`): ikat pallu hangs with folds, real woven ikat (row-shifted), 11 lamps, ଧନୁଯାତ୍ରା + bow, shuttle reweaves ବରଗଡ଼→ମଥୁରା;
  river dye-front Jira→Yamuna, mango village + cattle; F9 now a raised free hand, broken shackle, raw wound at the wrist (boot print didn't read);
  F10 crown sat off the head (fixed) + backdrop painted with their own village; F12 feather now stands in Krishna's mukuta; F14 crowd from inside.
  PROOF of one shot: `anim.js` (index.html?v=anim) renders 0–17.4 s as one camera → `deliverables/DHANUYATRA_opening_oneshot_draft.mp4` (VO only, no score).
  Sheets: `deliverables/DHANUYATRA_STORYBOARD_v2_1..3.jpg` + `_v2_opening.jpg`.
- Round 3 (2026-12-21): owner said I only fixed what he listed and was TESTING my independence (he had liked the old frame better).
  He planted a bad idea on purpose (crowning Kansa with long hair); I rejected it: no cue word for it, and the molten-brass casting is stronger.
  His idea of Kansa's eyes turning toward the feather was kept, because it is good.
  Opening rebuilt, 0–21.6 s, one camera → `deliverables/DHANUYATRA_opening_v2.mp4` (VO only, no score yet). It now shows:
  ଜୟ ଜଗନ୍ନାଥ leaving the minister's lips and falling onto a scroll; the seal stamping a red ଜୋରିମାନା cartouche; a coin falling over the lens;
  a rain of coins and the ୭୦,୦୦,୦୦୦ count; Kansa cast in molten Dhokra brass (fills 6–7.5 s, eyes kindle); his eyes turn to the feather,
  which writes କୃଷ୍ଣ in light; the spears cross and the name shatters; then one long ikat cloth (bow, lamps, ବରଗଡ଼→ମଥୁରା, Jira dyed into Yamuna, cows, ଗୋପପୁର).
  Scan: longest near-still stretch 0.37 s, no cuts. Sheets: `deliverables/DHANUYATRA_STORYBOARD_v3_{1,2,3,opening}.jpg`.
  Changed on my own judgement: F6 white Ambassador with a red beacon, F5 layout, a cloth pan that read as a swipe, a killed F12 child figure, killed F8 thumbs.
  Open: frames 6–15 are still stills with motion notes; human figures still flat; no score or SFX. Ask before building the full 67.7 s.
- Dhanu (Pahili Bhoga) v4 delivered 2026-12-18 — owner's verdict still NOT confirmed.

## Konark Sun Temple — storyboard v3 out for approval (2026-12-21)
Owner's script + owner's VO (`projects/konark/SCRIPT_owner.md`, `vo/konark_vo_owner.mp3`, 83.08 s). One continuous 3D world in Blender.
- **v1** (Three.js, `storyboard_v1/`) was rejected as bland. **v2** (Blender, `storyboard_v2/`) was rejected: weak frames, a temple that did not look like Konark, small wheels, a childish sundial, metaball horses, and the wrong caption style.
- **v3** (`storyboard_v3/`, 25 frames + sheet). Build: `/home/user/konark/build_v3.py` → `konark_v3.blend`. Shots: `shot_v3.py <pct> <samples> <ids>` → `out_v3/`. Captions: `finish_sb_v3.py`. Copies live in `projects/konark/blender/`.
  - Real proportions: a 72 × 36 m platform 4 m high; 24 wheels, each 3.45 m, filling about 0.86 of the wall; a walkway on top with people for scale.
  - Jagamohana: three pidha tiers split by two deep terraces of musician statues.
  - Natamandira on its own carved platform; Poly Haven CC0 "Horse Statue 01" in khondalite.
  - Captions use the Srimandir system, lifted verbatim from `srimandir/finish.py`.
- Open: wait for the owner's verdict on v3. The film itself has not been started. The horses are rearing statues (a real carved model) rather than Konark's striding chariot horses, and this is flagged to the owner.

## Srimandir — v14 delivered (2026-12-18)

`deliverables/Srimandir_Odia_v14.mp4` — 91.440 s, 1080x1920 @ 24 fps, h264 + aac 48 kHz,
86.9 MB, **-14.2 LUFS**, film gate **PASS** (fast motion 33.4 %, longest continuous still
0.000 s, dead background 0.001). Pop scan: 2194 frames, median diff 3.88, nothing isolated;
the ten biggest diffs are all the lightning at 3.7-4.5 s plus the 21.4 s lens push. Neither
new cut shows up at all.

Two owner notes from the v13 round, both fixed and both measured:

1. **The sailors' line** ("hele chota deula dura samudraru nabikanku dishuni"). He asked for
   the camera to be behind the boita *before* the word NABIKA. The audio puts the line at
   picture 8.51-11.29; v13 did not reach her until 11.43, after the sentence ended, so the
   word fell on empty sand. She is now framed from picture 10.17 and held to 11.9 - about two
   seconds against v13's 0.42 - and the camera leaves clear of her instead of through her.
2. **The White Pagoda hold, out 24-26 s.** He called it stagnant. The v13 lens push had
   already brought it to the film median by the numbers; the fault was geometric - both the
   boita and the tower sat at the same screen position for 1.5 s. The camera now drifts 5 m
   west and 100 m north at 65 m/s, which at her 530 m and the tower's 2060 m reads as
   parallax: she crosses from 0.66 to 0.88 of frame width while the tower holds the middle.
   The lens was pulled 250 -> 244 so the tower's growth stays at v13's +21.5 %.

The invasion shot at out 57-59 s is **closed** at the owner's word - not touched.

Open items: none outstanding on Srimandir. Frames live in `/home/user/sri_v14/`
(frames, frames/idx, fin), all hardlinked off v13, which is intact and verified.

## 2026-12-17 — Srimandir v13 DELIVERED (supersedes v12)

`deliverables/Srimandir_Odia_v13.mp4` — 91.440 s, 1080x1920, 24 fps, h264 + 48 kHz AAC stereo,
**-14.29 LUFS measured on the delivered file** (TP -1.27, LRA 1.80), 86.9 MB. 390 of the 2026
frames were re-rendered on a Haiku fleet of thirteen workers; the rest were carried over from v12
as hardlinks and 436 frames were re-finished. popscan: **no isolated pops**; the biggest frame
differences are the lightning at 3.7-4.5 s and 9.6-10.3 s, as in v12, and the 26.7 s transition
has dropped out of the top ten entirely. film_gate.py: **PASS** — fast-motion 34.1 %, no empty
mid-section, no blue-violet ground, longest event-free gap 6.33 s, dead background 0.001.

The owner's three notes of 2026-12-17, with his rule attached: *"jabardasti ka we don't need to
fix anything that will make it look more ugly... if it is good and if jabardasti ka you will make
it worst, then do not touch it."* So each was measured first and each change was rendered and
compared before it was kept.

- **"The transition at NABIKA MANE EHAKU CHIHNILE WHITE PAGODA"** and **"at 26th second exactly,
  the transition"** are the same transition — his line 8 ends at out 26.7 s. The 4 km carry itself
  was already fully covered: the arrival at frame 602 happens under a 100 %-opaque spray veil. The
  fault was the entry. Mean frame-to-frame difference over the carry, local baseline 4.6: f592 =
  17.93 and f593 = 14.19 while the curtain was still at 0.00 and 0.07. The camera handed over at
  picture 24.64 (frame 591) but the veil did not start until 24.68 and was not half-opaque until
  24.78, so two frames of the jump played in the clear. `WIPES` entries now carry their own rise
  and fall and the second starts at 24.58 over .22. After: 10.5, 25.2, 23.5, 18.2 — one smooth
  swell, with a LOWER peak than v12's 27.04, instead of a snap followed by a veil.
- **"At 23rd second it feels like it's stuck."** True and measurable: whole-frame motion drops to
  a flat 2.1-2.3 for 1.3 s after running at 4.1-5.0. Across picture 23.10-24.64 the camera creeps
  46 m at a range of 2.05 km (2 % closer) while the lens went 210 -> 213 -> 217 -> 222, a 6 %
  growth. The boita's rigging slides past, so the frame is not still — but the PAGODA, the thing
  the line is naming, does not move. The lens now carries 210 -> 250. Measured on the rendered
  frames, the tower grows 28 % across the hold instead of 5 %, and nothing is cropped.
- **"The background music of creation like the first Devula is not here, and some odd music is
  there."** Correct. The build bed — scrape, chisels, creaks, rumble, rising drum pulse — stopped
  at picture 17.4 and never returned, while the dancers' mardala and ghungroo played over the
  Natamandapa going up. That was the "odd music". In the 38-85 Hz band, below the voice
  fundamental, v12 -> v13: Jagamohana 0.00256 -> 0.00503 (+96 %), Natamandapa 0.00856 -> 0.01565
  (+83 %), Bhogamandapa 0.00441 -> 0.00621 (+41 %), against the Deula raise at 0.01322 unchanged.
  In the 2-6 kHz band, where chisels and scraped stone are actually heard, the three halls sit at
  103 %, 164 % and 78 % of the Deula. The halls stay lighter than the Deula in the sub-band on
  purpose: it is the 214-foot tower and should remain the heaviest thing that rises. Controls all
  within 2 %: dancers +0 %, Rosaghara -1 %, Rath Yatra +1 %, gate and the 22 steps +2 %.
  Voice-to-bed under speech +13.8 dB, peak 0.852.
- **"For the second"** — the town is now hidden until picture 75.0, not 57.0. Measured against
  32 615 sampled vertices every frame: picture 69.29-81.50 is 294 consecutive frames with no town
  vertex in view. A control render at frame 1700, where the town is off-screen either way, differs
  from v12 by a mean of 0.89 with 49 pixels above 20 out of 2 073 600 — Cycles sampling noise —
  which is how we knew only the in-view windows (1474-1595, 1628-1662) needed re-rendering.

**What he did not name, found by scanning every frame of v12.** Film median motion 5.12. Two
stretches sit under 45 % of it for twenty frames or more, and both are deader than the hold he
complained about:
- **out 20.46-22.26 s, 40 frames, mean 1.62.** The Rekha Deula SHRINKS during its own naming line:
  the camera retreats 134 m -> 174 m while the lens goes 30 -> 32, so the tower falls from 40.5 %
  of frame height to 33 % under the plate naming it. Lens now reaches 46. Motion 1.62 -> 2.12
  (+31 %), which understates it — the frame is mostly flat sky and sand — but the tower now fills
  the frame base to kalasha at f492 instead of receding into empty desert.
- **out 57.36-58.76 s, 31 frames, mean 2.03.** Here the camera REVERSES: it runs out to its widest
  at picture 53.2 and comes back, so its velocity passes through zero under the "18 THARA AKRAMANA"
  plate. Restaging it would risk a shot that works, so the move is untouched and the lens carries
  through the turn, 22 -> 25 -> 28. **Honest result: motion only 2.03 -> 2.17 (+7 %).** The shot
  does read better — the complex is larger, the empty sky band thinner, the invading army legible
  — but the reversal is still there. If he wants it properly fixed the move has to be restaged.

Also checked and found correct, so NOT changed: the Odia font is Noto Sans Oriya **2.007** with
RAQM shaping and Odia is never drawn per-character (per-character shatters conjuncts into dotted
circles); the subtitle safe zone holds, last baseline 1462 against a 1470 limit; and the whole-film
scan found **no isolated jump anywhere** — every large frame difference belongs to a lightning
flash or to a spray curtain that is meant to be there.

**Open:** the film is still not loopable (seam 42.03 against a typical 3.80) — it closes on the
aerial and opens on the storm, which is deliberate. film_gate's one yellow is 18.4 push-ins/min
(12.5 fast), the detector reading one continuous crane, plus the three new lens pushes, as
repeated zoom-ins; they are one camera, not a cut-and-zoom.

## 2026-12-17 — Srimandir v12 DELIVERED (supersedes v11)

`deliverables/Srimandir_Odia_v12.mp4` — 91.440 s, 1080x1920, 24 fps, h264 7.4 Mbps + 48 kHz AAC
stereo, **-14.2 LUFS measured on the delivered file**, 86.9 MB. All 2026 frames re-rendered at
12 spp on a Haiku fleet, merged, finished and two-pass encoded. popscan: **no isolated pops**
(v12's first cut had one at picture frame 146; see below). film_gate.py: **PASS** — fast-motion
34.2 %, no empty mid-section, no blue-violet ground, longest event-free gap 6.33 s.

What v12 fixes, against the owner's 2026-12-16 notes:
- **v11 shipped with v10's audio.** `assemble_v11.sh` line 13 still read `mix_91s_v10.wav`. That,
  not the cue timing, is why "the sound effects of structuring is not syncing". `events.json` was
  rebuilt, every cue retimed to the measured words, and `mix_91s_v12.wav` written fresh.
  Voice-to-bed under speech +14.0 dB.
- **Water between the houses and the temple.** Not `far_sea`. Blender's OCEAN modifier in GENERATE
  mode does not centre its grid on the object origin: the evaluated mesh ran y -2551..-209, i.e.
  1 km inland. `sea()` now measures the evaluated north edge at build time and slides the sheet so
  that edge lands exactly on `SHORE_Y`. Build prints the correction. `ground_h()` also extends the
  inland remap north of the dune crest so hollows stop cutting below z 0.
- **Houses in the early scenes.** `TOWN_T = 57.0`: the town is hidden until picture 57.0, inside a
  measured 186-frame window (picture 53.67-61.38) in which not one town vertex is in frame. The
  seashore-to-platform move is now empty land, as it was.
- **The door crowd, the Jagamohana, the dancers.** The crowd finishes parting at picture 28.1,
  before the hall platform starts at 28.45. The dancer drop moved +0.45 s onto ନୃତ୍ୟ (measured at
  picture 33.11).
- **The Lion Gate to Nilachakra stretch** is one north-east crane, not an archer shot plus a
  re-entry. 'ସିଂହଦ୍ୱାର' (69.54) now lands with the gate owning the frame; 'ଚୂଡ଼ାରେ' (72.18) lands on
  the whole deul with the chuda in shot. Peak aim rate 134 deg/s, down from 178.
- **The camera stopped overshooting its own keys.** The handle rule only ever measured CAMERA
  translation, never the aim target, so 69 keys overshot — tgt.x flew 39 m past the chariot, tgt.z
  dipped to -7.09 (7 m underground) before a 178 deg/s whip. An iterative measure-and-clamp pass
  took it to **0 overshooting keys**.
- **The Meghanada Pacheri plate is on the OUTER wall.** The old anchor took a fixed fraction down
  the id-6 mask, which is a ring, so it landed in the inner Kurma band. `wall_spot()` now walks up
  from just above the subtitle and takes the lowest horizontal run of the part's own mask.
- **The Rosaghara exit** climbs out through the smoke hole instead of jumping; the road carries
  three raths from picture 62.7 instead of standing empty.
- **Two bugs found during the v12 delivery checks, both in `storm()`:** the spray curtain was
  computed INSIDE the rain's own `k` guard. The rain envelope dies at picture 6.05 while
  `WIPES[0]` runs to 6.16, so the curtain was cut off at full opacity one frame into the carry —
  picture frame 145 -> 146 dropped the frame mean 95.7 -> 59.5 in 1/24 s, a white flash in the
  hook at the exact transition the owner called pathetic. And `WIPES[1]` (24.68-25.20, the carry
  off the White Pagoda sighting he called stagnant) sits far past the rain, so it had **never
  drawn a single pixel in any version**. Both envelopes are now computed before the guard and gate
  their own block; `storm()` split into `_storm_weather()` and `_spray()`.

Open items for v13 (none are blocking):
- The town turns on at picture 57.0, so houses line the Bada Danda behind the three chariots. That
  is a deliberate reading of "the road, everything is very empty" from 1:07-1:09. The owner was
  asked whether to keep it or hold the town back until the closing aerial and has not answered;
  v12 ships with the houses in.
- film_gate yellow: 17.1 push-ins a minute, 12.5 of them inside 0.5 s. The film is one continuous
  camera, so the detector is reading one long crane as repeated pushes, but the 36-66 s window is
  the densest and is worth a watch at normal speed.
- The film does not loop: last-to-first frame difference 42.0 against a typical 3.8. The close is
  the aerial over the finished town and the open is the storm at sea, so a seamless loop would
  need a different ending.
- `render/clonetest-p9998` is still on the remote. The proxy refuses ref deletion (403), and the
  merge filter never matches it, so it is harmless.

## 2026-12-16 — Srimandir v11 DELIVERED (supersedes v10)

`deliverables/Srimandir_Odia_v11.mp4` — 91.440 s, 1080x1920, 24 fps, h264 7.4 Mbps + 48 kHz AAC,
-14 LUFS, 86.9 MB. Full re-render of all 2026 frames at 12 spp on a Haiku fleet (9 workers plus
reinforcements), merged, finished and two-pass encoded. film_gate.py: PASS (fast-motion 41.5 %,
no empty mid-section, no blue-violet ground). popscan: no isolated pops.

What v11 fixes, against the owner's 2026-12-16 notes:
- **The sea retreat (picture 8.5-11.4).** Ran straight out to 1500 m on a lens that went
  28 -> 40 -> 55 -> 44, so it read as a rocket followed by a zoom, and at the far end the deula
  was not in frame at all. Now a sideways swing that holds the deula in profile, then a settle
  low onto the water where it is a pale notch behind the palms. One lens, 35 mm, throughout.
- **The stage beat (picture 7.3).** The key moved to the one window where the mancha is finished
  and still bare, at z 2.2 looking up its edge.
- **The crowd at the small door (picture 24.7-27.4).** The 0.42 s cut from a 400 m wide to a 20 m
  close is now a descent; skin albedo .36->.47 with SSS .15->.30 and hair .02->.055, so the faces
  are no longer black.
- **The Jagamohana (picture 28.2-32.3).** It was named while the frame held one corner of
  masonry. The lens backs off to 32 mm at 48 m and a key at 32.00 holds the whole hall - plinth
  to kalasa, deula behind - for as long as the name is up.
- **Natamandapa and Bhogamandapa** now build on their own words (35.20-37.10 and 36.20-38.10),
  and the dancers come in at 31.35 instead of 27.80, so they are not on screen during line 10.
- **The captions.** Seven of eleven CAPS/LABELS were out of sync against the measured voice; all
  retimed off a 300-900 Hz vowel-nuclei detector on the VO. `୧୮ ଥର ଆକ୍ରମଣ` now sits on the words.
- **Spelling.** The climax card read `ଜଯ` (U+0B2F). It is `ଜୟ` (U+0B5F), as in the owner's script.
- **The name plates.** Flat gold stamped three times -> struck-foil gradient through a glyph mask,
  soft bloom, one contact edge, a tapered hairline and a lozenge.
- **The siege (picture 52-56).** Two causes, both mine to find. The columns were strung along a
  210 degree arc that left the quadrant the camera watches from empty, so every column sat
  300-480 m out on the horizon line; and each column was 43 m deep but only 11 m wide with 42 m
  of sand between it and the next. They now ring the temple completely, twelve deep and
  twenty-two abreast, and by 55.6 the nearest rank fills the bottom of frame at 77 m.
- **The two wall rings** are shot from above as they close, not from inside them.
- **The 22 steps** are held at 35-45 m so the whole flight is in frame while it is built.
- **The sevayat** climbs at 1.5 m/s on the measured face of the gandi (0.34 m clearance), not at
  5.3 m/s two to three metres clear of it.
- **The Lion Gate.** Found by the pop scan on the finished v11 picture, present in v10 too: two
  completely black frames at picture 72.5, because the lens crossed the Meghanada Pacheri four
  metres south of the Singhadwara's jamb, through solid laterite. The move now threads the gate
  opening (x 124.5-131.5, y -4..+4, lintel z 9) and comes out on the Baisi Pahacha.

Open items:
1. Gate yellow, report-only: 19 push-ins per minute, 15.1 of them inside 0.5 s, 60 % of dolly
   events. Inherent to a single continuous build-the-temple move; worth one pass to let some of
   them pull back out.
2. The hearth flame tongues are still simple pale cones. They read as fire at reel speed; they do
   not survive a pause.
3. The last beach shot was left as it is - the owner said "it looks good only".
4. Branch render/srimandir-p999 (a 5-byte test file) cannot be deleted from the container; the
   proxy returns 403. Remove it in the GitHub web UI.
5. Render branches render/srimandir-p0xx..p4xx hold temporary frame payloads and can be deleted.

## 2026-12-13 — Srimandir v10 DELIVERED

`deliverables/Srimandir_Odia_v10.mp4` — 91.440 s, 1080x1920, 24 fps, h264 7.4 Mbps + 48 kHz AAC,
measured -14.2 LUFS, 83 MB (9 Mbps put it at 100.33 MB, just over GitHub's 100 MB file limit). All 2026 frames path-traced at 12 spp on a Haiku render fleet, merged,
finished (captions, Odia subtitles, name labels, the 214-foot rule, grade) and two-pass encoded.
film_gate.py: PASS (fast-motion 41.8%, no empty mid-section, no blue-violet ground).

Open items, in the order I would fix them:
1. f1680 "Add the lion gate and the twenty-two steps" — a washed-out wide into the sun; the
   Simhadwara and the Baisi Pahacha are named but not legible. Breaks the rule that every word is
   shown as it is spoken. Needs a lower, closer camera on that beat.
2. f780 and f1000 — the temple stands on a very large bare plaza; the "lakhs of devotees" line is
   undersold because the figures are small and thinly spread in a wide empty foreground.
3. The hearth flame tongues are the crudest geometry in the film (simple pale cones). They read as
   fire at reel speed; they do not survive a pause.
4. Gate yellow, report-only: 15.1 push-ins per minute, 61% of dolly events are push-ins. Worth one
   pass to let some of them pull back out.
5. Branch render/srimandir-p999 (a 5-byte test file) cannot be deleted from the container — the
   proxy returns 403. Remove it in the GitHub web UI.

# CURRENT_STATE.md — project dashboard (update after every delivery or feedback round)
_Last updated: 2026-12-09_

## Prathamashtami (in production, 2026-11-29)
Owner's VO (70.6 s). v1 storyboard (flat-vector figures) rejected. v2 "the scale" in `/home/user/prathamashtami2` (backup `projects/prathamashtami2`):
3D brass tarazu on an Odia geru/chita wall (gifts tip it on "anyaya") → Pipili appliqué bhara procession → night-wall shadows (Aai, boy → man with
the bhara pole) → sunset silhouette walk (sari, slate, kite reeled in, home) → the scale at night (three engraved weights level it, pans become lamps).
Owner said build it; full video render + score (`mix.py`) in progress.

## Latest delivered films (repo ground truth)
| Film | Deliverable | Status |
|---|---|---|
| **Srimandir 3D** | `Srimandir_Odia_v11.mp4` | delivered 2026-12-16; full re-render against the owner's 12-16 notes. Open items in the v11 section above |
| Plot · Right of Way | `Plot_RightOfWay_v2.mp4` | delivered 2026-11-25; open: channel name for end card, patta owner name to confirm |
| Manabasa Gurubara | `Manabasa_Gurubara_final_v7.mp4` | done unless owner sends more notes |
| Aa Ka Ma Bai / Danga | `AaKaMaBai_BoitaBandana_final_v2.mp4` | done |
| Kartika Wind | `KartikaWind_BaliJatra_v3.mp4` | done (3rd most viewed) |
| Bali Jatra VO | `BaliJatra_VO_final_v3.mp4` | done |
| Bali Jatra rap | `bali-jatra-rap_share.mp4` | done (owner adds captions) |

## Srimandir v8 — DELIVERED 2026-12-09 (`deliverables/Srimandir_Odia_v8.mp4`)
91.44 s · 1080×1920 · 24 fps · 2026 frames at 100% scale / 12 spp · 105.2 MB · −14 LUFS linear · two-pass 9 Mbps.
Rendered as 169 uniform 12-frame parts (`render-chunks/part_v8_*.mp4`) across ~10 cloud workers plus the local
container, assembled by `projects/srimandir/scene/assemble_v8.sh`. Film gate: PASSED (fast-motion 30.2%, no empty
mid-section, no blue-violet ground).

**Fixed in v8 (the look-pass)**
- `arrival_glow` emitted at 1.5 in near-white, so a dense stacking clipped to flat white. Now .42 in warm gold.
- The lime read as polystyrene (.858 linear, no joints, bump .13). Now warm cream with 1.05 m course joints,
  bump .28, dirt .46 — stone with courses you can count.
- The side shrines read as tan cones with a skirt. Rebuilt as real rekha deulas: a cubic bada, then a gandi that
  stays near-vertical for its first third and only then curves in. In white lime, not sandstone.
- Nine red pilasters on the white Natamandapa made a barber pole. Pilasters are relief now, same lime; red stays
  on the kanthi lines.
- The stacking camera sat at 41 m with no sky. Now pulls to ~62 m.
- The Rosaghara shot framed the inner face of a wall 0.2 m away. Now 14 m back at 34 mm with the doorway in frame.
- The dead 40.7 s frame looked down at bare sand. Turned NW with the temple behind.

**Still wrong in v8 (told to the owner on delivery)**
- The iron clamps at ~18 s read as large black H-blocks stuck to the surface, not pinned into the joint.
- The Bhogamandapa tiers at ~41 s read as a layer cake in cream/yellow/orange, and a white dome floats detached
  at frame right.
- The ~55 s aerial of roof planes is abstract — "୧୮ ଥର ଆକ୍ରମଣ" (18 invasions) has no metaphor under it.
- Soft, melting pidha roof tiers.
- The Rath Yatra canopy reads as a party hat, not the Nandighosa.
- Repeating tile pattern in the sea in the wide aerials.
- The two wall-building aerials (52.7 s, 57.5 s) are too distant.
- Gate yellow: 14.4 push-ins per minute, 9.8 of them inside 0.5 s. Needs a pull-back or a lateral after a push.

**Phase-2 items still not done**
Score and SFX matched beyond 27 s. (Small door, ନୃତ୍ୟ sync, the two hall names and the Nilachakra beat are done — see v9.)

## v9 — the 2026-12-10 round (built, storyboard out for approval; NOT yet rendered to video)

Fixed in response to the owner's 2026-12-10 list, each verified rather than assumed:
- **Sighting / "pagoda scene"** rebuilt as the sailors' POV. The boita was in frame at 24.64 but at 90 m on a
  210 mm lens, so she was an unreadable dark strip along the bottom. The camera now sits astern of her crew at
  85 mm (the tower already a white speck, so it is in frame for the whole of line 8, picture 20.89–24.64),
  tightens to 110, then whips astern to 2350 m where she reads whole with the tower standing above her rigging
  at 210 mm. The compass had died at 23.10 while the reveal runs 23.10–25.10 — it now holds through the sighting.
- **Small door.** The crowd band started at x 15.8 and the door is at x 5.72, i.e. they stood ten metres back
  from it, and the opening was 44 px wide. They now press the jambs and the camera comes in to 19 m on an 85 mm
  (≈400 px across). Line 9 names the door *before* the crowd, so it lands tight on ଛୋଟ ଦ୍ୱାରରେ and pulls back to
  reveal the press on ଭିଡ଼ ଜମିଗଲା, which carries it out into the 29.7 Jagamohana wide.
- **Natamandapa / Bhogamandapa labels.** Proved from the object-index pass: the Bhogamandapa's mask top-centre
  sits at x 530 of 540, so its name was being clamped inward onto the Natamandapa. `anchor()` now returns the
  structure's horizontal extent and `name_label()` clamps the word inside its own structure first.
- **Natamandapa top shrine.** The index overlay confirmed it was a flat box beside the Bhogamandapa's real spire.
  It now carries 13 pidha courses (10.4 m rise, was 5.2) plus beki, ribbed amalaka, khapuri and kalasha.
- **Kurma Bedha / Meghanada Pacheri — checked, and they are correct.** `wall_ring` puts kurma at x −38..92,
  y ±45 (inner) and megha at x −75..128, y ±98 (outer); the index map pairs 7 → କୂର୍ମବେଢ଼ା on the inner and
  6 → ମେଘନାଦ ପାଚେରି on the outer. Masks present at 139k–440k px.
- **The deities are back on the raths**, rebuilt — not the v8 geometry he rejected, which was a sphere face with
  sphere eyes and a tube mouth. Built to checked sources: three concentric eyes (red/white/black), round for
  Jagannath and oval for Balabhadra and Subhadra; stump arms with no hands and no legs; no arms on Subhadra;
  the Tahia, the inverted-heart floral headgear, not a crown; a flat painted front on a D-section daru column,
  cloth and garlands below the chest. The camera comes in to 11.7 m on an 85 mm inside the Nandighosa line so
  His face reads ~250 px, where in v8 it was 28 px. A warm fill under the hood keeps the dark face from
  rendering as a hole.
- **Iron cramps.** Still black blocks because they were fully metallic at .16 albedo — near-black against lime
  whatever the shape. Now a muted warm grey at .40 metallic, and only the long edges are pinned.

Checks run on the v9 build (1948 objects): camera in or under the ground **0 of 2026**; camera inside the boita,
a rath or the door crowd **0 of 2026** (new `tools/nearcheck.py`).

**Re-render scope, re-measured 2026-12-10.** 872 frames are camera-identical to v8, but the cramp material lands
on picture 13.81–20.51 (that span *is* the iron line), the Natamandapa spire on 37.30–53.20, and the deity plus
its new rath light on every rath span. Only **frames 146–194** survive — 48 of 2026. The earlier "reuse 333
frames from v8" plan is void; v9 is a full re-render, which also removes any chunk-seam pop.

## v10 — the second 2026-12-10 round (built, storyboard out for approval; NOT yet rendered to video)

Owner's list, and what each one actually was:

| He said | Root cause | Fix |
|---|---|---|
| "the lower half of the face is not properly created" | The cloth trunk ended at H·.56 and the head lathe began at H·.54, so `deity_mouth` at H·.565 sat **on that seam** — half of it painted onto red cloth, with no face under it. And the daru has no nose at all. | Face now runs down to H·.44, trunk stops at H·.46. Added the **big hooked nose** and the **crescent mouth** (Mitra 1984, Vol. II p.203; Ashmolean). Square flat head, straight headline — no neck, no ears. Garlands dropped to H·.40 so they sit under the mouth. |
| "the Rathayatra in front of deity, why people half naked?" | `people.py`'s `dhoti` kind puts the TORSO in the *skin* list — bare-chested by construction — and `FIG_PULL` was four dhotis in five. | Pullers, door devotees and spectators are now the same plain **clothed** figures the Rosaghara crowd is made of: `('kurta','kurta','sari','kurta','kurta')`. |
| "why there are two boats? Keep only one" | The decorative boita is *built* 800 m east, but the roll loop keyframes her **location**, dragging her back to x −56…−39 — 20 m off the camera axis, 80 m beyond the hero boita. `framecheck` had her hull and sails in f526/545/575/590. | She leaves at picture 19.0 s. Re-measured: only `shipfar_*` in every sighting frame. |
| "the previous temple is not visible" | The tower was clear, but 43 px wide at 21.9 s and 110 px at the reveal. | 22.70 s 70→95 mm, 23.10/24.64 s 170→210 mm. Tower now 66 px at 22.7 and **134 px wide, ~210 px tall** at the reveal, 110 px clear above the rigging. |
| "the compass… do not create it in such a major way" | 196 px across, mid-right edge — a HUD. | 92 px, top-right corner. Not bottom-right: the bottom 450 px is the caption safe zone. Every dimension is derived from R, so the rose, needle, ticks and "N" scale together. |
| "the aerial view… is very high maybe" | 390 m up, 935 m out — the spire was 272 px of a 1920 px frame. | 210 m, 640 m out, 46 mm. Spire **383 px**. Measured against the defect he raised *before* this one: temple base → shoreline is **936 px** (was 1214), so the temple still reads as far inland. |

Checks on the v10 build (1951 objects): camera in or under the ground **0 of 2026**; camera inside a solid **0 of 2026**.

Two more defects the **renders** found, which no amount of reading the code would have:

- **A black band 73 px tall across the final aerial**, between the water and the sky. Not the sea mesh: the camera's
  `clip_end` was 6000, so everything past 6 km was cut and the world background showed through. Lowering the camera
  put that cut inside the frame for the first time. `clip_end` is now 60000.
- **The Lord rendered grey, not black** — the 260 W key on the chariot lit the daru flat. Down to 120, eye rims
  narrower and darker, crescent thinner and wider, nose deeper in relief.

**Lesson (also in KNOWN_ERRORS).** `people2._garment_geo` is a surface of revolution. Three passes at clothing the
crowd failed the same way because the profile closed at a radius *narrower than the deltoid*: whatever height it
reached, the cloth tucked under the shoulder and the shoulder came through bare. Measure the mesh, do not read the
render: body half-width in the seam band is 0.259 m (kurta figure) and 0.254 m (sari); the garment now carries 0.276
and 0.267 there and closes at .802 of the body — the collarbone, clear of the chin.

**Also note:** `finish.py` SKIPS a frame whose `.jpg` already exists. Delete the output before re-finishing a
re-rendered frame, or you will review a stale image and conclude the fix did nothing.

## Srimandir v5 — DELIVERED 2026-12-05 (`deliverables/Srimandir_Odia_v5.mp4`)
91.440000 s · 1080×1920 · 24 fps · 2194 frames · −14.2 LUFS · true peak −1.3 dBFS · 88.1 MB.
Built from 60 chunks (2026 picture frames on the 84.4 s clock) retimed ×1.083886 onto the Odia VO.

**Fixed in v5**
- **Overlay sync.** `LABELS`/`CAPS` were still on the old English cut's clock, so names came and went
  *before* the line that said them (Rekha Deula overlapped its own line by nothing). Every timed
  overlay is now written as (VO second ÷ `K_RETIME`), ground truth `spans.txt`. Verified on real
  frames: ରେଖା ଦେଉଳ, ଜଗମୋହନ, ରୋଷଘର, ରଥଯାତ୍ରା + ନନ୍ଦିଘୋଷ and "White Pagoda" all land on the word.
- **Label placement** now derives from each part's own per-frame anchor, so it is identical in every
  render worker and the arrow stays short (no more 800 px leader on tall subjects).
- **Score balance.** Music was 21.5 dB under the voice — present in the file, inaudible as a score.
  Music bus +3.5 dB plus a build curve (−2 dB at the shoreline to +2 dB by Jai Jagannath). Foley
  untouched so every stone still lands on its frame. Voice-to-bed +14.3 dB, bed breathes +4.2 dB
  between lines.
- **Loudness.** `assemble.sh` was single-pass `loudnorm` (dynamic, would have flattened that
  breathe-up). Now two-pass `linear=true`.

**Known flaws — honest list, all need a re-render to fix**
1. **Nandighosa canopy is a bulbous onion/egg dome**; the real chariot canopy is a tapered cone.
   Most cartoonish object in the film, on screen ~8 s.
2. **The deity on the chariot has large googly cartoon eyes** — breaks "deities dignified".
3. **Bada Danda town buildings are flat grey boxes** with black rectangle windows.
4. **Subtitle crossfades double up**: the outgoing line and the incoming line overlap for ~0.1–0.2 s
   and the second line is briefly illegible (clearest at t≈37.7 s). Needs the fade-out to finish
   before the fade-in starts in `finish.py`.
5. The Rosaghara doorway shot is dark and framed waist-up, so a press of bare chests (authentic for
   sevayats) reads badly. Fix by lighting/framing — the garments ARE there, do not re-dress figures.
6. Attacker swarm with horses: not attempted, owner said drop it if costly.

**Render note.** Chunk 34 (frames 1148–1181, the kitchen-steam volumetrics) is the slowest range in
the film at ~2.3 min/frame. Two full-chunk workers stalled on it. Splitting it across 10 Haiku
helpers of 3–4 frames finished it in 14 min against ~85 min for one worker. Seam check on the
reassembled chunk: seam-to-within frame-difference ratio 0.97× — no popping, the build is
deterministic across containers.

## Srimandir v4 — work in progress (2026-12-05)
**Goal:** realism + a stronger hook + readable, aesthetic subtitles. No new temple geometry.

**Done and in the blend:**
- **Flag.** `flag_big` was parked inside the Nilachakra for the whole film. Cause was ordering, not
  placement: `build.py` sets `fb.location.z = -9.1` for the hand-down beat and the BUILD loop then
  reads `ob.location` as each part's resting home. Fixed by restoring `fb.location.z = 0` after the
  keyframes. Verified numerically: `flag_big z 76.90..79.70`, `nilachakra z 66.09..69.81`.
  (The older note here about moving `flag_small` was the wrong object and is superseded.)
- **Temple colour.** The near-white lime plaster was wrong; the real Srimandir is khondalite. In
  `mats.py`, `stone` / `plaster_dark` / `steps` / `sandstone` retoned to warm greys with more
  variation and dirt. Values are LINEAR, so .33 is about #9f978c on screen.
- **Opening hook.** The sun at t=0 sits at (0.98, -0.17, 0.11), six degrees up, and the camera was
  looking away from it — the first second was dark water under an empty sky. `anim.py` now opens a
  metre off the water looking INTO the sunrise, glitter path at the lens, then climbs to the site.
- **Crowds.** `people2._bake` joined body + garment only, so every figure was bald. They now carry
  a hair cap, a jura and, for the men, a beard.
- **Raiders.** Iron-and-leather instead of near-black, and each carries a spear.
- **Subtitles.** Were 38 px, all-italic, on a visible dark band. Now Cormorant Garamond roman with
  real letter-tracking, a gold italic accent (#f0c672), balanced two-line breaking and a soft
  glyph shadow instead of a plate. Baseline stays <= 1462.
- **Determinism.** Crowd height seeding no longer uses `hash()` on a str — Python randomises that
  per process, which would have desynced crowds across distributed render workers.
- **Label positions** precomputed into `labelpos.json`, so render chunks can split anywhere.

**Owner's call 2026-12-05 — leave the figures alone.** A base-mesh sevayat exists in
`projects/srimandir/scene/hero.py` (rigged, climb cycle, hair/jura/beard/brows/eyes/tilak) but is
NOT wired into `build.py`: the owner asked for the existing climber to stay. Its garments were the
unsolved part — bone-heat weighting crushed the dhoti to a flat sheet; bone-parenting fixed the
placement but the profile is still too narrow. Do not reopen this without being asked.

**Distributed render.** `projects/srimandir/scene/worker.sh` is the per-worker pipeline: build the
blend locally, render a frame range, burn subtitles, encode one CRF-10 chunk, push to `stage` under
`render-chunks/`. 60 chunks of 33-34 frames across the film's 2026 frames (84.4 s at 24 fps).
Measured cost: ~70 s per 1080x1920 frame at 12 spp on 4 cores, so ~40 min per worker.

## context-mode
- Cloned to `/home/user/context-mode` (ephemeral — will be lost on container restart)
- Not yet wired into `.claude/settings.json` as an MCP server
- Action needed: add it to MCP config if owner wants it persistent

## Odia voiceover script — ready to record
- **`SCRIPT_ODIA_v4.md` is the current script** (139 words, ~61 s) — short cut requested by owner.
- `SCRIPT_ODIA_v3.md` is the long version (180 words, ~64 s), kept.
- v3 origin: It is the owner's own draft verbatim, minus two unverified numbers
  (`କୋଡ଼ିଏ ଫୁଟ` platform height — unpublished; `ସାତଶହରୁ ବେଶି ଚୁଲି` — records say 240, not 700+).
- Owner's untouched original saved at `SCRIPT_ODIA_owner_draft.md` (do not edit). v1/v2 kept for reference.
- 171 words, 36 breath groups, **~66 s** (range 61–72 s).
- **Owner's measured Odia speaking rate: 1.84 s per breath group** (77% speech / 23% pause), derived from
  `projects/prathamashtami2/audio/vo.wav` (70.56 s) + its `ph.npy` (38 phrases). Use this for all future
  Odia VO length estimates instead of guessing a words-per-second figure.
- **Open decision:** existing cut is 84 s and its `mix.wav`/`ph.npy` belong to the old English VO.
  A ~66 s Odia VO needs either a re-cut to ~66 s or re-timing across 84 s. Owner's call.

## Open items (not yet done)
- ~~flag_small z fix~~ **WRONG DIAGNOSIS — superseded 2026-12-03.** The visible fault was `flag_big`, not
  `flag_small`, and it was an ordering bug, not an offset. Fixed and verified; see KNOWN_ERRORS.
- **claude-mem telemetry**: run `npx claude-mem telemetry disable` (privacy rule)
- **context-mode MCP**: not yet wired into `.claude/settings.json`; add if owner wants it persistent


## Prathamashtami v4 "the bhara" (2026-11-29)
- Source: `projects/prathamashtami2` (`index.html?p=4` → `film4.js`; scenes in `sc_v3.js` paper-cut + glass, `sc_house.js` watercolour house, `sc_rest.js` notebook / night city / doorway / golden hour; plates in `plates4/` painted by `paint_house.py`, `paint_day.py`; score `mix4.py`).
- Handoff chain (object carries each): pole → child's eye → Mahaprabhu's eye → bearer's pole → pole on pegs → ridge beam → sari → notebook cover → torn page → paper plane → home's window → doorway → brass weight → sun → shared pole.
- Media (7): paper-cut, stained glass, watercolour, notebook paper-cut, night-city paper-cut, doorway paper-cut, golden-hour layered cut.
- Render: `node $LIB/core/render/video.mjs <dir> --fps 30 --size 1080x1920 --workers 3 --q "p=4"` (~35 min); mux with `mux.sh v4_raw.mp4 mix4.wav out.mp4 30 0`.
- Open: 50–70 s calmer than the first half (gate: yellow, blue-violet night 16%); owner has not yet reviewed v4.

- v2 delivered 2026-11-29 (`deliverables/Prathamashtami_TheBhara_v2.mp4`): elder + younger girl as soft shadows on the doorway wall; peeking face is the same girl (round head, marigold); Aai + girl chest-up in the window; calmer Mahaprabhu (lotus halo, crown, garland). Look is selected with `&prop=1` (now the default look for renders). Pop scan: no isolated pops.

## 2026-12-05 — MPFB2 realistic characters are now available in this container
- Installed **MPFB2 2.0.18** (MakeHuman for Blender) into bpy 5.0.1 plus both CC0 asset packs
  (skins, hair, clothes, eyebrows, eyes, teeth, tongue, and the 52 ARKit face units).
  The `zack-3d-short` skill asked for Blender 5.2 + the extension store; neither is available here.
  Install recipe and the `bl_ext.user_default.mpfb` module-name gotcha: `REPO_INDEX.md`.
- First character built and delivered: **the sevayat** (`projects/sevayat/`), a standalone
  turnaround — front, three-quarter, side, back, shoulders, face close-up.
  Nothing in the Srimandir film was touched; the climbing sevayat figurine is unchanged.
- Open on this character: the dhoti still reads smoother than real cotton, and the hair is a
  short MPFB crop rather than a shaved head with a śikhā.

### Still pending on Srimandir (unchanged by this session)
- The surge in the opening beat still reads as a dark ridge rather than water.
- The music: `mix.py` is not yet retimed to the 91.44 s Odia VO, and `assemble.sh` still muxes
  the bare VO, so the delivered film has no score.
- `worker.sh` has never completed a full end-to-end pass; chunk prefix still `v2_`.

## 2026-12-17 — Dhanu / Pahili Bhoga delivered (v1)

`deliverables/DHANU_PahiliBhoga_v1.mp4` — 48.17 s, 1080x1920, 30 fps, 26 MB, h264+aac,
mix -14.4 LUFS / -2.2 dBTP. Sources mirrored in `projects/dhanu_oneshot/`.

Twelve scenes, one painted Pattachitra panel end to end, no cuts. The camera moves
through a carrier object at each of the eleven seams (pallu edge -> road -> bow of
Dhanu -> cold pot rim -> butter pot rim -> house door arch -> his plate rim -> dawn
sun -> bhoga cover rim -> thali rim -> kitchen door arch -> her arm).

Score written in code: Bhairav on D (the dawn raga). Cello drone, harp tanpura, flute
line, erhu for the question at 11.5-14.5, gong at 27.4 for dawn, tubular bell at 35.1
on the name. Ducked 7.5 dB under every spoken line (`projects/dhanu_oneshot/score/`).

### Open items on this film, honestly
- Scene 3: "Makar" is only a torana curl. The crocodile was drawn three times and
  never read as anything but a sticker, so it is not there. Dhanu (the bow) reads;
  Makara does not.
- Scene 4: there is no drawn question mark. The question is carried by the empty
  plate, the three ladles hung up and no cook in the room.
- The upper third of several panels (2, 3, 9, 10) is emptier than it should be.
- Scene 8's dawn sun rosette still reads a little like a flower.

## 2026-12-18 — Dhanu / Pahili Bhoga, first 10 s v3
`deliverables/DHANU_first10s_oneshot_v3.mp4`, sources in `projects/dhanu_fullbleed/`.
One continuous shot, no cuts. Fixed this round:
- she does not take a step until the VO reaches **ଯାଉଛନ୍ତି** (4.88 s, measured off `vo.wav`);
  she lays the ladle down during **କାରଣ** (3.8–4.8 s) so the step is motivated.
- the opening no longer sits still: a 17 % pull-back off the cold hearth, both deities in frame
  throughout, the last of the smoke dying away by 3.2 s.
- the Srimandir is **never faded out**. It enters frame right, she walks past it, the forward
  move carries it off the left edge. It sits up the slope so its foot never reaches the words.
- captions: one thought per card, each on its own words, none held after the voice leaves it,
  and **they no longer drift upward** — they fade in where they belong.
- nothing loud below screen y 1360: road edges, ruts and roadside grass fade out on a
  world-space line back-projected from that screen row (`yCut` in `world.js`); the sanctum
  wall's foot runs off frame with the floor drawn in front of it.
- the doorway is door-high now (OT 240), so she walks **through** it instead of past it.
- the light is driven by the clock (`nightAt(t)`, dusk 7.3 s → night 10.85 s), not by camera
  height, so it arrives evenly.
Still open: beats 4–7 (Rosaghara → Yashoda's courtyard → the dusk lane → the meal) to 27 s;
word-level sync for khechudi / pitha / Dhanu Muan.

## 2026-12-18 — Dhanu first 10 s v4: the opening earns its first three seconds
`deliverables/DHANU_first10s_oneshot_v4.mp4`. The room is turned round — **Mahaprabhu left,
the hearth in the middle, Ma Lakshmi right, facing him** — so that leaving requires a turn,
and the turn is the action the dead opening was missing. Four beats, each on its own words:
- 0.0–1.7 the **fire goes out on camera** (flame + the warm light it throws + embers going grey)
- 1.7–2.6 she **lays the ladle down** on the covered pot
- 3.88–4.30 she **turns under her pallu** — the cloth sweeps up over her head and across, she is
  covered for ~3 frames, and comes out facing the door. `o.flip` in `pfig.js` draws the mirrored
  figure; the swap is never seen because the cloth covers it. Culturally right: a woman draws her
  pallu over her head on stepping out.
- 4.88 the first step, on **ଯାଉଛନ୍ତି**
Lesson: in this flat side-profile style a turn is done with a carrier (cloth) over a mirror, never
with a rotation or a cross-fade. The carrier doubles as the metaphor.

## 2026-12-18 — Dhanu first 10 s v5 (current)
`deliverables/DHANU_first10s_oneshot_v5.mp4`. v4's mirrored room and pallu-turn were killed.
Back to: she at the hearth on the left, Mahaprabhu on the vedi to her right, she walks past him
and out. Opening beats kept from v4 minus the veil:
- 0.0–1.7 the fire goes out on camera (flame, the light it throws, embers going grey)
- 1.7–2.6 she lays the ladle down
- 2.55–3.30 she **lowers her head** (`o.bow`, head rotates on the neck) and lifts it at 4.4–4.88
- 4.88 the first step, on ଯାଉଛନ୍ତି
Road fixes: taper 230→86 (was 230→34) so the far road is wider than she is and she walks down
the middle of it; trees moved off the road to its far side; the deul rooted at `TB = GY + 40`
with `S = 1.0` so the road's bank covers its foot the way it covers the wall's.

### 2026-12-18 — DHANU_27s_oneshot_v1.mp4 (27.4 s, one shot)
Extends the approved v5 first 10 s to 27 s. Still one continuous camera, no cut anywhere.
- `projects/dhanu_fullbleed/night.js` is new: the second half of the world, x 3200–9900.
- 11–14 s: the camera crests the hill behind her and comes down the far face to the sanctum
  door, in on the **empty bhoga plate** — the answer to "then who will cook for Mahaprabhu?".
- 14.5–16.7 s: **Ma Yashoda** is not in the frame until the voice names her — a lamp finds her
  at 15.46, green sari (one colour, as always).
- 17–27 s: out through a courtyard gate into a night village. The register changes here by
  degree, not by a cut: past the gate the only things drawn in full are lamps and lit doorways,
  and the people in them are **silhouettes**. A bride goes up a lane with the same road-shape
  Ma Lakshmi took; at the far house a mother ladles and her son eats, and the shot pushes in
  and settles on that doorway.
- Camera: PCHIP, 0.54–30.6 screen px/frame, largest frame-to-frame change 1.65 (no stall, no jump).
- Audio: `dhanu_fb/out/mix27.wav`, −14.3 LUFS, peak −2.2 dBFS.
- Known flaws: the crest dive (11.5–12.5 s) is the fastest move in the film; 22.4–23.2 s is the
  thinnest stretch of picture.
- Still to build: 27–48 s (Pahili Bhoga, khechudi / pitha / Dhanu Muan, the return, the close).

### 2026-12-18 — DHANU_27s_oneshot_v2.mp4 (27 s) — 11–27 s rebuilt from scratch
v1 was killed. Owner's faults, all confirmed in the code: captions a full line out of step from
20.16 s; her walk clamped so she froze on the crest; a **second temple invented** on the far side
when she had just left the only one; four separate things faded in from nothing.
**The one shot was never the problem — the missing carrier was.** 0–10 s had one (the road).
From 11 s v1 had none and bolted three sets together.

v2: one road, two women. Ma Lakshmi walks on over the crest and out of frame — she never stops.
The camera holds on the empty road (that hold IS ରାନ୍ଧିବେ କିଏ?), and **Ma Yashoda rises over the
same crest coming the other way**, hidden by the hill until she is on it — no fade. The camera
comes down with her, turns off her at ଠିକ ଆମ ଘର ପରି, and the valley she came from opens below:
a village, drawn figures with faces, lamplight. The bride goes ON ବୋହୂ ବାପଘର ଗଲେ; the mother and
son are in frame the moment ପୁଅ ପୁଣି ମାଙ୍କ ହାତରନ୍ଧା ଖାଏ starts.

Killed in the rebuild: the second temple, every fade-in, the freeze at 12.6 s, the black
silhouettes (he praised the detailing of the face — silhouettes threw faces away).

Checks: **0 off-screen referents** (new check, below); camera 1.64–24.4 px/frame after the
opening hold, largest frame-to-frame change 3.07 at the turn; audio −14.3 LUFS, peak −2.2 dBFS.
Sync now comes from `VO_DHANU_WORDMAP.md`, never from audio energy.
Known weak points: 17.3–17.7 s (the turn) is the thinnest picture; the boy's face is small.
Still to build: 27–48 s.

## 2026-12-18 — DHANU / Pahili Bhoga, full 48 s, one shot (`deliverables/DHANU_48s_oneshot_v1.mp4`)

The whole voiceover is now on screen, 0:00–48:17, as one continuous camera move. Built on the
approved 27 s v2; nothing of it was thrown away.

Fixed from the owner's v2 notes:
- **The stagnant ending (22.80–26.95).** `ଆଉ ମା ତ ମା / ପୁଅକୁ ଭୋକ ଲାଗିବା ଆଗରୁ ଖାଇବା ତିଆରି କରିଦିଅନ୍ତି`
  is now an errand, not a pose: the mother is over the fire, straightens off it at `ମା ତ ମା` with
  the bowl in her hand, **walks** it the few steps to her son at `ଭୋକ ଲାଗିବା ଆଗରୁ`, bends and
  **puts the food down on his plate** at 26.0, and only then does he reach for it.
- **The bride no longer stands in the lane for ever** — she walks on and the next house hides her.

New, 27 → 48 s (carrier = the same road, a third time, at dawn):
- P16 `ସେଥିପାଇଁ ଏ ମାସ ସାରା` — the camera lifts off her doorway and climbs out of the valley; the
  month's nine moons run across the sky above it.
- P17 `ପ୍ରତିଦିନ ଭୋରରୁ` — above the village, first light behind the crest; the palette runs back
  from night to the pigment day the film opened in (`nightAt` 27.60→31.40).
- P18 `କୁଆ ରାବିବା ଆଗରୁ` — the crow crosses the dawn sky.
- P19 `ମହାପ୍ରଭୁଙ୍କୁ ଲାଗେ ଏକ ବିଶେଷ ଭୋଗ` — back down the same road, past the deul, in by the same
  opening she left by at 7.7 s, to the vedi. The hearth is relit.
- P20–P21 `ନାଁ ତାର? / ପହିଲି ଭୋଗ` — the plate; Ma Yashoda lifts the arati lamp.
- P22–P24 `ଘିଅ ଖେଚୁଡ଼ି · ଗରମ ପିଠା · ଧନୁ ମୁଆଁ` — each is **put** on the plate on its own word
  (37.26 / 39.13 / 40.23), a 0.16 s settle from above. Never a fade.
- P25 `ମକର ସଂକ୍ରାନ୍ତିରେ ମା ଲକ୍ଷ୍ମୀ ଫେରିବେ` — she walks back in by that opening. She is not faded
  in: the wall hides her and she comes out from behind its edge.
- P26–P28 — the last image: Mahaprabhu, Ma Yashoda, Ma Lakshmi returned, the bhoga steaming.
  The camera keeps pushing in slowly so it never sits still.

Checks: referent projection **0 of 17 off-screen**; camera motion max 27.6 px/f, largest
frame-to-frame change 3.97; **max luma jump 5.0 (was 10.2 in v2)**; −14.4 LUFS; 48.17 s.
`film_gate.py` not run on this film, by standing instruction.

Open: the owner's note that Ma Lakshmi's exit around 12–13 s is "manageable" — not touched.

## 2026-12-18 — DHANU 48 s v2 (`deliverables/DHANU_48s_oneshot_v2.mp4`)

Five notes came back on v1. What was real, what was not, and what was done:

1. **"No catchy element in the first 3–5 s."** Real. The opening held on two standing figures with
   a near-static camera. The hearth fire is now a live fire for the first two seconds, gutters up
   once at 1.95 s and goes out **across** ମା ଲକ୍ଷ୍ମୀ ରାନ୍ଧିବେ ନାହିଁ (2.10–3.45) instead of before
   it; embers go up off it; the smoke becomes a tall curling plume from 2.2 s, rising in the gap
   between the two figures (never across Mahaprabhu's face); and two diyas burn on the vedi, so
   something is alive in frame the whole hold. A global warm wash was tried first and **discarded**
   — it flattened the pigment.
2. **"One hand very long, one small — is it an issue?"** Measured: the far arm is 147 units against
   a near arm of 328–420. So the observation is right. **Both attempted fixes were rejected on
   sight and the arm is back exactly as it was**, byte-identical to the v1 build: a longer far arm
   read bad, and capping the near arm's reach made the elbow fold, which is worse than the length.
   Left alone deliberately. Not a religious problem; a drawing one, and the cure was worse.
3. **"29–31 s shifting not fluent."** Real, and measurable: the camera surged 23.7 → 35.1 → 29.8
   px/frame inside half a second. The keys in that window were re-spaced by **screen arc length**
   rather than by clock, and the entry key moved along the path. Now a clean ramp holding 25–27
   px/frame; largest frame-to-frame change 1.2 (was 4.0).
4. **"Should ପହିଲି ଭୋଗ be written in Odia?"** Yes. Added as a **title**, not a subtitle: the name in
   Noto Sans Oriya 600 in gold, a hairline under it, the reading in small letterspaced italic.
   One moment, at 36.06.
5. **"At 40 s Yashoda's right hand is bigger."** Same cause as (2); left as it is with it.

Checks: 0 of 17 referents off-screen; camera max 28.3 px/f, largest change 2.25; max luma jump
5.0; −14.4 LUFS; 48.17 s.

## 2026-12-18 — DHANU 48 s v3 (`deliverables/DHANU_48s_oneshot_v3.mp4`) — the one to use

**The arm is settled.** `pfig.js` is restored from commit `6609fef0` — the 220-line file with the
one-piece near arm and **no elbow**. The owner sent a screenshot of the v1 frame to show what the
arm must look like; this file is that frame's code, checked out, not re-derived.

What went wrong: I added a two-bone arm solver (`armAt`) while investigating his question about
hand length. It is anatomically correct and it **folds the elbow**, and the fold is what he was
objecting to all along — through three rounds. The measurement (far arm 147 vs near arm 328–420)
was true and irrelevant: the flat Pattachitra arm is a single smooth curve by convention, and a
reach that bends reads as a broken limb.

Opening (0–5 s), his idea, judged and taken: the smoke **billows while she is still cooking**,
then thins, shortens and goes out from the top down as the fire gutters (2.1–3.5) and is gone by
4.7. The fire flares once at 1.95 s and dies across ମା ଲକ୍ଷ୍ମୀ ରାନ୍ଧିବେ ନାହିଁ; her hand comes off
the pot at 1.70–2.60; two diyas burn on the vedi throughout. Nothing else was added — the note was
"do not overdo".

Carried from v2: the 29–31 s keys spaced by screen arc length, and ପହିଲି ଭୋଗ as a gold title plate
at 36.06. −14.4 LUFS, 48.17 s.

## 2026-12-18 — DHANU 48 s v4 (`deliverables/DHANU_48s_oneshot_v4.mp4`) — current

Seven notes, all taken. `pfig.js` untouched (the arm stays exactly as in `6609fef0`).

- **The fire now goes out at once.** It burns, gutters up at 2.18 and is out at 2.5 — a quarter
  of a second, not a slow dying. A soft airy puff is mixed in at 2.50 (`out/mix48b.wav`), low
  enough to sit under the voice. The smoke **lets go of the hearth** on the same beat: the column
  lifts off the ash in one piece, thins and is gone by 4.6.
- **Her head comes down further** (bow .105 → .152, at 2.62–3.46, after the hand).
- **A deeper pull-back** through the opening: k 1.060 → 0.930 by 4.88 (was 0.962), carried smoothly
  into the walk.
- **The moons are no longer up there waiting.** Each is drawn in turn from 8.30, one every 0.34 s,
  as a stroke closing round the disc — the month counted out across ଧନୁ ସଂକ୍ରାନ୍ତିରୁ ମକର ସଂକ୍ରାନ୍ତି
  ଯାଏ, on her path, while she walks.
- **The crow flies on and out of the top of the frame** (to 34.40) instead of ceasing to exist.
- **Ma Lakshmi's lotus is visible again at the end** — her walk now ends at x 1306 so her far hand
  clears the doorway's clip edge at 1530.
- **Something happens at the close.** On ଜଗତର ନାଥ her hand comes up in an offering; on
  କେବଳ ମାଙ୍କ ପୁଅ **his mother raises her hand to him**. Two small held movements, nothing more.

**Ma Yashoda's sari is the same green `#2f6b5c` at 16 s and at 36 s** — the colour is passed
explicitly and never tinted. It reads bluer on the road because the night palette is cold around
it. Continuity holds; nothing to fix.

Checks: 0 of 17 referents off-screen; camera max 28.3 px/f, largest change 2.25; −14.4 LUFS.
