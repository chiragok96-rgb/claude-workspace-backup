- **Srimandir v14** (2026-12-18) — `deliverables/Srimandir_Odia_v14.mp4`, 91.440 s,
  -14.2 LUFS, gate PASS, 86.9 MB. Fixes the sailors' line so the boita is in frame on the
  word NABIKA and held ~2 s (v13: absent on the word, 0.42 s on screen, camera flew through
  her rigging), and gives the out 24-26 s White Pagoda hold real parallax instead of a zoom
  while keeping v13's +21.5 % tower growth. Invasion shot untouched at the owner's word.

# 08 · Film history, deliverables and current status (as of 2026-11-25)

## Film index
| Film | Project dir (repo → restored) | Entry / render | Final deliverable(s) in `deliverables/` | Status |
|---|---|---|---|---|
| **Plot · Right of Way** (new Odisha property channel, film 1, 55.7 s VO) | `projects/plot1` → `/home/user/plot1` | `film.js` (+ `world.js` three.js model/projector, `proj.js`, `table.js` records, `layout.js`), `mix.py` | `Plot_RightOfWay_v2.mp4` (v1 kept); storyboard `Plot_RightOfWay_STORYBOARD_v1*.jpg` | **latest, delivered 2026-11-25** |
| Srimandir 3D (building Puri temple, 84.4 s VO, Blender Cycles one take) | `projects/srimandir` → `/home/user/srimandir` | `build.py` (+ `temple.py`, `world.py`, `people.py`, `kitchen.py`, `rath.py`, `anim.py`), `render.py`, `finish.py`, `mix.py` | `Srimandir_3D_v1.mp4` (delivered 2026-11-26) | weak: mannequin-like people in close shots, simplified carving; v2 = better figures + re-render close ranges (5–10 s, 24–26 s, 62–72 s) |
| Manabasa Gurubara (Lakshmi Purana, 55.8 s VO) | `projects/manabasa` → `/home/user/manabasa` | `film.js` (+ `sc_flow.js`, `sc_new.js`, `sc_final.js`, `sc_temple.js`, `sc_people.js`, `sc_jhoti.js`, `sc_lane.js`), `mix.py` | `Manabasa_Gurubara_final_v7.mp4` (delivered); older: `_v6`, `_v5_onetake`, `_final` | done unless owner sends more notes |
| Aa Ka Ma Bai / Boita Bandana (Danga, 53.6 s VO) | `projects/danga` | `film.js`, `sc_*.js`, `mix.py` | `AaKaMaBai_BoitaBandana_final_v2.mp4` | done |
| Kartika Wind (Bali Jatra, 49 s VO) | `projects/bj-wind` | `film.js` (render film.js directly) | `KartikaWind_BaliJatra_v3.mp4` + cover | done (3rd most viewed) |
| Bali Jatra VO (62 s) | `projects/balijatra-vo` | `film.js` via `?p=film` | `BaliJatra_VO_final_v3.mp4` + cover | done |
| Bali Jatra rap (song) | `opuscar-overlay/films/bali-rap` → `$LIB/films/bali-rap` | `film.js` (`--q "p=film"`) | `bali-jatra-rap_share.mp4` | done (owner adds captions) |
| Bali Jatra (song, sand/3D) | `projects/bali-yatra` | `film.js` | `bali-jatra_share.mp4` | done |
| Panchuka (reel) | `projects/panchuka-reel` (+ `panchuka` VO tools) | `film.js` | (older backup) | done — most viewed |
| Radha Pada Darshan | `projects/radha-pada-darshan` (+ `radha-pada` v1) | `film.js` | (older backup) | done — 2nd most viewed |
| Harihara Besha | `projects/harihara-besha` | `main.js` | — | done |
| Jadu Guni (+ext), Megha Kadamba | `projects/jadu-guni*`, `projects/megha-kadamba` | `main.js` + `build.sh` | — | lyric films |
| Jagannath 3D temple | `projects/jagannath-3d` | `main.js` (three.js) | — | asset |
| Bali toon | `opuscar-overlay/films/bali-toon` | — | — | rejected (cartoon) |

Storyboards: `deliverables/Manabasa_*STORYBOARD*.jpg`, `Danga_STORYBOARD_v3*.jpg`, `projects/*/STORYBOARD*.jpg`.
Source audio: `projects/<film>/audio/vo.mp3|wav`, older songs in `inputs/audio/`.

