# Jadu Guni (block world, 43.9 s): storyboard stage, waiting for the owner's approval
Story: she is a street magician with a small brass box, he is the volunteer; each line is one trick on him.
Boards: b1.js (1-6), b2.js (7-12), b3.js (13-17); shared parts bc.js; sheets in storyboard/. Word times: audio/words.txt (forced alignment on the separated vocal).
Haladi basanta is also the Odia name of the golden oriole: that bird is the finale. Loop: the valley is inside the box, dive in = frame 1.
Do not reuse Kabata Khola scenes. The other jadu-guni folders are older films: leave them alone.
For the film: action on the word, slow readable opening, no white/blank swipes, transitions through objects, fill 30.0-31.4, 33.7-35.5 and 38.5-40.3 (music only) with action, MORA/TORA/GAERE shown where clean, extra KUNI and CHUN MUNI hits land on their own beats.

## Film (approved, built)
- `film.js` = `a1.js` + `a2.js` + `a3.js` on helpers in `fx.js`. Time is song seconds; film starts at -0.9 (steady view of the mela from above, slow push for half a second, plunge, still on JADU). Lead-in is silent by request; song starts at 0.900 s of the video.
- `px/` = pictures of the next scene's first frame, used as mirrors, doors, honey drop and frames to dive through. Rebuild if a scene start changes: a 1.24, b 4.4, c 8.95, d 15.5, e 26.6, f 41.69 (last frame of 16), g -0.9.
- Render: `node shoot.mjs --film --k 1 --j 4 --o DIR`, then `sh finish.sh DIR audio/song-lead.mp3 out/jadu-guni-voxel.mp4`.
