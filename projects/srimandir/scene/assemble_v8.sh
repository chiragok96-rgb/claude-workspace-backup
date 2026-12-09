#!/usr/bin/env bash
# Final assembly. The v2 chunks already carry the restyled Odia subtitles burnt in by finish.py,
# so all that is left is: concat -> uniform retime 84.4 -> 91.44 s -> mux the Odia VO -> encode.
set -euo pipefail
export PATH=/home/user/tools/ffmpeg/bin:$PATH
REPO=/home/user/claude-workspace-backup
CH=$REPO/render-chunks
# 2026-12-09: assembly used to live under /home/user/srimandir, which worker_part.sh wipes with
# rm -rf on every part. Keep it outside that tree so a stray worker cannot delete the assembly.
WORK=/home/user/sri_assembly
VO=$WORK/mix_src.wav                             # voice + foley + bed, built by mix.py
SRC=/home/user/srimandir/audio/odia_vo_91s.wav   # the 91.44 s Odia recording mix.py needs
REC=$REPO/projects/srimandir/audio/mix_91s_v8.wav   # the mix rebuilt on the v8 build, committed as a fallback
OUT=$REPO/deliverables/Srimandir_Odia_v8.mp4
mkdir -p "$WORK"
# Chunk table for the v8 look-pass. Every part is a uniform 12-frame block (the last is 10), so
# the table is generated rather than hand-kept: 169 parts, frames 0-2025, gap-free by construction.
cat > "$WORK/chunks_v8.txt" <<'EOT'
v8_0000 0 11
v8_0012 12 23
v8_0024 24 35
v8_0036 36 47
v8_0048 48 59
v8_0060 60 71
v8_0072 72 83
v8_0084 84 95
v8_0096 96 107
v8_0108 108 119
v8_0120 120 131
v8_0132 132 143
v8_0144 144 155
v8_0156 156 167
v8_0168 168 179
v8_0180 180 191
v8_0192 192 203
v8_0204 204 215
v8_0216 216 227
v8_0228 228 239
v8_0240 240 251
v8_0252 252 263
v8_0264 264 275
v8_0276 276 287
v8_0288 288 299
v8_0300 300 311
v8_0312 312 323
v8_0324 324 335
v8_0336 336 347
v8_0348 348 359
v8_0360 360 371
v8_0372 372 383
v8_0384 384 395
v8_0396 396 407
v8_0408 408 419
v8_0420 420 431
v8_0432 432 443
v8_0444 444 455
v8_0456 456 467
v8_0468 468 479
v8_0480 480 491
v8_0492 492 503
v8_0504 504 515
v8_0516 516 527
v8_0528 528 539
v8_0540 540 551
v8_0552 552 563
v8_0564 564 575
v8_0576 576 587
v8_0588 588 599
v8_0600 600 611
v8_0612 612 623
v8_0624 624 635
v8_0636 636 647
v8_0648 648 659
v8_0660 660 671
v8_0672 672 683
v8_0684 684 695
v8_0696 696 707
v8_0708 708 719
v8_0720 720 731
v8_0732 732 743
v8_0744 744 755
v8_0756 756 767
v8_0768 768 779
v8_0780 780 791
v8_0792 792 803
v8_0804 804 815
v8_0816 816 827
v8_0828 828 839
v8_0840 840 851
v8_0852 852 863
v8_0864 864 875
v8_0876 876 887
v8_0888 888 899
v8_0900 900 911
v8_0912 912 923
v8_0924 924 935
v8_0936 936 947
v8_0948 948 959
v8_0960 960 971
v8_0972 972 983
v8_0984 984 995
v8_0996 996 1007
v8_1008 1008 1019
v8_1020 1020 1031
v8_1032 1032 1043
v8_1044 1044 1055
v8_1056 1056 1067
v8_1068 1068 1079
v8_1080 1080 1091
v8_1092 1092 1103
v8_1104 1104 1115
v8_1116 1116 1127
v8_1128 1128 1139
v8_1140 1140 1151
v8_1152 1152 1163
v8_1164 1164 1175
v8_1176 1176 1187
v8_1188 1188 1199
v8_1200 1200 1211
v8_1212 1212 1223
v8_1224 1224 1235
v8_1236 1236 1247
v8_1248 1248 1259
v8_1260 1260 1271
v8_1272 1272 1283
v8_1284 1284 1295
v8_1296 1296 1307
v8_1308 1308 1319
v8_1320 1320 1331
v8_1332 1332 1343
v8_1344 1344 1355
v8_1356 1356 1367
v8_1368 1368 1379
v8_1380 1380 1391
v8_1392 1392 1403
v8_1404 1404 1415
v8_1416 1416 1427
v8_1428 1428 1439
v8_1440 1440 1451
v8_1452 1452 1463
v8_1464 1464 1475
v8_1476 1476 1487
v8_1488 1488 1499
v8_1500 1500 1511
v8_1512 1512 1523
v8_1524 1524 1535
v8_1536 1536 1547
v8_1548 1548 1559
v8_1560 1560 1571
v8_1572 1572 1583
v8_1584 1584 1595
v8_1596 1596 1607
v8_1608 1608 1619
v8_1620 1620 1631
v8_1632 1632 1643
v8_1644 1644 1655
v8_1656 1656 1667
v8_1668 1668 1679
v8_1680 1680 1691
v8_1692 1692 1703
v8_1704 1704 1715
v8_1716 1716 1727
v8_1728 1728 1739
v8_1740 1740 1751
v8_1752 1752 1763
v8_1764 1764 1775
v8_1776 1776 1787
v8_1788 1788 1799
v8_1800 1800 1811
v8_1812 1812 1823
v8_1824 1824 1835
v8_1836 1836 1847
v8_1848 1848 1859
v8_1860 1860 1871
v8_1872 1872 1883
v8_1884 1884 1895
v8_1896 1896 1907
v8_1908 1908 1919
v8_1920 1920 1931
v8_1932 1932 1943
v8_1944 1944 1955
v8_1956 1956 1967
v8_1968 1968 1979
v8_1980 1980 1991
v8_1992 1992 2003
v8_2004 2004 2015
v8_2016 2016 2025
EOT

