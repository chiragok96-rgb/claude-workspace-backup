#!/bin/sh
# sh skills/propertykatha-reel/new_film.sh paper|3d propertykatha/<new-name>   Starts a film from the newest approved code of that style, then installs what it needs.
set -e
R=$(cd "$(dirname "$0")/../.." && pwd); T=${2:?name of the new folder}; case $T in /*) ;; *) T=$R/$T;; esac
[ -e "$T/one.js" ] && { echo "$T already exists"; exit 1; }; mkdir -p "$T"
if [ "$1" = paper ]; then SRC=red-footprints; else SRC=fathers-water; fi
cd "$R/propertykatha/$SRC"; git ls-files | grep -v '^audio/\|^SCRIPT\|^assets$\|^maps$\|^node_modules$' | tar cf - -T - | tar xf - -C "$T"; cp -rn "$R/skills/propertykatha-reel/kit/maps" "$T/" 2>/dev/null || true; mkdir -p "$T/audio"
sh "$R/skills/propertykatha-reel/setup.sh" "$T" --asr
