---
name: voxel-lyric-film
description: Make a vertical 9:16 lyric music video from a song in a premium block-world (voxel, Minecraft-like) 3D look, entirely in code - block people, block lyrics that build word by word on the singing, one continuous flying camera through a new world per line. Use when the owner sends a song or lyrics and asks for the "Minecraft style", block or voxel music video, romantic lyric film, or "like those reference videos".
---
# Voxel lyric film

**Start with `BLOCK-WORLD-GUIDE.md` in this folder.** It is the newest summary of the method, the owner's rules and all finished films, and wins over anything below.

## READ FIRST: kit2 and the owner's latest rules (newest, outrank all below)
The owner said the Hrudaya film had many mistakes and wants the reference level **in one go, without iteration rounds**.
1. Read `REFERENCE-STUDY.md` fully before planning. It lists every hidden joint, word placement, light and rhythm figure.
2. **Start from `kit2/`**: `mkdir projects/<name> && cp -rL` everything except `node_modules`, then `npm i`. (`kit2/demo.js` is a tested example of three sets joined as one shot. Do not reuse its scenes.) `kit/` and the older projects are superseded.
3. **Words on screen are in English letters** (romanised Odia, e.g. MANA MORA), Inter Tight 800 cubes, `rows` 18-22. No Odia script and no second caption line unless asked. This replaces "Song's own script only".
4. **"One shot" is a feeling, not a rule.** Use separate sets (`takes`) and hide every swap inside an object: match colour, direction and speed; cover the lens 3-5 frames; never pure white (owner reads it as a flash).
5. Every word sits on, hangs from, stands in or is written into something. Never two consecutive words in the same place. One accent colour.
6. People 45-60% of frame height, always acting: `blend(poseA,poseB,u)` between poses; faces `open smile happy shy sad shut shout lookL lookR wink`.
7. Self-check before the owner sees anything (all must pass):
   - contact sheet every 8 frames; every joint frame by frame (12 in a row); stills at `--k 1` for each word
   - no word cut by the frame or a head; readable in under half a second; each word visible at least .6 s nearly still
   - `tools/scan.py`: mean 7-12, fast 20-35%, still under 10%, no blank run over 4 frames
   - brightness: 95th percentile at least 160; faces are never darker than their background
   - cover the text, mute the sound: can the word be guessed?
   - text between 250 px and 1470 px
8. kit2 tools: `word(..,{grad,vary,paint:1,exit:'burst|fall|rise|wind|sink|zip'})`, `userData.tip(T)` (where a pencil point should be while it builds), `hang(word,h)`, `lamp(x,y,z)`, `pix(rows,palette)`, `lake()`. Draft at `--k .5 --j 4` renders about 4 frames a second. Always render into a NEW folder name (shoot.mjs skips existing frames).

Analysed from four reference reels (35-80 s, 720x1280, 30 fps, Hindi love songs). References teach the grammar only: **never reuse their scenes** (sunset stone gate, blue house and letters, flower birdcage, veena tunnel and book, two-colour whirl) or their characters and costumes.

