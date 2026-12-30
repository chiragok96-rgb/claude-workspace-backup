# Start here: how the approved Sili Sili style is made
Finished film: `out/sili-sili-voxel-v3.mp4`. Every rule below comes from the owner's feedback. PLAN.md has the full history (older plans in it were rejected).

## New film
Copy this folder to `projects/<new name>` without `out/`, `px*/`, `storyboard*/`, `lettering-test/`, `audio/`; run `npm i`. Keep the engine and characters, write NEW places and a NEW story. Never edit this folder or older films.
- `vox.js` engine (everything is a function of time) - `dolls.js` + `people.js` the couple, materials - `kit.js`, `props.js`, `bc.js` helpers - `world.js` river and field - `c1.js`, `c2.js`, `c3.js` the six scenes - `film.js` joins them, lens blur
- `type.js` smooth 3D lettering `T()`, one font and material per phrase - `inlay.js` `paint()`, words painted flat on a surface - `letters.js` `strokes()`, words made of stars or flowers
- Version 3 is the switch `txt=new`; `txt=0` is version 2.

## Steps
1. Word times from the song: `tools/vocal.py`, then `tools/align.py` -> `audio/words.txt`. The owner's lyrics are the truth.
2. Storyboard pictures, owner approves, then video.
3. Stills: `node shoot.mjs --k .5 --j 4 --q "txt=new" --o <new folder> 2.0 4.9`
4. Pictures for the scene changes: `sh tools/px.sh px3 "txt=new"` (again whenever a scene's first frame changes).
5. Film: `node shoot.mjs --film --k 1 --j 4 --q "txt=new" --o <new folder>` (about 30 min, skips frames that exist), then `sh finish.sh <folder> audio/song.mp3 out/<name>.mp4`.
6. Check: `Q="txt=new" node tools/safe.mjs`, `python3 tools/scan.py <folder>`, a contact sheet, every scene change, old and new words never overlapping.

## Owner's taste
- Letter each word the way people really write it in that place: bold paint on a wall, white patterns on a pot, flowers for decoration, one letter per drawer, stars in the sky, print on a balloon. Never one font everywhere, never letters hung on threads, never a big object that blocks the sky.
- English letters for Odia words. The action happens exactly when the word is sung.
- Calm colours, no colour clash (red cape needs a gold wall), readable, nothing childish: elegant.
- Handsome clean-shaven guy, cute fair big-eyed girl; no giant realistic faces or hands.
- Smooth scene changes through an object; no white or black flashes; the end loops to the start.
- Text between 250 and 1470 px from the top. Keep every earlier version. Plain, short language. Get it right in one go.
