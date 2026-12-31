# Titanic x "Tu Dhire Dhire Chal Re Samaya" - plan

40 s, 1080x1920, 30 fps. One camera, no cuts, last frame = first frame. Status: film made (`film.js`), storyboard approved by the owner.
Worlds: `w1.js` sky + bow, `cabin.js` her cabin, `w2.js` ice + rain, `w3.js` night sea, `w4.js` the promised day + her room, `w5.js` deep + wreck turning new + staircase. Tools: `flow.js`.
Render: `node shoot.mjs --film --k 1 --j 4 --q "txt=new" --o F` (resumes; add `--from A --to B` for a part), then `sh finish.sh F audio/song.mp3 out.mp4`.
Checks: `python3 tools/scan.py F` (jumps), `Q=txt=new node tools/safe.mjs` (words inside the safe area).
Storyboard stills: `storyboard/storyboard-1..3.jpg` (sheets), `storyboard/01..13.jpg`; from `board.js`.

Decided with the owner after the first cut:
- "Mora baki ayusa" is the game idea: Minecraft-style 3D block letters, ten life hearts; the hearts leave him and build the word AYUSA, then stream into Rose. A golden light line was tried and rejected (nobody reads "life" from it).
- "Chhabi tara" happens in her cabin (`cabin.js`): she lies on the sofa, he draws her. The flying scene at the bow always stays.
- Jack is the singer: only his mouth sings, he draws, he holds the brush (small). Rose never sings. Old Rose is living the years he gave her.
- The second "Dhire dhire chala re samaya" is a waltz: her turn lifts the rose petals, the words appear in gold in the marble. Owner loves it, do not change.

How places join: `film.js` `trans`. `fx` = both worlds full frame joined by a shader (paint, ripple, dawn, dark). `host` = one world is seen live through an opening in the other (skylight, the drawing, crack in the ice, the diamond, the glass dome).

## What the five references do (feeling only, nothing copied)
- One or two colours and one accent per place. Next place, new colours.
- Rich = thousands of the same thing (flowers, lamps, windows, waves), so it reads as texture and not clutter.
- 30-45 % of each frame is calm (sky, sea, wall). The word stands there and is the brightest thing.
- Words are real things of the place: gate sign, flower bed, station board, loom, ink. Often there unlit, then lit when sung.
- One or two words at a time. Each one is acted out in the same second.
- No cuts: a world becomes a small thing in the next (door, cage, stamp, cup), or the camera goes through an opening.
- Aerials at the start and end. The end is the start.

## Story
Jack gives Rose his remaining life. That one gift becomes her hundred years. The blue diamond leads the camera all the way.