## Owner's review of Megha Kadamba: read before planning (these outrank everything below)
The film looked good but the owner found it messy: the pictures sat *next to* the lyric instead of *being* it. Rules for every new film:
- **Every important word gets its own visible event**, starting when that word is sung and staying at least about .6 s with the camera nearly still. Test: cover the text and mute the sound; can you still guess the word? If not, change the picture. Show the verb or the feeling, not a place that goes with it (restless = he cannot keep still; "I don't know" = visible confusion; mind racing = show the *mind*, not only speed; fate joined = show *fate*, not only a garland).
- **No travelling decoration.** An object may lead the camera only if the lyric gives it a reason to move (e.g. his voice leaves when he asks and returns as the echo).
- **Check the literal meaning and the cultural detail** (alta = red footprints and the act of painting the feet; srungara = adorning: sindoor, bindi, bangles, alta). Ask the owner when unsure.
- Camera moves belong *between* words. If the lyric is short, one place with one clear idea beats many places.
- The storyboard states, per word: word, meaning, what is seen.
- **Never build giant realistic faces or hands out of blocks** (rejected: "pathetic"). Emotion comes from the small couple, close to the lens. The owner wants a cute, fair, big-eyed girl and a handsome **clean-shaven** guy (the beard was rejected): `projects/hrudaya-shunyata/people.js` (`toy(HER)`, `toy(HIM)`, same API as `person`).
- **Not strictly word by word.** 1-4 words per picture, by phrase. One strong metaphor carried through the film beats a new gag per word. Pretty, light and tender beats dark and heavy.
- **English line (optional):** tiny, light, lower-case italic (Cormorant Garamond) just below the Odia; no stroke, shadow or box; hide it while the picture behind is busy. Nothing (rope, crack, ring, shadow) may cross either line.
- **A real place, not a coloured void.** An all-pink room with floating captions was rejected. Build one specific, lived-in place full of props, lit by warm practical lamps against navy or teal night, with few strong accents (red, marigold).
- **Words belong to the set**: built out of a wall, a board, the sky above a roof; cream letters with one gold or red accent word. Keep the wall behind them calm.
- **Never put every word in the same top-centre spot.** Change place, height and size each line: standing on rooftops, afloat on the water, on the rim of the well above a crowd of lamps, small row + big row, one word above each person and the verb between them, beside a reflection. Use real thickness (`depth` 9-15), a slight camera yaw and a dark cast copy on the wall (`ON` in `film.js`) so the letters look built, not pasted.
- **Let a word act**: it dies with the lamps, turns from cream to red when the knife appears, echoes smaller below itself.
- Odia marks below the letter (ୁ ୃ ୍) must never be cut by water, floor or a head: ତୁମେ half sunk reads ତମେ.
- **One central prop whose change is the metaphor** (lamps die = emptiness, his voice relights them = asking).
- Mirror shots: keep word, face and reflected face between 13% and 77% of the frame height; put words on layer 1 so the water does not reflect them.
- `projects/hrudaya-shunyata/` is the worked example, finished film in `out/` (heart-shaped stepwell at night): shadows that hide what the people do not (canvas shadow plane), a reflection that shows someone else (`water.js`, layer 2), a person dissolving into petals, a typographic echo, a loop from the sky back to the sky. The English line is built into the film: `cap()` in `film.js`, one screen size, hung under its word, on layer 1 so the water never mirrors it. Betrayal scene: smiling people give flowers, the flowers touch, and in the wall shadow the same hands point knives at each other: the exact opposite of what happens in front. Pure black shadow, no red glow, knives in the clear gap between the shadow heads (owner's choice; rejected: knives above the heads, red knives).

## What makes the format work
1. **One flight, no cuts.** Hold (slow drift) 1-2.5 s while a word is read, then a whip of .25-.5 s to the next place. About a quarter to a third of frames are fast with heavy motion blur; under 6% are still.
2. **Worlds join by passing through something**: a doorway, a flame, a flower, an eye, a turning page, petals that fill the lens. The world changes only while that object fills the frame. Match colour and direction on both sides. **Never use a flash: the owner read even a 3-frame one as a transition and rejected it, above all in the opening.** Best of all, build one real, connected valley with every place laid out along the flight path, and let one object (a flower, a boat) lead the camera from place to place so nothing is ever swapped. Worked example: `projects/megha-kadamba-voxel/film.js` (also has a time-varying sky/light track and a mirror lake in `water.js`). Send an image storyboard and get approval before any video render.
3. **The words are objects in the world.** Chunky extruded letters in the song's own script, built left to right from tiny cubes exactly when sung (about .3 s), standing on or above the scene, casting shadows. They leave with meaning: burst, fall, petals, wind. 1-4 words at a time, upper-middle of the frame, never over a face. One strong colour for the emotional word.
4. **One picture per phrase, literal and surprising.** The lyric becomes a physical event (a house assembles from flying bricks as "build a house" is sung).
5. **The same couple in every world**, instantly recognisable by two fixed outfits and one flying cloth. Small tender acting: turning, reaching, shy look, blink.
6. **One recurring object** carries the story and returns in the last shot. The last picture returns to the first place, changed, so it loops.
7. **Look:** coloured blocks with small tone variation, low warm sun with long shadows, haze, soft contact shading, gentle bloom, creamy contrast. A clear palette per world, light changing dusk -> night -> day with the song.

## Start here: the approved standard
`projects/megha-kadamba-voxel/` is the owner-approved film and has a newer engine than `kit/`. For a new film copy that folder (not `out/`, `storyboard/`), run `npm i`, keep `vox.js`, `water.js`, `tools/`, and write a new `film.js` with new places, story and lead object. Do not reuse its scenes.
- **Word times: `tools/vocal.py` then `tools/align.py`** (links inside). Exact to about .05 s; guessing from onsets was wrong by up to .7 s. Use this instead of Whisper.
- **`warp`** (world time <-> song second) re-times the whole flight to the singing without touching the scenes; lyrics are written in real seconds.
- **Actors never jump.** One track per person `[time,x,y,z,heading]` plus blended poses (`SHE`, `HE`, `pose`). They leap, run and hop between places. Check every hand-over with `trans.sh` (stills .05 s apart).
- **Letters have a dark edge** (`edge`), so they read on any background. In fast runs lock words to the runners or to the camera, 3-4 units from the lens.
- **Song's own script only in the picture.** A burned-in romanised line lands on faces; give `captions.py` (.srt) instead.
- Order: storyboard images -> owner approves -> video. Full render about 2 s a frame on 4 cores (30 s film = about 30 min).

## Workflow
Never edit `kit/`. New film: `cp -r kit <repo>/projects/<name>`, `npm i` there, write `film.js` (`demo.js` is the worked example).
1. **Song.** `python3 tools/beats.py song.mp3 beats.json` (tempo, beats, hits, loudness). Default length 35-60 s: propose the best section if the song is longer.
2. **Word times.** Whisper model: github k2-fsa/sherpa-onnx release `asr-models/sherpa-onnx-whisper-turbo.tar.bz2` (560 MB), then `tools/asr.py`. ASR text of singing is unreliable: the owner's lyrics are the truth, ASR only locates phrases. Place each word on a measured onset in the vocal, then check by overlaying words on the audio.
3. **Map** `line | word times | literal event | world and palette | camera | how we pass into the next world`. Whips land on beats or strong hits. Check the story reads with the sound off.
4. **Build** one take per world: `{from,to,sky,fog,sun,ambient,look,keys,build(scene)=>up(t)}`.
5. **Stills** at every word and join: `node shoot.mjs --k .4 --o T 1.2 3.4 ...`; view faces and text at `--k 1`.
6. **Draft** at `--film --k .5`, `python3 tools/scan.py F`, look at every join frame by frame.
7. **Final** `node shoot.mjs --film --k 1 --j 4 --o F` (background; resumes), then `sh finish.sh F song.mp3 out.mp4`.

## Engine (`vox.js`)
`Bag` static boxes · `swarm` moving boxes (water, petals, lights, bricks that assemble) · `line([['word',time],...],{size,color,lit,out,exit,maxW})` · `person({...outfit})` with `userData.pose(t,{walk,armL,armR,headY,sit,kneel,wind,sing})` · camera keys `{t,p,l,fov,roll}` (velocity-continuous; two close keys = whip; end both sides of a join moving) · motion blur, contact shading, bloom and grade are automatic. Everything is a pure function of t; use `rng`, never Math.random.

## Limits and lessons
- Horizontal view is narrow: at 6.5 units away and fov 46, text wider than 2.9 units leaves the frame (`maxW`). Leave more room if the camera slides sideways.
- Odia needs `rows` 32 or more, or the letter counters close up.
- Bright whites go dull unless `lit` is .35 or more in daylight, .8 at night. A flame colour above about 2.3 turns white.
- Text on white clouds or pale sky is weak: put a darker mass behind it or use a deep colour.
- A person carrying something: parent it to `userData.hand`, do not animate it separately.
- Text stays out of the top 250 px and bottom 450 px.
- Workspace rule on romanised captions: the references use the song's own script, so that is the default here; ask once if unsure.
- The workspace rule "mix styles per line" becomes "new world and palette per line" here: the material stays blocks.
