---
name: propertykatha-reel
description: Make a PropertyKatha reel (Odia property, land and legal explainer, vertical 1080x1920) from a voiceover and script as one connected world - a single camera journey with no cuts, ending on a wide shot where every scene is seen together on one island, then the Follow card. Always asks first which of the two approved styles to use, 3D or paper-cut. Use for any PropertyKatha, plot, patta, registry, mutation, Bhulekh, SC/ST land or property video, or when asked for "the Gold Thread style", "the connected world style", "one shot no cut", "the 3D one" or "the paper cut one".
---
# PropertyKatha reel: one connected world, two styles

Approved reference: **"The Gold Thread"** (55 s, made in both styles). The owner said: *"everything was really connected. This is how I really want."* This folder holds the complete working engine, so it works in any account.

**New here (another account, a new month)?** Read this file, then `references/`:
- `rules-sound.md` music and transition sounds (**most important to the owner**)
- `rules-people-and-reuse.md` who and what may be reused from old films, and dignity rules
- `rules-script-and-voice.md` writing the script and making the narration (Cartesia, Akash)
- `checklist.md` to go through before sending anything

**PropertyKatha is a private, non-commercial project:** free plans are fine; never bring up business use or paid plans.
**Narration: Cartesia voice Akash** (owner's choice, 2 January 2027: "this voiceover is really great"). Details in `references/rules-script-and-voice.md`. Make one full reading, send it alone, wait for a yes, then render. If the owner sends their own recording, use that instead.

**Everything else can be made here:** topic → script (owner approves) → voice (Akash, owner listens) → pictures → sound → full HD. The owner should only have to say the topic and approve the script. Reply in short, plain English.

## Step 1: ask which style (every time, before any work)
If the owner has not already named one, ask, and show `references/style-3d.jpg` and `references/style-paper.jpg`:
> Which style for this video: **3D** or **paper-cut**? (Or both.)

- **3D** (`--f 3d`): a sculpted, realistic miniature world. Real grass, trees, red earth cliffs, people with natural proportions and calm faces. Best for trust and serious legal topics. Recommend it when they are unsure.
- **Paper-cut** (`--f paper`): layered handmade paper theatre. Scalloped arch, sunburst, puppets with jointed limbs, visible paper grain and soft shadows. Best for festive, cultural or gentle storytelling.

**Only these two.** A third look, photo-realistic Blender people with faces kept out of frame ("The Four Keys", first version), was rejected by the owner. "3D" always means the Gold Thread look with this engine, even when the owner asks for more realism.

**Owner's latest direction (after "The Four Ribbons", the bold paper-cut):**
- The bold look (deep teal and dark red, strong contrast, heavy colours) was accepted but not preferred. **Paper-cut default = the softer earlier look** (Gold Thread / Right Price: ivory and warm gold light, gentle contrast). A little of the bold look may be mixed in, for example at the warning moment.
- Keep from Four Ribbons: large dark ink on papers, larger captions (no plate), details between places so no stretch is empty, `tools/` checks. Text must stay easy to read in the softer light.
- Vary in moderation and learn from what performs; do not lock into one recipe.
- For "Mother's Sari" the owner let Claude choose and got soft paper-cut (family story). If they say "you decide": **paper-cut for family, inheritance, culture; 3D for fraud, documents, office steps**, and tell them why.
- **Latest paper-cut code and look: `propertykatha/mothers-sari/`** (daylight cream, sage hills, laterite and gold, dark ink captions; dark red only at the warning word). 3D: `kit/`.

- **Newest 3D code and look: `propertykatha/kite-string/`** (January 2027, "my brother sold our land without asking"): open teal sky, people about 1.6 units tall, low hills, trees with a few golden ones, flowers, one flying object that leads the camera. Notes under "Start here for the next 3D film".
- **Earlier 3D code and look: `propertykatha/fathers-water/`** (January 2027; topic and script also made by Claude when the owner said "from scratch, you decide"; the voice is the owner's). New there: `water.js` (streams, falls, sluice gates, fields that turn green or crack dry, stepped tank), anchors tied to single spoken words (`audio/words.json` + `retime.py`), crisp focus (aperture .022). For the next 3D film invent a **new linking object and new people**; do not reuse the water story.

- **Colour: rich, one small step below the strong films (owner's rule, corrected 2 January 2027).** The owner first said Leaning Tree and Father's Water were a bit too vibrant. The first answer (pale sage, pastel trees, `clean_grade.py` 0.6) was then called **"very faded"**. Right level: "from the previous one, just a bit less, not much".
  - measure, do not guess: `python3 tools/colour.py "FRAMES/*.jpg"`. Good: chroma about **.09**, darks (p4) **.30-.36**, contrast (sd) **.135-.15**. Faded and rejected: .072 / .41 / .126. Too strong: .095 / .156.
  - sky from warm gold at the horizon to a clear **teal** at the top; warm key light about 4, low sky light (`dome` .8, `ei` .38); greens with body; deep browns and reds kept;
  - **fewer small things**: no flower rims, patterned boards or sparkle; empty space round the subject. That is what "clean" means, not pale colour;
  - numbers: `D` and `PP` in `route.js` of `red-footprints/`. An older strong film is calmed without rendering again: `python3 skills/propertykatha-reel/clean_grade.py look.cube 0.25`, then ffmpeg `lut3d=look.cube:interp=tetrahedral` while encoding, sound copied.
  - send one full-size picture of the look before the long render.
- **Latest paper-cut code and look: `propertykatha/red-footprints/`** (January 2027; clean sheets, one town house whose door opens and shuts, `props.js` holds people, house and things, timing by spoken words). `mothers-sari/` is the older, fuller paper look.

Both share the story, voice, captions, camera idea and ending. Only the material (and the score arrangement) changes. Ask nothing else unless blocked. Make a storyboard only if asked.

## Step 2: the rules that make it this format (never drop these)
1. **One world.** Every scene is a real place standing on the same round island (`route.js`). Nothing is a separate shot.
2. **One camera, one take.** It travels round the island once. No cuts, fades, wipes, swaps, cloud covers or melts between scenes. The next place is already standing there when the camera arrives.
3. **One thread through everything.** A single object links all the places and carries the meaning (Gold Thread: a golden rope that holds the home, ties the documents, and becomes the bow on Follow). **Invent a new linking object and new metaphors for each script**; do not reuse the gold thread story.
4. **The ending is the main thing.** Near the end the camera rises and shows the **whole island in one circle, every place from the film visible together**, then comes down to the opening place, now resolved (worried family → safe family), with logo, PropertyKatha and the Follow button. Hold to the last frame. It ends on the CTA; no loop.
5. **Opening:** a finished picture on frame one, question caption already up, **main person in sharp focus**. Someone does one clear thing (raises an offer, takes one step), and the warning word makes them stop and draw back. Something must happen in the first 3 s.
6. **One visual metaphor per spoken phrase**, and motion in every frame (wind, breathing, blinking, dust, drifting camera).
7. **Premium, authentic, never cartoonish.** Ivory, laterite red, leaf green, gold, deep brown. No blue-violet, emoji or sticker fonts. Odisha details must be real. Show Adivasi and SC/ST people with dignity.
8. **Captions:** 2-4 Odia key words, one accent word in gold or red, small spaced English line below. Out of the top 250 px and bottom 450 px. Nothing may cross them. **Owner's fixed rule: nothing behind the words** (no glow, plate, dark or white patch), and **one look in the whole film**: white letters with one gold accent, slight 3D depth, a tight drop shadow. Make them readable with a deep sky and by keeping trees and buildings below them, never with a patch.
9. **Sound:** follow `references/rules-sound.md`: the voice always on top, a different sound for each camera move, music that follows the meaning, few effects, -14 LUFS, peak <= -1.5 dB.
10. **Follow card (owner's fixed rule):** no hand or finger. The logo disc pops up, then the raised letters of PropertyKatha stand up one by one **with no box behind them**, on clear sky. When the voice says "Property Katha" the letters turn to gold one after another; when it says "Follow" the button swells, brightens and a gold cord is drawn round it. Each has its own soft sound. Code: scene `end` in `propertykatha/leaning-tree/one3d.js`.
11. **People and houses:** follow `references/rules-people-and-reuse.md`.

For PropertyKatha these replace any general workspace rule about romanised captions or mixing many styles.

## Step 3: workflow
Work in the cloud, never on the owner's computer. Never edit `kit/` or an older film; always start a new folder.
1. **Set up:** `sh skills/propertykatha-reel/new_film.sh paper|3d propertykatha/<new-name>` copies the newest approved code of that style and installs everything. (Or by hand: `sh setup.sh <new film folder> --asr`) (about 1 min; fetches fonts, three.js, Poly Haven textures, recorded instruments and foley, speech model). Needs Node, Python, ffmpeg, Chromium with Playwright, and network access to npm, PyPI, github.com, api.polyhaven.com and dl.polyhaven.org. The folder starts as a full copy of The Gold Thread, which renders as is: use it as the worked example and replace its content.
2. **Time the voice:** put it at `audio/vo.mp3`. `ffmpeg -i audio/vo.mp3 -af silencedetect=n=-34dB:d=0.12 -f null -` for phrase edges, `python3 tools/asr.py audio/vo.mp3 ~/pk-sounds/sherpa-onnx-whisper-turbo 0-2.6 2.7-3.9 ...` for words. Tell the owner about lines spoken but not in the script, or the reverse.
3. **Fact-check** legal claims by web search. List what could not be confirmed. Names, plots and papers are samples marked as such; never copy a government form.
4. **Plan in a table:** time, phrase, place on the island, metaphor, action, caption, sound. Pick the linking object and the resolved ending first.
5. **Set the numbers** (see "Where the timing lives").
6. **Build the scenes** in `one3d.js` or `onepaper.js`, one `S(name, end, {keys, build, up})` each. `build(o)` returns the models, `up(o)` returns `(t,E)=>...` which poses them at time t. Everything is a pure function of t.
7. **Test stills:** `node shoot.mjs --f 3d --k .3 --s 3 --j 4 --o T 0 1.2 2.7 ...` then `python3 tools/tc.py T sheet.png 8`. Look at every phrase middle and every journey between places. **Then look at the opening and every face, hand and stamp at full size** (`--k 1`, cropped); small sheets hide blur and floating objects.
8. **Sound:** read `references/rules-sound.md`, then rewrite the sections, `JOURNEY` (one sound per camera move),, chords and cue times in `score.py`, then `python3 score.py film && python3 mix.py film -8 -8.5 && python3 tools/check_mix.py` (older films use `3d` or `paper` as the name).
9. **Final:** `node shoot.mjs --film --f 3d --s 6 --k 1 --r .75 --j 3 --an 4 --o F` in the background. On 4 cores the older films took about 9 s per frame (4-5 hours for 55 s); with the faster `one.js` of `leaning-tree/` (each sub-frame refreshes only one of the two shadow maps, light forest sections) it starts at about 1.5 s per frame, so about 1-2 hours for 90 s. Measure the first 60 frames before quoting a time; it resumes and skips finished frames. Give the owner an honest time from the first 50 frames. Never edit the film's files while it renders: pages reload and pick up the change.
10. **Check:** `python3 tools/scan.py F` for jumps, `python3 tools/sheet.py F sheet.jpg 0 <dur> .8 18` for the whole film.
11. **Encode:** `sh finish.sh F 3d <Name>` → `out/<Name>.mp4`. Send it, say honestly what is still imperfect, commit the source (not assets, frames, wavs or videos).
To patch: move only the changed frames to a backup folder and run step 9 again. Give every new version a new name.

## Where the timing lives (change all of these for a new voice)
| File | What |
|---|---|
| `film.json` | `dur` length in seconds; `mute` stretches of the voice to silence; `wide` start and end of the whole-island shot |
| `route.js` `BASE` | each place: `i` scene, `a` degrees round the island, `k` arrival and leaving time of the camera, `v` when it exists, `y`/`z` offset, `tilt` for big papers; `PAPER` = paper-only changes |
| `route.js` `TL` | light through the day (`day`, `red`, `eve`) |
| `route.js` `height` | the land, including the gorges at 184, 337 and 11 degrees under the bridge scenes; move or remove them with the places |
| `route.js` `route()` | camera keys, including the climb to the wide shot and the return (written as fixed times near 50 s) |
| `one3d.js` / `onepaper.js` | scenes, `SLAMS` (camera shake at hits), `CAPS` (caption times), `END` (end card) |
| `panels.js`, `paper.js` | caption words (`cap:['Odia *accent*','ENGLISH']`) and phrase times; also older models the scenes reuse |
| `score.py` | `SEG` sections (start, end, beats), chords, melody, every sound cue |

## Reusable parts
`cast.js` people: walk, side-step, reach, nod, worry, clothes, skin tones · `puppets.js` paper people · `acts.js` animation helpers (`walk`, `reach`, `kf`, `ss`, `drawTube`, `imp`) · `real.js` trees, grass, clouds, houses · `papers.js` permission letter, patta, tahasil page, stamps, seals · `world.js` Odisha relief map · `cut.js` paper sheets, thread, rings · `kit.js` magnifier, pen, coins, stamp, brass scales.

## Mistakes already made (do not repeat)
- The same whoosh at every transition, and thumps as loud as the voice (now measured by `check_mix.py`).
- A tribal family drawn like characters from other scenes, with the darkest skin and a temple-topped house.
- A sister's hand over her mother's face in the photo; a swinging cradle crossing a caption; coins that looked like wood.
- A legal line spoken wrongly because the recording skipped two words: always compare the recording with the script.
- Running the voice model and four picture workers together: out of memory. One heavy job at a time.
- A stopped render was still running beside the new one: slow, and it mixed old pictures into the new film. After stopping, confirm it is gone (`ps`), delete frames made before the last edit, and look at a few frames of every stretch before encoding.
- **Blurred main person in the opening** (focus was on the house). Focus on the person, aperture about .03.
- **Cartoonish walking.** No creeping, sliding, sudden turns or back-and-forth. Best is standing, then one real step with the foot lifting and landing. Tie leg phase to distance moved.
- **Floating:** dancers' feet and objects in hands. Attach props to the hand, feet to the ground height.
- **Stamp:** its size must equal its printed mark, it must land exactly there, and the print appears only on landing. Do not enlarge it.
- Papers popping out: make them rise slowly from a real place.
- Transitions between separate scenes: the owner rejected these twice. Only one connected world.
- Captions unreadable over trees, or crossed by buildings when the camera moves.
- Camera too quick between far places: put neighbours in the story next to each other on the island.
- Do not leave a paused render running beside tests; the machine runs out of memory.
- When asked for both styles, deliver both, and say which is finished and which is not.

## Older look
The earlier desk style ("Registry vs Patta", one take over a wooden desk with brass figures) is in `references/desk-style.md`. Use it only if the owner asks for it by name; it needs the `propertykatha/the-name/` folder from the repo.

## Start here for the next 3D film
**`propertykatha/kite-string/`** (45.8 s, January 2027) is the one `new_film.sh 3d` copies. Everything was made here, voice Akash. What is new and worth keeping:
- **Timing by spoken words, by name.** `audio/words.json` holds `{"3":{"year":12.72,...}}`; the scenes, captions, light and `score.py` all use `X(line,'word')`. A new reading of the same script needs only `lines.json`, `words.json` and `python3 retime.py`.
- **The linking object flies and leads the camera** (`kite.js`, flight table `FLY` in `route.js`). Between two places it is just ahead of the lens, so a move is never empty. Set its half-way time from the camera's half-way time (the middle of the two camera stops); if it is earlier, it flies out of the picture and the move goes empty.
- A cloth tail or ribbon is computed from where its owner was a moment ago (`drag`), so it always trails correctly. Strings are tied by the scenes: push `{p,g,u}` into `KT.str` only while that scene speaks, or far places tie themselves to it in the whole-island shot.
- **Hands on things:** `grab(person,hand,point,u)` with `ik:1`. Keep `lean` under about .35: a deeper bow tears the shirt at the shoulder. To show heavy work, let the person pull a rope and lean back.
- **Bigger people and calmer land** look far more expensive than small people in a full landscape: 1.6 units tall, camera 9.5-11 away, hills under 2 units, trees low behind the place.
- **Nothing tall behind the words:** beams, hammers, kites and roofs stay below 490 px at 1920 (about 2.9 units at z -0.3 with this camera).
- **Whole island:** one large picture made of flowers in the middle (it rises and sinks at the start and end of the shot, `FK.position.y`), a layered rock under side (`UN`), soft painted clouds on flat cards (`CL`; balls of cloud looked like foam), and many copies of the linking object going up on "Share".
- Legs of a paper stand must be shorter than the paper, or their tips show through the sheet.
- `grp()` now accepts nested lists; `THREE.Group.add([a,b])` still fails silently, so always spread.
- Light levels for 3D (presets `P3` in `route.js`): key 4.6, `ei` .30, `dome` .76, saturation 1.12 give chroma about .09.

Older notes (`fathers-water/`, 59.9 s, January 2027): topic, script, pictures and sound were made here; the delivered version uses the owner's own narration. Swapping that narration in took about 2 hours (30 min timing and sound, 85 min HD render, 10 min checks and encode), so get the voice before the first render. New compared with `leaning-tree/`:
- **Every action sits on a spoken word.** `voice.py` joins the chosen takes (`audio/picks.json`) → `voice/words.py script.json vo.mp3 lines.json` prints the second of every word → write those seconds into `audio/words.json` against the fractions used in the scenes → `retime.py` writes `film.json`. Scenes, captions, lights and sound all follow.
- **Streams as the connected thread** (`water.js`): the same stream passes under the camera in every move, so a journey is never empty.
- A still talking scene needs something being made while the voice speaks (the ribbon ties itself round the land, then comes undone on the word that cancels it).
- Look for these on the draft sheet: a dust puff that reads as a ball (leave it out), a roof under the small English line (make the building 10% smaller and raise the look-at), a caption still up when the camera lifts or dives (end it .3 s before the move), small signs whose English line touches the border, one frame that suddenly gets darker (count lamps smoothly, not one by one).
- A long question and its answer in one take come out flat: make each sentence its own take, then join.
- Sharper pictures: aperture .022 near people.
- **Swapping in the owner's narration for a finished film:** the pictures must be rendered again (their lines ran up to 4 s later). Steps: copy it to `audio/vo.mp3`, write `audio/lines.json` from the pauses, get word times with `voice/words.py`, refill `audio/words.json`, `retime.py`, about 30 test stills, render, then `score.py` and `mix.py` again. The scene code stays the same. Where the speaker leaves a shorter pause than before, give that camera move a little more time (arrive .66 s into the line instead of .48).
- Keep the film under 60 s when the voice allows it (the end card needs 1.7 s after the last word).
- Real render time of this film: 1703 frames in 85 minutes (3 s a frame; the first 60 frames looked like 2 s). Quote 90 minutes for a 57 s film, not 55.
- `shoot.mjs --film` ignores the times given after it and starts the whole film; for a few full-size test pictures leave `--film` out.

**Next paper-cut film** (from `red-footprints/`, January 2027):
- Pictures and sound can be built **before** the voice: `film.json` holds planned line times, everything uses `T(line, fraction)`. When the voice comes: `audio/vo.mp3`, `audio/lines.json`, `audio/words.json`, `python3 retime.py`, about 25 stills, HD render, `score.py`, `mix.py`. Sound preview without a voice: `python3 mix.py film -8 -8.5 novoice`.
- **Between two places the camera lifts a little and looks down at the road**, where the linking object (here the footprints) runs on ahead. A move is then never an empty blur (loop over `i<7` in `route.js` `route()`).
- **Wide shot:** the island sits on flat pale mist with a few paper clouds and a smoothly cut rim (`rim`, `far0` in `onepaper.js` `land`). Look-at height -5 keeps the top of the island clear of the English line. Sink anything big in the centre before the camera lands, or it hangs in the sky.
- No clouds within 30 degrees of the home place: they end up behind the words and the name.
- `G.add([a,b])` fails silently in the picture (console error): write `G.add(...list)`. A cloth colour close to the gold-foil list turns into metal.
- Footprints need length 1.4 x width and clear toes, or they read as blobs.
- **Lamps:** the engine has three moving lamps. A place outside its own time window must not take one (fixed in `one.js`: `if(w>0)`), or the place in front of the camera goes dark in one frame when the whole island appears. `fathers-water/` and older films still have the old line.
- **Sun and clouds** must set and rise (`dn` in `land`), never be switched off at the start and end of the wide shot. `tools/check.py` does not catch this; look at 15 frames a second around `wide[0]-.4` and `wide[1]+.4`.
- **Faces tell the story from frame one:** worried widow and child, in-laws `stern` (new mood), not smiling; happy only after the answer.

Also still true (from `leaning-tree/`, 90 s, 14 lines):
1. Make the voice, run `voice/pick.py`, then `python3 retime.py`: every scene, caption, light and sound is written as `T(line, fraction)`, so all of it follows the voice.
2. Measure pauses inside each line (silencedetect at -32 dB, 0.13 s) and put each action on its word.
3. `python3 stills.py OUT .3 line:frac ...` for quick looks; draft; `tools/scan.py D`; `python3 tools/every.py D from to step out.jpg` for contact sheets.
- A stop must stay visible until the camera has really left: end its window at `T(next, .15)`, never before the move (this made a one-frame jump at 54.87 s).
- Tree tops must end below the small English line: raise the look-at height, pull back a little.
- Wide shot: look-at is `[angle, radius, height]`; a small radius brings the island lower, clear of the words. Pull the last ring of ground in to the cliff edge so the bottom is not jagged.
- Cracks, splits, wounds in wood: dark opening with a thin torn pale edge, tapered at both ends (`split` in `one3d.js`). Bright or glowing squiggles look cartoonish.
- Look at one real HD frame two minutes into the final render; small drafts hide such things.
- **Contrast:** the deep teal sky and saturation 1.12 of leaning-tree were later judged **a little too strong**; stay one small step below (see Step 1). A pale cream sky is still wrong: the white words need the dusty teal at the top.
