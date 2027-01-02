# python3 mix.py 3d|paper [mus dB] [fx dB] [novoice: music and sounds only, for a preview]  -> audio/<film>_mix.wav (-14 LUFS, true peak <= -1.5 dB); voice first, everything else breathes under it
import sys,os,re,json,subprocess as sp,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *
FM=sys.argv[1];md=float(sys.argv[2]) if len(sys.argv)>2 else -6.;fd=float(sys.argv[3]) if len(sys.argv)>3 else -7.5;FJ=json.load(open('film.json'));n=int(FJ['dur']*SR);MU=''.join(f"volume=enable='between(t,{a},{b})':volume=0," for a,b in FJ['mute'])
def lufs(f):
    o=sp.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'\n\s+I:\s+(-?[\d.]+)',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
def ld(f):
    x=wavfile.read(f)[1].astype(float);x=x if x.ndim==2 else np.stack([x,x],1);x=x[:n];return np.vstack([x,np.zeros((n-len(x),2))])
sp.run('ffmpeg -v error -y -i audio/vo.mp3 -af "'+MU+'highpass=f=75,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=1.5,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120:makeup=2" -ar 48000 -c:a pcm_f32le audio/vo_clean.wav',shell=True,check=True)
g=lambda f,to:ld(f)*10**((to-lufs(f)[0])/20)
v=g('audio/vo_clean.wav',-15.);m=g(f'audio/{FM}_mus.wav',-15.+md);x=g(f'audio/{FM}_fx.wav',-15.+fd)
e=np.sqrt(F((v.mean(1))**2,6,'low',1).clip(0));e=np.maximum.accumulate(e.reshape(-1,480).max(1)[None],0)[0];r=np.zeros_like(e);y=0.
for i,q in enumerate(e):y=max(q,y*.965);r[i]=y
r=np.array([r[i:i+28].max() for i in range(len(r))]);k=np.clip(r/ np.percentile(r,75),0,1)**.6;  # the music steps down a quarter second BEFORE each word, so first syllables stay clear
k=np.convolve(k,np.hanning(15)/np.hanning(15).sum(),'same');k=np.interp(np.arange(n),np.arange(len(k))*480+240,k)[:,None]
b=F(m,[900,4200],'band',1);m=(m-b*.38*k)*10**(3.2/20)*10**(-6.5*k/20);x=x*10**(1.5/20)*10**(-3.5*k/20)
# voice guard: while a word is being spoken no effect may come closer than 11 dB (music: 9 dB) under it; in the pauses the sounds stay free
def ev(q,w=960):e=np.sqrt(np.convolve((q.mean(1) if q.ndim==2 else q)**2,np.ones(w)/w,'same')+1e-12)[::240];return e
ve=ev(v);hold=ve.copy();y=0.
for i in range(len(ve)):y=max(ve[i],y*.985);hold[i]=y
sp_=hold>np.percentile(ve,75)*.22
def guard(q,under):
    e=ev(q);e=np.array([e[i:i+7].max() for i in range(len(e))]);g_=np.where(sp_,np.minimum(1,hold*10**(-under/20)/e),1.);g_=np.array([g_[max(0,i-3):i+9].min() for i in range(len(g_))]);g_=np.convolve(np.pad(g_,6,'edge'),np.hanning(13)/np.hanning(13).sum(),'valid');return q*np.interp(np.arange(n),np.arange(len(g_))*240,g_)[:,None]
x=guard(x,11.);m=guard(m,9.)
# a big hit that lands on the first letter of a word steps back for that letter and blooms just after it: film.json "soft" = [[from,to,dB],...]
for a_,b_,d_ in FJ.get('soft',[]):
    tt=np.arange(n)/SR;w=np.clip((tt-a_+.03)/.03,0,1)*np.clip((b_+.12-tt)/.12,0,1);x=x*(10**(d_*w/20))[:,None]
np.savez_compressed('audio/stems_8k.npz',v=v.mean(1)[::6].astype(np.float32),m=m.mean(1)[::6].astype(np.float32),x=x.mean(1)[::6].astype(np.float32));NV='novoice' in sys.argv;s=(m+x) if NV else v+m+x;pre=f'audio/{FM}_pre.wav';out=f'audio/{FM}_mix.wav';wavfile.write(pre,SR,s.astype(np.float32));TG=-19 if NV else -14;G=TG-lufs(pre)[0]
for _ in range(2):
    sp.run(f'ffmpeg -v error -y -i {pre} -af "volume={G}dB,aresample=192000,alimiter=limit=0.8:attack=4:release=80:level=disabled,aresample=48000" -c:a pcm_s16le {out}',shell=True,check=True);l=lufs(out);G+=TG-l[0]
print(FM,'LUFS',l[0],'peak',l[1],'| voice over music while speaking (dB):',round(20*np.log10(np.sqrt((v[k[:,0]>.7]**2).mean()/(m[k[:,0]>.7]**2).mean())),1),'over fx',round(20*np.log10(np.sqrt((v[k[:,0]>.7]**2).mean()/(x[k[:,0]>.7]**2).mean())),1))
