# Jadu Guni: voxel lyric film (approved standard)

43.9 s, 1080x1920, 30 fps, one connected block-world island, seamless loop. `film.js` is version 2. `film3.js` is version 3. **`film4.js` is version 4 (newest)**: one thing becomes the next (match transitions) instead of flights.

| File | Does |
|---|---|
| `film.js` | the film: camera keys, light, words, scenes, acting. Pure function of song time |
| `world.js` | the island (places `P`, roads, eye lake), and `WAVE`, a ripple that runs through ground and houses |
| `vox.js` | boxes, swarms, `line()` block letters (`solid:1` = thick letters whose front lights up and sides stay shaded) |
| `chibi.js`, `cast.js` | tiny-cube people with acting faces |
| `film3.js`, `world3.js`, `people.js`, `letters.js`, `props.js` | version 3: film, added places, big-block people, solid letters, smooth props |
| `check.mjs`, `tools/scan.py` | word safe-area check, pop / freeze / blank check |
| `storyboard/v3`, `v4` | the approved storyboard |

```bash
npm i
node check.mjs film4.js
node shoot.mjs --film-file film4.js --k .5 --s 1 --j 4 --o /tmp/stills 0 .3 5.9 22
node shoot.mjs --film --film-file film4.js --k .3 --s 1 --j 4 --o /tmp/motion
node shoot.mjs --film --film-file film4.js --k 1 --j 4 --o /tmp/frames
sh tools/encode.sh /tmp/frames song.mp3 out/new.mp4
```
Do not edit `film.js` or `world.js` while a full render runs: each block of 60 frames loads them again. Test in a copy.
