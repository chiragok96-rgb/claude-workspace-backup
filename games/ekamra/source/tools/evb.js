const W=G.W; W.setHour(16.8); W.focus.set(-140,0,1172); W.populate(); await W.settle(30000); for(let i=0;i<30;i++){ G.tick(1/30,true); W.look(); W.draw(.03); } window.OUT=BAD; return BAD.length
