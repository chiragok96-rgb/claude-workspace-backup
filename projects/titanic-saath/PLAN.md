# Titanic x "Agar Tum Saath Ho" - plan

44.46 s, 1080x1920, 30 fps, 1334 frames. One camera, no cuts, last frame = first frame. Sister film of `titanic-samaya` (that one is finished, do not touch it).
Song: `audio/song.mp3` (from the owner). Word times: `song.js`. Voice alone until 8.46 s, then the beat drops.

Words are Hindi in English letters, the owner's own spelling. Reason: most Hindi on Indian social media is typed in English letters (Bali et al. 2014: 84 % of Hindi Facebook posts). No study compares reels with one script against the other, so this is a judgement, not a proof.

## Story
"If only the moment would stay." Time stops on the first line and bursts free when the beat drops. Every place is found inside a thing of the place before.

| Time | Line | Picture | Words are | Way to the next place | File |
|---|---|---|---|---|---|
| 0.0-4.1 | Pal bhar thahar jaao | the flying pose in front of a sun that is a clock; the second hand sweeps, then stops, and the spray hangs in the air | the clock's own numerals turn into P A L B H A R; Thahar jaao on the dial | camera swings round to her face | a1.js |
| 4.5-8.4 | Dil ye sambhal jaaye | dusk; the diamond on her heart beats, the line stumbles and steadies | the heartbeat line writes them | into the diamond, the next place is broken up in its facets | a1.js |
| 8.5-16.1 | Kaise tumhe roka karun | rockets, the lifeboat goes down, their hands part, she jumps back to him | sparks of the rockets, falling as glitter | camera falls down the side of the ship into a lit porthole | a2.js |
| 16.2-23.9 | Meri taraf aata har gham phisal jaaye | the party below deck; three signs come nearer; HAR GHAM lands as stone over their heads, the ship leans, it slides off | painted signs, stone letters, paint on the plank | face to face, into her eye | a3.js |
| 24.6-30.7 | Aankhon mein tum ko bharun | inside her eye: he sits in the pupil and draws her | gold on a dark ring round the pupil; BHARUN is glass that fills with light on the long note | the pupil opens until it is a round window | a4.js |
| 31.4-38.9 | Bin bole baatein tumse karun | she stands outside, he inside, fogged glass between them; palms meet | written with a finger in the fog | the glass clears from their hands outward, the staircase is behind it | a4.js |
| 39.3-44.46 | Agar tum saath ho | the grand staircase: he turns, holds out his hand, she takes it on "saath" | gold capitals over the clock | between them into the clock: it is the first sunset | a5.js |

## How to render
`node shoot.mjs --film --k 1 --j 4 --q "txt=new" --o F` (resumes; `--from A --to B` for a part). Stills: `node shoot.mjs --k .4 --o T --q "txt=new" 12.5 27`.
Checks: `python3 tools/scan.py F` (jumps), `Q=txt=new node tools/safe.mjs .1` (words inside x 40-1040, y 250-1470).

## How places join
`film.js` `trans`, always `host:0`: the outgoing world shows the incoming one live on a surface (`win`) and the camera flies up to it (`gate`). `fitS` in `flow.js` keeps the picture behind a round window filling it, so it looks like a real opening and never shows a stretched edge.

## Lessons
- Transparent things on the same plane need a `renderOrder`; without it the clock lost some numerals at certain camera angles.
- Letters on a bright textured ground get lost: the iris needed a dark enamel ring behind the words.
- Handwriting on glass must be thin and not glow, otherwise it cannot be read.

## Status (2026-12-31)
- `deliverables/titanic-saath_share.mp4`: the owner's finished film. Kept as it is.
- `deliverables/titanic-saath_share_v2.mp4`: the same film with fixes, 1334 frames, 44.47 s, same sound. Frames 0-59, 147-206 and 429-911 are copied from the first file bit for bit; 60-146, 207-428 and 912-1333 are new.
- Fixed in v2: clock words (2-4.9 s), the dive into the heart (7.8-8.4), arms open for the leap (12.4-12.8), writing on the glass and his hand (32-38), Rose leaving through the wall (38.4-38.7), petals over the title and glare on the hands (39-43.2).

