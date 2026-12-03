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
