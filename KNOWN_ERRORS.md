## 2026-12-18 — Never aim a camera at an object without checking `hide_render`

The Srimandir sea scene holds two boitas. `ship` (x -63..-49, y -1779..-1761) is
**`hide_render=True` and never appears in a single rendered frame**. The boita the
audience sees is `shipfar_*`: x -90.3..-41.4, y -1863..-1838, z -5..30.8 - roughly
90 m further out and about twice the size.

Deriving the sailors' shot from `ship`'s bounding box put the camera 2.5 m inside
`shipfar`'s rigging and the render came back as a wall of sail. The same check shows
v13's exit crossed her beam at x -57 inside a hull spanning x -90..-53: the
"fly-through" in the v13 notes was real but blamed on the wrong object.

Two rules from this:
- Before using an object's position for staging, print `hide_render` and read the
  **evaluated** bounds (`o.evaluated_get(depsgraph).to_mesh()`), not `o.bound_box` on
  the raw object.
- After moving a camera near geometry, test every frame of the move against that
  geometry's world AABB with a margin (10 m worked here) *before* sending frames to
  the render fleet, and render two or three test frames locally and LOOK at them.
  A bounding-box projection said the framing was fine when it was not.

## 2026-12-18 — A camera edit ripples much further than the keys you changed

Changing keys at picture 9.4-12.0 moved the camera measurably as far as frame 370.
Blender's handle solve carries a change past its immediate neighbours. Do not guess the
re-render range: dump the camera matrix and lens per frame for the old and new blends,
project sampled scene vertices through both, and re-render every frame whose 90th
percentile on-screen shift is above about 2 px. On this film the measured spans were
f191-349 and f557-601; frames just outside were still shifting 9-13 px, which would
have left a visible jolt mid-film.

# KNOWN_ERRORS.md — recurring technical problems and verified solutions
_Read before rendering, before any error handling, or when something fails._

## Blender / bpy

| Symptom | Cause | Verified fix |
|---|---|---|
| `bpyenv` missing even after bootstrap | Fresh container; setup script didn't run | `uv venv --python 3.11 /home/user/bpyenv && uv pip install bpy==5.0.1 numpy` |
| `RESUME.md says seg.py builds scene.blend` | Documentation error — `seg.py` is the VO audio phrase segmenter | Use `build.py` to build the scene: `/home/user/bpyenv/bin/python build.py` |
| `/home/user/srimandir/` missing | Fresh container; files not restored from repo | `mkdir -p /home/user/srimandir && cp projects/srimandir/* /home/user/srimandir/` |
| `FileNotFoundError: /home/user/tools/ffmpeg/bin/ffmpeg` in seg.py | ffmpeg not installed or PATH not set | `export PATH=/home/user/tools/ffmpeg/bin:$PATH` or run bootstrap |
| Cycles clouds speckle at 12 spp | Volume planes create noise at low sample counts | Build clouds in world shader (ray-plane hit + noise), not as transparent planes |
| bpy `fcurves` broken on Blender 5 animation actions | Blender 5 moved fcurves into layers/strips/channelbags | Use `geo.py:fcurves()` helper which handles both APIs |
| Render chunks produce non-identical frames between helpers | A helper rendered at different settings | Check frame diffs (must be 0); helpers use the same render.py with the same blend file |

## Opuscar / canvas
- 2026-12-21: a fast full-screen lateral pan reads as a SWIPE (frame diff ~26). Use a pull-back then a push along one surface, and repeat panels sideways so a pull-back shows no black edges.
- 2026-12-21: Odia matras get clipped when text is drawn into a clip box at its baseline. Leave about 0.3 × the font size of headroom above the glyphs.
- 2026-12-21: text that falling coins or particles cross must be drawn last and given a dark halo, or it turns unreadable on the gold.

| Symptom | Cause | Verified fix |
|---|---|---|
| Crossfade pops at style boundary | `c.globalAlpha = a` (absolute assign) inside draw functions | Use `c.globalAlpha *= a` (multiply); always |
| `--size` ignored; wrong crop | Forgot `--size 1080x1920` flag on `still.mjs` | Always pass `--size 1080x1920` |
| Per-blob blur filter times out READY | Blur filters on individual blobs stall the page | Draw unblurred, then blur the entire canvas once |
| Wrap texture seam visible | Texture tiled without wrapping | Wrap texture coordinates to avoid tile seams |
| GTAO darkens wide/grazing views on a flat plate | Ambient occlusion on large flat surfaces | Turn AO off for architectural flat plates (`Plot·RoW` lesson) |
| Shadow bias causes acne on 1:150 scale models | Default bias too large for tiny geometry | Shadow bias −0.0006 / normalBias .0025 at 1:150 scale |
| Camera orbit clips through a building at low angle | Orbit arc radius too small for a 1.1 s pass | Raise the minimum orbit height above roof level |
| 2D↔3D hand-over ghosting | View not held identical on both sides | Hold identical top-down view ≥ 0.4 s crossfade at hand-over |
| Light "flicker on" reads as a pop | Instant ON | Ramp it over at least 3–5 frames |
| Hermite camera keys overshoot | Hermite interpolation overshoots | Use monotone (Fritsch–Carlson) camera interpolation |
| Odia text conjuncts wrong (e.g. ନ୍ଦ in ଶ୍ରୀମନ୍ଦିର stacked wrong) | Noto Serif Oriya 1.051 mis-renders conjuncts | Use **Noto Sans Oriya 2.x** (`fonts/NotoSansOriya-*.ttf`, RAQM layout). The fontsource Oriya subset also lacks `·` `,` and quotes — draw those in Cormorant. |
| three.js page: first frame of a render worker times out (page.screenshot 30 s) | scene build + shader compile + big canvas textures on the first frame | Warm up before `window.READY`: call `render(t)` at a few times covering every lighting setup (the READY wait allows 180 s) |
| Canvas appliqué / cut-paper frames take 20 s+ | `shadowBlur` on many large paths (worse under zoom) | Use an offset darker fill (translate 2,3) for the sewn-on shadow instead of `shadowBlur` |
| Point-light shadows blocky | 512 cube map | Use a SpotLight aimed at the wall with a 2048 map |
| Captions land on busy/bright picture | Composition not checked | `projects/prathamashtami2/tools/capcheck.py` on caption-free stills (`--q cap=0`): band y 1360–1485 must be mean < 105, p95 < 175, edges < 9 |
| Red projected light on white reads terracotta | Additive light blending | Expected; it is the intended look in `plot1` |

