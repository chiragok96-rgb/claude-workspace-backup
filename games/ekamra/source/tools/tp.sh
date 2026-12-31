# tp.sh name x z height : overhead picture
export PAGE=index.html; cd /tmp/ekamra
timeout 100 node play.mjs shots/$1 "tier=1&w=700&h=700&dpr=1&skip=1" "$(cat bot.js)" "G.set.rain=0; G.W.setHour(12); $(cat top.js)" "$5; await top3($2,$3,$4)" shot:0 > $1.log 2>&1; grep ERR $1.log
