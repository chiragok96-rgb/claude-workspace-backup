---
name: voxel-lyric-film
description: Make a vertical 9:16 lyric music video from a song in a premium block-world (voxel, Minecraft-like) 3D look, entirely in code - block people, block lyrics that build word by word on the singing, one continuous flying camera through a new world per line. Use when the owner sends a song or lyrics and asks for the "Minecraft style", block or voxel music video, romantic lyric film, or "like those reference videos".
---
# Voxel lyric film

Analysed from four reference reels (35-80 s, 720x1280, 30 fps, Hindi love songs). References teach the grammar only: **never reuse their scenes** (sunset stone gate, blue house and letters, flower birdcage, veena tunnel and book, two-colour whirl) or their characters and costumes.

## What makes the format work
1. **One flight, no cuts.** Hold (slow drift) 1-2.5 s while a word is read, then a whip of .25-.5 s to the next place. About a quarter to a third of frames are fast with heavy motion blur; under 6% are still.
2. **Worlds join by passing through something**: a doorway, a flame, a flower, an eye, a turning page, petals that fill the lens. The world changes only while that object fills the frame. Match colour and direction on both sides. **Never use a flash: the owner read even a 3-frame one as a transition and rejected it, above all in the opening.** Best of all, build one real, connected valley with every place laid out along the flight path, and let one object (a flower, a boat) lead the camera from place to place so nothing is ever swapped. Worked example: `projects/megha-kadamba-voxel/film.js` (also has a time-varying sky/light track and a mirror lake in `water.js`). Send an image storyboard and get approval before any video render.
3. **The words are objects in the world.** Chunky extruded letters in the song's own script, built left to right from tiny cubes exactly when sung (about .3 s), standing on or above the scene, casting shadows. They leave with meaning: burst, fall, petals, wind. 1-4 words at a time, upper-middle of the frame, never over a face. One strong colour for the emotional word.
4. **One picture per phrase, literal and surprising.** The lyric becomes a physical event (a house assembles from flying bricks as "build a house" is sung).
5. **The same couple in every world**, instantly recognisable by two fixed outfits and one flying cloth. Small tender acting: turning, reaching, shy look, blink.
6. **One recurring object** carries the story and returns in the last shot. The last picture returns to the first place, changed, so it loops.
7. **Look:** coloured blocks with small tone variation, low warm sun with long shadows, haze, soft contact shading, gentle bloom, creamy contrast. A clear palette per world, light changing dusk -> night -> day with the song.

## Newest standard: one connected island (`projects/jadu-guni-voxel/`)
Copy this folder for the next film (not `out/` or `storyboard/`). It replaces the megha engine where they differ.
- **Real map, real loop.** `world.js` builds one island with a ring road and 9 places (`P`, `at(place,[x,y,z])`). The camera makes exactly one turn, so last frame = first frame. Everything is there all the time; nothing is swapped.
- **People are made of tiny cubes** (`chibi.js`, `vox:.0175`), with a painted pixel face (gaze, lids, kajal, blush, hearts, drool). Smooth toy-like dolls were rejected. Kajal goes on the UPPER lid only.
- **Fine pixel grid on every surface** (`blk()`), so walls and roads look rich near and far.
- **Words wait dark, then light up when sung** (`ghost` = seconds shown before). They hang on banners, boards, walls, water, steps. Script: ask; this owner chose romanised English letters here, Odia script for Megha Kadamba.
- **Literal acting per word**, light and funny: honey drop from the lips, heart eyes and drool for being love-struck, a lake that is an eye. "Haladi basanta" is a BIRD (oriole), not only a season: look up local words before drawing them.
- **Check, in this order:** `node check.mjs` (every word inside the safe area), stills 0.1 s apart in every flight, then `--film --k .2 --s 1` for the whole motion, then the full render.
- Flights: a spline between two close keys can cut through a roof or wall. Add a key that climbs first, then flies. Never hide a person or a prop while it is still in the frame.
- Glossy faces mirror a lamp placed in front as a white blob: put lamps high and to the side.
- Speed: static world in tiles (`Bag.tiles`), water reflection once per frame, plain cubes for far people.

### Approved by the owner on Jadu Guni v2 (this is the bar)
**Text: solid objects in the world, never an overlay.** Four attempts were needed to get this right.
- Every word is thick block letters (`solid:1`, `depth` 9-14) that REST ON something real: a signboard, a swing seat on ropes, a shelf, a branch, a small dock, the ground. `beam()` in `film.js` makes the support and brings it in with its word.
- On the ground, stand the word up and lean it back about 32 degrees, in front of the people. Not flat paint, not printed on a surface: both were rejected.
- Front face lights when sung, sides stay shaded, a shadow falls behind. Gold italic for the key word, cream sans for the rest, red or pink for the emotional word.
- Never cover a face, an eye or the main object. Small letters set into a board look flat: enlarge them and bring them well forward.