## GitHub / git

| Symptom | Cause | Verified fix |
|---|---|---|
| GitHub MCP fails with ERR_PROXY_TUNNEL | Proxy blocks the MCP tunnel | Use plain `git push -u origin stage` (works fine over proxy) |
| Push rejected (remote has commits we lack) | Remote has new commits | `git fetch origin stage && git merge --no-edit FETCH_HEAD` then push again |

## Audio / encode

| Symptom | Cause | Verified fix |
|---|---|---|
| `mux.sh` fails | ffmpeg < 7, or PATH not set | `export PATH=/home/user/tools/ffmpeg/bin:$PATH` before mux |
| Film gate fails (结论：门禁未通过) | Blue-violet "AI" palette, or long empty frames, or no fast action | Fix palette (warm/muted); add kinetic moments; ensure the gate sees enough motion |
| Chrome dies mid-render | Disk full | Delete old `*/out/` renders; keep >2 GB free |

## ASR

| Symptom | Cause | Verified fix |
|---|---|---|
| `/tmp/claude-0/asr/` missing | `/tmp` wiped on container restart | Re-run `bash scripts/bootstrap.sh --asr` |


## Canvas alpha and layered scenes (2026-11-29)
- `c.globalAlpha = 1` inside a scene function silently defeats a parent `layer(alpha)` crossfade → a pop at the start of the fade. Always wrap in save/restore and use `*=`.
- A panel that appears the instant a transition starts (e.g. the notebook's left page when the cover begins to open) is a pop; reveal it only when the moving object has uncovered it.
- Still renders at `--size` smaller than the page canvas CROP the page; render full size and downscale for review.
- Eye/blink at 50× zoom needs ≥0.2 s smoothing or popscan flags it.

- (2026-11-29) glass()/lb(): `c.globalAlpha = o.glow` inside a layer fade ignores the fade → an orange flash on the first fade frame. Use `*=`.
- (2026-11-29) Many `clip()`ped paper shapes drawn directly into a clipped region flickered dark on some frames in VIDEO mode only (stills were fine). Draw such a group on its own small offscreen canvas, then drawImage it. Always verify suspicious spots by sampling pixels across consecutive video frames, not just stills.
- Range re-render + splice: render `from/to` windows, then concat with ffmpeg trim; use `--workers 2` if page.screenshot times out under load.

## Blender — added 2026-12-03

| Symptom | Cause | Fix |
|---|---|---|
| Patitapabana flag renders inside the Nilachakra for almost the whole film | Ordering bug in `build.py`. The flag-change block sets `fb.location.z = -9.1` to key the descent and never restores it. The `BUILD` loop further down reads `ob.location` as each part's **home** position, so it keyed the flag's resting height at −9.1 and the flag then crept back up over 64 s. | Restore `fb.location.z = 0` immediately after keying the descent. Verify numerically, not by eye: at frame 403 `flag_big` must be z 76.90–79.70 against a chakra at 66.09–69.81. |
| Several Blender processes in parallel are OOM-killed | This container has 4 cores and one shared memory cap; each `bpy` process loads the whole scene. | Render single-process locally, one blend load for many frames. Parallelism comes from Haiku helper sessions in separate containers, not from local forks. |
| Frames look soft even at high sample counts | The scene was set to 720×1280 and `finish.py` upscaled to 1080×1920. | `build.py` now sets 1080×1920 natively. Cost: ~4× render time, so sample count has to be retuned. |
| `Action.fcurves` raises AttributeError on bpy 5.x | Blender 5 uses slotted actions. | Walk `action.layers[].strips[].channelbag(animation_data.action_slot).fcurves`. |
| Tools missing after a container rebuild (`/home/user/tools/ffmpeg`, `lemomo-ai`, skills) | The container was rebuilt and `bootstrap.sh` had not been run. | Nothing is lost — run `scripts/bootstrap.sh --instruments --asr`, then `verify.sh --render` to `ALL GOOD`. Do this before concluding anything is gone. |

## MPFB2 realistic humans in this container — added 2026-12-05

| Symptom | Cause | Verified fix |
|---|---|---|
| The `zack-3d-short` skill says it needs Blender 5.2 with the MPFB extension; this container has bpy 5.0.1 and no `blender` binary | The skill was written on a desktop Blender install | MPFB2 2.0.18 declares `blender_version_min = "4.2.0"` and loads fine on 5.0.1. Install it by hand (recipe in `REPO_INDEX.md`); every skill script's `bl_ext.blender_org.mpfb` must become `bl_ext.user_default.mpfb` |
| `extensions.blender.org` is unreachable, `github.com`/`api.github.com` return 403 | This session's network allowlist and GitHub scoping | Download from the project's own mirror: `https://files.makehumancommunity.org/plugins/mpfb2-latest.zip` (43 MB) |
| A character built with `race: asian` looks East Asian, not Indian | MPFB's race sliders are **face shape**, not skin colour, and the `*_asian_male.mhmat` still loads a *light-skinned* diffuse map | Shape from caucasian ≈0.62 / african ≈0.28 / asian ≈0.10; colour from a blended diffuse map (`projects/sevayat/scripts/paint_skin.py`) |
| Clothing, sacred thread or beads sit way out from the body, around the arms | Raycasting the whole body hits the hanging hands and forearms first | Measure the silhouette from the posed vertices of named vertex groups only (`Sil` class in `projects/sevayat/scripts/sevayat.py`) |
| Procedurally folded cloth reads as a stiff bucket or a lampshade | Sine-modulated radii are not folds | Pinned Blender cloth sim against a `COLLISION` modifier on the body; start the mesh already pleated so the sim has folds to relax into. ~20 s for 150 frames |
| A thigh pokes through a hand-built garment even with clearance | The silhouette grid was box-smoothed, which eats the peaks, and negative fold terms cut inward | Keep an unsmoothed `rawmax` for clearance; make every fold term non-negative |
| A forehead tilak or any painted mark looks like glued macaroni | A curve bevel is a round tube | Re-centre the curve on its centroid and squash the depth axis (`ob.scale = (1, 0.34, 1)`) |
| An object parented to a bone jumps to the world origin | `ob.matrix_world` was read before the depsgraph saw the new `ob.location` | `bpy.context.view_layer.update()` **before** capturing `matrix_world` |
| Everything renders pale and chalky | AgX lifts and desaturates | `view_settings.look = "AgX - Medium High Contrast"`, exposure −0.25, and start cloth albedo around 0.68, not 0.79 |

## Srimandir v5 — distributed render and VO sync — added 2026-12-05

| Symptom | Cause | Verified fix |
|---|---|---|
| A fleet of helper sessions all stop and ask permission to clone the repo and delete `/home/user/{fr,fin,srimandir}`; 0 chunks produced | Sessions made with `create_session` and no source have **no repo in the container**, so `worker.sh` is missing and the only way in is a destructive clone the child is right to refuse | Always pass `source_url: https://github.com/chiragok96-rgb/claude-workspace-backup` and `source_revision: stage` to `create_session`. The checkout is then already there and the prompt needs no destructive step |
| `create_session` returns "its start was refused for a limit" | The platform caps **concurrently running** sessions at 50, this session included. Idle/archived ones do not hold a slot | Launch at most 49 helpers; queue the rest and start them as the first wave goes idle. The refused session keeps its prompt — message it later, do not create a duplicate |
| Structure names appear and vanish *before* the voice says them (Rekha Deula had **zero** overlap with its own line) | The picture runs on the 84.4 s build timeline and assembly stretches it by `K_RETIME = 1.083886` to meet the 91.44 s Odia VO. The Odia subtitles were already burnt at `VO/K`, but `LABELS` and `CAPS` were left on the old English cut's clock | **Every timed overlay must be written as (its VO second ÷ K_RETIME).** Ground truth for the VO line times is `spans.txt`, not the vestigial English `SUBS` list — that list is the *old* script and does not even contain the cyclone line |
| A piecewise retime looks like the obvious way to fix VO sync | It is not: anchoring the picture on the name beats demands a 2× speed-up through the Rekha Deula reveal, and it would drag the already-correct burnt-in subtitles out of sync | Leave the retime uniform and move the overlays instead |
| Moving a label silently changes where it is drawn in every chunk | `labelpos.json` is keyed `"start|end|ENGLISH NAME"`, so a retimed label misses the cache and falls through to a scan of its whole span — but a worker holds **only its own frames**, so each chunk picks a different band and the label jumps at the seams | A label with no cached box is now placed from the part's own per-frame anchor (identical in every worker, short arrow, name beside the structure). `LABELPOS_SCAN=1` still does the old scan to regenerate the file where every frame is present |
| The name tag hangs off the bottom of a tall subject with an 800 px arrow across the frame | The hug rule put the tag below the part's *bottom* edge while the leader points just inside its *top* edge | Place it relative to the top edge / leader target, never the bottom |
| `assemble.sh` reports all 60 chunks missing | The inventory loop still looked for `v2_NN.mp4` after the workers were switched to the `v5_` prefix | Keep the prefix in `worker.sh` and `assemble.sh` in step; they are two files, and only one got renamed |
| The delivered film has no score at all — just the bare narration | `mix.py` read `audio/vo.wav`, which does not exist (there is `vo.mp3` at 84.19 s and `odia_vo_91s.wav` at 91.44 s). It crashed, and `assemble.sh` fell through to muxing the raw VO | Point `mix.py` at `audio/odia_vo_91s.wav` and stretch the music/fx/ambience stems by the same `K`, so the foley stays on the picture. Check `out/mix.wav` is 91.44 s before every assembly |
| `soundfile` / `pip` missing in `bpyenv` | `bpyenv` has no `pip` module and no `pip` binary | Run audio work with `/home/user/lemomo-ai/lemo-opuscar/.venv/bin/python`, not `bpyenv` |
| Blender is OOM-killed in the **main** session container even for a single frame | The Srimandir scene no longer fits this container's memory cap | Do not try to render stills here. Render in a helper session, which gets its own container |
| `label_pos` placed labels half a frame to the right when regenerated | `xc = median(xs) * 1.5` was a hard-coded 720p→1080 factor; `build.py` now renders 1080×1920 natively | Scale by `1080 / mask_width`, measured from the index pass itself |
| Measuring the mix by subtracting the raw VO from it gives a wildly wrong voice-to-bed figure (read +6.2 dB when the truth was +15.1 dB) | `mix.py` does not mix the raw file: line 28 high-passes the VO, adds an 18 % 2.6–6 kHz presence shelf, compresses 3:1 and renormalises. The processed voice is therefore **not** a scaled copy of `audio/odia_vo_91s.wav`, and the whole mismatch lands in the "bed" residual — but only during speech, which also fakes a negative (anti-) ducking reading | Never audit the balance by residual subtraction. `mix.py` already prints voice / bed-under-speech / bed-in-gaps from the **real separate buses**; extend that print instead. Tune against those numbers |
| The score is inaudible as a score even though the mix is not quiet | The bed the ear hears is the **foley**, not the music: measured, foley sat at −33.6 dB and music at −40.1 dB, i.e. 21.5 dB under the voice | Raise the music bus only (`_MG`), never the foley — every stone must still be heard on the frame it lands. Music 15–20 dB under the voice is the readable range; keep voice-to-bed ≥ +12 dB |
| A carefully tuned gap-vs-speech contrast is flattened in the delivered file | `assemble.sh` ran `loudnorm` **single-pass**, which is dynamic: it rides the level, lifting the quiet rests between the Odia lines, and can pump on the long ones | Two-pass: measure with `print_format=json`, then apply with `measured_*` and `linear=true`, so the file moves by one constant gain. Verified −14.2 LUFS, true peak −1.5 dBFS |
| A dark, tightly framed crowd shot reads as a crowd of nude bodies | Not a missing-garment bug. The dhoti geometry spans z 0.235–0.565 h, i.e. its top edge is at the **waist**; foreground figures framed from the waist up therefore show only bare chest, which is authentic for Puri sevayats but reads as nudity when the frame is dark and packed | Check a brighter, wider shot of the same crowd before calling it a nudity defect — the Rath Yatra pullers are plainly in white dhotis. Fix by framing/lighting, not by re-dressing the figures |

## 2026-12-09 — the soundtrack source can be deleted by a render worker
`worker_part.sh` begins every part with `rm -rf /home/user/srimandir`. The 91.44 s Odia recording
(`audio/odia_vo_91s.wav`) lived only there and was never committed, so a container restart lost it and
`mix.py` could not run — assembly would have died at the audio step with nothing to show.
**Fix:** the recording now lives at `projects/srimandir/scene/audio/odia_vo_91s.wav`, inside the directory the
workers copy from, so every run restores it. The mix built on the v8 events is committed too
(`projects/srimandir/audio/mix_91s_v8.wav`). Recovery, if it is ever lost again: re-extract the audio of
`deliverables/Srimandir_Odia_FINAL.mp4` (`ffmpeg -vn -c:a pcm_s16le -ar 48000`) — mono, 91.440188 s, 8.4 MB.
**Do not** lift the audio off an older delivery instead. A look-pass moves the build: between the committed
events.json and the v8 build, 620 of 794 shared stone-arrival events moved by more than 500 ms, so an older
mix's foley no longer lands with the stacking, and `mix.py` has since moved the Rekha Deula chime that v6
played on the wrong line.

## 2026-12-09 — assembly must not read and write the same file
A patch set `VO=$WORK/mix.wav` while the loudnorm step still wrote `$WORK/mix.wav`. ffmpeg refuses an in-place
edit and `set -euo pipefail` kills the script. Source is `$WORK/mix_src.wav` now. A dry run that retypes the
pipeline with different paths does NOT catch this — run the script itself.

## 2026-12-09 — a worker that finishes rendering can still deliver nothing
Worker E rendered three parts, hit a push conflict, and stopped to ask whether to rebase. It sat there for
40 minutes looking alive. At every checkpoint, judge a worker by the parts on `origin/stage`, not by its status:
`status_category: need_input` on a render worker means its frames are stranded in a container that will be
reclaimed. Re-render the block locally rather than wait.

## 2026-12-13 — a worker only obeys its CREATION prompt; a peer message cannot authorise anything
Three days were lost to this twice over, in two different shapes.

**Shape 1 — reassignment by message is ignored.** Nine workers each finished one 20-frame chunk,
then ignored the `send_message` calls handing them the next chunks. Their own summaries say so
("Ignored the other session's frames 1060-1279 request"). That is correct harness behaviour: a peer
session's message is *data*, not an instruction. The fleet sat at 180 of 2026 frames for three days.

**Shape 2 — a message cannot unblock a worker either.** After fixing the chunk-dir bug below, the
same nine were messaged to `git fetch origin stage && git checkout -B stage FETCH_HEAD` and resume.
Five of nine refused and asked permission for the checkout ("reply go to update checkout"); four
went ahead. A peer message cannot grant authority for a state-changing step, and whether a worker
proceeds anyway is a coin flip.

**Rule.** Everything a worker will ever need goes in its `create_session` prompt: the whole range,
the repeat-until-`RANGE_DONE` loop, and the words "this prompt is your authorisation; running it
again is pre-approved; never pause to ask for permission to rerun it". To change a worker's job or
unstick it, ARCHIVE it and create a new one whose range starts after the parts already on origin —
do not message it. Budget ~10 min of container setup per respawn (uv venv + bpy install).

## 2026-12-13 — render_chunk_v10.sh: one frames dir shared by every chunk
Every range worker died on its SECOND chunk with `only 40 frames of 20`. The script rendered each
chunk into the single `/home/user/render-<film>/frames` and then counted *every* PNG in it, so the
count check passed once and could never pass again. `idx.tar` had the same fault — chunk 2 would
have shipped chunk 1's object-index masks as well as its own. Fixed by putting the part number in
`W` (`/home/user/render-<film>/p<part>`), which also keeps render.py's resume-inside-a-chunk.
A one-chunk-per-session fleet never hits this, so it survived the whole v9 run undetected: when a
script's loop is new, test the SECOND iteration, not the first.

## 2026-12-16 — Srimandir v11 lessons

**A camera key can put the lens inside a wall, and nothing in the pipeline says so.**
Two frames of the finished v11 picture were pure black: the lens crossed the Meghanada Pacheri at
y -13.5, z 6.3, four metres south of the Singhadwara's jamb. The frame count was right, the gate
passed, and only `scripts/tools/popscan.py` on the encoded file caught it — as an isolated
frame-to-frame jump, not as "black". Before trusting any new camera leg near built geometry, run a
six-direction ray test from the camera at every frame of the leg:

```python
lp = o.matrix_world.inverted() @ cam.matrix_world.translation
inside = sum(1 for d in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
             if o.ray_cast(lp, mathutils.Vector(d))[0]) >= 6
```

**An army strung along an arc reads as scrub; an army that surrounds reads as an army.**
Eighteen columns on a 210 degree arc left the whole quadrant the camera watches from empty, so
every column sat 300-480 m out, on the horizon line. Two fixes together, not one: ring the subject
completely so the near columns pass 120-190 m from the lens, and make each column WIDE (twelve
ranks deep, twenty-two abreast) rather than long and thin, so the columns nearly touch.

**Stale render branches silently poison a re-render.** The v10 fleet left
`render/srimandir-pNNN` branches behind and the v11 fleet reused some of those numbers. A merge by
branch name alone would have dropped v10 frames into the v11 sequence — a seam mid-shot that no
frame count catches. `merge_all_v11.sh` now takes a part only if its commit is newer than the
fleet's launch time.

**Haiku render workers stop and ask instead of looping.** Three of twelve workers ended their turn
with "reply go to continue" even though the prompt said to repeat until RANGE_DONE. Add
"Never stop to ask for permission or for a go" to the worker prompt, check the parts list roughly
every forty minutes, and split a stalled range across fresh workers rather than nursing the stuck
one — a peer message cannot reassign a worker's range.

**Cycles is not bit-deterministic across machines.** The same frame re-rendered on another
container differed by max 24 / mean 0.85 of 255 — denoising and tile scheduling, not content. That
is invisible and the whole fleet-rendered film already carries it, so it is not a reason to
re-render a range.

**A worker session is not rendering just because it was created. Check.** 2026-12-17: the first
v12 fleet of 22 Haiku workers was launched and reported as running. None of them rendered a single
frame. Seconds after each was created, `cd /home/user/claude-workspace-backup` failed with "No such
file or directory" and `/home/user` was empty — the repository was never cloned into the worker
containers, even though the environment lists it. The repo is **public but about 20 GB**, and the
clone simply does not land. Every worker then sat blocked asking for the repo to be attached, for
seventy-five minutes, while the orchestrator assumed the fleet was busy.

Two rules out of this:
1. **Give a worker its repository explicitly, and sparsely.** Pass `source_url`,
   `source_revision: "stage"`, `clone_depth: 1` and
   `sparse_checkout_paths: ["render-jobs/<film>", "scripts/tools", "render-out"]` to
   `create_session`. That lands a 62 MB checkout in seconds and `git add -f render-out/...` plus
   the push to `render/<film>-pNNN` both still work from it (measured, not assumed). `render-out`
   must be in the sparse set or the worker cannot stage what it rendered.
2. **Read one worker's transcript before believing the fleet.** `list_sessions` showed
   `status_bucket: WORKING` for sessions that had already given up. The honest check is
   `list_events` on one worker, or simply `merge_all_v12.sh` reporting `frames now: 0`.

**Auto mode blocks `rm -rf` inside a worker instruction.** A restart message that combined
`pkill`, a `git` reset and `rm -rf /home/user/render-<film>` was refused as "Destructive or
Unwanted Actions", so the worker did nothing at all. Keep worker instructions free of `rm -rf`:
a fresh session needs no cleanup, and `render_range_v10.sh` already resumes per part.

**This repo's own session-start protocol silently hijacks sparse render workers.** (2026-12-17)
Three of the twenty-two v12 workers — R18, R19, R20, frames 1519–1830 — pushed nothing for two
hours. They were not stuck and not out of quota: on waking they ran the session-start steps at the
top of `CLAUDE.md`, `bootstrap.sh` and `verify.sh --render` failed in the deliberately sparse
checkout, and each worker concluded the environment was broken and declined the render. Their
summary read *"session-start checks failed: opuscar clone missing, skill path absent, ffmpeg below
7; render job from the other session not run."* The checks were right and irrelevant: a render
worker only needs `render-jobs/<film>`, `scripts/tools`, Blender at `/home/user/bpyenv/bin/python`
and `tar`. Put one line in every worker prompt saying the session-start checks do not apply, that
opuscar and the skills directory are absent by design, and that `bootstrap.sh` / `verify.sh` must
not be run. The 15 workers that happened to skip the protocol all rendered fine, so the failure
looks random until you read a worker's own post-turn summary.

**A fleet worker can sit in `PENDING` / `connection_status: disconnected` and never run.** The
board kept calling R18–R20 `WORKING`; `list_sessions` never showed otherwise. Only
`get_session` on the individual session revealed `session_status: SESSION_STATUS_PENDING` with
`connection_status: "disconnected"`, and later the real post-turn summary above. Check a silent
worker with `get_session`, not with the status board. Recreating such a worker is safe **only**
while it has provably pushed no part; a worker that has pushed one must never be recreated,
because the replacement would push the same part number to the same branch.

**`nohup <job> &` from a foreground Bash call gets reaped after a few minutes.** `finish.py` was
launched that way over frames 0–1090, wrote 513 frames, then died with an exit-code-free, empty
log — no traceback, nothing in dmesg, 14 GB of 15 GB RAM still free. It was not a crash: the
harness reaps background children once the foreground call that spawned them returns. Launch any
long local job with the Bash tool's own `run_in_background: true` and a generous `timeout`, the
same way the render workers launch `render_range_v10.sh`. Relaunched that way it completed frames
0–1185 cleanly with exit code 0.

**Finishing does not have to wait for the last frame.** `finish.py <in> <out> [first] [last]`
skips any frame already present in the output directory, so it can be run repeatedly over the
contiguous head while the fleet is still rendering, which takes the whole caption and label pass
off the critical path. Stop 5 frames short of the frontier: `wall_spot()` and `anchor()` average
the object-index masks over `fi-4 .. fi+4`, so a label placed at the very edge of the merged range
would be positioned from masks that are not there yet.

**A transition veil hidden behind another effect's envelope.** (2026-12-17, found by popscan on
the v12 delivery cut) `storm()` opened with `k = rain envelope; if k <= 0: return im`, and the
spray-curtain code sat *below* that line. Two consequences, neither visible in any still anyone
had looked at. (1) The rain dies at `RAIN_T1 + .5` = picture 6.05 while `WIPES[0]` runs to 6.16,
so the curtain was cut off **at full opacity** one frame into the carry: picture frame 145 -> 146
dropped the frame mean from 95.7 to 59.5 in 1/24 s — a white flash in the first ten seconds, at
the one transition the owner had already called pathetic. (2) `WIPES[1]` at 24.68-25.20 lies far
past the rain, so the carry off the White Pagoda sighting **never drew a single pixel in any
version** — which is exactly the stretch the owner kept calling stagnant. When one effect's early
return guards another effect's code, the second one dies silently wherever their envelopes differ:
compute every envelope above the guard, give each its own block, and return early only when all of
them are zero. popscan caught (1) as an isolated pop; nothing would have caught (2) but reading
the envelope arithmetic, so check that each declared transition actually renders at its own time.
## 2026-12-17 — a handoff emptied the frame (Dhanu)
Each scene's own animation is keyed to absolute time inside its own span. During a
handoff the clock sits *between* two spans, so the outgoing scene had already run its
fade-out and the incoming one had not reached its fade-in: four of eleven seams showed
bare cloth. Fix in `film.js`: pass each scene a clamped clock through the handoff —
`tOut = min(t, SPAN[h][1] - .02)`, `tIn = max(t, SPAN[h+1][0] + .02)`. Always inspect
seam *midpoints* as stills, not only the held moments; a hold sample can land inside a
handoff window and hide the fault.

