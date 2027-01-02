# Order of work (saves hours)
1. Script approved. 2. Voice finished and approved (its length sets every other time). 3. Scenes, people check and sound, all judged on the quick draft (about 15 minutes for every frame). 4. Only then ONE full HD render, with nothing else running: about 4 seconds a frame on 4 cores, so 60 s of film = about 2 hours, 86 s = about 2 h 45. Tell the owner this time before starting.

# Before sending any video
- [ ] Law and steps checked; unconfirmed points told to the owner
- [ ] Words of the voice checked against the script; any mismatch told
- [ ] Draft of every frame watched as contact sheets (every transition, every phrase); `scan.py` shows no jump
- [ ] Nothing crosses a caption; no label or face cut; no hand on a face; feet on the ground
- [ ] People rules (`rules-people-and-reuse.md`) read against every person and house
- [ ] `check_mix.py`: voice on top, no two neighbouring moves alike
- [ ] First 3 s: finished picture, question on screen, something happens
- [ ] Whole island in one circle, then logo, PropertyKatha, Follow: name turns gold when spoken, button lights up on "Follow", no finger; no patch behind any caption
- [ ] File: 1080x1920, 30 fps, right length, -14 LUFS, peak at or below -1.5 dB
- [ ] Source committed and pushed; one new lesson written into the skill
- [ ] Honest list of what is still not perfect
- **Sun and words:** no bright sun, moon, cloud or palm behind the small English words, also while the camera moves. `sunTop()` in `red-footprints/onepaper.js` keeps the sun below the caption line by itself; reuse it.
- **Words and moves:** a caption is gone about 0.14 s before its line ends, so it does not hang over a moving camera.
- **Short pauses in the voice:** a camera move needs about 1.0-1.2 s. Let the next scene's first camera stop arrive about 0.3-0.5 s after its line starts (fraction .11-.18), and make the pause longer only where the first word is the action ("ନା।").
- **Whole-island shot:** its caption starts only when the island has sunk below the caption line (`WD[0]+1.12`), not while the camera is still rising.
- **Flicker:** two flat sheets at exactly the same height swap from frame to frame (steps of the house in Red Footprints, 0:00-0:07; the owner saw it at once). Never end two boxes at the same height: lower the inner one by .03. Test: brightness of a still area frame by frame, the second difference must stay under 0.5 (`tools/flick.py FRAMES from to`).
- **Faded greens and blues:** the owner likes the reds and yellows but called pale grey-green trees "extremely faded". Use deep greens (trees #3c6f41 #568a47 #78a552, hills #588643 #759c4e #93b068), blue-teal sky (#1f6c7d at the top, #7cb8ae lower), teal sari #2c7c7d, and less all-round light (`dome` .62, `ei` .29, `ki` 4.35). Level to reach: chroma .091-.095, p4 .33-.36, sd .134-.138.
- **Look at frame 10 and frame 30 at full size before the long render**, not only at frames where the action is complete: props ease into hands there.
- **Water, grass and thin lines:** shoot 4-5 neighbouring full-size frames and run `tools/flick.py`; above about 6 in one block it sparkles. Calm water: bump .75, roughness .20, env 1.35, picture blurred 2.5 px, flow speed .42.
- **Dust** is many small grains, never a few big balls (`dust` in `kite-string/acts.js`).
- `ps aux | grep shoot.mjs` before starting a render: an old draft still running halves the speed.
- **Look at each caption's last half second** (its end + .34 s is when it is fully gone), not only its middle: the camera lifting away put a dome and kites behind two captions. End the caption before the camera leaves.
- **Stopping a render:** plain `kill` on `node shoot.mjs` does not stop it (it starts new browsers). Use `kill -9` on your own process and its children, then check that none is left; two renders in one folder mix old and new frames.
- **Hands and arms: crop every person at full size, in every scene, before the long render** (in Kite String a hand target behind the shoulder made the arm look cut off, and only an HD crop showed it). A hand target must be in front of the body (z larger than the person's z) and to the side, never behind.
- **Tie a held tool to the palm** with `LOC(o,HP(person,hand,t))` in `kite-string/one3d.js`, not to the target the hand is reaching for: the hand can lag behind the target.
- To fix something while a render runs, copy the film folder to the scratchpad (link `assets`, `audio`, `node_modules`), fix and test there, then copy back.