**The opening must show the title word's FEELING, not only write it.** "Jadu guni" (enchantress): the town is dark under her spell and its lake is her giant burning eye: ember rings turning against each other, a serpent pupil, lashes on fire, houses torn from the ground circling above. The pupil snaps wide, a wave turns night to gold, and the camera dives after a spark to the girl, all in 1.2 s. Frame 1 is a HIGH AERIAL of the whole dark island (black sea) that drops to the eye; the title scales so it stays the same size on screen; dark lids squeeze the eye to a burning slit just before the burst. In the last second the camera rises and night falls again, so it loops.
- The brightest thing in frame 1 must be the idea itself; make everything else dark. A pretty sunny eye was clear but not magical, and the owner would have scrolled past.
- An eye reads with a slim kajal line, plenty of white, a wide pupil and two glints. A thick black band, a blue lid and a blink confused the owner.

**Rejected here, do not repeat:** a giant version of the girl over the town, a signboard hiding the eye, puffy lips and salt sparkles, one huge bird filling the frame, words painted flat on the eye.

**Working method**
- Asked to improve, change only what was named. Reworking a scene the owner already liked made it worse. Keep the old frame beside the new one and choose honestly.
- When a reference is about text, pull the exact frames the owner names and study them large before designing.
- One or two clear birds beat a flock. Repeated calls ("kuhu kuhu") get one camera step back per call.

## Earlier standard: Megha Kadamba
`projects/megha-kadamba-voxel/` has a newer engine than `kit/`; use `film2.js` + `vox2.js` (version 2). Version 1 (`film.js`) was criticised, see the next section. For a new film copy that folder (not `out/`, `storyboard/`), run `npm i`, keep `vox.js`, `water.js`, `tools/`, and write a new `film.js` with new places and story.

