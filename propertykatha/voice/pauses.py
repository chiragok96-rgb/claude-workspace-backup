# python3 pauses.py in.wav out.wav "10.01=.50 11.98=.50 ..."   make the silence that starts near each time last the given seconds (longer or shorter). The voice itself is not touched.
import sys,numpy as np
from scipy.io import wavfile
sr,x=wavfile.read(sys.argv[1]);x=x/32768.;h=sr//100;e=np.sqrt((x[:len(x)//h*h].reshape(-1,h)**2).mean(1))<.012;g=[];s=None
for i,v in enumerate(e):
    if v:s=i if s is None else s
    else:
        if s is not None and i-s>=8:g.append((s/100,i/100))
        s=None
if len(sys.argv)<4:print(' '.join(f'{a:.2f}({b-a:.2f})' for a,b in g));raise SystemExit
out=[];p=0;log=[]
for w in sorted(sys.argv[3].split(),key=lambda q:float(q.split('=')[0])):
    t,d=map(float,w.split('='));a,b=min(g,key=lambda q:abs(q[0]-t));assert abs(a-t)<.08,(t,a);m=int((a+.62*(b-a))*sr);k=d-(b-a);r=int(.03*sr)
    q=x[max(p,m-r):m+r];lo=np.sqrt((q**2).mean());out.append(x[p:m])
    if k>0:n=int(k*sr);bed=np.resize(np.concatenate([q,q[::-1]]),n) if lo>1e-4 else np.zeros(n);out.append(bed);p=m
    else:p=m+int(-k*sr)
    log.append(f'{a:.2f}: {b-a:.2f} -> {d:.2f}')
out.append(x[p:]);y=np.concatenate(out);wavfile.write(sys.argv[2],sr,(np.clip(y,-1,1)*32767).astype(np.int16));print('%.2f s -> %.2f s'%(len(x)/sr,len(y)/sr));print('\n'.join(log))
