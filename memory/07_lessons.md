- 2026-12-18 (Srimandir v14): an object can be `hide_render=True` and still sit in the
  scene looking authoritative. The sailors' boita named `ship` never renders; `shipfar` is
  the one on screen, 90 m further out and twice the size. Check `hide_render` and read
  EVALUATED bounds before staging a camera, then test the move against the geometry's AABB
  and render two test frames locally and look at them. A bounding-box projection passed a
  framing that turned out to be a wall of sail.
- 2026-12-18 (Srimandir v14): a camera key change ripples far past its neighbours - keys at
  picture 9.4-12.0 moved frames out to 370. Measure the re-render range by projecting scene
  vertices through the old and new cameras per frame and keeping everything above ~2 px of
  shift; do not infer it from which keys you edited.

# 07 · Lessons learned (what worked, what was rejected — do not repeat the rejected)

## Universal lessons
- **Single-style films get rejected** ("same flow, same theme, monotonous"). Mix 2–5 media, each chosen for a line's meaning.
- **Crossfades/overlays between scenes read as "hundreds of cuts".** Build physical bridges (see 02/05). Side-swipes = "jabardasti".
- **Childish/cartoon looks get rejected**: code-drawn cartoon characters (bali-toon), rounded sticker fonts, toy-like stacks ("abacus"),
  candy colours, eyeball-like top-down heads, stick figures (unless asked), flat "kid painting" openings.
- **Food drawn literally looks childish** (Manabasa 56-bowl mandala, "dahibara/thunka puri" 3D food). Use a metaphor or an authentic
  object (clay pot towers of the Puri kitchen + an Odia counter).
- **Repetition kills** (Manabasa v2 "rice grains swirling again and again" = "worst video"). One device may thread the film, but
  each line needs a new image.
- **Expressions must be visible but not exaggerated**: push in on the face; keep deities cute/dignified (Balabhadra's anger: brows
  gently down, eyes 30 % narrower).
- **Sync exactly to words**; even 0.1–0.4 s early is noticed (door slam moved to "pasibani", face to "Jagannath", crow on the word).
- **Text spelled fully**: Odia neon "କଟକ" missing ତ, train boards "Bengaluru/Hyderabad" truncated → always render text and read it.
- **Anatomy**: a hand facing the wrong way, an over-large nose, black silhouettes where you can't tell mother from man → fix.
- Too many similar elements (Danga: big moons + small rotating moons) look "weird"; simplify.
- Fast on/off flicker (moon blinking) looks bad; slow, readable changes.
- Always test stills at every line mid-point and every bridge; scan frame diffs for pops; patch ranges instead of re-rendering everything.
- Draw functions must multiply alpha (`*=`), or crossfades pop. Pass `--size 1080x1920` to `still.mjs` or the crop is wrong.
- Per-blob blur filters in canvas time out READY; draw unblurred then blur the canvas once. Wrap textures to avoid tile seams.
- Keep >2 GB disk free when rendering; Chrome crashes on a full disk.

## Per film
**Bali Jatra rap (`opuscar-overlay/films/bali-rap`)** — feedback: Odia neon text incomplete; no metaphor for "nida kahaku hue" (show people
waking); bad transitions between worlds ("must feel like one camera"); "hassa" not shown; repeated ripple effect; 3D food out of style;
"pocket hella khali" meaningless (idea: figure turning out pockets, one coin drops); phone call needs a zoom; "Danga bhasa" painting style
didn't suit; boita looked like a yellow blob; light from the map should run beyond the screen; **no captions** (owner adds them).
`bali-toon` (cartoon version) was rejected.

**Bali Jatra VO (`balijatra-vo`)** — kept: one continuous camera, scent-of-cloves gold thread, Raghuvamsha verse in gilt Odia, sandstone
relief, Ravana Chhaya→Wayang shadow play, lightbox fair, palm-leaf poem. Fixed: weak opening ("small kid painted"), ମହୋଦଧିପତି needed
contrast, clove visible when cloves are mentioned, Sadhaba hidden by the sail (re-compose), subtitle font upgraded (Inter Tight +
gold Cormorant), captions moved off busy areas.

