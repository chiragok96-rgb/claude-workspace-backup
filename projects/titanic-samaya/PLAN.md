# Titanic x "Tu Dhire Dhire Chal Re Samaya" - plan

40 s, 1080x1920, 30 fps. One camera, no cuts, last frame = first frame. Status: film made (`film.js`), storyboard approved by the owner.
Worlds: `w1.js` sky + bow, `w2.js` ice + rain, `w3.js` night sea, `w4.js` the promised day + her room, `w5.js` deep + wreck turning new + staircase. Tools: `flow.js`.
Render: `node shoot.mjs --film --k 1 --j 4 --q "txt=new" --o F` (resumes; add `--from A --to B` for a part), then `sh finish.sh F audio/song.mp3 out.mp4`.
Checks: `python3 tools/scan.py F` (jumps), `Q=txt=new node tools/safe.mjs` (words inside the safe area).
Storyboard stills: `storyboard/storyboard-1..3.jpg` (sheets), `storyboard/01..13.jpg`; from `board.js`.

Changed after approval: "Mora baki ayusa" is now written by one line of golden light that runs from his palm to her heart (no game look). The second "Dhire dhire chala re samaya" is a waltz: her turn lifts the rose petals and the words appear in gold in the marble around them.

How places join: `film.js` `trans`. `fx` = both worlds full frame joined by a shader (paint, ripple, dawn, dark). `host` = one world is seen live through an opening in the other (crack in the ice, the diamond, the glass dome).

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
| 1 | 0.0-1.9 | Ankichi mun | aerial, golden sea, the ship | foam of the wake | dive past the funnels to the bow |
| 2 | 1.9-4.0 | Chhabi tara | he draws, she stands at the rail | handwriting on the page | her drawn eye turns, the page's sky becomes the real sky |
| 3 | 4.0-7.4 | Hate ranga tuli dhari | flying pose, brush paints the sky | paint strokes | last blue stroke spreads and turns the sky to night |
| 4 | 7.4-10.8 | Kemiti chiribi taku | iceberg, he holds the picture | carved in ice, torn by the crack | camera goes into the crack, ice melts to rain |
| 5 | 10.8-13.3 | Barasare oda kari | rain, his coat over both | ink running down the wall | follow a drop into the puddle, puddle is the sea |
| 6 | 13.4-16.6 | Mana kuhe debi taku | carved door, freezing sea, ship going down | stars | the heart in his hand opens into ten |
| 7 | 16.8-20.0 | Mora baki ayusa | life bar empties into her | red glowing glass | last heart rises, becomes the sun |
| 8 | 20.2-23.4 | Ta sathire gote dina | pier, horse ride he promised | bulb sign | the day freezes into a photo on her bed |
| 9 | 23.6-26.5 | Mora sahe barasa | old Rose, 100, quilt of 100 hearts | stitching | the diamond slides off the quilt into water |
| 10 | 26.7-29.8 | Andhara taku daba luchei | diamond and drawing sink, dark climbs | lit only near the diamond | follow the blue light down |
| 11 | 30.0-33.2 | Lage bhari bhaya | the wreck, Jack with the light | rusted letters on the bow | light sweeps the wreck, rust turns to oak and gold |
| 12 | 33.5-36.9 | Tu dhire dhire chala re samaya | grand staircase, one step per word | gold on the oak wall | they reach us, camera tilts up past the clock |
| 13 | 37.1-40.18 | Dhire dhire chala re samaya | hand in hand, looking up | stained glass in the dome | through the glass, gold sky = frame 1 |

## Fixed facts
- Ship: 269 x 28 m, four raked buff funnels with black tops, two masts, crow's nest, forecastle, well decks, bridge wings, A deck glazed forward and open aft, boats in two groups a side, name on the bow, red below water.
- Staircase: oak, iron and gilt rail, cherub lamp, glass dome, clock between the two winged figures. Clock shows 2:20.
- Script is romanised Odia. Every phrase is one string in `board.js`, so an Odia-script version needs an Odia font per line and no scene changes.
- Text stays inside x 40-1040, y 250-1470. Faces stay clear.
