# python3 tools/check_mix.py : is the voice always clearly on top? are neighbouring transitions different? (run after score.py + mix.py)
import numpy as np,re,sys,json
from scipy.io import wavfile
Z=np.load('audio/stems_8k.npz');v,m,x=Z['v'],Z['m'],Z['x'];sr=8000;h=int(.25*sr);n=len(v)//h
R=lambda q:np.sqrt((q[:n*h].reshape(n,h)**2).mean(1)+1e-12);db=lambda q:20*np.log10(q);V,M,X=R(v),R(m),R(x);on=V>np.percentile(V,75)*.35
gm=db(V/np.sqrt(M**2+X**2));gx=db(V/X);print(f'while the voice speaks: music+effects are {np.median(gm[on]):.1f} dB lower (middle), worst moments:');w=[(float(i*.25),round(float(gm[i]),1)) for i in np.argsort(np.where(on,gm,99))[:8]];print(w)
bad=[a for a in w if a[1]<5];lim='FAIL' if bad else 'ok';print('voice on top everywhere:',lim,bad)
sr2,f=wavfile.read(f'audio/{sys.argv[1] if len(sys.argv)>1 else "film"}_fx.wav');f=f.mean(1);s=open('score.py').read();T=[eval(q,{'z':lambda t:t+json.load(open('film.json'))['dl']}) for q in re.findall(r'^ \((z\([\d.]+\)|[\d.]+),lambda t',s,re.M)]
def sig(t):
    q=f[int(t*sr2):int((t+1.2)*sr2)];S=np.abs(np.fft.rfft(q*np.hanning(len(q))))**2;fr=np.fft.rfftfreq(len(q),1/sr2);b=np.geomspace(80,9000,15);e=np.array([S[(fr>=b[i])&(fr<b[i+1])].sum() for i in range(14)]);return db(np.sqrt(e/e.sum()+1e-5)),db(np.sqrt((q**2).mean())),(S*fr).sum()/S.sum()
P=[sig(t) for t in T];vl=np.median(db(V[on]))
lv=lambda q,t:20*np.log10(np.sqrt((q[int((t+.2)*sr):int((t+1.0)*sr)]**2).mean()+1e-12))-vl
for i,(t,p) in enumerate(zip(T,P)):print(f'move at {t:5.1f}s  {lv(x,t):6.1f} dB against the voice (music there {lv(m,t):.1f})  pitch centre {p[2]:5.0f} Hz',('' if not i else f' difference from the one before {np.sqrt(((p[0]-P[i-1][0])**2).mean()):.1f} dB'+('  TOO ALIKE' if np.sqrt(((p[0]-P[i-1][0])**2).mean())<4 else '')))
