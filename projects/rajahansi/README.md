# Rajahansi (look test, waiting for the owner's yes)
Song: "Rajahansi", 23.01 s, about 106 BPM. Block world stays; people are now rounded, soft-shiny toys.
- `toy.js`: HER(), HIM(), swan(). Smooth geometry only. `userData.pose(t,{f:{gx,gy,happy,open,smile,lidL,lidR,brow,pup},armL,armR,walk,hipX,headY,tilt,tail...})`
- `look.js`: 4 test pictures. `node shoot.mjs --film-file look.js --k 1 --s 8 --j 4 --o DIR 0.5 1.5 2.5 3.5` (then grade with the LUT from `tools/grade.py`)
- `out/look/`: the pictures sent to the owner. Other files are copies of the `jadu-guni-voxel` engine (that project is untouched).

## Look 2 (owner: nose and lips lower, more elegant, more contrast)
- `FACES` in `toy.js`: `sweet` (A), `elegant` (B, default), `odissi` (C). `toy_v1.js` = first face, kept for comparison. `look2.js` = portraits, pictures in `out/look2/`.
- What fixed the face: nose at y -.146 and lips at -.258, oval lower face with small chin, shaped nose (bridge, tip, wings), slimmer width, less flat light.

## Round 3: researched face structures (waiting for the owner's choice)
- `toy.js` `FACES.oval`, `FACES.heart` (her) and `FACES.man` (him): egg outline (`w0`), sockets, cheekbones, muzzle and chin. Older faces are unchanged.
- `look3.js` portraits, `look3s.js` scenes, `measure.mjs` prints the proportions, pictures in `out/look3/`.
- Targets: eye to mouth 36 % of face length, pupils 46 % of face width, lips 1:1.6 to 1:2. Eyes are larger than life on purpose.
- To do: open (singing) mouth looks stiff, teeth strip too flat; test in motion.

## Round 4: round doll faces (current direction)
The owner rejected round 3 (oval, heart) and asked for the cute "Round doll" look. Use `FACES.doll` (her) and `FACES.dollHim` (him) in `toy.js`:
ball head, tall oval eyes set low, tiny button nose, very small mouth close under it, fair skin, soft blush.
`look4.js` portraits, `look4s.js` scenes, pictures in `out/look4/`. Not yet tested in motion.

## Storyboard v1 (waiting for the owner's OK)
`board.js` holds the 12 scenes (t = n+.5), `storyboard/board_1..3.jpg` the labelled sheets, `storyboard/word_times.tsv` the sung time of every word.

## Words made from the scene (under review)
The owner felt the storyboard words read like subtitles. `board_craft.js` rebuilds 4 scenes (t .5, 4.5, 6.5, 10.5) with the lyric as a painted sign, lipstick, flowers, cloud and rain.
Rule for the film: no floating gold word plus white line; every word is made of something in that scene. `storyboard/words_before_after_1..2.jpg`.

## Storyboard v2: words made by the scene (waiting for the owner's OK)
Learned from two more reference videos (ideas only, nothing copied): something in the scene makes each word, one word at a time on the singing, old words stay behind in the world, sizes change a lot, and one shape or colour carries us to the next scene.
- `kit.js` props and word makers (`fat`, `caps`, `pts`, `mist`, `sheet`), `board2.js` 12 scenes (t = n+.5), `storyboard/words_board_1..3.jpg` (built by `make2.py`).
- `motion1.js` -> `storyboard/motion_test_line1.mp4`: first line moving with the song (rendered at 720x1280 and enlarged). To improve: leaf to stall join (frame 51) is still quick.

## The film: one shot, one world, no cuts (`film.js` + `sets.js`)
- `sets.js` = the storyboard scenes with handles (`userData.h`); `film.js` places them side by side (`O`), runs one camera (`keys`) through them, blends light and sky (`env`) and times every word to the singing.
- Path: cloud -> river town from the air -> paan leaf on her counter -> board -> scent over the roof -> bed on the terrace -> her window -> through it to the mirror -> cage -> heart -> palace steps -> fire -> up to the birds -> rain cloud -> the first cloud again (loops).
- Render: `node shoot.mjs --film --film-file film.js --k .667 --s 0 --j 4 --o DIR` (about 42 minutes for 690 frames), then grade, enlarge to 1080x1920 and add the song. The last 4 frames are blended towards frame 0 for the loop.
- `rajahansi_one_shot.mp4` = the finished film. Words appear only when sung; unsung words stay hidden.

