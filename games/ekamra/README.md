# Ekamra (ଏକାମ୍ର): Old Town to Rajmahal

Open-world action game for phones, set on the real streets of Bhubaneswar, from Lingaraj temple to Rajmahal Square.
Everything runs in the browser (three.js, WebGL2, plain modules, no build step). The Android app is a thin wrapper around the same files.

**Working on it? Read `HANDOFF.md` first.**

- `web/` the whole game. Serve the folder with any web server and open `index.html`.
- `android/` the Android app. `EKAMRA_KEY=<password> sh android/build.sh <work dir> <key store> <out.apk>` (needs Ubuntu packages aapt, zipalign, apksigner, dalvik-exchange, libandroid-23-java and a JDK). Updates install over an older copy only if signed with the same key store.
- `pipeline/` the scripts that made the data: map, buildings, textures, people, vehicles, animals, sounds, music, voices. Their inputs, working tools and `setup.sh` are in `source/`.

Handy page options: `?tier=0|1|2` picture quality, `?skip=1` no opening, `?new=1` fresh save.

Main code: `main.js` game loop and menus, `world.js` everything in the city per frame, `city.js` + `citybuild.js` streets and buildings (built in a worker), `temple.js` temples, `folk.js` + `body.js` people, `cars.js` vehicles and traffic, `law.js` police and fights, `story.js` missions and taxi, `lines.js` Odia dialogue, `sfx.js` sound.

Map © OpenStreetMap contributors (ODbL), Overture Maps, Google Open Buildings (CC BY 4.0), Microsoft footprints. Full list in `web/credits.html`.
The voices were generated with a model licensed CC BY-NC 4.0, so this build is not for sale as it stands: replace `web/snd/vo` first.
