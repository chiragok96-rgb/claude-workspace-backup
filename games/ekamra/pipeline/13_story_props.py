"""Turns three small street props beside Bindu Sagara into Mausi's food cart, a bench and water pots (safe to run again)."""
import json, sys, numpy as np
W=sys.argv[1] if len(sys.argv)>1 else 'web/data/world'; j=json.load(open(W+'.json')); raw=bytearray(open(W+'.bin','rb').read()); I=j['idx']; T={n:i for i,n in enumerate(j['types'])}
A=lambda k:np.frombuffer(raw,dtype=I[k][2],count=I[k][1],offset=I[k][0])
off=A('pOff'); pos=np.frombuffer(raw,dtype=I['pPos'][2],count=I['pPos'][1],offset=I['pPos'][0]); att=np.frombuffer(raw,dtype=I['pAtt'][2],count=I['pAtt'][1],offset=I['pAtt'][0])
CX,CZ,NX,NZ,S=j['chunk']; want=[('lunchcart',-63.3,921.5,.99,7),('bench',-66.6,926.4,.99,3),('pots',-61.3,918.3,.99,5)]; used=set(); rot=lambda r:int(round((r%6.28319)/6.28319*256))%256
for n,x,z,r,v in want:
    c=int((z-CZ)//S)*NX+int((x-CX)//S); ks=range(off[c],off[c+1]); done=[k for k in ks if att[k*4]==T[n] and abs(pos[k*2]/16-x)<.1 and abs(pos[k*2+1]/16-z)<.1]
    if done: used.add(done[0]); print(n,'already there'); continue
    c2=[k for k in ks if k not in used and j['types'][att[k*4]] in('trash','bin','bricks','sand','sacks','sign','chairs','tulsi','p_scoot','p_bike','goat','dog','cowsit')]; k=min(c2,key=lambda k:(pos[k*2]/16-x)**2+(pos[k*2+1]/16-z)**2); used.add(k); print(n,'replaces',j['types'][att[k*4]],pos[k*2]/16,pos[k*2+1]/16)
    pos.flags.writeable or None; o=I['pPos'][0]+k*4; raw[o:o+4]=np.array([round(x*16),round(z*16)],'<i2').tobytes(); o=I['pAtt'][0]+k*4; raw[o:o+4]=bytes([T[n],rot(r),v,0])
open(W+'.bin','wb').write(raw)