echo "=== chunk inventory ==="
MISS=""
TOT=0
: > "$WORK/list.txt"
while read -r tag a b; do
  f="$CH/part_$tag.mp4"
  if [ ! -s "$f" ]; then MISS="$MISS $tag"; continue; fi
  n=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 "$f")
  want=$((b - a + 1))
  if [ "$n" != "$want" ]; then echo "chunk $tag has $n frames, want $want"; MISS="$MISS $tag"; continue; fi
  TOT=$((TOT + n))
  echo "file '$f'" >> "$WORK/list.txt"
done < "$WORK/chunks_v8.txt"
echo "frames: $TOT / 2026"
if [ -n "$MISS" ]; then echo "MISSING OR SHORT:$MISS"; exit 1; fi
[ "$TOT" -eq 2026 ] || { echo "frame total wrong"; exit 1; }

echo "=== concat ==="
ffmpeg -y -loglevel error -f concat -safe 0 -i "$WORK/list.txt" -c copy "$WORK/clean.mp4"

echo "=== retime ==="
# 84.4 s of picture over a 91.44 s recording. A piecewise warp anchored on the name beats was
# tried and rejected: it demanded a 2x speed-up through the Rekha Deula reveal. Uniform it is.
ffmpeg -y -loglevel error -i "$WORK/clean.mp4" \
  -vf 'setpts=1.083886*PTS,fps=24' \
  -an -c:v libx264 -crf 12 -preset medium -pix_fmt yuv420p "$WORK/picture.mp4"

echo "=== score ==="
# 2026-12-09: the 91.44 s Odia recording lived only under /home/user/srimandir, which every
# worker_part.sh run deletes with rm -rf, and it was never committed - so a container restart lost
# it and mix.py could not run. It was recovered by re-extracting the audio of
# deliverables/Srimandir_Odia_FINAL.mp4, exactly as it was first made (mono, 48 kHz, 91.440188 s,
# 8.4 MB), and now lives at projects/srimandir/scene/audio/odia_vo_91s.wav so that every worker's
# "cp -r scene" restores it. The mix rebuilt on the v8 build is committed too, as a fallback: the
# v6 mix must NOT be reused, because this look-pass moved 620 of 794 stone-arrival events by more
# than 500 ms and mix.py also re-times the Rekha Deula chime that v6 played on the wrong line.
if [ ! -s "$VO" ]; then
  if [ -s "$SRC" ]; then
    /home/user/lemomo-ai/lemo-opuscar/.venv/bin/python /home/user/srimandir/mix.py || exit 70
    [ -s /home/user/srimandir/out/mix.wav ] || { echo "mix.py produced no mix"; exit 71; }
    cp /home/user/srimandir/out/mix.wav "$VO"
  else
    echo "    no $SRC on disk - using the committed mix recovered from the v6 delivery"
    [ -s "$REC" ] || { echo "no $REC either"; exit 71; }
    cp "$REC" "$VO"
  fi
fi

echo "=== audio at -14 LUFS (two-pass, linear) ==="
# Pass 1 measures, pass 2 applies ONE constant gain (linear=true). Single-pass loudnorm is dynamic:
# it rides the level, lifting the quiet gaps between the Odia lines, which flattens the +4.2 dB
# breathe-up of the score that mix.py deliberately tunes and can pump on the long rests. Linear mode
# moves the whole file by a fixed amount, so the mix lands in the film exactly as it was built.
MEAS=$(ffmpeg -hide_banner -nostdin -i "$VO" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 \
  | python3 -c 'import sys,json,re; t=sys.stdin.read(); m=re.search(r"\{[^{}]*\"input_i\".*?\}", t, re.S); d=json.loads(m.group(0)); print("measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s" % (d["input_i"], d["input_tp"], d["input_lra"], d["input_thresh"]))')
[ -n "$MEAS" ] || { echo "loudnorm pass 1 gave no measurement"; exit 72; }
echo "    $MEAS"
ffmpeg -y -loglevel error -i "$VO" -af "loudnorm=I=-14:TP=-1.5:LRA=11:${MEAS}:linear=true" -ar 48000 -ac 2 "$WORK/mix.wav"

echo "=== two-pass encode ==="
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -c:v libx264 -b:v 9M -pass 1 -passlogfile /tmp/sri2pass -preset slow -pix_fmt yuv420p -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i "$WORK/picture.mp4" -i "$WORK/mix.wav" \
  -map 0:v -map 1:a -c:v libx264 -b:v 9M -pass 2 -passlogfile /tmp/sri2pass -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
ls -la "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