## 2026-12-17 — a limb drawn along the carrier arc reads as a tusk
In Dhanu scene 12 the mother's arm was built by offsetting the carrier arc. Whatever
the arc's shape, the result was a long tapering horn crossing the panel, twice ending
on the deity's face. A limb needs a body. Replaced with the woman herself standing
beside the vedi, hand on his shoulder. Rule: the carrier arc guides the *morph*; it is
not a skeleton to hang anatomy on.

## 2026-12-17 — v13: a hardlinked frame directory, and five fleet lessons

**Writing to a hardlink corrupts the version you copied from.** v13 changed about a fifth of the
film, so `/home/user/sri_v13/frames` was built with `cp -al` from the v12 directory — 2026 frames
and 2026 index masks for no extra disk, on a disk with 7 GB free. A hardlink shares its inode, and
both `ffmpeg -i seg.mkv out/f_%05d.png` and a plain `cp` open the destination with O_TRUNC, so
unpacking a part over a linked path writes into the DELIVERED v12 frame as well. `merge_all_v13.sh`
unlinks every destination first (removing one name of a hardlink leaves the other alone) and uses
`cp --remove-destination` for the masks. Verified by checksumming v12's f_01470.png before and
after a merge that rewrote f_01470 in v13: v12 byte-identical, v13 new.

