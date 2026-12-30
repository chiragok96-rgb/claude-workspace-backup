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
