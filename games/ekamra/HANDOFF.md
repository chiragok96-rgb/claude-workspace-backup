# EKAMRA (ଏକାମ୍ର): handover for the next chat

Read this whole file before touching the game. It holds what the owner wants, what was learned, how to work, and what to improve.
Goal from the owner: **improve it, never make it worse.** Written at version 2.0 (31 Dec 2026).

## 1. What it is
An open-world action game for phones (GTA-like in spirit; that name must never be the title or appear in it), set on the real streets of Bhubaneswar from Old Town / Lingaraj to Rajmahal Square.
Everyone wears native Odia clothes; all voices are Odia. 8 story missions, taxi work, police, fights, radio, day/night, rain.
Plain web code (three.js r188, WebGL2, no build step) in `web/`; the Android app wraps the same files.

## 2. What the owner asked for (keep to all of it)
1. "Extremely realistic": light, shadow, water on the road, people, vehicles, everything. This is the main goal.
2. **Map accuracy is the most important thing**, above all around Lingaraj. The owner knows the area very well and will spot wrong lanes.
3. **Landscape 16:9, phone only.** A laptop version comes later, only when asked.
4. Vehicles must be whole and correct (version 1 had cut-off tyres). Riding must be easy with one thumb.
5. Walking is the default and must look like walking; running is a separate button.
6. Real native Odia wear and real Odia lines. Clean, classy type; never childish or sticker fonts.
7. The owner is not a developer: decide yourself, do not ask for approvals, use few tokens, reply short and plain, be honest about flaws. Look at pictures before saying something is good.
8. Nothing is ever installed on the owner's own computer.
9. The owner mentioned an "extremely realistic" picture as the target look. It never arrived in the chat. If they attach it, match its light and mood (reference only, no copying).

## 3. State at 2.0
Done: landscape screen (an upright phone gets a turned page), map corrected against satellite pictures (5.1k false buildings out, 7.2k missing in, temples/tanks/roads/lion-gate court moved), 17 vehicle types with new wheels, glossy paint, one-thumb riding with obstacle help, real walk and run, wet roads with reflections, contact shadows, sun rays, softer trees and stone.
Tests passed: all 8 missions, real-touch walk/run/ride/exit in both phone positions, 70 s hopping drive with flat memory, sound levels, menus. Clumsy-thumb ride 100 s: motorbike 1 bump, scooter 2, auto 7, no falls.
Cost per frame while driving (calls / triangles): Fast 209/355K, middle 290/524K, best 373/788K.

**Not proven or not good yet**
- Never run on a real phone; speed there is unknown. First ask the owner how it ran and on which phone.
- House and shop fronts are not copies of real ones. Vaital Deula's position is a best reading; small shrines are unchecked.
- People and trees still look like a game up close. The auto's body is plain. Large open ground looks empty in places.
- No laptop layout.

## 3a. Map and Bindu Sagara pass (1 Jan 2027)
The owner said the map felt made up. Checked against a satellite picture of **13 January 2026** (0.34 m, Esri/Vantor) and visitors' photographs (one of April 2026, the rest 2022-2024 or undated). Roads, lake edge, tanks and the Lingaraj wall line up; what stood beside the roads was wrong.
- **Rebuilt from photographs:** Bindu Sagara with red laterite steps, lily beds, floating fountain (colour show 18:36-21:00), green cabin, light rings; Jala Mandira island; Kedareswara and Gouri; small ghat shrines; red earth round Sukasari; the sellers' umbrella rows and white corner pavilion at Lingaraj; Ananta Basudeva's laterite yard. 402 trees in hand-drawn groves replace invented houses.
- **Life by the clock** (`web/js/fair.js`): 78 carts in 23 groups, bathers in the morning, food row lit in the evening, empty at night.
- Parked vehicles and transformers can no longer stand in the carriageway (about 465 removed). `python onroad.py` lists anything that does.
- Lane walls stand only where a real yard is behind (8,209 to 4,185): the old ones blocked shop fronts and trapped riders.
- Mission 8: Tiger now waits for a rider who fell behind (it used to fail at once), and goons walk round bikes and carts.
- All 8 missions, touch in both positions, rides, menus, sound and memory pass. Driving cost (calls/triangles): Fast 210/375K, middle 270/489K, best 330/573K.
- The menu error "reading 'p'" was seen once earlier and never again; cause unknown.
- Riding buttons no longer touch; radio moved away from the steering thumb.
- `fix.py` has new lists: `GROVE`, `EARTH`, `SHRINE`, `WALLS`, `TANK`, `END`. After a change to roads run `01_map.py` first, then `map.sh` and `post.sh`.

