# Tu Dhire Dhire Chal Re Samaya, Titanic, second version (storyboard stage, waiting for approval)
Separate from `titanic-samaya` (other branch). Song: `audio/song.mp3`, 40.18 s, starts singing at 0.1 s.
Story: one day with her is worth his hundred years, so he asks time to walk slowly. Lead objects: his drawing, the ship's clock.
Rebuild pictures: `node shoot.mjs --k 1 --j 4 --film-file board.js --q "txt=new" --o NEW 2 12 ... 122` (t = 10n+2); sheets: `node storyboard/sheets.mjs`.
Scene list, times and the join after each scene: the `L` table in `storyboard/sheets.mjs`.

## Word times (s)
Ankichi .1 mun .55 | Chhabi tara 1.9 | Hate 4.12 ranga 4.82 tuli 5.44 dhari 6.04 | Kemiti chiribi taku 7.4-10.8 | Barasare 10.98 oda 12.42 kari 12.86 | Mana 13.44 kuhe 14.02 debi 15.12 taku 15.74 | Mora 16.8 baki 17.43 ayusa 18.36 | Ta 20.24 sathire 20.6 gote 21.93 dina 22.57 | Mora sahe barasa 23.6-26.5 | Andhara 26.76 taku 27.48 daba 28.35 luchei 28.83 | Lage 30.03 bhari 30.53 bhaya 31.17 | Tu dhire dhire chala re samaya 33.5-36.9 | Dhire dhire chala re samaya 37.1-40.18

## To do in the film
- Aerial moments: opening dive, wet deck, lifebelt, beach, end clock.
- Words appear on the singing: written by the pencil, painted, torn, washed off, window by window, dug in sand, carved, left dry in ink, dropped on chains, engraved.
- Scene 9: sapling grows through the seasons first; the couple ages; make them really sit on the bench.
- Scene 11: iron must not touch his hair; arms take the weight. Scene 6: he pushes the ring over to her.
- No flashes; every join hidden in paper, water, flame, wave, leaves, ink, gold light. Scene 13 ends on the frame of scene 1.

## Finished film
`deliverables/tu-dhire-dhire-samaya-v2.mp4` (1080x1920, 30 fps, 40.17 s, loops). Source: `film.js`, `s1.js` to `s3.js`, `base.js`.
Render: `node shoot.mjs --film --k 1 --j 4 --q "txt=new" --o FRAMES` then `sh finish-b.sh FRAMES out.mp4`.
Sound: `tools/sfx.py` builds every effect from noise, timed to the picture; `tools/mix.py` keeps them under the song, which is not altered.
