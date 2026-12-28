# Kabata Khola (30.1 s) - storyboard stage, waiting for owner's approval
Story: a drunk husband at his own shut door, one lotus for his wife that survives everything. Sets: `board1-3.js` (frames 1-17), `props.js`, `people.js` (faces drunk/angry/dizzy, folded lungi, kneel).
Word times: `lyrics.txt` (forced alignment on the separated voice). SANDHA = the bull (the singing matches the bull, not "evening").
Hidden joints for the film: 1>2 through the keyhole | 2>3 push into the photo on the wall | 3>4 gold frame > gold sun | 4>5 cord pull, sun turns to moon | 5>6 moon > bottle glass | 6>7 green glass > lane, siren light | 7>8>9>10 one run, a pole or a dog crosses the lens | 10>11 splash | 11>12 push into one of the nine doors | 12>13 broom sweeps the lens | 13>14 into his mouth, out with the shout | 14>15 into a lit window | 15>16 lotus fills the lens | 16>17 door shuts | 17>1 door wood.
Check in the film: words base above y 1470, TADE on the dog stays sharp, HO and KABATA use the same door for the loop.

## Finished film (approved storyboard -> film.js)
- `film.js` (takes 12-17) imports `s2.js` (7-11) and `s1.js` (1-6). Output: `out/kabata-khola.mp4`, 1080x1920, 30 fps, 30.1 s.
- Render: `node shoot.mjs --film --k 1 --j 4 --o <NEW folder> --from 0 --to 31` (about 10 min), then `sh finish.sh <folder> audio/song.mp3 out/kabata-khola.mp4`.
- Portals: `p3.jpg`, `p12.jpg`, `p1.jpg` are stills of t=2.34, 20.05 and 0. If those sets change, re-render the stills before the film.
- Film helpers for reuse: `K`, `seq`, `hop`, `wpos` (s1.js); `portal`, `zoom` (constant-speed dive into a picture), `lens` (object that wipes the lens; keep it to .2 s) (props.js).
- Lessons: put a dark slab under tiled floors (bright lines show through the gaps); extend a scrolling road past the camera; every word needs a still camera while it is readable.

## Version 2 (owner's notes) -> `out/kabata-khola-v2.mp4` (v1 is kept: `out/kabata-khola.mp4`, code at commit 9497af6)
- Opens on an aerial of a vast village and flies down; the loop portal `p1.jpg` shows that aerial. New portal `p6.jpg` (t=7.5) sits inside the small bottle.
- DINA to HELE is one set: he pulls a cord, the sun becomes the moon (`env` lerp). POLICE to KUKURA is one take (`f7`), no wipe.
- He bites the broom on the word KHAYE.
- Owner's taste: show a vast connected world early; no blank or white swipes; if two lines share a place, keep them in one unbroken shot; do not rush; act the word ON the word.

## v3 (final), what changed from v2
- `t0:-1.2333`: film time still equals song time; frame 0 is 1.2333 s earlier. `audio/song-intro.mp3` = two beats of the song's own accompaniment, then the untouched song. Mux v3 with that file.
- Opening aerial glides; KABATA stays readable longer. MU shown at 2.36, 7.32, 27.48.
- DINA: only the golden boy and the sun. SARA: grandmother enters left, children right. One soft push into v2's SUNA PILA. (Everybody running out of the sun on DINA was rejected by the owner: too busy, spoils the SUNA PILA reveal.)
- 11.34-12.0: the chase turns at a crossroads with a camera pan; the dogs come from the other street. Owner rule: keep only if the pan is visible, else v2.
- Broom hits at 21.32 and 21.6; KHAYE cut moved to 21.86, first bite 22.18.
- Owner rule: never replace a liked moment unless the new one is clearly better.
