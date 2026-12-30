"""python3 beats.py song.(mp3|wav) [out.json]  -> tempo, beat grid, strong hits, loudness sections. Needs ffmpeg + numpy."""
import sys,json,subprocess,numpy as np
SR,H=22050,256
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
n=(len(x)-1024)//H; w=np.hanning(1024); F=np.empty((n,513),np.float32)
for i in range(n): F[i]=np.log1p(80*np.abs(np.fft.rfft(x[i*H:i*H+1024]*w)))
on=np.r_[0,np.maximum(np.diff(F,axis=0),0).mean(1)]; k=43; on=np.maximum(on-np.convolve(on,np.ones(k)/k,'same'),0); fr=SR/H
def score(b):
    P=60/b*fr; best=(0,0)
    for ph in np.linspace(0,P,24,endpoint=False):
        i=np.round(np.arange(ph,n-1,P)).astype(int); i=i[i<n]; v=on[i].mean(); best=max(best,(v,ph))
    return best
T=np.arange(60,180,.25); S=[score(b) for b in T]; pr=np.exp(-.5*(np.log2(T/100)/.7)**2); j=int(np.argmax([s[0]*p for s,p in zip(S,pr)])); b=float(T[j])
f=np.linspace(b-.25,b+.25,21); j=int(np.argmax([score(q)[0] for q in f])); b=float(f[j]); ph=score(b)[1]
beats=[round(float(t),3) for t in np.arange(ph/fr,len(x)/SR,60/b)]
th=np.percentile(on,97); hits=[]
for i in range(2,n-2):
    if on[i]>th and on[i]==on[max(0,i-6):i+7].max(): hits.append([round(i/fr,3),round(float(on[i]/on.max()),2)])
rms=[round(float(20*np.log10(np.sqrt(np.mean(x[i:i+SR]**2))+1e-6)),1) for i in range(0,len(x)-SR,SR)]
o=dict(duration=round(len(x)/SR,3),bpm=round(b,2),beats=beats,hits=hits,rms_per_second=rms)
if len(sys.argv)>2: json.dump(o,open(sys.argv[2],"w"))
print(f"{o['duration']} s, about {b:.2f} BPM (could be half/double; check by ear), {len(beats)} beats, {len(hits)} hits"); print("loudness/s:",rms)
