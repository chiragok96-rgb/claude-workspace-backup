# Sili Sili Pabanare (block world, 37.8 s)
Owner asked for the finished film straight away: no storyboard. New story, new places; nothing reused from Kabata Khola or Jadu Guni.
Idea: one love story told by a red ribbon and a blue one. Red is hers, blue is his. The ribbons tie her braid, the gift, the sky, the churning rope and at last one shawl for two.

| line | what is seen |
|---|---|
| (music .0-.8) | river bend from the air, steady slow push, sudden plunge, stillness on the girl exactly on SILI |
| Sili sili pabanare | the breeze: every pinwheel, reed and petal answers it |
| chuti udigale / sajadibi kemiti | her ribbon flies off, hair streams across the frame; he catches it and braids jasmine into her hair |
| Dhire to kana pakhare ani mu khunchi debi | slow: the hibiscus travels to her ear and is tucked in; the lens dives into the flower |
| Tiki nikhi jani tate bhala paibare bahaduri kemiti | a wall of drawers, one per little thing of hers; all light up, hers opens, they become a heart; he flies past with a cape and lands on one knee |
| Upahara bhali tate mu kholuthibi | a gift that keeps opening, layer after layer. Her line: she pulls the ribbon, and he springs out of it with the night sky as her gift |
| Chiki miki sapanara nali neli jodidei bandhineba akasaku ame duhen nijapain | the star cloth he threw is the sky; red and blue ribbons twist into one rope, tie the sky like a bundle, and it lifts them |
| Janha nain tara prema ku phentiki | inside the tied sky: the moon bows into the pot, stars pour in, two half hearts drop in, all is churned to foam |
| Mencha mencha sapana mora | dollops of that foam, each with a dream on top |
| sakalara sita kakara | sunrise at the same river bend, shivers, one shawl, mist turns to dew |
| To muhanre bindu bindu se lage | dew falls on her forehead drop by drop and stays as a bride's sandal dots; the last drop holds the first picture, dive in = loop |

- `film.js` = `c1.js` (t1, t2) + `c2.js` (t3, t4) + `c3.js` (t5, t6); shared parts `kit.js`, the river bend `world.js`. Time is song seconds, film starts at 0.
- `px/*.jpg` = first frame of the next scene, stored raw, shown inside the flower, gift paper, star cloth, balloon, foam and dewdrop. Rebuild with `sh tools/px.sh` whenever the first frame of a scene changes.
- Word times: `audio/words.txt`.
- Render: `node shoot.mjs --film --k 1 --j 4 --o DIR`, then `sh finish.sh DIR audio/song.mp3 out/sili-sili-voxel.mp4` (ffmpeg 7+ on PATH).
- Text check without rendering (a few seconds): `node tools/safe.mjs` lists every word that leaves x 40-1040 / y 250-1470 while it should be readable (words flying off during a dive are expected).

## Lettering (v3)
`letters.js`: every word is an object of its scene; add `st:` to a `W(...)` call. `?txt=0` = the earlier cube lettering.
Flags (Sili Sili Pabanare, blown off on CHUTI), satin ribbon (Chuti Udigale, Nali Neli), jasmine and marigold (Sajadibi Kemiti), jewellery on gold threads (Dhire to kana pakhare), drawer plates (Tiki Nikhi Jani), foil balloons tied to the gift (Upahara bhali tate), letters flying out of the gift (Mu kholuthibi), star studs (Chiki miki, Tara), two-colour rope (Jodidei), moon (Janha), piped cream (Phentiki, Mencha), ice (Sita kakara), dew hanging from the branch (Bindu bindu), red enamel and gold (the key words).

## Storyboard v4 (waiting for the owner's approval)
The v3 lettering above was rejected before its render finished: it still read as signs added on top. New rule: the place itself is the page; one or two colours per scene; the couple make the words.
`board.js` = 18 stills of the redesigned scenes (`node shoot.mjs --film-file board.js --k .67 --o DIR 101 111 ... 271`), sheets in `storyboard-v4/`. `fonts/allure-line.json` = single-line script (EMS Allure, OFL).

## Lettering test (waiting for the owner)
Storyboard v4 was rejected (too minimal). The v2 visuals stay exactly as they are; only the lettering changes. `?txt=cut` = one rounded hand-cut letter for the whole film, cream with a wood edge, red for the key word. Comparison in `lettering-test/`. To do if approved: fewer threads, UPAHARA on the palace roof, BINDU only from the branch, a better colour for KHOLUTHIBI on the red wall, KEMITI clear of him, margins.

## Words painted into the scene (`?txt=in`, waiting for the owner)
The hung letters (`txt=cut`) were rejected as clumsy. Owner's own examples: MU KHOLUTHIBI flat on the floor, PHENTIKI on the pot, revealed as it turns; fewer colours, above all in the opening; TATE / BAHADURI / KEMITI on the drawer wall stays; the red cape must not mix with the red wall.
`inlay.js`: `paint()` = flat coat of paint on a surface, lit by the scene, revealed on the singing. Opening: sail of a boita (`boita()` in `world.js`), calmer pinwheels, flowers and kites. Palace: UPAHARA BHALI TATE on the wall, MU KHOLUTHIBI on the floor. Sky: CHIKI MIKI SAPANARA in small stars. Pot: JANHA / NAIN TARA / PREMA KU / PHENTIKI round the belly, it turns. Morning: MORA SAKALARA on the sun. Shawl: TO MUHANRE / BINDU BINDU / SE LAGE. Cape is cream.
Still to do: NALI NELI JODIDEI, BANDHINEBA AKASAKU, AME DUHEN NIJAPAIN, MENCHA MENCHA SAPANA (sail again), SITA KAKARA; shawl words must appear on the singing; ending dive with the new camera height; rebuild `px2/`; margins; TIKI NIKHI JANI check.

## Lettering designed line by line (`?txt=new`, storyboard v5, waiting for the owner)
`txt=in` (boat sail, same font everywhere) was rejected: covers the sky, one font, red on red; only the star CHIKI MIKI was liked; red cape and the branch must stay. `type.js`: `T()` = smooth solid type, a typeface + material per phrase (fonts in `fonts/`, all open licence). Scenes are v2's. Changes: calmer pinwheels and kites, no white wind line, heart of drawers lights gold so the red cape stands out.
Before the final: lower BAHADURI (it sits above y 250), entrance/exit overlaps (UPAHARA leaving while MU rises), slight fade instead of shrinking letters on BHALA PAIBARE, `safe.mjs`, rebuild `px2/`, all joints.

## v3 delivered: `out/sili-sili-voxel-v3.mp4` (`?txt=new`)
Rule from the owner: letter each word the way people really write it in that place (bold paint on a wall, white patterns on a pot, flowers for decoration, one letter per drawer), never one stylish font everywhere. KHOLUTHIBI stands in 3D, then lies down as paint on the floor. First-frame pictures for this version: `px3/` (`sh tools/px.sh px3 "txt=new"`). Margins: `Q="txt=new" node tools/safe.mjs`.
