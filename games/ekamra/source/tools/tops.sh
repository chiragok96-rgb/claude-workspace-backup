export PAGE=index.html; cd /tmp/ekamra
timeout 110 node play.mjs shots/top "tier=2&w=1400&h=1375&dpr=1&skip=1" "$(cat bot.js)" "G.set.rain=0; G.W.setHour(12); $(cat top.js)" 'await top3(-200,1125,590)' shot:0 > top.log 2>&1; grep ERR top.log; tail -n 1 top.log | cut -c1-200