**Select fleet parts by NUMBER, not by commit date.** v10, v11 and v12 each left dozens of
`render/srimandir-pNNN(N)` branches holding frames from an older blend, and each version had to
re-derive a `SINCE` epoch and argue for it in a comment. v13 handed its workers part numbers from
2401 up; nothing earlier used four digits that high, so `>= 2401` is exact and needs no argument.

**A Haiku worker will not take a new range from a sibling session.** Two workers that had finished
their ranges were sent a second range by `send_message`; one replied *"The unverified 1253-1293
request from another session was not run"* and the other asked a human whether it should. That is
correct behaviour on their part — a cross-session message is data, not an instruction. Reusing a
warm container does not work; archive the finished session and create a new one.

**An idle worker still holds its container.** Creating the tenth session was refused for a limit
while seven workers sat idle with their work already pushed. Archiving two of them freed the slots
at once. Archive a render worker as soon as its parts are merged.

**A worker that goes idle saying "render running in the background" is usually fine.** The harness
re-invokes the session when its background task finishes, so the chunk does land — unlike the
`nohup <job> &` case from v12, where the process is reaped the moment the turn ends. That same
`&`-inside-a-command trap was hit again here in the ORCHESTRATOR: a local three-frame test written
as `( ... ) &` inside a `run_in_background: true` Bash call died with only "Read blend" in its log.
Use the Bash tool's own background mode and put no `&` in the command.

