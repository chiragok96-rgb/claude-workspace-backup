#!/bin/bash
# Lays out the work folder /tmp/ekamra from what is saved here. Run once in a new cloud container: bash games/ekamra/source/setup.sh
# "bash setup.sh all" also installs the 3D model tools (node) and Blender's Python module (needed only for people, animals and sky).
set -e; D=$(cd "$(dirname "$0")" && pwd); W=/tmp/ekamra; R=/home/user/claude-workspace-backup
[ -d "$R/games/ekamra" ] || { mkdir -p /home/user; ln -sfn "$(cd "$D/../../.." && pwd)" "$R"; }   # the scripts use this fixed path
mkdir -p $W/{geo,sat,seg,assets/objv/glb,assets/rb,veh,voice,pp,shots,solid,snd,tex,tools,apk,bak/st,deliver}
cp -n $D/tools/*.* $W/; cp -n $D/tools/map/*.py $W/; cp -n $D/tools/people/* $W/tools/; cp -n $D/tools/tex/* $W/tex/; cp -n $D/tools/snd/* $W/snd/
cp -rn $D/map/geo/. $W/geo/; cp -n $D/map/sat/* $W/sat/; cp -n $D/vehicles/glb/* $W/assets/objv/glb/; cp -n $D/vehicles/work/* $W/veh/
cp -rn $D/voice/. $W/voice/; [ -d $W/voice/out ] || cp -r $D/voice/lines_wav $W/voice/out; cp -n $D/people/rb/* $W/assets/rb/; cp -rn $D/people/pp/. $W/pp/; cp -rn $D/people/beast $W/; cp -rn $D/textures/. $W/
[ -d $W/venv ] || python3 -m venv $W/venv; $W/venv/bin/python -m pip install -q -r $D/requirements.txt
$W/venv/bin/python - <<'P'
import numpy as np,pickle; pickle.dump(np.load('/tmp/ekamra/sat/road_w.npz')['a'],open('/tmp/ekamra/sat/road_w.pkl','wb'))
P
if [ "$1" = all ]; then (cd $W/tools && npm i --no-audit --no-fund --silent) & $W/venv/bin/python -m pip install -q bpy==5.3.1; wait; fi
echo "ready: $W"
