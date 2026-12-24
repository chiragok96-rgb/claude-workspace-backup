# A small sampler: real recorded instruments (VSCO 2 Community Edition, CC0) and foley (Kenney, CC0).
import numpy as np,os,re,glob,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;V=os.environ.get('VSCO','/home/user/sgossner/vsco-2-ce')+'/';KE=os.environ.get('KENNEY','/home/user/boyquotes/kenney-rpg-audio-for-godot/addons/kenney rpg audio')+'/'
_c={}
def rd(f,trim=True):
    if f in _c:return _c[f]
    if f.endswith('.ogg'):
        b=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout;x=np.frombuffer(b,np.float32).reshape(-1,2).astype(float);sr=SR
    else:
        sr,x=wavfile.read(f);k=1. if x.dtype.kind=='f' else float(2**(8*x.dtype.itemsize-1));x=x.astype(float)/k
        if x.ndim==1:x=np.stack([x,x],1)
        x=x[:,:2]
    if sr!=SR:g=np.gcd(sr,SR);x=resample_poly(x,SR//g,sr//g,axis=0)
    if trim:
        e=np.abs(x).max(1);p=e.max()+1e-9;i=np.argmax(e>p*.03);x=x[max(0,i-int(.003*SR)):]
        # drop the digital tail
        e=np.abs(x).max(1);j=len(e)-np.argmax(e[::-1]>p*.002);x=x[:j]
    _c[f]=x;return x
def f0(x,lo,hi):
    y=x.mean(1);n=min(len(y),int(.7*SR));a=min(int(.12*SR),max(0,len(y)-n));y=y[a:a+n];y=y-y.mean();y=y*np.hanning(len(y));s=np.fft.irfft(np.abs(np.fft.rfft(y,2**17))**2);L=np.arange(len(s));a,b=int(SR/hi),int(SR/lo);w=s[a:b];k=a+int(np.argmax(w))
    if 0<k<len(s)-1:
        d=(s[k-1]-s[k+1])/(2*(s[k-1]-2*s[k]+s[k+1])+1e-12);return SR/(k+d)
    return SR/k
NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def midi(n):m=re.match(r'([A-G])([#b]?)(-?\d)',n);return 12*(int(m[3])+1)+NN[m[1]]+(m[2]=='#')-(m[2]=='b')
class Inst:
    def __init__(s,pat,layer=None,oct=0,gain=1.,verbose=False):
        s.z={};s.g=gain
        for f in sorted(glob.glob(V+pat)):
            m=re.findall(r'_([A-G][#b]?\d)(?:_|\.)',os.path.basename(f))
            if not m or(layer and not re.search(layer,os.path.basename(f))):continue
            s.z.setdefault(midi(m[0])+12*oct,[]).append(f)
        s.k=sorted(s.z);assert s.k,pat;s.rr=0
    def tune(s):
        r=[]
        for k in s.k:
            h=440*2**((k-69)/12);x=rd(s.z[k][0]);best=min(((abs(12*np.log2(f0(x,h*2**o*.94,h*2**o*1.06)/(h*2**o))),o) for o in (0,)),key=lambda q:q[0]);r.append((k,round(12*np.log2(f0(x,h*.35,h*2.9)/h),2)))
        return r
    def note(s,m,dur=None,vel=.7,rel=.25,att=0.):
        k=min(s.k,key=lambda q:(abs(q-m),q));fs=s.z[k];x=rd(fs[s.rr%len(fs)]);s.rr+=1;r=2**((m-k)/12)
        if r!=1:
            n=int(len(x)/r);p=np.arange(n)*r;i=np.minimum(p.astype(int),len(x)-2);fr=(p-i)[:,None];x=x[i]*(1-fr)+x[i+1]*fr
        else:x=x.copy()
        if dur is not None:
            n=int((dur+rel)*SR);x=x[:n] if len(x)>n else x;R=min(len(x),int(rel*SR));x=x.copy();x[-R:]*=np.cos(np.linspace(0,np.pi/2,R))[:,None]**2
        if att:a=min(len(x),int(att*SR));x[:a]*=np.sin(np.linspace(0,np.pi/2,a))[:,None]**2
        return x*vel*s.g/(np.abs(x[:SR]).max()+1e-6)
def F(x,f,k,o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
def ir(d=2.6,pre=.018,lo=250,hi=6500,seed=1):
    r=np.random.default_rng(seed);n=int(d*SR);t=np.arange(n)/SR;x=r.standard_normal((n,2));y=F(x,hi,'low')*np.exp(-t*6.9/d)[:,None]*.6+F(x,1800,'low')*np.exp(-t*5.2/d)[:,None]*.7;y=F(y,lo,'high');y*=np.minimum(1,t/.02)[:,None];y=np.vstack([np.zeros((int(pre*SR),2)),y]);return y/np.sqrt((y**2).sum(0)).mean()
def verb(x,w=.25,**k):h=ir(**k);y=np.stack([fftconvolve(x[:,i],h[:,i])[:len(x)] for i in (0,1)],1);return x+y*w
class Mix:
    def __init__(s,dur):s.n=int(dur*SR);s.b={}
    def add(s,bus,x,t,g=1.,pan=0.):
        if x.ndim==1:x=np.stack([x,x],1)
        b=s.b.setdefault(bus,np.zeros((s.n,2)));i=int(t*SR)
        if i<0:x=x[-i:];i=0
        n=min(len(x),s.n-i)
        if n<=0:return
        a=(np.clip(pan,-1,1)+1)*np.pi/4;b[i:i+n]+=x[:n]*g*np.array([np.cos(a),np.sin(a)])*1.414
SETS=dict(cello=('Strings/Cello Section/susvib/*.wav','v1_1'),celloF=('Strings/Cello Section/susvib/*.wav','v3'),cpizz=('Strings/Cello Section/pizzT/*.wav','v2'),cspic=('Strings/Cello Section/spic/*.wav','v2'),vln=('Strings/Violin Section/susVib/*.wav','v1'),vlnF=('Strings/Violin Section/susVib/*.wav','v2'),vpizz=('Strings/Violin Section/Pizz/*.wav','v2'),vtrem=('Strings/Violin Section/Trem/*.wav','v1'),vla=('Strings/Viola Section/susvib/*.wav','v1'),bass=('Strings/Solo Contrabass/SusVib/*.wav','v1'),harp=('Strings/Harp/*.wav',None),flute=('Woodwinds/Flute/expvib/*.wav',None),flutes=('Woodwinds/Flute/susvib/*.wav',None),horn=('Brass/F Horn/sus/*.wav','v2'),piano=('Keys/Upright Nr1/*.wav','_mf'),pianos=('Keys/Upright Nr1/*.wav','_pp'),glock=('Percussion/Glock/*.wav',None),mar=('Percussion/Marimba/*.wav',None))
if __name__=='__main__':
    for n,(p,l) in SETS.items():print(n,Inst(p,l).tune())