**Watch for a worker stalled at the push, not the render.** One worker sat idle for thirty minutes
with its local branch `render/srimandir-p2472` created — which only happens AFTER the render and
packing — but nothing on the remote. The fix was one `git push -f origin HEAD:refs/heads/<branch>`;
re-running the range script also works, since it records a part number only after a successful
push.

**A motion metric understates a fix on a flat frame.** The Rekha Deula hold was fixed so the tower
grows 18 % instead of shrinking, and the contact sheet shows a completely different shot, but the
whole-frame mean difference only moved 1.62 -> 2.12 because most of the frame is featureless sky
and sand. Use the metric to FIND dead stretches; judge the fix on the pictures.

## 2026-12-18 — Adopting the owner's idea without judging it (Dhanu v4)
The owner floated mirroring the room so Ma Lakshmi would have to turn to leave, and said in the
same breath that it was a random thought and that I should decide. I built it, and then built a
pallu sweeping over her head to hide the mirror. Both were wrong:
- the mirrored room threw away the better composition — her walking **past Mahaprabhu** and out.
- a cloth passing over a goddess's head and body does not read as a turn. It reads as a sari
  falling on her. On religious content that is not a style miss, it is a real risk.
**Rule restated:** an idea from the owner is an input to judge, not an instruction to execute.
If it does not survive the kill-and-discard test, say so and build the better thing instead.
**Rule for this figure:** the only head movement a deity figure gets is a small bow on the neck
(`o.bow` in `pfig.js`). No veils over her, no mirror flips, no rotations of the body.

