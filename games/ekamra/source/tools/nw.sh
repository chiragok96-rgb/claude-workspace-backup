cd /tmp/ekamra; export PAGE=index.html
J='await wait(6000); one(); G.W.draw(1/30); return {tiles:G.W.city.tiles?.size, calls:G.W.R.info.render.calls, tris:G.W.R.info.render.triangles}'
timeout 80 node play.mjs shots/wk "tier=0&w=640&h=360&dpr=1&skip=1" "$(cat bot.js)" "$J" shot:a > wk.log 2>&1 &
sed "s#await pg.goto#await pg.route('**/*.worker.js',r=>{const q=r.request(); return q.resourceType()=='script'\&\&!globalThis.W1?r.continue():r.continue()}); await pg.addInitScript('window.NOWORKER=1'); await pg.goto#" play.mjs > play_nw.mjs; grep -c NOWORKER play_nw.mjs
timeout 80 node play_nw.mjs shots/nw "tier=0&w=640&h=360&dpr=1&skip=1" "$(cat bot.js)" "$J" shot:a > nw.log 2>&1 & wait; tail -4 wk.log nw.log | cut -c1-300
