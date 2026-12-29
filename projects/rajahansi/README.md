# Rajahansi (look test, waiting for the owner's yes)
Song: "Rajahansi", 23.01 s, about 106 BPM. Block world stays; people are now rounded, soft-shiny toys.
- `toy.js`: HER(), HIM(), swan(). Smooth geometry only. `userData.pose(t,{f:{gx,gy,happy,open,smile,lidL,lidR,brow,pup},armL,armR,walk,hipX,headY,tilt,tail...})`
- `look.js`: 4 test pictures. `node shoot.mjs --film-file look.js --k 1 --s 8 --j 4 --o DIR 0.5 1.5 2.5 3.5` (then grade with the LUT from `tools/grade.py`)
- `out/look/`: the pictures sent to the owner. Other files are copies of the `jadu-guni-voxel` engine (that project is untouched).

## Look 2 (owner: nose and lips lower, more elegant, more contrast)
- `FACES` in `toy.js`: `sweet` (A), `elegant` (B, default), `odissi` (C). `toy_v1.js` = first face, kept for comparison. `look2.js` = portraits, pictures in `out/look2/`.
- What fixed the face: nose at y -.146 and lips at -.258, oval lower face with small chin, shaped nose (bridge, tip, wings), slimmer width, less flat light.