## Manabasa v7 timeline (the most recent, most refined film — use as the template)
0.20 face fades in on "Jagannath" (1 s); pots land tier by tier 0.1–1.93 with the 1→56 counter; 1.9–2.5 steam to his face; 2.7–3.0
fires die; 2.84–3.42 sunrise sweep (face→shadow); 3.3–5.55 shadows walk, doors shut (4.12, 4.79); 5.45–6.5 tilt down, grain lands
6.45 ("Why?"); 6.5–13.25 jhoti floor, title 7.0–9.4, Lakshmi's steps 9.3–12.6; 13.25–14.15 tilt up to Shriya; wet wash 13.6–14.45;
jhoti 14.4–15.25; gold 15.15–15.95; push into the doorway light 15.85–16.62 → temple; Balabhadra appears 16.94, anger 18.3–18.95
with a push-in, doors slam 20.55; puppet morph 20.75–21.6; curse, 12 lamps out 23.4–24.55; rice → dust wipe 24.75–26.95; dusk lane,
lit door (opaque 28.2 → translucent 30.5–31.9), portal push 31.6–32.95; hut, aroma 33.15–34.45, push on face 34.0–34.85, eyes widen
34.45–34.8, eye push 34.95–37.05; temple doors open in the pupil 37.9–38.8; tilt down to the feast 39.5–40.45; wash 41.95–42.95;
every hand in the pot 42.95–44.3; aerial pull-back 43.1–49.3; rows → palm leaf 49.3–50.6; gold line 51.9; flame push 54.75–55.8 → loop.
VO phrase table: `projects/manabasa/ph.npy`; word onsets measured: "Jagannath" 0.20, "Balabhadra" 16.94, "atakaile" 17.5,
"se gharu asicha" 18.30, "pasibani" 20.55.

## Open items / ideas not yet done
- Manabasa: palm-leaf Odia lines other than "ମହାପ୍ରସାଦେ ନାହିଁ ଜାତିଭେଦ" are Claude's wording — owner should proofread.
  Aerial devotees are simple shapes; the eye push (35.9–36.4 s) is the fastest move.
- Future films: owner may send a new VO/script any time; follow 03_workflow.md. Owner-ranked best references: Panchuka, Radha Pada
  Darshan, Kartika Wind, plus Manabasa v7 for one-take machinery.

## Plot · Right of Way (property channel, film 1) — notes
- New channel: premium, non-religious, Odisha real estate / property facts. Owner approved storyboard v1 and asked for the video.
- Look: warm-white 1:150 architectural model on a plinth (Opuscar `white-model` grammar: data = projected light; gold = ours/safe,
  vermilion = claim/danger, cream = the record) + an `archive-lighttable` table of records (Bhulekh sheet, pattas, deeds, loupe).
  2D table drawn crisply between 17.85 and 42.55 s; hand-overs at an identical top-down view (D 3.6 ↔ 1155 px/unit).
- Captions: one Odia key phrase per line (one gold accent) + a small English line; readouts (₹, days) and pins in-picture.
- Open: channel name/handle for the end card (currently only "FOLLOW"); the patta's owner name ଶ୍ରୀ ହରିହର ମହାନ୍ତି is invented — owner to confirm.

## Prathamashtami "Bhara" (storyboard v1, 2026-11-29) — `projects/prathamashtami`
Owner's VO (70.6 s): the eldest's burden was trust, not a gift. Storyboard delivered (30 real-engine stills, captions burned in, `STORYBOARD*.jpg`);
awaiting approval to render. Spine: pool of light + the bhara pole (ଭାର→ଭରସା). Decisions to confirm: son/daughter, shared-enduri ending, Aai = grandmother.
Not built yet: `mix.py` score/SFX, full render, pop scan, gate, loop seam (floor tilts back up to the dawn window).

## Sevayat character study — delivered 2026-12-05
Standalone realistic character (not part of any film yet): a Puri Jagannath temple sevayat, built
with MPFB2 + cloth sims. Six-view turnaround delivered. Source `projects/sevayat/`, turnaround in
`deliverables/Sevayat_turnaround_2026-12-05.jpg`.
Open: the dhoti reads smooth, the hair is an MPFB crop rather than a shaved head with a śikhā,
and the sacred-thread run over the left collarbone kinks. The Srimandir film's own figurines,
including the climbing sevayat, are untouched.

**Srimandir Odia v5 — delivered 2026-12-05.** `deliverables/Srimandir_Odia_v5.mp4`, 91.44 s,
1080×1920, −14.2 LUFS, 88.1 MB. Odia overlay sync corrected (every timed overlay rewritten as
VO second ÷ 1.083886), score rebalanced so it reads as a score, loudness two-pass.
Open for v6: the Nandighosa canopy is a bulbous onion dome instead of a tapered cone, the chariot
deity has googly cartoon eyes, the Bada Danda buildings are flat grey boxes, and subtitle
crossfades double up for ~0.1–0.2 s. Attacker swarm with horses not attempted (owner said drop it
if costly). The film's figurine humans and the climbing sevayat are untouched, as instructed.

- **Srimandir v8** — delivered 2026-12-09. `deliverables/Srimandir_Odia_v8.mp4`, 91.44 s, 2026 frames at 12 spp,
  105.2 MB, gate passed. The look-pass: arrival-glow blowout, lime material and course joints, side shrines
  rebuilt as rekha deulas, red pilasters off the Natamandapa, stacking / Rosaghara / 40.7 s cameras.
  Open: iron clamps read as stuck-on H-blocks (~18 s), abstract roof-plane aerial (~41 s), Bhogamandapa layer
  cake and floating dome (~55 s), soft pidha tiers, party-hat Rath Yatra canopy, tiled sea, distant wall aerials,
  14.4 push-ins/min.

