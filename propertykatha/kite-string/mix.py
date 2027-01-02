# python3 mix.py 3d|paper [mus dB] [fx dB] [novoice: music and sounds only, for a preview]  -> audio/<film>_mix.wav (-14 LUFS, true peak <= -1.5 dB); voice first, everything else breathes under it
import sys,os,re,json,subprocess as sp,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *
FM=sys.argv[1];md=float(sys.argv[2]) if len(sys.argv)>2 else -6.;fd=float(sys.argv[3]) if len(sys.argv)>3 else -7.5;FJ=json.load(open('film.json'));n=int(FJ['dur']*SR);MU=''.join(f"volume=enable='between(t,{a},{b})':volume=0," for a,b in FJ['mute'])
def lufs(f):
    o=sp.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'\n\s+I:\s+(-?[\d.]+)',o)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1])
def ld(f):
    x=wavfile.read(f)[1].astype(float);x=x if x.ndim==2 else np.stack([x,x],1);x=x[:n];return np.vstack([x,np.zeros((n-len(x),2))])
# tone match: a deep voice almost disappears on a phone (which plays little under 400 Hz). Bring the balance of any narration most of the way to the voice of the owner's approved films, so it is as clear and as loud as they are
from scipy.signal import welch,firwin2,fftconvolve
def tone(x,part=.85,lo=-8.,hi=9.):
    C=100*2**(np.arange(14)*.5);T=np.array([-19.,-11.1,-7.1,-8.8,-8.9,-8.3,-11.5,-10.9,-12.6,-13.5,-15.4,-19.8,-22.4,-25.]);k=2400;e=np.sqrt((x[:len(x)//k*k].reshape(-1,k)**2).mean(1));y=x[:len(e)*k][np.repeat(e>np.percentile(e,80)*.35,k)]
    fr,P=welch(y,SR,nperseg=4096);b=np.array([P[(fr>=c*2**-.25)&(fr<c*2**.25)].sum() for c in C]);V=10*np.log10(b/b.sum());d=T-V;d-=np.median(d[2:6]);G_=np.clip(d*part,lo,hi);G_=np.convolve(np.pad(G_,1,'edge'),[.2,.6,.2],'valid');print('tone match dB',dict(zip(C.round().astype(int).tolist(),G_.round(1).tolist())))
    f=np.concatenate([[0],np.geomspace(60,20000,200),[SR/2]]);h=firwin2(4097,f/(SR/2),10**(np.interp(np.log(f.clip(1)),np.log(C),G_)/20));return fftconvolve(x,h,'full')[2048:2048+len(x)]
# first a gentle pre-balance and the compressor, then the match: a compressor lifts "s" and "ch" sounds, so the match must come after it
sp.run('ffmpeg -v error -y -i audio/vo.mp3 -ac 1 -af "'+MU+FJ.get('pre','highpass=f=75,bass=g=-4:f=160,treble=g=4:f=2500,acompressor=threshold=-22dB:ratio=2.8:attack=6:release=110:makeup=2')+'" -ar 48000 -c:a pcm_f32le audio/vo_tone.wav',shell=True,check=True)
_r=wavfile.read('audio/vo_tone.wav')[1].astype(float);_r=tone(_r,FJ.get('tone',.85));wavfile.write('audio/vo_tone.wav',SR,(_r/np.abs(_r).max()*.7).astype(np.float32))
# then hold the soft word endings up (slow, gentle) and trim the peaks, so every word is equally easy to hear
sp.run(f"ffmpeg -v error -y -i audio/vo_tone.wav -af \"volume={-18-lufs('audio/vo_tone.wav')[0]:.2f}dB,acompressor=threshold=-27dB:ratio=2.2:attack=15:release=160:knee=6:makeup=3,alimiter=limit=0.63:attack=2:release=60:level=disabled\" -ar 48000 -c:a pcm_f32le audio/vo_clean.wav",shell=True,check=True)
_r=tone(wavfile.read('audio/vo_clean.wav')[1].astype(float),1.,-6.,4.);wavfile.write('audio/vo_clean.wav',SR,(_r/np.abs(_r).max()*.7).astype(np.float32))   # a last small correction
g=lambda f,to:ld(f)*10**((to-lufs(f)[0])/20)
v=g('audio/vo_clean.wav',-15.);m=g(f'audio/{FM}_mus.wav',-15.+md);x=g(f'audio/{FM}_fx.wav',-15.+fd)
# the music that runs under the whole film: no single note may keep ringing (film.json "ring" = [[Hz,dB],...]), and its level stays even: quiet parts come up, strong parts come down, slowly, so it never appears or disappears by itself
from scipy.signal import iirpeak,lfilter
for h_,d_ in FJ.get('ring',[]):b1,a1=iirpeak(h_,14,fs=SR);m=m+lfilter(b1,a1,m,axis=0)*(10**(d_/20)-1)
def even(q,amt=.6,up=8.,dn=5.):
    k=4800;e=(q[:len(q)//k*k].mean(1).reshape(-1,k)**2).mean(1);w=np.hanning(33);e=np.convolve(np.pad(e,16,'edge'),w/w.sum(),'valid');L_=10*np.log10(e+1e-9);g_=np.clip((np.percentile(L_,65)-L_)*amt,-dn,up);g_=np.convolve(np.pad(g_,8,'edge'),np.hanning(17)/np.hanning(17).sum(),'valid');return q*10**(np.interp(np.arange(len(q)),np.arange(len(g_))*k+k/2,g_)/20)[:,None]
if FJ.get('even',0):m=even(m,FJ['even'])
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