| # | Time | Line | Picture | Words are | Way to the next place |
|---|---|---|---|---|---|
| 1 | 0.0-1.9 | Ankichi mun | aerial, golden sea, the ship | foam of the wake | dive past the funnels, through a skylight into her cabin |
| 2 | 1.9-4.0 | Chhabi tara | her cabin at sunset: she lies on the sofa, he draws her | handwriting on the page | camera goes into the drawing, colour floods it from the blue heart, the drawing is the bow |
| 3 | 4.0-7.4 | Hate ranga tuli dhari | flying pose, he stands behind her and paints the sky | paint strokes | the last blue stroke runs down wet; the camera flies over their heads into it, the ice is already painted inside |
| 4 | 7.4-10.8 | Kemiti chiribi taku | iceberg, he holds the picture | carved in ice, torn by a black stone-like crack | camera goes into the crack, ice melts to rain |
| 5 | 10.8-13.3 | Barasare oda kari | rain, his coat keeps her and the picture dry; the wet words show what the rain would do to it | ink running down the wall | follow a drop into the puddle, puddle is the sea |
| 6 | 13.4-16.6 | Mana kuhe debi taku | carved door, freezing sea, ship going down | stars | the heart in his hand opens into ten |
| 7 | 16.8-20.0 | Mora baki ayusa | life bar empties into her | 3D blocks, AYUSA built from his hearts | the blocks stream into Rose, the sun comes up behind her, the camera flies over the water into it, they are already dancing inside |
| 8 | 20.2-23.4 | Ta sathire gote dina | the party below deck: spin hand in hand, he twirls her, kick steps, into his arms (dance.js, every step on the .214 s pulse). `?day=horse` gives the pier ride of version 2 | paper flags that drop open | the last pose freezes into the photo she holds in bed; the horse photos stay on her quilt |
| 9 | 23.6-26.5 | Mora sahe barasa | old Rose, 100, quilt of 100 hearts | stitching | the diamond slides off the quilt into water |
| 10 | 26.7-29.8 | Andhara taku daba luchei | diamond and drawing sink, dark climbs | lit only near the diamond | follow the blue light down |
| 11 | 30.0-33.2 | Lage bhari bhaya | the wreck, Jack with the light | rusted letters on the bow | light sweeps the wreck, rust turns to oak and gold |
| 12 | 33.5-36.9 | Tu dhire dhire chala re samaya | grand staircase, one step per word | gold on the oak wall | they reach us, camera tilts up past the clock |
| 13 | 37.1-40.18 | Dhire dhire chala re samaya | waltz in rose petals, seen from above | gold in the marble floor | through the glass, gold sky = frame 1 |

## Fixed facts
- Held paper: fists sit on its side edges, a thumb lies in front (`grip`, `thumb` in w2.js). Hands never pass through the sheet.
- One-shot join: `gate()` in flow.js gives the last camera in front of a surface; the next world is projected on that surface with it (paint in w1.js, sun in w3.js, page in cabin.js).
- Ship: 269 x 28 m, four raked buff funnels with black tops, two masts, crow's nest, forecastle, well decks, bridge wings, A deck glazed forward and open aft, boats in two groups a side, name on the bow, red below water.
- Staircase: oak, iron and gilt rail, cherub lamp, glass dome, clock between the two winged figures. Clock shows 2:20.
- Script is romanised Odia. Every phrase is one string in `board.js`, so an Odia-script version needs an Odia font per line and no scene changes.
- Text stays inside x 40-1040, y 250-1470. Faces stay clear.

## Version 4: a new first and last second (the owner asked for the aerial opening of the Hindi film here too)
`film4.js` + `w0.js`: we hang above the clouds, fall during the bar before "Ankichi" (.67 s), keep gliding while the sea is written ("mun" now comes at 1.34 s, about .2 s sooner, as sung) and go on into the old dive. The last second rises out of the dome to the same clouds, so the film loops. `w1.js` only got optional arguments.
Render with `--q "txt=new" --film-file film4.js`; frames 0-78 and 1176-1204 are new, `tools/join4.sh` joins them with version 3. Result: `deliverables/titanic-samaya_share_v4.mp4` (1205 frames, same sound). Version 3 stays as it is.

## Version 5: one straight fall
The owner found v4's zoom into the ship odd and wanted to be with the two of them just after 1 s. v4 also had one wrong frame (73: the camera was inside the ship). `film5.js` + `w0b.js`: we look at the two of them from the first frame, the distance shrinks in one breath, through the middle of the skylight, there by about 1.2 s; "Ankichi mun" stands in the room and he draws while it is sung. `cabin.js` only got optional arguments. Join: `tools/join5.sh`.

## Version 6: the fall on a slant
The owner felt v5 "just dipped in" from straight overhead (80 degrees) and asked for 65-75. `film6.js` + `w0c.js`: from behind and above at 60 degrees (reads as about 65 with the wide lens), starting closer (1500), eased softer, the tilt to the room spread over .75-1.68 s so fall and tilt are one move. Clouds that stood in the way of the rise at the end are left out. Frames 54-194 are v5's. Join: `tools/join6.sh`.