## Patching a finished film
`tools/splice.sh` encodes only the new frames with the film's own x264 settings (level 4.1, ref 4, two passes, so SPS/PPS are identical), `tools/join.sh` copies the untouched keyframe groups and the sound. Both use scratch paths at the top: set `S` first. Groups must start on a keyframe; seek with the exact time (`N/30`), a small offset either way loses or shifts a frame.
Fast zooms need many blur samples: 3-8 per frame shows stacked outlines, 24-40 is smooth.

## Next version: storyboard (2026-12-31, waiting for the owner's yes)
The owner rejected v2 as the same film again and missed the aerial start. `storyboard/storyboard-1.jpg` and `-2.jpg` show the new version. New stills are real 3D scenes in `storyboard/new.js` (render: `node shoot.mjs --k 1 --o T --film-file storyboard/new-a.js --q "txt=new" 2 12 22 32 42 52 62 72`; 92-122 are the pictures inside the tears).
- New: aerial sea clock with the ship as its hand (0.0-2.3), dive (2.3-3), frozen splash (to 4.4), her eye (24.6), falling tears (26), lamp light on the ship's side (31.4) and her answer (36.3), the clock opens onto the aerial view (43-44.46).
- Kept: heart, rockets and leap, party, staircase.

## v3: new opening, new middle, new ending (`film3.js`)

v2 (`film.js`, a1-a5) is unchanged and can still be rendered. v3 keeps its heart, rockets, party and staircase, and replaces the rest:

| Seconds | What | File |
|---|---|---|
| 0 - 2.4 | One fall from the first frame: clouds, the sea is a clock made of foam, the ship is its hand and wipes the numerals into PAL BHAR | `b1.js` (`sky`), `sea.js` (`dial`) |
| 2.4 - 5.2 | Everything stops: the splash hangs in the air and is "Thahar jaao"; the camera swings round to her | `b1.js` (`front`) |
| 24.1 - 26.2 | Into her eye, Jack is alive in it; a tear swells and falls | `b4.js` (`eyeB`, `him`) |
| 26.1 - 30.9 | "tum ko bharun": one great tear full of him, four small ones with their days (hands, jump, drawing, dance); glass letters fill with light | `b4.js` (`dropsB`), `art/tears/` |
| 30.7 - 39.2 | The tear falls past her balcony into his lamp and lights it; they talk with light; the pool of light opens into the staircase | `b4.js` (`deckB`) |
| 42.4 - 44.46 | Through the rim of the clock, straight into the fall of the first frame | `b5.js` |

How the joins work: where two worlds meet, the shared thing (the iris, the tear, the clock face) has one path written once, and both worlds place it at the same spot and size on the screen.

Render: `node shoot.mjs --film --k 1 --j 4 --q "txt=new" --film-file film3.js --o F3 --from A --to B` for 0-6.9, 23.7-39.2 and 42.4-44.47, then `tools/join3.sh` (copies the kept keyframe groups of v2 bit for bit, sound untouched).
Word check: `Q="txt=new" node tools/safe.mjs .1 --film=film3.js --all`.

The sea from very high up needs its own waves (`wv` in `sea.js`): the regular swell repeats and looks like knitted cloth. Flat glows over the sea need `polygonOffset`, or they flicker against it from that height.

Status: v3 is finished: `deliverables/titanic-saath_share_v3.mp4` (1334 frames, 44.47 s, sound copied from v2).

## v4: the camera is with them before the first word (`film4.js`)

The owner on v3: the fall must happen in the bit of music before "pal bhar"; nothing may stand still at "thahar jaao"; something must happen at "dil ye sambhal"; the tears stay; choose the better "bin bole baatein" and make it flow.