### Owner's corrections (these win over anything below)
- **No single object travelling through the film.** The owner found the flying flower messy and pointless. "Connected" means the WORLD and the camera flow from place to place. A symbol appears only on its own word (kadamba only in the chorus).
- **Every lyric word must be readable as a picture with the sound off.** Before storyboarding, write for each word: what does a first-time viewer SEE that means this word? If the answer needs explaining, it fails. Both halves of a phrase count ("mana bega" needs heart AND speed).
- The action must be big in frame and last as long as the word (a 0.2 s turn or tiny feet do not count): get close, let one thing happen, hold it.
- **Close shots stay calm: one subject, one symbol, 2-3 colours, empty space around it.** Dense detail and many colours belong only to wide and aerial views. Rejected as clumsy: rainbow powder, a row of heart outlines plus crystals, dozens of spiky flowers behind two people. Approved direction: a dark cave whose exit is ONE heart of light that beats and grows; only the couple and a setting sun; two soft powder clouds.
- Let the world hold things back: the kadamba tree grows only when the chorus names it.
- Faces: soft arched brows and a clear smile (flat brows looked stern). Letters: 50 rows, no gaps, thin edge.
- **Words are props, not captions (the bar set by the owner's 6th and 7th references).** Each line belongs to its place: lamps floating on a lake, painted on a boat's sail, solid letters the hero jumps across, carved on a stone lintel, painted on a lime-washed wall, hung from threads, resting on a rain cloud. No sticker outline. Turn haze off on letters, and never let a head, post or powder cover one.
- **One light story:** dusk to night, warm practical light (lamp, sun, moon) on the people against a cool world, soft blur behind them in close shots.
- **Acting faces:** big glossy eyes and moods (open, happy, wonder, blink). Switch moods, never blend them as numbers (that blanks the face).
- **No blue-violet haze:** grade nights to peacock navy and dusk to warm rose with `projects/megha-kadamba-voxel/tools/grade.py` (a LUT at encode time, no re-render). Took the film gate from 44% violet (red) to 0%.
- Close the loop: the finished world folds back into the ground so the last frame equals the first.
- Prefer true Odia detail over generic: alta plate and footprints, palasha and abira for Phagun, hata ganthi over the kalash, mukuta, Konark's mirror lady.
- Judge honestly, not to please the owner or any other AI; say plainly where the owner is right or wrong, with evidence.
- Keep drifting petals at least 2 units from the lens; watch for sun reflections beside faces. Do not reuse its scenes.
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

### Later corrections by the owner (these win over anything above)
- Rejected openings: fire and closing lids (scary), standing blue locket with stars (childish), heart pupil and heart ring (cluttered), border round the title.
- Asked for: a clean mix of the first golden town, the sunny amber eye with lashes, and the magical dark one. Clean, simple, beautiful. Waiting for approval (`storyboard/v6`).
- Close-up of a face: neither filling the screen nor far away; about half the width. No star or grains on the lips, only a soft shine.
- Nobody may appear or change place between two moments. If the next moment has two people, the second is already sitting there off screen and the camera draws back to find them.
- Cute, not cartoonish: few props, no symbols stuck on the picture.
- When showing two separate scenes send two clips; a cut between them reads as a bad transition.
- Opening angle: start far and LOW over the town with the eye only half seen behind the gate, then climb fast so it opens up; never start with the eye already centred.
- Words appear only at the moment they are sung. No grey preview of words still to come.
- Let a moving thing deliver the words (honey rolls down the steps and leaves meetha, jhari, jae as each is sung).
- Faces must be smooth: no visible lines between the tiny cubes (`chibi.js` draws a flat skin over the face and keeps cubes only on its curved edge).
- **NO dispersion ("Thanos snap") on words, ever, in or out.** This overrides the older notes about words bursting, falling or blowing away. `block()` in `vox.js` makes each letter ONE solid mesh: it stands up when sung and folds down in .2 s inside the camera whip.
- No clutter of loose blocks: honey is one smooth sheet that fills step by step with ~20 tiny drips; petals and swirls stay small and never cross a face. If a scene has many loose yellow cubes, it is wrong.
- Be the judge: the owner sometimes proposes a weak idea on purpose to test it. Compare with the earlier version, say honestly which is better, then build that.
- Heads: `voxelize` lights the head as one rounded form (smooth normals), which removes lines on cheeks from every angle.
- White words on the ground need `lit` near .05, or they glow and look soft.

## Lessons from Jadu Guni v2 (rejected) -> v3
- Never build faces or lyrics from tiny cubes: they read as pixelated. Use `people.js` (about 15 big smooth blocks, one flat crisp drawn face) and `letters.js` (true font outlines, extruded). World blocks stay blocky.
- Every camera move needs a cause inside the story. Name the carrier before writing the key: a thread that pulls him, a falling drop, flowing honey, a scent, his fall, a drawn line, a flying bird. No carrier = no move.
- The first second must be readable: slow push, one idea.
- A thing named in the lyric arrives on its word (the star rises on "Pahantiya tara", not before).
- Storyboard = real stills from the film code, each captioned with the words sung and what moves the camera.
- **Rides between places.** `ride(t0,t1,pts)` + `chase()` in `film3.js`: something is followed through the sky and the camera flies behind it (magic cloud, leaping honey drop, he floats on a scent, koel, stairs of light, star sparks). A ride needs its subject in frame the whole way, no wall or leaves crossing the lens, a thin tapering trail, and a soft lamp behind the subject (a lamp above turns hair grey).
- **Every word stands on or in something**: hanging plank, gate board, stair, shop banner, mirror frame, sign in the pond, bowl rim. If it has nothing to stand on, build the thing first.
- After a word lands, hold and drift out slowly (tree on "Amba", koels on "Kuhu").
- Props with a recognisable outline (birds, star, moon, drop, eyes) are smooth solids from `props.js`, not cubes.
- Checks: `node check.mjs film3.js` (words inside the safe area), a quarter-size render of the whole film + `tools/scan.py` (pops), then the full render. Lamp hand-overs and the loop point are where light jumps hide.

## Lessons from Jadu Guni v3 (rejected joins) -> v4 (`film4.js`)
- **Do not make something fly between every line.** The owner called it pathetic: too fast, needless, and it steals time from the scene. At most two or three rides in a film, each with a story reason. This overrides the "Rides between places" note above.
- **Match transition = default.** Push softly into one thing until it fills the frame, swap the place on that frame (`cut:1` key, helper `X()`), pull back from a thing of the same colour, shape or person. Used: honey -> ripe mango, his dark hair -> his hair in the night lane, her eye -> koel's eye, star glow behind her -> same pose in a flower field, leaves sweeping past the lens. Both sides must match in colour on the exact frame; check frame by frame and with `tools/scan.py`.
- **End a scene on one person, begin the next with that person** (or the other one reacting).
- Repeated words ("kuhu, kuhu"): hold on one, snap to the next, then a real zoom-out that reveals the last word. Never show the last word before it is sung.
- Spellbound face (`spell` in `people.js`): wide gold-rimmed eyes, small open mouth, no blink, slow weightless sway. Half-closed lids read as bored.
