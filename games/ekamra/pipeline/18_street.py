"""Applies the result of tools/street.js to world.bin: things standing in lanes go to the edge; what cannot fit is taken away."""
import json,sys,numpy as np
d=json.load(open(sys.argv[1])); W='web/data/world'; j=json.load(open(W+'.json')); raw=bytearray(open(W+'.bin','rb').read()); ix=j['idx']
def pos(o,k,x,z): raw[o+k*4:o+k*4+4]=np.array([round(x*16),round(z*16)],'<i2').tobytes()
if 'none' not in j['types']: j['types'].append('none'); json.dump(j,open(W+'.json','w'),ensure_ascii=False,separators=(',',':'))
nn=j['types'].index('none')
for k,(x,z) in d['move'].items(): pos(ix['pPos'][0],int(k),x,z)
for k,v in d['turn'].items(): raw[ix['pAtt'][0]+int(k)*4+1]=v
for k in d['hide']: raw[ix['pAtt'][0]+k*4]=nn
for k,(x,z) in d['tm'].items(): pos(ix['tPos'][0],int(k),x,z)
for k in d['th']: raw[ix['tAtt'][0]+k*4+1]=0
open(W+'.bin','wb').write(raw); print({k:len(v) for k,v in d.items()})