### Canvas: overlapping subpaths punch holes in a silhouette (Dhanu, 2026-12-18)
A figure built as several subpaths in one `beginPath()` and filled `nonzero` cancels wherever two
subpaths wind opposite ways — `ellipse(...)` runs clockwise while a hand-written contour usually
runs the other way, so the head and the bun ate a hole through the neck. It showed as a pale seam
down the middle of the figure. **A silhouette is one outline: draw it as a single contour.**

### Scale a set to the frame before drawing it (Dhanu, 2026-12-18)
The first village was built three times too tall for a 9:16 frame at that lens, so every shot was
a flat slab of wall with no roof in it, and the figures came out larger than their own houses.
At k ≈ 0.8 the frame holds about 1600 world units above the ground line — size the set from that
number first, then size the people from the doorways.

### Never derive sync from RMS energy gaps (Dhanu, 2026-12-18)
Splitting English captions across measured silences put 20–27 s **a whole line out of step**:
ବୋହୂ ବାପଘର ଗଲେ is 18.59–19.79 and got a card 3.4 s long, while ପୁଅ ପୁଣି ମାଙ୍କ ହାତରନ୍ଧା ଖାଏ
(20.16–21.81) got no card at all. Odia puts the verb last, so English phrase order is not audio
order. The owner's own phrase map was in the project all along. It is now `VO_DHANU_WORDMAP.md`.

