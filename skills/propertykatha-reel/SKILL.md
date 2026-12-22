---
name: propertykatha-reel
description: Make a PropertyKatha reel (Odia property/land/legal explainer, vertical 1080x1920) from a voiceover and script, in the channel's fixed house style - a one-take camera gliding over a 3D desk where deeds, stamps, offices and brass figures come alive. Use for any PropertyKatha, plot, patta, registry, mutation, Bhulekh or property video, or when asked for "the same style as the Registry vs Patta video".
---
# PropertyKatha reel

Reference film: `propertykatha/the-name/` in the `claude-workspace-backup` repo (approved: "too great"). Reuse its code and look; invent new scenes and metaphors for each new script. If the folder is missing, get the repo first. Never overwrite it: copy it to `propertykatha/<new-name>/`.

## House style (same in every video, so the channel is recognisable)
- **Look:** warm, premium 3D miniature world on one long wooden desk. Palette: ivory, laterite red, gold, deep brown. Never cartoonish, no emoji, no sticker fonts, no blue/purple.
- **Style mix** (names from the `explainer-video` skill): `finance-diorama-3d` leads (~70%), `lemmino-noir-dossier` (~20%: dark town, gold route), `magnates-corkboard` (~10%: red thread, red circles only).
- **One take:** one camera, no cuts or pops. It glides, cranes and pans; scenes rise from, or sink into, the desk. No Ken Burns on stills.
- **Motion in every frame:** palms sway, figures hop like board pieces, paper curls, dust drifts, watch ticks, camera always drifts.
- **One visual metaphor per spoken phrase**, plus one idea running through the film (reference: the gold name that won't stick, then finally stays).
- **Cast:** Ram Babu = brass figure, red gamcha, round spectacles. Old owner/objector = dark walnut, turban. Buyer = ivory.
- **Light tells the story:** lamp = calm, dark = question, cold = trouble, night = the process, dawn = the solution, day = office/end card. Problem first, solution after about 60%.
- **Hook:** frame one is a finished, beautiful picture with a question caption. The biggest hit (stamp slam) lands by about 5 s.
- **Captions:** 2-4 key words in Odia script, white with one gold word, small spaced English label below. Clear of the top 250 px and bottom 450 px. Numbered badge for steps. Nothing may cross a caption.
- **End card:** Ram Babu's plot with a house, slow camera pan, logo, PropertyKatha, Follow, held to the last frame. No loop needed.
- **Sound:** voice first, foley matched to the picture, very soft sparse piano. Export a piano version and a no-music version.

## Workflow
1. **Setup:** in the new folder run `npm ci` and `python3 fetch_assets.py` (CC0 Poly Haven, ~120 MB). `pip install numpy scipy pillow sherpa-onnx`. Work in the cloud, never on the owner's computer.
2. **Time the voice:** `ffmpeg -i vo -af silencedetect=n=-34dB:d=0.12 -f null -` gives phrase edges. `tools/asr.py` (sherpa-onnx-whisper-turbo from the k2-fsa GitHub releases) matches words. Tell the owner about any line spoken but missing from the script.
3. **Fact-check** legal claims, office steps and menu names by web search. List what could not be confirmed. Names, plot and case numbers are fictional samples; the phone page is a generic design, never a copy of a government site.
4. **Shots:** write `panels.js`, one entry per phrase (`t, vo, en, see, snd, cap, light, cam, build`).
5. **Storyboard only if asked:** `node render.mjs --s 16 --k .75 --o frames`, `node sheets.mjs`, then wait for approval. `sheets.mjs` and `talking.py` expect 34 shots and the old titles; update them.
6. **Animate:** `sets.js` holds one `S(name,x,z,from,to,build)` per place on the desk and returns `update(t)`. `movie.js` holds the camera (`HOME`, `OFF`, `CAM`, `TRAV`, `HOLD`), light moods, captions and end card. Update `DUR`, and 66.3 in `shoot.mjs`, `score.py`, `mix.sh` and `finish.sh`.
7. **Check cheaply:** `node shoot.mjs --k .3 --s 4 --o DIR 0 1.5 2.4 ...` then `python3 tools/tc.py DIR sheet.png 10`. Look at every phrase middle and every transition. Then a draft of all frames: `node shoot.mjs --film --s 3 --k .3 --r 1 --j 4 --o DIR` and `python3 tools/scan.py DIR` (jumps, still moments).
8. **Sound:** set cue times in `score.py`, run it, then `sh mix.sh VO -8 -12.5 audio/mix_piano.wav` and `sh mix.sh VO -8 off audio/mix_nomusic.wav` (-14 LUFS, peak <= -1.5 dB).
9. **Final:** `node shoot.mjs --film --s 9 --k 1 --j 4 --an 4 --o F` (about 65 min for 66 s on 4 cores, in the background, no tokens; it resumes and skips finished frames). Then `mkdir -p out; sh finish.sh F`. To patch, delete only the bad frames and run it again.
10. **Deliver:** check duration, loudness and a contact sheet, send both MP4s, be honest about flaws. Commit the source, not `assets/`, `node_modules/` or videos.

## Reusable parts
- `papers.js`: patta, sale deed, loan form, Form 3, case file cover, objection letter, calendar leaf, plates, name slips, phone screens, ink stamps, gold text.
- `kit.js`: paper with curl, true magnifier, pen, stamps, figures, palms, land, house, bank, government office, night town, thread, coins, phone, scroll, gold flakes.
- `sets.js` helpers: `kf` (keyframes), `walk`, `strike` (stamp slam), `live` (paper whose print changes), `setLens`, `drawTube` (thread tying), `slabRoute` (gold road), `sway`, `curl`.

## Mistakes already made (do not repeat)
- Action must land while the camera holds; stamps clear within 0.6 s so the print can be read.
- Objects enter low from the side, never falling past the caption.
- Neighbouring sets show up during glides: hide leftovers, and keep stacked papers at clearly different heights (the 48 s bug).
- Lights ramp up; no strobe flicker. Offices stay dark until switched on.
- Shots under 1 s need short travel times (`TRAV`), or nothing is seen.
- Never send a video before its encode has finished.
- Keep tokens low: small contact sheets, one round of fixes, patch frames instead of re-rendering.
