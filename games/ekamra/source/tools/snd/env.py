import soundfile as sf,numpy as np,glob,json
I=json.load(open('cc0.json'))
for f in sorted(glob.glob('wav/*.wav')):
    k=f[4:-4]
    if 'Tabla' in I[k][1]: continue
    a,sr=sf.read(f); a=a.mean(1) if a.ndim>1 else a; n=int(sr*.25); e=[np.sqrt((a[i:i+n]**2).mean()) for i in range(0,len(a)-n+1,n)]; m=max(e) if e else 1; print(k,I[k][2][:22],round(len(a)/sr,1),'pk',round(abs(a).max(),2),''.join('_.:-=+*#%@'[min(9,int(9*(x/m)**.5))] for x in e[:90]))
