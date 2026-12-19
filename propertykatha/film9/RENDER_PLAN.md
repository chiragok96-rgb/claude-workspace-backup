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