**Street View is not checked.** Google refuses its pictures to the cloud browser (403); do not disguise the browser. Ways that work: the owner's Google Map Tiles API key saved as a network secret (host `tile.googleapis.com`, header `X-Goog-Api-Key`), a shared computer folder, or best, a walking video from the owner. Look only, never copy or trace.
**Still generic:** most house and shop fronts, Gourishankar (place not found), Mukteswar garden details, Markandeswara walls, everything north of the lake.

## 4. Best next improvements (in this order)
1. Owner's corrections of lanes and places (section 7 tells how).
2. Real phone speed: tune `guess()` in `main.js` and the tier table.
3. People up close: faces, skin, hair, cloth folds (`people.js`, `pipeline/people/`). More different people.
4. Trees up close, tank water, the auto body, more street life on the empty ground near Lingaraj.
5. Better house fronts on Rath Road and around Bindusagar.

## 5. Start working
```bash
git fetch origin claude/sharp-davinci-n6ujj3 && git checkout claude/sharp-davinci-n6ujj3
bash games/ekamra/source/setup.sh        # makes /tmp/ekamra with sources, tools and Python (about half a minute)
bash games/ekamra/source/setup.sh all    # also 3D model tools and Blender module (vehicles, people, animals)
```
To see the game, serve `web/` with any web server. Options: `?tier=0|1|2` quality, `?skip=1` no opening, `?new=1` fresh save.

### Test tools (run from `/tmp/ekamra`, first `export PAGE=index.html`; pictures land in `shots/`)
| Command | Does |
|---|---|
| `bash look.sh NAME TIER HOUR WET x z x2 z2 [height] [99]` | street picture from (x,z) to (x2,z2); 99 = exact spot. `lk_NAME.log` has errors |
| `bash tp.sh NAME x z HEIGHT` | overhead picture |
| `bash veh2.sh` / `bash ppl.sh ...` | all vehicles / a row of people |
| `bash wk.sh`, `bash rd.sh` | walking strip / clumsy-thumb rides |
| `bash m2.sh` (missions 1-5), `n6.sh` (6,7), `n8.sh` (8,3), `m4b.sh` (all of 4) | play missions with a bot; results in `m*.log`, look at `"done"` |
| `node touch2.mjs 844 390` and `390 844` | real touches: walk, run, ride, get off. **Mouse tests hide bugs, always use this** |
| `node menus.mjs 844 390`, `node snd.mjs 844 390`, `node op.mjs` | menus, sound levels, title and opening flight |
| `bash pf.sh`, `bash soak.sh`, `node prof.mjs` | cost per tier, long drive memory, time per function |
| `node evb.mjs evb.js out.json` | lists shaders that fail to compile, with the reason (must print 0) |
At most 4-5 browsers at once, and never two mission scripts together (memory runs out).

## 6. How the code is laid out (`web/js`)
`main.js` loop, menus, start. `view.js` landscape page and touch turning. `input.js` thumb, `player.js` walk/ride/camera, `hud.js` screen. `world.js` all per-frame work. `engine.js` render passes (shadow, contact shadow, reflection, sun rays, final look) and shared light code. `city.js` + `citybuild.js` streets and buildings, 100 m tiles, built in a worker. `temple.js`/`temples.js` temples. `trees.js`, `wires.js`, `extras.js`. `folk.js`/`body.js`/`people.js`/`herd.js` people and animals. `cars.js`/`inst.js` vehicles. `nav.js` roads for traffic, `solid.js` walls to bump into, `law.js` police and fights, `story.js` missions, `lines.js` Odia lines, `sfx.js` sound.

Rules of the world: x = east, z = south, metres; origin UTM 45N (378425, 2239460). Heading h: forward = (sin h, cos h); car model turn = h - 90 degrees. Traffic keeps left. In `nav.at`, positive offset = left.

