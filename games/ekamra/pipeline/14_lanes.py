"""Applies the result of tools/lanes.js: new kerbside spots go into world.bin, removals and tight lanes into solid.json."""
import json, sys, numpy as np
d=json.load(open(sys.argv[1])); W='web/data/world'; j=json.load(open(W+'.json')); raw=bytearray(open(W+'.bin','rb').read()); o=j['idx']['pPos'][0]
for k,(x,z) in d['move'].items(): raw[o+int(k)*4:o+int(k)*4+4]=np.array([round(x*16),round(z*16)],'<i2').tobytes()
open(W+'.bin','wb').write(raw); s=json.load(open('web/data/solid.json')); s['drop']=sorted(set(s['drop'])|set(d['drop'])); s['tight']=d['tight']; json.dump(s,open('web/data/solid.json','w'),separators=(',',':')); print(len(d['move']),'moved',len(s['drop']),'dropped',len(s['tight']),'tight')
