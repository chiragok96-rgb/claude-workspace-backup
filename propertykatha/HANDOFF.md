# PropertyKatha: start here on a new account

**First message to paste in a new Claude Code session with this repository selected:**

> Read `CLAUDE.md`, `propertykatha/HANDOFF.md` and `skills/propertykatha-reel/SKILL.md` with its references. We are continuing the PropertyKatha page. My next topic is: ...

## Once, on the new account
1. Connect GitHub to the new Claude account and give it this repository.
2. Make a cloud environment. In its network settings allow the hosts listed in `propertykatha/voice/setup.sh` (voice) and also: `api.polyhaven.com`, `dl.polyhaven.org`, `registry.npmjs.org`, `pypi.org`, `files.pythonhosted.org`, `github.com`, `release-assets.githubusercontent.com`, `raw.githubusercontent.com` (pictures and sounds).
3. Other skills: `bash scripts/install-skills.sh`. The PropertyKatha skill loads by itself through `.claude/skills/`.
4. If the work is not on the `main` branch, say in the first message which branch to use.

## Films so far
| Film | Folder | Style | Owner's verdict |
|---|---|---|---|
| The Gate | `film/` | 3D land and map | first video |
| Registry vs Patta | `the-name/` | desk, brass figures | "too great" |
| Ten Years | `ten-years/` | desk | delivered |
| The Gold Thread (SC/ST land) | `gold-thread/` | 3D **and** paper-cut | "this is how I really want", the format |
| The Right Price (compensation) | `right-price/` | paper-cut | liked, soft look |
| The Four Keys | `four-keys/` | realistic 3D | rejected: no realistic Blender look again |
| The Four Ribbons (Section 44) | `four-ribbons/` | bold paper-cut | good, but too much contrast |
| Mother's Sari (Section 15) | `mothers-sari/` | soft paper-cut | soft paper style; sound and people rules began here |
| The Leaning Tree (neighbour's tree, BNSS 152) | `leaning-tree/` | 3D | delivered in full HD |
| The Father's Water (father gives all land to one son) | `fathers-water/` | 3D | older 3D code; script approved ("great"); cloned narration rejected; final version uses the narration the owner sent on 2 January 2027; delivered that day as `PropertyKatha_FathersWater_3D_YourVoice.mp4`, owner then asked for slightly calmer colour; the first try (`..._Clean.mp4`, strength 0.6) was too faded, `..._Balanced.mp4` (strength 0.25) replaces it |
| The Red Footprints (can in-laws put a widow out of the house) | `red-footprints/` | paper-cut, rich but one step calmer | **newest paper code: start the next paper film from here**; narration by Akash (Cartesia), approved 2 January 2027; delivered that day in full HD, 45.9 s, first as `PropertyKatha_RedFootprints_PaperCut_Akash.mp4` (owner: voice low, steps flicker, greens and blues faded), then corrected as `..._Akash_v2.mp4`; render 41 minutes on 4 cores with `--j 4`; script in `red-footprints/VOICE_SCRIPT.txt` |
| The Kite String (brother sold the family land without asking) | `kite-string/` | 3D | **newest 3D code: start the next 3D film from here**; topic, script, voice (Akash), pictures and sound all made here on 2 January 2027 |

Finished MP4 files are not all in this repository (they are large): keep your own copies from the chats. Any film can be rendered again from its folder.

## Next, asked for by the owner on 2 January 2027
1. **Remind the owner before the next voice:** try more spaces and expression inside Cartesia itself (tags are listed in `skills/propertykatha-reel/references/rules-script-and-voice.md`), one short test line first.
2. **Posting to Instagram and YouTube through their APIs:** to be discussed after The Red Footprints is delivered. Checked on 2 January 2027: YouTube Data API allows about 100 uploads a day, scheduling needs the video uploaded as private first, and its pages disagree on whether a new unchecked project can post publicly (test with one private upload). Instagram needs a professional (creator) account; an app used only for one's own account needs no app review; up to 100 posts a day; the video must sit at a public web address while it is posted. Nothing is connected yet, and nothing may be posted without the owner's yes for that video.

## Owner in one paragraph
Not a technical person; wants short, plain answers and honest opinions, not many questions. Wants premium, clean, never cartoonish work, one continuous shot, voice clear above everything, varied soft sounds, and every video better than the last with little time and few tokens. Give a real time estimate, send the full HD file, and say what is still not perfect.

## The project
- **PropertyKatha** is Chirag's premium, classic Instagram page about Odisha property and real estate. It is not a religious page.
- **Logo:** a brown Odisha map with a white house and a gold door, on cream.
  - Original: `inputs/propertykatha_dp.jpg`
  - Circular cutout: `deliverables/propertykatha_logo.png`
  - Use it only if it looks perfect. Otherwise leave it out, because Chirag can add his own.
- **Video 1, "The Gate"** (delivered 2026-11-25). Topic: before you pay an advance, check the road's plot number on the Bhulekh map and read its patta. If a person's name is on it, get the Right of Way on registered paper.
  - `deliverables/PropertyKatha_TheGate_v1.mp4`: full mix
  - `deliverables/PropertyKatha_TheGate_v1_NoMusic.mp4`: voice and sound effects. **Chirag chose this version.**
  - `deliverables/PropertyKatha_TheGate_v1_VoiceOnly.mp4`: voice only
  - `deliverables/PropertyKatha_TheGate_cover.jpg`: cover image
  - `docs/the-gate-storyboard.html`: storyboard
  - `docs/vo-timing.md`: phrase timings measured from the voiceover
  - `inputs/plot1.mp3`: Odia voiceover

## Chirag's standing preferences
- Premium, classic, clean, posh look. Never cartoonish or sticker-like.
- The first 10 seconds must be a strong hook.
- Everything moves naturally:
  - wind in palms and grass, waves across fields, birds, dust in the light
  - papers that slide, curl and settle
- No still images with zoom in and out (no Ken Burns), and nothing stagnant.
- One continuous camera is preferred. Changes happen through the camera, never through hard cuts.
- Slow, subtle camera motion.
- No frame pops: scan the diffs between consecutive frames. One deliberate hit is fine, such as the gate clang.
- Subtitles:
  - key words only
  - each one an Odia hero word (Noto Serif Oriya) with a small gold English label (Inter Tight caps)
  - Cormorant italic for the one accent term
  - numbers in a lining serif (Noto Serif latin), not Cormorant's old-style figures
- All text stays inside its frame or paper, with nothing clipped or overflowing. Keep text out of the top 250 px and bottom 450 px of a 1080×1920 frame.
- Audio: −14 LUFS integrated with true peak at or below −1.5 dB. Keep the music about 10–14 LU under the voice and ducked. Chirag may ask for no music.
- Show a storyboard first only when he asks for one. Once he approves, deliver the finished video.
- Ask before pushing anything to GitHub.

## Where this differs from the repo's CLAUDE.md (which was written for the music reels)
- CLAUDE.md rule 2 says to romanise Odia. For PropertyKatha, use Odia script for the key words, with a small English label under each.
- CLAUDE.md rule 5 says to mix styles on every line. For PropertyKatha, keep one house look across the videos so the brand is recognisable, and change the medium inside that one look (land → map → documents).

## The house look (keep it the same in later videos)
- **Land:** a 3D golden-hour scale model of laterite land. Palms, paddy with bunds, a laterite wall and an iron gate. Warm haze, soft shadows.
- **Map:** the land flattens into a cream cadastral map, styled like Bhulekh but never a copy of the government site.
- **Documents:** cream papers on a lamp-lit table, with fake soft shadows, paper curl, a brass magnifier (real 2D magnification) and a wooden stamp.
- **Palette:** ivory, laterite red, palm green, gold, deep brown (the logo's brown).
- **End card:** logo, PropertyKatha in dark brown Cormorant, and a brown Follow pill, on a soft cream glow.

## Toolchain
- **three.js 0.160** in headless Chromium (Playwright, SwiftShader WebGL). Each page exposes `window.render(t)`.
- **Custom shaders:** sky and clouds, wind sway, paddy waves, paper curl.
- **Canvas 2D:** subtitles, map, documents, magnifier, stamp, grain, vignette.
- **Python (NumPy + SciPy):** `score.py` synthesises the piano, strings and sound effects. `score_split.py` with `NOMUSIC=1` writes the sound effects without the music.
- **FFmpeg 6.1:** ducks the music under the voice (sidechain), sets loudness, encodes H.264 at 9 Mbps with AAC 256k and faststart.
- Speech-to-text works from the k2-fsa GitHub release (`tools/asr.py` in each newer film).

## How to re-render (from `propertykatha/film/`)
```bash
npm ci                                   # three + @fontsource fonts
python3 -m http.server 8123 &            # fonts need http, not file://
mkdir -p stills frames
node still.js 0.5 6.6 24.9 35.6          # test stills -> stills/
for w in 0 1 2; do node render.js $w 3 & done; wait   # 1,667 frames, about 25 min on 4 cores
python3 popscan.py                       # frame-pop and loop check
pip install numpy scipy && python3 score.py && bash mix.sh 4      # writes mix.wav at -14 LUFS
ffmpeg -framerate 30 -i frames/f_%05d.jpg -i mix.wav -c:v libx264 -preset slow -b:v 9M -pix_fmt yuv420p \
  -c:a aac -b:a 256k -shortest -movflags +faststart out.mp4
```
To patch only some frames, run `node render.js 0 1 218,219,220` and then re-encode.

## Timeline of video 1 (seconds)
| Time (s) | What happens |
|---|---|
| 0–2.7 | Price counts up to ₹20,00,000 |
| 3.6–4.9 | Time-lapse |
| 6.45 | Gate clang |
| 7.5–10.5 | Board on the gate: "ଏ ରାସ୍ତା ମୋ ଜମି" |
| 11 | "He wasn't wrong." |
| 13–16.8 | Survey lines over the land |
| 17–19 | Land flattens into the map |
| 19.4–21.4 | Gold road trace, plot 412 |
| 22–23.7 | Patta lifts off the map |
| 23.6–28.6 | Safe case |
| 28.8–32.4 | Caution case |
| 32.3–37.7 | Sale Deed and magnifier on "Right of Way" |
| 37.8–42.5 | Registered stamp paper and seal; "ମୁହଁ କଥା" turns to dust |
| 42.5–48.2 | Back to the land, gate opens |
| 48.4–55.56 | Share line and end card; loops back to frame 0 |