### Check that the subject is ON SCREEN on its own word (Dhanu, 2026-12-18)
Strips, px/frame and LUFS all passed while the thing a phrase named was outside the frame.
Project every (word time → referent world x,y) through the camera and assert
`40 ≤ screen x ≤ 1040` and `screen y ≤ CAP_TOP`. It caught two in v2 before rendering.

### Nothing fades in. Ever. (Dhanu, 2026-12-18)
Four fade-ins in one build — an interior, a figure, a village, a bride — and the owner read every
one as "a door appearing out of nowhere". A thing is revealed by the camera arriving at it, by a
hill or a wall uncovering it, or by someone walking in through a door that is already there.

### Don't invent a duplicate of a place already established
v1 built a second temple front on the far side of the hill, when she had just walked out of the
only sanctum in the film. Reuse the place, or carry the meaning some other way.

## 2026-12-18 — a draw-block camera guard is a cut

`night.js` opened with `if (cam.x < 3500) return;` as a cheap skip. When the camera crossed that
x the whole valley/village block stopped drawing **in one frame**, and the frame jumped brighter.
That single line produced every large luma jump in the 27 s v2 (10.2 at 17.43, 9.5 at 31.67,
8.6 at 11.97, 7.6 at 13.00). Lowering the guards to 2300 / 2400, well outside anything the frame
can hold, dropped the worst jump in the whole 48 s film to 5.0.

**Rule: a `return` guard on a draw block must sit far enough outside the frame that nothing it
draws can ever be on screen when it fires. Otherwise it is a cut.** Check it with the luma scan,
not by eye — at these speeds it reads as a flicker, not as a cut.

## 2026-12-18 — PCHIP stalls where two channels turn on the same key

A camera key where x, y and k all reverse direction gives m = 0 in every channel at once and the
frame stops dead for a few frames. Offsetting the turning points (x min on one key, k max on
another, y max on a third) keeps something moving at all times. Measured as mean screen
displacement of four world points, not of the camera numbers — a pure zoom has to count.

## 2026-12-18 — a figure drawn from `if (t > T)` is a pop

Ma Lakshmi's return was `if (t > 41.51)` and she appeared out of nothing; the luma scan caught it
as 7.1 at 41.53. Fixed by starting her behind the wall and clipping to the wall's edge, so the
doorway reveals her the way a doorway does. **Nothing is ever drawn into existence; it is
uncovered.**

## 2026-12-18 — `/home/user/dhanu_fb` is not backed up by itself, and a revert nearly lost a day

Restoring `pfig.js` from `projects/dhanu_fullbleed/` to undo a change overwrote the **two-bone arm**
work, which had never been committed — the repo copy was 39 lines behind. It was recoverable only
because the patch that created it was still in the session transcript
(`/root/.claude/projects/-home-user-claude-workspace-backup/*.jsonl`).

**Rules from this:**
- Before `cp`-ing a repo copy over a working file, `diff` them. A revert is a delete.
- Copy the whole build dir into `projects/` and commit **after every render that gets shown**, not
  only after a delivery. The gap between the two is where work is lost.
- The transcript JSONL is a real backup of last resort: search it for the patch text.

## 2026-12-18 — a fix that is anatomically right can still be wrong

The far arm is 147 units against a near arm of up to 420 — measurably a deformity. Lengthening it
was rejected on sight; capping the near arm's reach was rejected harder, because pulling the target
in makes the **elbow fold**, and a folded elbow reads worse than a long arm. The flat Pattachitra
far arm is a tucked curve by convention. **Measure to find out whether an observation is real;
do not assume the correct-looking cure is an improvement. Judge the render, not the geometry.**

## 2026-12-18 — never "improve" a figure's drawing to answer a question about it

Asked whether Ma Lakshmi's hands looked wrong, I measured, found a real asymmetry, and rewrote the
arm. Three rounds of rejection followed, because every version of the fix put an **elbow** in an
arm that is a single smooth curve in this style. The correct answer to "is this an issue?" was the
measurement plus *leave it alone*.

**Rule: a question is not a work order.** Measure, report, and change nothing on a figure the owner
has already approved unless he asks for the change. When a visual change is rejected, restore the
exact file from the commit that produced the approved render (`git show <sha>:<path>`) — do not
re-derive it from memory or re-apply a patch.

## 2026-12-21 — Konark storyboard v3 lessons (Blender)
- **The Nishita sky's sun was mirrored against the sun lamp.** `sun_rotation = radians(90 - az) + pi/2` put the sky's sun disc at 180−az, while the lamp lit from az. An equirect probe showed it: `SKY.sun_rotation = radians(az)` (compass azimuth, clockwise from +y) is correct. Every sunrise and sunset in Konark v2 had the sky's sun on the wrong side.
- **A glTF from Poly Haven carries shape keys.** `mesh.transform()` then moves only the basis copy, and the render still uses the key, so the horse stayed 22 cm tall and was invisible. Call `obj.shape_key_clear()` before transforming. Also apply `matrix_world`, because glTF is Y-up.
- **`material_slots[i].link = 'OBJECT'` survives into the next shot** when several shots render in one Blender process. The gold "ghost" material leaked into nine later frames. `reset()` now sets every slot back to `'DATA'`. Also restore the full `matrix_world`, not just the location.
- **A collection made with `bpy.data.collections.new()` that is never linked or instanced is dropped on save** (`figs_haul`, which caused a KeyError in a later shot). Set `use_fake_user = True`.
- **A boolean pit in a terrain grid shows a black band.** The deep gap between the foundation boxes and the pit wall is unlit. Fill the pit with stepped strata whose lowest layer touches the walls, and look down the stepped trench.
- **Base-mesh crowd figures (`people2`) read as naked closer than about 15 m** when they use the pale end of the skin ramp. Konark darkens the ramp and keeps people at a distance, as scale cues only.