Places (x, z): Lingaraj tower (-258,1161), lion gate (-180,1192), start (-112,1006), Mausi's stall (-63,921), Ananta Basudeva (-35,925), Vaital (-383,721), Mukteswar (467,701), Rajarani (787,615), Kalpana (580,-1030), Rajmahal (85,-1420).

### Traps already paid for
- Shader pieces are changed with text replacement (`world.js` environment map). If you edit `lit`/`emit`, check that the replacement still hits, or night ground turns white.
- A shader that fails to compile shows only as "program not valid" in the log. Run `evb.mjs` after every shader change.
- Contact shadow must read depth at exact pixel centres, or dark lines appear.
- Reflections are switched off on grass through `g_cov.webp`; without that, lawns look like water.
- Satellite pictures show tall things leaning north-west by about 0.25 of their height: use the foot, not the top.
- Map temple points from open data are only right to 20-30 m; check each on the picture.
- After any map rebuild, look at the start place, the stall and every mission stop: parked things may block them.

## 7. Changing the map
All hand corrections live in `pipeline/fix.py`: `TEMPLES` (name -> x, z, angle, clear radius; `None` = remove), `PAVE` (paved courts), `KEEPZ` (areas whose buildings must stay), roads and removals. Then:
```bash
bash /tmp/ekamra/map.sh      # 4 minutes: 02_world, 03_dress, 04_pack  ("map.sh 3" skips the first, 90 s)
bash /tmp/ekamra/post.sh     # half a minute: walls, props, lanes, street things (always after map.sh)
```
Checked: from the files saved here this gives exactly the saved `web/data`, byte for byte.
`python ovl.py out.jpg x0 z0 x1 z1 scale` draws the map over the satellite picture. That needs the pictures, which are not saved here: `satall.py` fetches them again (Esri World Imagery). To read new land cover: `run.py 0 1`, then `cover.py` (OpenEarthMap UperNet model from Hugging Face in `seg/m`).
Google Maps, Earth and Street View may be **looked at** to check a place; do not copy or trace them into the game.

## 8. Vehicles, people, voices, sound
- Vehicles: `source/vehicles/glb` (CC BY models, authors in `web/credits.html`), settings per type in `pipeline/models/vehicles.mjs`, wheels in `wheels.mjs`; build with `bash veh.sh`, then `packtex.py veh .../vehicles_tex.bin 1024 1 <names in the order of veh.sh>`. After a rebuild, the pulsar texture needs its purple cowl turned dark again (pixels with blue and red clearly over green -> dark grey).
- People: Microsoft Rocketbox bodies (MIT) in `source/people`, clothes and weaves by `pipeline/people/*` (`pp.sh`). Skin/cloth work pictures (123 MB) are made again by `ptex.py`. Animals: `beast.sh` needs the Rocketbox animal folder from GitHub.
- Voices: 57 lines, all computer-made people, no real person cloned. Text and speaker in `source/voice/lines.json`, the steady voice of each person in `source/voice/ref`, generator `gen.py` (OmniVoice inside VoiceStudio), then `pipeline/19_voices.sh`, `17_sound_list.py`. Keep the same `ref` files so characters keep their voices. Two processes with 2 threads each is the fastest on 4 cores.
- The voice model is **non-commercial (CC BY-NC)**: before selling the game or running ads, replace `web/snd/vo`.
- Textures: Poly Haven / ambientCG (CC0); `source/tools/tex/dl.py` fetches them again. Street sounds: FSD50K CC0 clips.

## 9. Android app and private link
- `android/Ekamra.apk` is still version 2.0, without the 1 Jan 2027 map pass (needs the signing key). Build: `EKAMRA_KEY=<password> sh android/build.sh <work dir> <key store> <out.apk>` (Ubuntu packages aapt zipalign apksigner dalvik-exchange libandroid-23-java, and a JDK). Raise `versionCode` in `AndroidManifest.xml` each time.
- The signing key is **not** here because this repo can be read by others. The owner has it as `ekamra_signing_key.zip`; ask for it. With another key the old app must be removed first and saved progress is lost.
- The private play link belongs to the account that made it (1 Jan 2027: artifact `28e60974-632f-4b4a-9644-5368456bd813`; the older `0202f065-0d90-482d-9b19-87daef4114bc` is in another account). From the same account update it (list its files first, send the changed ones). From another account create a new one from `web/`; do not use a public link, large data files are not served there.
