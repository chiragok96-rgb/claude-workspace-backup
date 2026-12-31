s=open('snd.mjs').read(); T="console.log('t',JSON.stringify(await S()),await E('[G.law.stars,G.dying,G.paused,G.W.player.p.hp,G.W.player.car&&G.W.player.car.hp,G.sfx.st].join()')); "
s=s.replace("""await E("G.sfx.voice('a1')")""",T+"""await E("G.sfx.voice('a1')")""").replace("await E('G.rainNow=1",T+"await E('G.rainNow=1").replace('lev(4000)','lev(300)'); open('snd2.mjs','w').write(s)