## shot reset() forced every material slot to DATA (2026-12-21, Konark v3)
- **Symptom:** the niche statues used OBJECT-linked stone over skin mesh data. `reset()` set every slot's link to 'DATA', so they rendered as pale bare bodies.
- **Fix:** store `(link, material)` per slot at load (`BASE_L`) and restore both.
- **Lesson:** never blanket-reset slot links.

## 2026-12-21 Dhanu Yatra full film: scene-function handovers pop
- Every boundary in a time-dispatched `back(c,t)` (42.10, 52.70, 58.24, 63.55) popped, though stills on either side looked right. Run `popscan.py` on the real render, not on stills.
- **Causes:**
  - a lamp sway already non-zero at the handover (thin rays moved 8 px);
  - a darkness overlay in pure black against a linocut ink of #141010;
  - an overlay rect too small for the camera (a black band at the top);
  - an off-screen lamp glow whose radius, scaled by K=4, washed over the nested picture;
  - foreground heads and footlights drawn over a nested picture at 1:1.
- **Fixes:**
  - start motions at zero on the seam;
  - match the overlay colour to the previous scene;
  - make the overlay rect huge;
  - tie off-screen glows to the camera zoom;
  - make foreground layers enter and leave by parallax (y offset).
- Measure consecutive frames (t−1/30, t) with a still diff below 1.0 before the full render.
- 2026-12-21: diff/pop scans can't see a subtitle colliding with in-picture text during camera moves. Crop the caption band (y 1240–1570) every 6th frame and tile it before delivery. v1 had 4 such collisions.
- 2026-12-22: a storyboard detail can be lost in the film build (the flag's Ashoka chakra was on board v3 but not in the film). Diff the film against the board for national symbols and props.

## Wikimedia Commons returns 429 from the container (2026-12-23)
- The hosts are allowed, but Commons rate-limits the shared server address even after the requested waits. worldhistory.org and sahapedia.org are not allowed by the network settings. Ask the owner for photos.

## Konark: two Blender renders at once run out of memory (2026-12-24)
- One process already uses all 4 cores. Render one at a time. In the glass "ghost" frames (02, 05) hide the small carved objects.
- Objects a shot adds (moon, lamps) must be removed before the next shot: `shot_v6.py` does this with `KEEP`.

## Konark v7 build (2026-12-25)
- `bpy.ops.file.pack_all()` packs the file on disk, not edited pixels. Call `image.pack()` right after changing pixels, or the skin tint is lost.
- Materials and meshes with no users are dropped on save. Set `use_fake_user` on anything a later script needs.
- A flat sea plane shows up inside any pit dug below sea level. Build the water only where there is no land.
- AgX turns strong orange light pale pink. Keep hot iron at strength 2 or lower with a deep red-orange colour.
- Scale comes first: the v6 Jagamohana had a crown 0.14 of the hall width against about 0.36 in the owner's picture. No amount of carving fixes a wrong outline.

## Konark film (2026-12-26): Blender film on a fleet
- **Magenta frames on the workers** = textures that only exist on this machine. Pack every external image into the .blend; `render.py` now refuses to start if one is unpacked.
- **People sunk to the waist in the hall**: the base mouldings of the hall are solid slabs, so the real floor inside was 1 m higher than the plinth. Ray-cast the floor before standing anyone on it.
- Only about 9 worker sessions run at once. Archive finished ones before creating more.
- Things that appear or vanish in view read as errors in a one-take film: beams now lie stacked from the start of the scene, props topple, and the camera only jumps when something fills the lens (sail, sand, iron, sunrise, flame).
- A fast sideways run past carved wheels smears them. Orbit away from the wall and look along the row instead.
- Glowing coals and hot iron clip to flat pink under AgX. Use a dark-to-orange noise at strength under 0.5.
- A raised ring mesh on water reads as stone steps. Use a flat strip whose glow fades to transparent.
- A test script whose output goes through `| grep` shows nothing if it is killed: print to a file.
- Cloth or flame that fills the lens reads as a blank card. Give a sail seams and a coloured band; paint a flame as one soft diya shape, never a wall of fire (people nearby would look burnt).
- A white-out goes grey under the vignette and shows the caption shade as a dark band. `finish_film.py` now warms bright frames, drops the vignette and fades the caption there.
- "Seven horses" must be countable: check that every number in the script can be counted in the picture.
- Finished worker sessions refuse a follow-up message from this session. Archive them and create new ones with the full prompt.
- Background commands stop after 2 hours at most: split long local render queues.
- **Washed-out final (2026-12-26):** `LEMO_COLOR=bt709 mux.sh` squeezes the range a second time when the picture is already limited range (Blender films from `finish_film.py`): blacks become 16, whites 235. Take only the sound from `mux.sh` and encode the picture straight from the `.mov`. Always compare black and white levels of the final MP4 with the graded frame.
- Check every sound hit against the music (50 ms peak per stem). A hit under +3 dB is buried; lift only that moment (`lift` in the Konark `mix.py`).

## Konark film v2 (2026-12-26)
- **Dark patch where dust overlaps:** Cycles draws black after `transparent_max_bounces` (default 8) see-through layers. Set 64 in every film scene. `scripts/tools` has no check for it: count dust cards crossing one pixel (more than 7 is a risk).
- **A burst of big grains reads as "black dots"** against a bright sky. Grains .015 or smaller, thrown low, falling.
- **Solid things turning to sand:** cutting the model at a falling edge looks like draped cloth. Limit the edge to a cone slope (about 34 degrees), use the beach's own sand material on the melted part, and grow a real sand heap under it.
- **"Roar" under a film:** ask what makes it before touching the music. Here it was the `creakw` wood creak (a low resonant buzz) in seven places, not the score.
- **Fleet: at most 8 sessions run at once.** A session whose start was "refused for a limit" often does not start from a later message. Archive it and create it again when a slot is free.
- Never copy files into a folder made of symlinks: the copy writes through to the original.