**Kartika Wind (`bj-wind`, 3rd most viewed)** — gold wind threads weave the ikat ribbon (Odisha's daughter = President); scissors must
actually *cut* on "kholibe" (half falls out of frame; Indonesia's batik enters from that side); the golden line from Rashtrapati Bhavan
flows into the Odisha map (continuous, no disappear/appear); crow returns on the exact word; last-line visuals strengthened (silks→sails).

**Panchuka (`panchuka-reel`, most viewed)** — ink river, heron that won't touch the fish, five moons → ୫, ୪ seal, palm-leaf calendar,
Klimt gold beshas. Restraint + one vermilion accent.

**Radha Pada Darshan (`radha-pada-darshan`, 2nd most viewed)** — one red thread from the hem through the amla tree to Sakshigopal,
the legend drawn as jhoti on the floor, loom/ikat cloth hiding and revealing the feet, counter to 2,00,000+.

**Harihara Besha** — stained glass → shadow puppet → pattachitra styleframes; Whisper word map. **Jadu Guni / Megha Kadamba / Radha Pada (v1)** —
lyric films: one continuous ink line; lightbox → watercolour → impasto per musical section.

**Danga / Aa Ka Ma Bai (`danga`)** — storyboard rounds rejected: "mother counting knots on fingers", paper-origami boat, cartoonish first
frame, black genderless mother, truncated city names, same scene repeated. Final v2 fixes: children playing on the ghat (small slow
actions); one set of moons (no extra small rotating moons); the hand-to-moon push with readable finger folds (no fast moon blinking);
the boita sinks slowly, wider; the train visibly moving with wheels, city names readable in slow passes; festival window (Dussehra,
Diwali, Raja swing + rain); Diwali SFX removed; dawn ghat; push into the sun → Cuttack's light → back to the first flame (loop).

**Manabasa Gurubara (`manabasa`)** — rejected in order: v1 (childish food bowls, bad hands, black raised hand, confusing Ananda Bazar),
v2 rice-grain film ("worst video", repetitive swirls), v3 (single style, weak hook, devotees "sitting on a boat"), v4 (dissolves =
"no continuity", 56 diyas don't say bhoga, multiple cuts in the "first morsel" shot). Accepted direction v5→v7: one continuous take;
56 clay-pot towers + smooth Odia counter; face fades in on "Jagannath"; sunrise sweep face→shadow; 2.5D tilts; wet-wash cleaning +
Lakshmi-pada jhoti drawn by Shriya's hand; push into the gold doorway light → Lakshmi at the temple; Balabhadra's gentle anger when he
speaks; Lakshmi becomes her own shadow puppet; rice→dust wipe; doorway portal (opaque light → translucent) into the hut; aroma thread;
Lakshmi inside Jagannath's eye; tilt down into the feast; red lines washed away; every hand in one pot; aerial rows → palm-leaf lines;
lamp flame → hearth fire loop.

**Plot · Right of Way (`plot1`)** — technical lessons: GTAO on a big flat plate darkens wide/grazing views (whole plate goes grey) → AO off;
shadow bias −0.0006 / normalBias .0025 at 1:150 scale; low camera orbits must rise over roofs (a 1.1 s orbit clipped through a house);
a 2D↔3D hand-over must hold the identical view on both sides through a ≥0.4 s crossfade (else ghosting); a light "flicker on" reads
as a pop — ramp it; projected red on white reads terracotta (additive light); Hermite keys overshoot — use monotone (Fritsch–Carlson).
Owner feedback on v1 (2026-11-26) → v2: inside a loupe every word, tick, underline and stamp must be WHOLE (frame the lens on the full
phrase: page centre + page radius + gentle magnification ~1.3–1.5, and move the camera so the lens sits above the caption line);
captions: no ALL-CAPS, no English sublines, no full narration — only a few key words (Odia + the property terms people use: Plot, Gate,
Advance, Patta), and NO white/dark band behind them (it hid the picture) — text colour adapts to the luminance behind it, soft halo only;
end card must be classic (gold-foil Cormorant italic, ornament rule, Odia line), not a plain caps word.

- Odia text: use Noto Sans Oriya 2.x (fonts/NotoSansOriya-*.ttf, RAQM layout). The old Noto Serif Oriya 1.051 mis-renders conjuncts (ନ୍ଦ in ଶ୍ରୀମନ୍ଦିର stacked wrong); the fontsource Oriya subset lacks · , and quotes, so draw those in Cormorant.
- Cycles clouds: build them in the world shader (ray-plane hit + noise), never as transparent planes (speckle at 12 spp).
- Distributed renders: split by measured seconds per section, not frame count (kitchen/steam frames are 1.5–3x slower; helpers 1–2 finished last on Srimandir). Helpers are pixel-identical (check frame diff 0). The session proxy cannot delete other branches: temp render branches need deleting by the owner or by each helper on its own branch.

**Prathamashtami (`prathamashtami`)** — advisor review before building changed the plan: (1) build and test characters first (new boy, man+pole, Aai in the sc_people look);
(2) do not reuse a previous film's visible hero devices: gold plaques (Panchuka), eye push (Manabasa), lane-wall shadows (Manabasa) → replaced by words inlaid in gold ON the pole,
a camera crane-up, a cloth carrier, a bund with a shadow that carries the pole; (3) fact-check deity claims before drawing a face (Niali bhara: whole trinity, link to Balabhadra disputed);
(4) frame 0 must already be lit; (5) plan 2–3 fast beats for the gate. Layout lessons: keep lit floors/jhoti out of the caption band (y 1390–1470); title in-picture at y~300, not over a window;
a hard-edged cloth "wipe" reads as a swipe — go INTO the cloth instead; the macro sleeve still reads like a bandage (weak).

## 2026-12-05 — MPFB2 realistic humans
- MPFB2 2.0.18 runs on this container's bpy **5.0.1** even though the `zack-3d-short` skill asks
  for Blender 5.2 and the extension store. Install from `files.makehumancommunity.org/plugins/`;
  the module is `bl_ext.user_default.mpfb`, not `bl_ext.blender_org.mpfb`. Full recipe in `REPO_INDEX.md`.
- MPFB's race sliders are **face shape, not skin colour**, and the `asian` axis gives East-Asian
  features. For an Odia character: caucasian ≈0.62 / african ≈0.28 / asian ≈0.10 for shape, and
  blend the light- and dark-skinned diffuse maps for colour.
- Garments: hand-shaped sine folds read as a bucket. Use a pinned Blender cloth sim against a
  `COLLISION` modifier on the body, starting from an already-pleated mesh. ~20 s for 150 frames.
- Measure a body's silhouette from posed vertices of named vertex groups, never by raycasting the
  whole body — the rays hit the hanging hands and the cloth ends up around the arms.
- A curve bevel used as a painted mark (tilak, stripe) looks like glued macaroni until you
  re-centre it and squash the depth axis.
- AgX lifts and desaturates: use the `AgX - Medium High Contrast` look and start cloth albedo near 0.68.
- Never audit a mix by subtracting the raw VO from it. `mix.py` EQs and compresses the voice first,
  so the mismatch lands in the "bed" residual during speech only — it read voice-to-bed as +6.2 dB
  when the buses said +15.1 dB, and faked backwards ducking. Print the real buses instead.
- When a score seems inaudible, check WHICH bed the ear is hearing. In Srimandir it was the foley at
  −33.6 dB; the music was 6.5 dB below that. Raise music alone, never the foley.
- `loudnorm` single-pass is dynamic and flattens a tuned gap-vs-speech contrast. Two-pass with
  `linear=true` moves the file by one constant gain.
- A 9 Mbit 91 s vertical film is ~105 MB and GitHub rejects it at the 100 MiB hard limit. 7.5 Mbit
  lands ~88 MB with no visible loss.
- A dark, tightly packed, waist-up crowd shot reads as nudity even when every figure is dressed —
  the dhoti's top edge is at the waist. Check a brighter, wider shot before calling it a bug.
- Splitting one slow chunk across many small workers wins almost linearly: fixed setup is ~7 min and
  these frames cost ~2.3 min each, so 10 workers of 3–4 frames did in 14 min what one worker needed
  ~85 min for. Verify no popping afterwards with a seam-vs-within frame-difference ratio (got 0.97×).

- 2026-12-09 (Srimandir v8): anything a render needs that lives under `/home/user/<film>` is deleted by the next
  worker — `worker_part.sh` starts with `rm -rf`. Voice recordings, mixes and events belong in the committed
  scene directory. Audio recovered from a delivered mp4 is only safe if the build has not moved since.

## 2026-12-13 — the render fleet, and what actually makes it finish
A worker obeys its CREATION prompt and nothing else. A peer `send_message` can neither reassign it
nor authorise a state-changing step: five of nine workers stopped and asked permission for a
`git checkout` they had been messaged to run. To change a worker's job, ARCHIVE it and create a new
one whose range starts after its last pushed part. Put the whole range, the repeat-until-RANGE_DONE
loop, and explicit standing authorisation ("running it again is pre-approved; never pause to ask")
in the creation prompt.

Judge a worker by the parts on origin, never by its status. Two workers reported themselves as
"resuming in background" while having pushed nothing for over an hour.

Single-chunk helpers on the slowest tail are worth their ~10 min of container setup once a range is
down to its last few parts, and deliberate duplicate coverage is fine: whichever part lands first is
merged, the other is discarded.

Run finish.py on what has already merged instead of waiting for the full render. Doing that on
2026-12-13 surfaced a crash at picture second 18.04 that would otherwise have appeared only at the
very end, after the last frame landed.

## 2026-12-17 (Srimandir v12)
- An effect's early-return guard can silently kill another effect written below it. In `storm()`
  the spray curtain lived under the rain's `if k <= 0: return im`, which cut the first wipe off
  mid-curtain (a white flash at picture 6.08) and meant the second wipe, at 24.68-25.20, never
  rendered at all in any version. Compute every envelope above the guard.
- `list_sessions` is not evidence about a render worker. Three v12 workers sat at
  `PENDING`/`connection_status: disconnected` for two hours while the board called them WORKING.
  `get_session` on the individual session tells the truth, including its post-turn summary.
- This repo's own session-start protocol (bootstrap.sh, verify.sh --render) runs inside sparse
  render workers, fails there as it must, and makes the worker decline the render job. Every
  worker prompt must say the checks do not apply and must not be run.
- `nohup <job> &` from a foreground Bash call is reaped a few minutes later, with an empty log and
  no traceback. Use the Bash tool's own `run_in_background: true`.
- `finish.py` skips frames already present in the output directory, so it can run on the
  contiguous head, and on disjoint complete blocks in parallel, while the fleet is still
  rendering. Stop 5 frames short of a frontier: label placement averages idx masks over fi-4..fi+4.
- Keep intermediate render payloads out of git. `render-chunks/` had grown to 449 tracked files
  and 3.0 GB, which is most of why `.git` reached 19 GB and why the first v12 fleet could not
  clone the repository at all.
- (2026-12-17, Dhanu) A scene's internal fades are keyed to its own span; during a
  handoff the clock is outside both spans, so clamp each side's clock or the frame
  goes empty.
- (2026-12-17, Dhanu) Never build a human limb by offsetting the carrier arc. Draw the
  person. A floating arm reads as a horn.

- 2026-12-17 (Srimandir v13): a hardlinked frame directory saves 4 GB when only part of a film
  changes, but every write must unlink first or it corrupts the version it was copied from.
  Select fleet parts by number, not commit date. Archive a render worker once its parts are
  merged — an idle worker still holds its container, and it will refuse a new range sent from a
  sibling session. A motion metric finds dead stretches; only the pictures judge the fix.

## 2026-12-18 — Dhanu 48 s

- A `return` guard on a draw block (`if (cam.x < 3500) return;`) is a cut if anything it draws
  can still be on screen when it fires. It caused every large luma jump in the 27 s cut.
- A figure drawn from `if (t > T)` pops. Hide it behind geometry and clip; let the doorway reveal it.
- PCHIP stalls where several camera channels reverse on the same key. Offset the turning points.
- An action beats a pose: 'she has the food ready' had to become fire → bowl → walk → set down,
  with the food appearing on the plate on the word, before it read at all.

## Konark storyboard v3 (2026-12-21)
- Nishita `sun_rotation` = compass azimuth in radians. The old `90-az+pi/2` mirrored the sky's sun against the lamp.
- Poly Haven glTF models carry shape keys: clear them before `mesh.transform`.
- Per-object material slots leak between shots rendered in one process. Reset them, and the full `matrix_world`, each shot.
- An unlinked collection with no users is dropped on save. Set `use_fake_user`.
- Reuse the Srimandir caption functions verbatim (pull them with ast from `finish.py`); the owner wants one caption system across films.
- 2026-12-21 Konark v3→v4: never CG humans in religious films (read as naked); metaphors or owner's green screen instead. reset() slot-link bug.

## 2026-12-21 Dhanu Yatra round 3
- The owner tests independence with planted bad ideas; judge every frame myself. Every phrase must be visual and readable with no sound and no English. Nothing may hold still for more than 1 s. A fast pan reads as a swipe.
- 2026-12-21 Dhanu Yatra full: popscan every handover of a time-dispatched film; caption glow for light backgrounds; puppet-cut rings make a shadow feather read; abir blobs read childish.
- 2026-12-25 Konark v6 rejected: wrong Jagamohana outline, empty frames, no people, no stacking, no sea. v7: measure the reference first; fully clothed MPFB2 workers; one living site.
- 2026-12-26 Konark film: draft the whole film at 35% before the full render; the draft found sunk workers, vanishing props and two visible cuts that stills had missed.
- 2026-12-26 Konark film v1: count every number on screen; lens-filling cloth, flame and white need detail or warmth; new sessions instead of follow-up messages to finished workers.
- 2026-12-26 Konark film v2: owner spots inconsistent physics (one temple melts, another does not) and covered cuts; find a bad sound's source before changing music; look for flaws the owner missed (black dust patch at 25.9 s).