## Storyboard v3: one crowded town, slower camera (waiting for the owner's OK)
Owner's notes on the first film: too clean and empty, normal font, everything too fast; the quilt words were liked.
- `dense.js` = own block font (`cells`, `blockWord`, `madeOf`, `pxText`) and crowded-town props (houses, stalls, people, lanterns, temple, boats, animals).
- `board3.js` = 13 pictures (t = n+.5) in 5 places: her street, the house (his roof, her window, her mirror), the night fair, the river steps, the sky, then back to the street in rain.
- `storyboard/make3.py` builds `storyboard/dense_board_1..3.jpg`.
- For the film: 5 big moves instead of 11, words stay while the next is sung, people, lamps and water always move. To polish: SE DEKHAI contrast, JHARI JAUCHI thickness, cats.

## Second film: `rajahansi_crowded_town.mp4` (made from storyboard v3)
- Source: `film2.js` (one take, one connected town) and `dense2.js` (block letters with a timing registry, live people, props). Same `vox.js` engine; `film.view` lets a camera path have parts, joined only while a cloud covers the picture (18.36 s, 20.96 s, loop).
- Path: town from the air, her street, his roof, her window on the same tall house, her room, through the mirror to the fair, over the river to the palace steps, the sky, her street in the rain. Frames after 22.79 s are the first shot at t-23, so it loops without a seam.
- Render: `node shoot.mjs --film --film-file film2.js --k .75 --s 0 --j 4 --o DIR` (about 21 min), then the LUT, encode and mux as before.
- Checks: 690 frames, 23.000 s, -13.9 LUFS, film gate passed (yellow note: many push-ins). The jump scan only finds the cloud passes. Checked by stills, not by watching with sound.

## Third film (storyboard v4, "elegant")
`film3.js` + `dense3.js` (film 1 and film 2 files stay untouched). Owner's notes on film 2: too crowded, no cloud transitions, no fast sewing, arrow must be seen, she must not stop walking, real loop.
- One idea per shot: cage, heart and palace stairs stand on one empty plaza (`plaza`, `stairs`) with a low skyline and open sky.
- Scent ribbon circles him; quilt words appear alone; she walks from window to mirror; golden arrow leads the camera and lands on the front of the heart.
- She walks one step per beat, NIA burns behind her, LAGI JAUCHI glows in front.
- Fire to sky is a plain camera rise; birds write BANA HANSI and then become the MEGHA cloud; camera falls with the rain to frame 0 (t=23 equals t=0).
- Sheets: `storyboard/elegant_board_1..3.jpg`, made by `storyboard/make4.py`. Finished video: `rajahansi_third.mp4` (23 s, 1080x1920, loops).
- Beauty pass before the render: silk scent ribbon (`silk`), dream skin and light (`dreamy`, `aura`), purple night plaza with moon, blossom trees, lotuses and diyas, golden palace arch with marigold swags, fire that stays on every step behind her, matte clouds (`cloudy`) instead of pink balls.

## Fourth film (`film4.js`, `type4.js`, `many4.js`, `dense4.js` -> `rajahansi_fourth.mp4`)
Every line is its own world and the words use 14 different typefaces (fonts/, all open licence from fontsource).
Banaras ghats and her paan boat -> his heart leaves his chest and becomes the setting sun -> night falls, stars write RATI HELE ->
his bed flies, she flies above him -> the moon inside her palace window -> hall of mirrors that all wink -> sky full of cages ->
sea of hearts with arrows -> lake with hundreds of swans, fire only from NIA -> flight with hundreds of geese over Banaras -> rain -> frame 1.
`many4.js` = one cheap merged model drawn hundreds of times: this is how a frame gets full and stays clean.

Owner's rule: never use devotional songs, gods, or state/cultural anthems for celebrity or hero videos.

## Fifth film
`film5.js` + `type5.js` -> `rajahansi_fifth.mp4`. Same story as film 4, rebuilt after the owner called film 4 washed out and cluttered: one big idea, one calm area and one line of words per scene; little glow; far fewer instances; new Banaras temples; real window with the moon outside.
