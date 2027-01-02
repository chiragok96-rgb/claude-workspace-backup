# Workspace instructions (restore into the root of a fresh cloud environment as `~/CLAUDE.md`)

This workspace makes short films entirely in code (Node + three.js + Playwright + Python + ffmpeg),
mainly vertical 9:16 Odia-culture reels (Cuttack Bali Jatra, Jagannath, Radha-Pada, Jadu-Guni, Panchuka, …).

## Standing rules from the owner (always follow)
1. **Never install anything on the owner's local computer.** All work happens in the cloud container.
2. **Captions/subtitles:** clean, posh, aesthetic; never overlap anything. Keep text out of the top 250 px and
   bottom 450 px of a 1080x1920 frame (baselines y <= ~1470). Odia lines are shown **romanised** in a premium sans
   (Inter Tight) with one gold italic (Cormorant) accent word per line. Never use childish/sticker display fonts.
3. **Transitions:** smoothest possible, especially between different styles (the "Panchuka" standard):
   wet-edge washes, push-ins that become the next scene, light flashes that build and decay. No hard pops.
4. **A metaphor for every lyric/voice line.** Content must be classy and viral (colour, motion, meaning, loopable).
5. **Mix styles per line** (neon, low-poly island, glass studio, watercolour, 3D map, paper-cut, sand, ...);
   never one style for a whole film. Pick the style for beauty, not ease. Real things -> 2.5D/3D.
6. **Cheapest model that keeps the best quality.**
7. **References are references only.** Never copy a reference video's characters/art/music/layout.
8. Do not delete or overwrite the owner's existing work. Work in `films/<name>/` (never edit `styles/` or `core/`).
9. Deliver a finished video, not a storyboard, when the owner says so. Be honest about flaws.

## Toolchain facts (verified)
- Opuscar root: `~/lemomo-ai/lemo-opuscar` (pinned commit in MANIFEST.md). Project pages expose `window.render(t)`,
  `window.READY`, `window.DUR`. Stills: `LEMO_ANGLE=swiftshader node core/render/still.mjs films/<film> <t...> --size 1080x1920 --q "p=film"`
  (first arg is the FOLDER holding index.html - a bare `<film>` fails with "no index.html").
  Video: `node core/render/video.mjs <film> --fps 30 --size 1080x1920 --workers 3 --q "p=film" --out x.mp4`
  (30 s per-frame screenshot timeout; reduce parallel workers if it trips; render ranges with `from`/`to` query params).
- System ffmpeg is 6.1 and Opuscar's `setup.sh` will report "missing ffmpeg7+" against it; the bundled static
  build at `~/tools/ffmpeg/bin` is 8.1 - put it on PATH first and the warning is harmless.
- Blender is available as a Python module: `pip install bpy` (Cycles, headless, path-traced 3D). NOT in the
  Opuscar stack - use the `code-motion` skill. Good for rule 5's "real things -> 2.5D/3D".
- Mux/loudness: `sh core/render/mux.sh video.mp4 song.wav out.mp4 30 0` (needs **ffmpeg >= 7**: put `~/tools/ffmpeg/bin` on PATH).
- Gate: `cd ~/.claude/skills/huashu-art-motion && uv run scripts/film_gate.py out.mp4` (fails on blue-violet "AI" palettes,
  long empty frames, no fast action). Share encode: two-pass 9 Mbps H.264, AAC 256k, yuv420p, faststart.
- No image generator is available (no Codex CLI): everything is drawn procedurally. Imagery hosts (EOX, NASA GIBS, ArcGIS)
  are blocked; elevation tiles at s3.amazonaws.com/elevation-tiles-prod work; npm fontsource packages work for fonts.
- ASR for beat/line timing: `scripts/helpers/asrwork/phr.py` (sherpa-onnx Whisper-turbo, language 'hi'); see INSTALL.md.
- Song timing (rap): 115 BPM, bar = 2.09 s, one lyric line per bar.

## Project map
See README.md. Each `projects/<name>` is one finished film or experiment; `opuscar-overlay/films/` holds the
Opuscar-hosted films (bali-rap = latest, bali-toon = rejected cartoon attempt).

## Lessons (do not repeat)
- A single-style film, code-drawn cartoon characters and a rounded sticker font were all rejected.
- Test stills at every line mid-point and every bridge before a full render; scan frame diffs for pops; patch bad ranges
  and splice instead of re-rendering everything.

## PropertyKatha videos
Use the `propertykatha-reel` skill (`skills/propertykatha-reel/SKILL.md` and its `references/`). Its rules replace rules 2 and 5 above for these videos.
- **PropertyKatha is the owner's private, non-commercial project, not a business.** Free plans and non-commercial tools are fine. Never bring up business use, commercial licences or paid plans for it (the owner has said this many times); when it becomes a business, the owner will buy the plan themselves.
- Ask first: **3D or paper-cut?** (if the owner says "you decide", choose and give the reason). One connected world, one camera, no cuts, whole-world circle ending; PropertyKatha and then Follow light up when spoken (no finger). Captions: white and gold letters, nothing behind them.
- **Sound matters most:** voice always on top, a different soft sound for each camera move, music that follows the meaning, few effects (`references/rules-sound.md`).
- **Do not reuse people or houses drawn for a community** (`references/rules-people-and-reuse.md`).
- Script, voice, pictures and sound are made here. **Narration: Cartesia, voice Akash (`propertykatha/voice/cartesia.py`, name `akash`), whole script in one request, one reading only (1 credit a character, 20,000 free a month), no "!" after a short word, then small breaths between sentences with `voice/pauses.py`; English words and numbers in English letters** (owner's choice, 2 January 2027: "this one is really great"; key kept in the cloud environment). The old cloned voice was rejected twice. Order: script → voice → the owner listens and says yes → then the pictures. Never start a long render on a voice the owner has not approved.
- Test everything yourself before sending (`references/checklist.md`); tell the owner exact seconds of anything doubtful.
- Improve quality every time, with less time and fewer tokens: start from the newest film of the same style, write each new lesson into the skill, and push.
- **Never ask the owner the same question twice.** Check these answers first, then act. Settled: the "Sabyasachi M" voice and every narration the owner sent are the owner's own voice (confirmed twice, last on 2 January 2027), and cloning it in Cartesia and Google for PropertyKatha is approved. When the owner settles something new, write it here the same day.
