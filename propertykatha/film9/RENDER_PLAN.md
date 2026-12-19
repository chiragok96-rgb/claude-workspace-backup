# film9 full render - 1989 frames @ 0.72 scale (777x1382), 12 samples

Cloud concurrency limit observed: **9 helper sessions at a time** (part 10 was refused at create).

## Assignment
- Helpers (56-frame parts, branch `render-m9-p<N>`): parts 1..31 = frames 0..1735
- This container (direct into `film9/cycles/`): frames 1736..1988 (253 frames)

## Part -> frames
part k = (k-1)*56 .. k*56-1
1:0-55 2:56-111 3:112-167 4:168-223 5:224-279 6:280-335 7:336-391 8:392-447 9:448-503
10:504-559 11:560-615 12:616-671 13:672-727 14:728-783 15:784-839 16:840-895 17:896-951 18:952-1007
19:1008-1063 20:1064-1119 21:1120-1175 22:1176-1231 23:1232-1287 24:1288-1343 25:1344-1399 26:1400-1455 27:1456-1511
28:1512-1567 29:1568-1623 30:1624-1679 31:1680-1735

## Waves
- wave 1 (live): parts 1-9
- wave 2: parts 10-18   (session for part 10 already exists, parked - wake with one message)
- wave 3: parts 19-27
- wave 4: parts 28-31

## Collect
`bash propertykatha/film9/collect9.sh <N>` unpacks branch render-m9-p<N> into `film9/cycles/`.
Local tail needs no collection.

## Then
1. verify 1989 PNG + 1989 JSON in cycles/
2. pixel-compare every helper's check frame 1085 against each other
3. seam scan at every part boundary
4. `CONSUME=1 python3 ov9.py cycles final`  (frees disk as it goes)
5. encode via compose9.sh (adapt: CONSUME empties cycles/, so skip its pre-check)
6. huashu gate, then deliver

## revision (wave 3 onwards)

The local container renders at ~98 s/frame while it is also doing tool work, so the
tail 1876-1988 would have taken ~3 h and become the critical path. It was handed to
helpers instead as two extra parts, and this container now stays free for collecting
and compositing:

    part 32 = frames 1876-1931
    part 33 = frames 1932-1988

Locally rendered and already in cycles/: 1736-1875.

    wave 3: parts 19,20,21,22,23,24,25 + 32  (8 started)  and 33 parked by the limit
    wave 4: parts 26,27,28,29,30,31

A session refused for the concurrency limit is NOT re-created - it keeps its prompt and
is woken with a single send_message once a slot frees.

Seam check before compositing: `python3 seam9.py cycles` - it reports the frame-to-frame
mean difference at every part boundary as a robust z-score against the whole film, so a
helper that disagreed about the scene shows up as a pop.

## IMPORTANT: regenerate anchors AFTER the last collect, before compositing

anim9.py now exports `bkf0..bkf3` (the bank fascia panel's four projected corners) and `bkk`
(how far the bank has grown). ov9.fascia_sign letters that panel in true perspective, which is
what makes the bank read as a bank instead of a grey slab.

The helpers were started from a commit WITHOUT those keys, and collect9.sh untars each part's
json.tar over cycles/ - so collecting always restores the old anchor files. Therefore:

    1. collect every part first
    2. then, locally:  ANCH=1 /home/user/bpyenv/bin/python anim9.py cycles 0-1988 1 4
       (anchors only - no Cycles pass; ~0.4 s/frame, about 13 min for all 1989)
    3. verify:  python3 -c "import json;print('bkf0' in json.load(open('cycles/f_00150.json')))"
    4. only then run compose9.sh

Pixels are unaffected by this change, so nothing needs re-rendering.
