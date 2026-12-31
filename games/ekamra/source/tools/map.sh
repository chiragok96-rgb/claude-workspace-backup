cd /home/user/claude-workspace-backup/games/ekamra/pipeline; S=/tmp/ekamra; PY=$S/venv/bin/python
[ "$1" = 3 ] || $PY 02_world.py $S/geo > $S/s2.log 2>&1; $PY 03_dress.py $S/geo > $S/s3.log 2>&1 && $PY 04_pack.py $S/geo ../web/data > $S/s4.log 2>&1; echo done >> $S/s4.log