| Seconds | What | File |
|---|---|---|
| 0 - 0.7 | The whole fall, one curve of distance (`LD`), ends at eye level before "Pal" is sung at 0.70 | `c1.js` (`sky4`, `C4`) |
| 0.7 - 2.4 | The two of them sway and laugh; behind them the first film's watch with a new face (midnight blue, gold rim: same colours as the sea clock). Its second hand writes P A L B H A R | `c1.js` (`watch`, `pose`) |
| 2.4 - 4.5 | "Thahar jaao": the world's own time stops (`wt4`): watch, sea, hair, gulls, both of them and the splash in the air; the camera only creeps. On "dil" everything runs on | `c1.js` (`wt4`, `splash`) |
| 4.5 - 8.4 | Her heart leaves the diamond, flies round them with a line of light, stumbles, is caught in their hands and goes home; the camera follows it in | `c1.js` (`HP`, `heart`, `pose`) |
| 30.6 - 39.2 | The great tear becomes the round window (one path, `S4`), then the glass scene with the first film's own finger writing (`hand` in `a4.js`) and a camera that sweeps from her back to both faces (-25 to +36 degrees) and sparks from him to her | `c4.js` |
| 42.4 - 44.46 | Clock rim, matched to the new fall | `c5.js` |

Everything else is v3, copied bit for bit. `a1`, `a4`, `b1`, `b4` only got options; without them they do what they did.
Render 0-8.44, 30.63-39.2, 42.4-44.47 with `--film-file film4.js`, then `tools/join4.sh`.

Lessons: say the time of the first sung word first, then plan the opening backwards from it. The stop on "thahar" works only if there is a lot of movement before it and it all runs on afterwards. `?dial=pearl` shows the light dial that lost against the blue one. A round thing on a wall shows no camera move until the angle changes by 40 degrees or more. Give each arm the side its own shoulder is on, or they cross.

Fixed on the way: coming out of the locket (8.43 s) every earlier version slipped by about 20 px in one frame, because the picture in the diamond was still enlarged by 10 % on arrival (`fitS`); `front4` now eases it to 1 before the camera is through.

Status: v4 is finished: `deliverables/titanic-saath_share_v4.mp4` (1334 frames, 44.47 s, sound copied from v3).

## v5: the camera never stops
The owner called v4 perfect except that the camera stood still on "thahar jaao". `c1.js`: the camera now glides on (about 8 degrees round them towards the front, slowly closer) while the world stands still; the watch goes most of the way with it (`WZ`) so the words stay in the frame. Only frames 30-163 are new (`tools/join5.sh`).
Status: finished, `deliverables/titanic-saath_share_v5.mp4`.

## v6 (storyboard sent, full render waits for the owner's OK)
Owner: the clock on the sea and the two lamps were better. `film6.js` + `c6.js`: b1's clock, zoom begins on "bhar", the camera glides through "thahar" and sinks into v5's heart scene; lamps and ending as in v3.
Render plan: frames ~42-175 new; 0-41 and 919-end from v3; the rest from v5.
To do in the full render: v5 joins with a small step at frame 165 in the preview, so render further and join later; "Thahar" ends slightly above y=250; the lamp camera is almost still at 32-34.7 s and 36.3-38.1 s, give it the same slow glide.
v6b: the owner said the first preview was out of sync; the opening now keeps version 3's own times (letters done at 1.70, fall from about 1.95) with only a slight push on "bhar". Full quality clip `deliverables/titanic-saath_opening_v6b.mp4`: frames 0-44 v3, 45-163 new, from 164 v5. Lamps and full film wait for the owner's OK on this.
v6 is finished: `deliverables/titanic-saath_share_v6.mp4` (`tools/join6.sh`, 1334 frames, same sound). On "thahar" the camera is about 6 degrees lower and the bow wave hangs in the air (`spray` in c6.js); the lamp camera glides (`deck6` in b4.js). New frames 45-163 and 950-1145; the rest from v5 (middle) and v3 (ending, loop).
