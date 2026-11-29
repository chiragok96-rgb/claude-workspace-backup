# PRATHAMASHTAMI — "BHARA" (ଭାର → ଭରସା) — treatment v1 (storyboard stage)

Owner's own Odia VO, 70.6 s (`audio/vo.mp3`), younger sibling's POV. Loops. 34 lines mapped (Whisper phrases `ph.npy` + the owner's transcript).
Reading: **ଭାର** = the uncle's gift-load, carried on a shoulder pole, AND the load of the house the eldest later carries. The VO turns ଭାର into ଭରସା.

## Spine
1. **The pool of light**: the dawn sun-patch falls only on the eldest (hook); at each "ବଡ଼" it closes round him (3 different beats); at the end two lamps light the floor for both.
2. **The pole**: uncle's bhara → Srimandir procession → the boy's shadow carries it → the man carries it → three words inlaid in gold → baskets become lamps.

## Carriers (none repeats Manabasa's visible devices)
hook → crane up the wall into the sunrise → Srimandir watercolour → push to the gate → into a white kurta that is Aai's sari (cloth, no wipe edge) → bund at golden hour (shadow carries the pole) → pan away, banyan passes the lens, the man walks out → lit hut doorway blooms → macro palm → run up his arm to the pole (3 gilded words) → down the rope into the basket's glow, pull back → night courtyard (mirror of the hook) → baskets turn to lamps → 2.5D tilt to the floor → two hands, two enduri → loop (tilt back up to the dawn window).

## Decisions flagged for the owner
- Eldest = a son (boy → man, shown in clear profile, never frontal); younger = a daughter (girl → woman).
- Final shared enduri (one each) is my addition to the script.
- "Aai" is drawn as the grandmother (old woman, white sari). If Aai means mother in the owner's dialect, redraw younger.
- Niali bhara: sources say it goes to the whole Srimandir trinity and the maternal link to Balabhadra is disputed, so no deity face is shown; the procession arrives at the Singhadwara.
- Captions: English gloss, Cormorant Garamond + one gold italic word, y <= 1470; Odia only in-picture (title, the 3 words on the pole, slate ଅ ଆ ଇ).

## Code
`film.js` (timeline, captions, grain) · `sc_fig.js`/`sc_fig2.js` (figures: girl, boy, man+pole, Aai) · `sc_court.js` (courtyard, props, cast shadow) · `sc_puri.js` · `sc_bund.js` · `sc_end.js` (macro strip, night courtyard, floor) · `sc_tilt.js`.
Stills: `node core/render/still.mjs /home/user/prathamashtami <t…> --size 1080x1920 --out storyboard --prefix t_`.
