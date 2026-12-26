# every audible thing in the film, with time, size, distance and left/right place -> events.json
import sys; sys.argv=['film']
from film import *
import json
KY=np.asarray(KEY)
def pan(t,p):
    c,e,l,_=cam_at(min(max(t,0),85.9)); q=e.to_matrix().transposed()@(Vector(p)-c); d=(Vector(p)-c).length; return round(max(-1,min(1,(q.x/max(.5,abs(q.z)))*2.0)),2), round(d,1)
out={'ev':[[round(float(e[0]),3),e[1],round(float(e[2]),2) if len(e)>2 and isinstance(e[2],(int,float)) else 0] for e in sorted(EV,key=lambda e:e[0])]}
L=[]
def add_(kind,t,i): p,d=pan(t,C[i]); L.append([round(float(t),3),kind,round(float(SZ[i]),2),p,d])
for i in range(n):
    if CL[i]=='p': add_('plat',23.65+KY[i]*1.45,i)
    if CL[i]=='t': add_('tower',41.6+KY[i]*2.75,i)
    if CL[i]=='t' and RUIN[i]: add_('re',79.55+KY[i]*1.95,i)
    if CL[i]=='h': add_('hall',52.95+KY[i]*3.0,i)
    add_('un',B1T[i],i)
out['land']=sorted(L)
out['fly']=sorted([[round(float(f[4]),3),f[8],round(max(f[0].dimensions),2),*pan(f[4],f[1]),f[6]] for f in FLY],key=lambda x:x[0])
out['burst']=sorted([[round(float(b[0]),3),k,len(b[2]),*pan(b[0],b[2][0])] for k,B in (('chip',CHIP),('spark',SPK),('sand',SAND)) for b in B.B])
out['dust']=sorted([[round(float(d[0]),3),round(float(d[4]),2)] for d in DUST])
json.dump(out,open('events.json','w'))
for k,v in out.items(): print(k,len(v),v[:4],v[-2:])
import collections; print(collections.Counter(x[1] for x in out['fly']),collections.Counter(x[1] for x in out['burst']))
