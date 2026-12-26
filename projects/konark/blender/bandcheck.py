# how clear is the voice? speech band (300-4500 Hz) of the voice against the bed, second by second, only while someone speaks
import numpy as np, soundfile as sf, subprocess, sys; sys.path.insert(0,'/home/user/lemomo-ai/lemo-opuscar/core/audio'); import sfx as X
m,_=sf.read('out/mix.wav'); b,_=sf.read('out/bed.wav'); SR=48000; v=(m-b).mean(1); b=b.mean(1); f=lambda x:X.bp(x,300,4500); V,B=f(v),f(b); r=[]
for i in range(0,83*2): s=slice(i*SR//2,(i+1)*SR//2); a,c=np.sqrt(np.mean(V[s]**2)),np.sqrt(np.mean(B[s]**2)); r.append((i/2,20*np.log10(a/(c+1e-9)),20*np.log10(a+1e-9)))
q=[x for x in r if x[2]>-32]; print('speech half-seconds',len(q),'median SNR %.1f dB'%np.median([x[1] for x in q])); print('lowest',[(t,round(s,1)) for t,s,_ in sorted(q,key=lambda x:x[1])[:14]])