## Srimandir (Odia) — v10 delivered 2026-12-13
`deliverables/Srimandir_Odia_v10.mp4`, 91.440 s, 1080x1920, 24 fps, -14 LUFS, gate PASS.
2026 frames at 12 spp, picture built at 84.4 s and retimed x1.083886 onto the 91.44 s Odia VO.
New in v10: the dhwaja attached to its staff and pole from 17.5 s (it hung unattached for 57 s in
v9), the 214-foot measuring rule drawn for the first time, the door crowd at 170 figures with an
undyed-cotton palette, the Rosaghara fire unblocked and visible, and the Odissi score lifted 5-7 dB
above the surrounding bed.
Known flaws are listed in CURRENT_STATE.md — the lion gate / 22 steps beat is the one to fix first.

- **Srimandir (Odia, 91.44 s, 9:16)** — v12 delivered 2026-12-17.
  `deliverables/Srimandir_Odia_v12.mp4`, 86.9 MB, -14.2 LUFS, film_gate PASS, popscan clean.
  Supersedes v11 (which had shipped with v10's audio). v12 fixes the inland water, the town
  timing, the door crowd / Jagamohana / dancer sync, the Lion Gate to Nilachakra crane, 69
  overshooting camera keys, the Meghanada Pacheri plate on the outer wall, the Rosaghara exit,
  the empty road, and two long-standing `storm()` bugs that flashed the 6 s carry and silently
  dropped the White Pagoda carry entirely.
  Open: the town is on from picture 57.0 (houses behind the chariots) pending the owner's call.
- **Dhanu / Pahili Bhoga** — delivered 2026-12-17, v1. 48 s, one Pattachitra panel,
  twelve scenes, eleven camera-through-carrier seams, original Bhairav-on-D score.
  `deliverables/DHANU_PahiliBhoga_v1.mp4`, sources `projects/dhanu_oneshot/`.
  Open: Makara not legible; no drawn question mark in scene 4; empty upper thirds.

- **Srimandir (Odia, 91.44 s) — v13 delivered 2026-12-17.** `deliverables/Srimandir_Odia_v13.mp4`,
  -14.29 LUFS, film_gate PASS, no isolated pops. Over v12: the town is hidden until picture 75.0;
  the three halls carry the Deula's construction bed (+96/+83/+41 % at 38-85 Hz); the White Pagoda
  grows 28 % while it is named instead of 5 %; the 26 s spray curtain leads the cut instead of
  arriving two frames late; the Rekha Deula no longer shrinks during its own naming line. The
  camera reversal at out 57.4-58.8 s is only partly improved (+7 %) and still wants restaging.

## 2026-12-18 — DHANU / Pahili Bhoga

`deliverables/DHANU_48s_oneshot_v1.mp4` — the full 48.17 s, one continuous shot, all 28 voiceover
phrases on screen on their own words (see `VO_DHANU_WORDMAP.md`). Source in
`projects/dhanu_fullbleed/`, build dir `/home/user/dhanu_fb`. −14.4 LUFS; max luma jump 5.0;
0 referents off-screen. Supersedes `DHANU_27s_oneshot_v2.mp4` and `DHANU_PahiliBhoga_v1.mp4`
(both kept).

Konark Sun Temple (owner's script + VO, 83 s): storyboard v3 out for approval 2026-12-21
(`projects/konark/storyboard_v3/`). v1 (Three.js) and v2 (Blender) were rejected. The film itself has not been started.
- 2026-12-21 Konark: v3 storyboard rejected (naked-looking figures); v4 storyboard with no humans, khondalite colour, fatter halls.

- 2026-12-21 Dhanu Yatra: round 3 sent → opening v2 (0–21.6 s, one camera) + storyboard v3. Awaiting the owner's verdict and a go-ahead for the full 67.7 s.
- 2026-12-21 Dhanu Yatra: FULL FILM v1 delivered (`deliverables/DHANUYATRA_full_v1.mp4`, 67.7 s, one camera, loops, scored). Awaiting verdict.
- 2026-12-22 Dhanu Yatra: v3 delivered (ending payoff, flag chakra, Krishna flute shadow). Awaiting verdict.
- 2026-12-25 Konark: v6 storyboard rejected; v7 (22 stills, new Jagamohana, sea, clothed workers, stacking) sent for approval.
- 2026-12-26 Konark: v7 storyboard approved; full 86 s film rendering on the Haiku fleet (see CURRENT_STATE.md).
- 2026-12-26 Konark film v1 (86 s, one take) finished and sent: `deliverables/Konark_Sun_Temple_v1.mp4`. Waiting for feedback.
- 2026-12-26 Konark film v2 (all v1 feedback fixed) sent: `deliverables/Konark_Sun_Temple_v2.mp4`. Waiting for feedback.
