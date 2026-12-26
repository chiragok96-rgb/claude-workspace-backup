#!/bin/sh
# sh setup.sh <new film folder> [--asr]   Copies the kit there and fetches everything it needs (free CC0 / OFL assets). Safe to run again.
set -e
KIT=$(cd "$(dirname "$0")" && pwd)/kit; T=${1:?give the new film folder}; mkdir -p "$T"; cd "$T"; T=$(pwd)
[ -f one.js ] || cp -r "$KIT"/. .
pip install -q numpy scipy pillow sherpa-onnx 2>/dev/null || pip install -q --break-system-packages numpy scipy pillow sherpa-onnx
command -v ffmpeg >/dev/null || echo "MISSING: ffmpeg"
npm ci --silent & python3 fetch_assets.py &
S=${PK_SOUNDS:-$HOME/pk-sounds}; mkdir -p "$S"
[ -d "$S/kenney" ] || git clone -q --depth 1 https://github.com/Boyquotes/kenney-rpg-audio-for-godot "$S/kenney" &
if [ ! -f "$S/vsco/.ok" ]; then   # only the recordings the score uses, not the whole 5 GB
 rm -rf "$S/vsco"; git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/sgossner/vsco-2-ce "$S/vsco"
 cd "$S/vsco"; git sparse-checkout set --no-cone '/Brass/F Horn/sus/' '/Keys/Upright Nr1/' '/Percussion/' '/Strings/Cello Section/pizzT/' '/Strings/Cello Section/spic/' '/Strings/Cello Section/susvib/' '/Strings/Harp/' '/Strings/Solo Contrabass/SusVib/' '/Strings/Viola Section/susvib/' '/Strings/Violin Section/Pizz/' '/Strings/Violin Section/Trem/' '/Strings/Violin Section/susVib/' '/Woodwinds/Flute/expvib/' '/Woodwinds/Flute/susvib/' '/Miscellania Raw/Misc 1/' '/Miscellania Raw/Misc 2/' '/VSCO 1 Percussion/varWood/'
 git checkout -q; touch .ok; cd "$T"
fi
if [ "$2" = "--asr" ] && [ ! -d "$S/sherpa-onnx-whisper-turbo" ]; then curl -sfL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 | tar xj -C "$S"; fi
wait
for f in node_modules/three assets/hdr/lythwood_room.hdr assets/tex assets/mdl "$S/kenney/addons" "$S/vsco/Strings/Harp"; do [ -e "$f" ] || { echo "MISSING: $f"; bad=1; }; done
[ -z "$bad" ] && echo "ready: $T"
