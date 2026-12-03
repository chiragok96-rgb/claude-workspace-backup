# CURRENT_STATE.md — project dashboard (update after every delivery or feedback round)
_Last updated: 2026-11-27_

## Prathamashtami (in production, 2026-11-29)
Owner's VO (70.6 s). v1 storyboard (flat-vector figures) rejected. v2 "the scale" in `/home/user/prathamashtami2` (backup `projects/prathamashtami2`):
3D brass tarazu on an Odia geru/chita wall (gifts tip it on "anyaya") → Pipili appliqué bhara procession → night-wall shadows (Aai, boy → man with
the bhara pole) → sunset silhouette walk (sari, slate, kite reeled in, home) → the scale at night (three engraved weights level it, pans become lamps).
Owner said build it; full video render + score (`mix.py`) in progress.

## Latest delivered films (repo ground truth)
| Film | Deliverable | Status |
|---|---|---|
| **Srimandir 3D** | `Srimandir_3D_v3.mp4` + `Srimandir_3D_v3_no_text.mp4` | most recent delivery; v4 realism work in progress (see below) |
| Plot · Right of Way | `Plot_RightOfWay_v2.mp4` | delivered 2026-11-25; open: channel name for end card, patta owner name to confirm |
| Manabasa Gurubara | `Manabasa_Gurubara_final_v7.mp4` | done unless owner sends more notes |
| Aa Ka Ma Bai / Danga | `AaKaMaBai_BoitaBandana_final_v2.mp4` | done |
| Kartika Wind | `KartikaWind_BaliJatra_v3.mp4` | done (3rd most viewed) |
| Bali Jatra VO | `BaliJatra_VO_final_v3.mp4` | done |
| Bali Jatra rap | `bali-jatra-rap_share.mp4` | done (owner adds captions) |

## Srimandir v4 — work in progress
**Goal:** realism improvements only; no new temple geometry.

**Pending fix (owner approved, not yet applied):**
- `flag_small` z: change `z_pole + 6.75` → `z_pole + 8.1` in `build.py` so both flags cluster near the top of the pole with a clear gap above the Nilachakra wheel. `flag_big` stays at `z_pole + 9.7`.
- File: `/home/user/srimandir/build.py` AND `projects/srimandir/build.py` (both must be updated)
- After edit: rebuild `srimandir.blend`, re-render frame 403, send still for owner approval.

**Planned realism improvements (not yet started):**
- Rain-streak weathering in stone material (`mat_stone()` in `geo.py`)
- Brighter sky: increase `Background Strength` from 0.08 → ~0.12 in `world.py`
- Sun energy cap: raise peak from ~4.8 to ~6.0
- Singhadwara lion sculptures at the main gate
- Better flag visibility at distance

**Test stills sent (approved frame quality):**
- `still_test/f_00403.png` — full vimana from sea (t=16.8 s)
- `still_test/f_02025.png` — final aerial (t=84.4 s)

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
