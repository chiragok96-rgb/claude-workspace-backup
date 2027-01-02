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
    t,d=map(float,w.split('='));a,b=min(g,key=lambda q:abs(q[0]-t));assert abs(a-t)<.08,(t,a);k=d-(b-a);n=sr//100
    c=range(int((a+.04)*sr),int((b-.03)*sr)-n,n//4);m=min(c,key=lambda i:(x[i:i+n]**2).sum())+n//2 if len(c) else int((a+b)/2*sr) # cut at the quietest point
    f=min(int(.025*sr),m-int(a*sr),int(b*sr)-m);u=np.linspace(0,1,f)**1.5;x[m-f:m]*=u[::-1];x[m:m+f]*=u # soft fades into true silence: a looped piece of the recording was heard as a flutter
    out.append(x[p:m])
    if k>0:out.append(np.zeros(int(k*sr)));p=m
    else:p=m+int(-k*sr)
    log.append(f'{a:.2f}: {b-a:.2f} -> {d:.2f}')
out.append(x[p:]);y=np.concatenate(out);wavfile.write(sys.argv[2],sr,(np.clip(y,-1,1)*32767).astype(np.int16));print('%.2f s -> %.2f s'%(len(x)/sr,len(y)/sr));print('\n'.join(log))
