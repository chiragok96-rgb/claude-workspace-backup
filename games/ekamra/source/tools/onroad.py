# things that stand on a carriageway or in water, by kind, from the packed world
import json,numpy as np,cv2,collections
R='/home/user/claude-workspace-backup/games/ekamra/web/data/'; W=json.load(open(R+'world.json')); b=open(R+'world.bin','rb').read()
T={'uint8':'u1','int16':'i2','uint16':'u2','uint32':'u4'}
def g(k): o,n,t=W['idx'][k]; return np.frombuffer(b,T[t],n,o)
road=cv2.imread(R+'g_road.webp',0).astype(float); r=W['ras']; print('ras',r,road.shape,list(W['idx']),[k for k in W if k!='idx'])
rd=lambda x,z:(road[min(max(int(z-r[1]),0),road.shape[0]-1),min(max(int(x-r[0]),0),road.shape[1]-1)]-128)/15.9
P=g('pPos').reshape(-1,2)/16; A=g('pAtt').reshape(-1,4); c=collections.Counter(); ex={}
for (x,z),a in zip(P,A):
    d=rd(x,z); t=W['types'][a[0]]
    if d<-.3: c[t]+=1; ex.setdefault(t,[]).append((round(x),round(z),round(d,1)))
print(c.most_common()); print({k:v[:4] for k,v in ex.items()})
for t in W['temples']:
    if rd(t['x'],t['z'])<t['r']*.6: print('temple near road',t['n'],t['x'],t['z'],t['r'],round(rd(t['x'],t['z']),1))
import sys
for X,Z in [(16,231),(205,891)]:
    print('NEAR',X,Z,'road',round(rd(X,Z),1),[(W['types'][a[0]],round(x,1),round(z,1),round(rd(x,z),1)) for (x,z),a in zip(P,A) if (x-X)**2+(z-Z)**2<49])
    wv=g('wVert').reshape(-1,2)/16; wo=g('wVo'); print(' walls',[tuple(np.round(wv[i],1)) for i in range(len(wv)) if np.hypot(*(wv[i]-[X,Z]))<8][:6]); tp=g('tPos').reshape(-1,2)/16; print(' trees',[(round(x,1),round(z,1),round(rd(x,z),1)) for x,z in tp if (x-X)**2+(z-Z)**2<49])
