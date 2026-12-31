cd /home/user/claude-workspace-backup/games/ekamra; S=/tmp/ekamra; PY=$S/venv/bin/python
$PY - <<'P'
import json; p='web/data/solid.json'; d=json.load(open(p)); d['drop']=[]; d['tight']=[]; json.dump(d,open(p,'w'),separators=(',',':'))
P
timeout 100 node $S/evo.mjs $S/slice.js $S/solid/slice.json && $PY pipeline/12_solid.py $S/solid/slice.json $S/solid/out.json $S/shots/solid.png && $PY - <<'P'
import json; S='/tmp/ekamra/'; p='web/data/solid.json'; d=json.load(open(p)); d['polys']=json.load(open(S+'solid/out.json')); json.dump(d,open(p,'w'),separators=(',',':'))
P
$PY pipeline/13_story_props.py; timeout 100 node $S/evo.mjs pipeline/tools/lanes.js $S/lanes.json && $PY pipeline/14_lanes.py $S/lanes.json; timeout 100 node $S/evo.mjs pipeline/tools/street.js $S/street.json && $PY pipeline/18_street.py $S/street.json
