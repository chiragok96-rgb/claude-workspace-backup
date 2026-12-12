# Original score and sound effects for film8. Everything here is synthesised from
# scratch with numpy - no samples, no loops, nothing borrowed. The music is written
# against the camera's own arrival times, so every accent lands where the camera
# settles on a subject and every swell lands where it starts to travel again.
import numpy as np, subprocess, os
SR=48000; DUR=79.97; N=int(SR*DUR)
rng=np.random.default_rng(7)
def z(): return np.zeros(N)
def at(t): return int(t*SR)

# --- the camera's arrivals: the film's own beat grid -------------------------
ARR=[0.03,2.95,5.65,7.96,9.95,12.50,16.80,19.12,24.25,26.41,30.89,35.33,36.84,
     41.29,42.86,45.85,48.26,50.96,56.81,59.23,61.93,64.92,67.85,72.53,77.02]
# board / document reveals, for the paper swells
REV=[5.65,14.34,16.80,19.0,23.4,28.6,34.8,36.7,42.4,45.3,47.9,54.6,56.5,58.9,65.6,67.2,71.9]

# --- helpers ----------------------------------------------------------------
def env(n,a,d,s,r,sl=.6):
    e=np.zeros(n); a=max(int(a*SR),1); d=max(int(d*SR),1); r=max(int(r*SR),1)
    su=max(n-a-d-r,0)
    e[:a]=np.linspace(0,1,a)
    e[a:a+d]=np.linspace(1,sl,d)
    e[a+d:a+d+su]=sl
    e[a+d+su:]=np.linspace(sl,0,n-a-d-su)
    return e
def place(buf,sig,t,g=1.0):
    i=at(t); j=min(i+len(sig),N)
    if i<N: buf[i:j]+=sig[:j-i]*g

# D minor / Kafi colour. The drone is D and A, the melody sits on D E F G A C.
D=73.416
SCALE=[D*2,D*2*9/8,D*2*6/5,D*2*4/3,D*2*3/2,D*2*9/5,D*4]

def pluck(f,dur,bright=1.0,detune=.0015):
    n=int(dur*SR); t=np.arange(n)/SR; o=np.zeros(n)
    for h,amp in [(1,1),(2,.42*bright),(3,.22*bright),(4,.12*bright),(5,.06*bright),(7,.03*bright)]:
        dec=np.exp(-t*(2.2+h*1.3))
        o+=amp*dec*np.sin(2*np.pi*f*h*(1+detune*h)*t+rng.random()*6)
    o*=np.exp(-t*1.1)
    o[:int(.004*SR)]*=np.linspace(0,1,int(.004*SR))
    return o*.5

def bell(f,dur):
    n=int(dur*SR); t=np.arange(n)/SR; o=np.zeros(n)
    for h,amp in [(1,1),(2.76,.5),(5.4,.26),(8.9,.12)]:
        o+=amp*np.exp(-t*(1.4+h*.5))*np.sin(2*np.pi*f*h*t)
    o[:int(.003*SR)]*=np.linspace(0,1,int(.003*SR))
    return o*.33

def thump(f0=58,dur=.6):
    n=int(dur*SR); t=np.arange(n)/SR
    f=f0*np.exp(-t*9)+34
    o=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)
    nz=rng.normal(0,1,n)*np.exp(-t*60)*.25
    return (o+nz)*.8

def frame_drum(dur=.35):
    n=int(dur*SR); t=np.arange(n)/SR
    nz=rng.normal(0,1,n)
    b,a=_bp(240,1500)
    o=_f(b,a,nz)*np.exp(-t*16)
    o+=np.sin(2*np.pi*(120*np.exp(-t*12)+72)*t)*np.exp(-t*13)*.7
    return o*.5

from scipy.signal import butter,lfilter,sosfilt,butter as _b2
def _bp(lo,hi): return butter(2,[lo/(SR/2),hi/(SR/2)],btype='band')
def _f(b,a,x): return lfilter(b,a,x)
def lp(x,fc): b,a=butter(2,fc/(SR/2),btype='low'); return lfilter(b,a,x)
def hp(x,fc): b,a=butter(2,fc/(SR/2),btype='high'); return lfilter(b,a,x)

# --- 1  the drone: a tanpura-like bed that never stops ----------------------
drone=z(); t=np.arange(N)/SR
for f,g in [(D,.30),(D*1.5,.20),(D*2,.14),(D*3,.055),(D*4,.030)]:
    for det in (-.0009,0,.0011):
        drone+=g*np.sin(2*np.pi*f*(1+det)*t+rng.random()*6)
drone*=.5
# slow breathing, and a long opening fade so nothing starts on a wall of sound
drone*=(.62+.38*np.sin(2*np.pi*t/11.3))
drone*=np.clip(.30+t/1.4,0,1)
drone=lp(drone,1600)

# --- 2  the arc: the score grows with the argument and settles at the answer -
# 0-12 question, 12-31 the cost, 31-42 the benchmark, 42-51 the saving,
# 51-62 the gift, 62-72 the record, 72-80 the send-off
def ramp(pts):
    xs=np.array([p[0] for p in pts]); ys=np.array([p[1] for p in pts])
    return np.interp(t,xs,ys)
arc=ramp([(0,.52),(5,.58),(12,.64),(19,.70),(26,.62),(31,.80),(36,.72),
          (42,.88),(48,.95),(51,.70),(57,.78),(62,.66),(68,.80),(72,.92),(77,.55),(80,.30)])

# --- 3  pulse: a soft frame drum on the bar, doubled where the film pushes ---
BPM=80.0; BEAT=60/BPM; BAR=BEAT*4
pulse=z()
k=0; tb=0.03
while tb<DUR-.4:
    strong=(k%4==0)
    place(pulse,frame_drum(.42 if strong else .3),tb,(.85 if strong else .42))
    if strong: place(pulse,thump(),tb,.55)
    tb+=BEAT; k+=1
pulse*=np.clip(arc*1.1,0,1)

# --- 4  the motif: a six-note phrase that answers itself, keyed to arrivals --
mel=z()
PHRASE=[0,2,4,3,2,0]
for i,a in enumerate(ARR):
    base=SCALE[PHRASE[i%len(PHRASE)]]
    place(mel,pluck(base,2.4,1.0),a,.46+.22*np.interp(a,t[::1000],arc[::1000])/1.0)
    place(mel,pluck(base*1.5,1.8,.7),a+BEAT*.75,.20)
    if i%3==2: place(mel,pluck(base*2,1.6,.55),a+BEAT*1.5,.15)
# counter-line an octave down, every other arrival
for i,a in enumerate(ARR[::2]):
    place(mel,pluck(SCALE[PHRASE[(i*2)%len(PHRASE)]]/2,3.0,.6),a+BEAT*.5,.22)

# --- 5  reveal bells: one soft bell wherever a board or a page appears -------
bells=z()
for i,r in enumerate(REV):
    place(bells,bell(SCALE[(i*2)%5]*2,2.2),r,.30)
place(bells,bell(SCALE[0]*2,4.0),77.02,.42)
place(bells,bell(SCALE[4]*2,4.0),77.3,.30)

# ============================ sound effects ================================
sfx=z()
def whoosh(dur,lo,hi,g=1.0):
    n=int(dur*SR); tt=np.arange(n)/SR
    nz=rng.normal(0,1,n)
    out=np.zeros(n); step=1024
    for s in range(0,n,step):
        e=min(s+step,n); frac=s/max(n-1,1)
        fc=lo+(hi-lo)*np.sin(np.pi*frac)
        b,a=_bp(max(fc*.5,60),min(fc*1.9,18000))
        out[s:e]=_f(b,a,nz[s:e])
    out*=np.sin(np.pi*np.clip(tt/dur,0,1))**1.3
    return out*g

# the money flying to the registry, 7.96 - 10.6
place(sfx,whoosh(2.7,320,2600,.15),7.96)
for i in range(11):                       # notes fluttering past
    place(sfx,bell(SCALE[(i*3)%6]*4,.5),8.1+i*.19,.038)

# the arch the road passes under, around 11.2
place(sfx,whoosh(1.4,120,700,.16),10.9)

# the stamp pressing into the deed at 16.80, lifting at 17.9
st=thump(74,.5); place(sfx,st,16.95,.55)
place(sfx,hp(rng.normal(0,1,int(.18*SR))*np.exp(-np.arange(int(.18*SR))/SR*26),900),16.95,.10)
place(sfx,whoosh(.45,600,2200,.09),17.9)

# every board and page that rises: a wooden settle, never a pop
for r in REV:
    place(sfx,whoosh(.55,180,1100,.085),r-.05)
    place(sfx,thump(62,.34),r+.42,.16)

# the plot pillars growing, 31.0 onward
for i in range(7):
    place(sfx,thump(70,.30),32.2+i*.22,.13)

# the send-off
place(sfx,whoosh(1.1,400,3000,.13),72.0)

# ============================ mix ==========================================
def rev(x,dec=1.9,wet=.26):
    n=int(dec*SR); ir=rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*(5.0/dec))
    ir=lp(ir,5200); ir/=np.abs(ir).sum()/40
    w=np.convolve(x,ir)[:N]
    return x*(1-wet)+w*wet

music=drone*.34 + mel*.75 + bells*.62 + pulse*.30
music=rev(music,2.2,.30)
music*=arc*.9+.12

# duck the music under the voice
import wave,contextlib
vo_src='../film7/vo.mp3'
subprocess.run(['ffmpeg','-y','-i',vo_src,'-ar',str(SR),'-ac','1','-f','wav',
                '/tmp/vo48.wav','-loglevel','error'],check=True)
import scipy.io.wavfile as wv
_,vo=wv.read('/tmp/vo48.wav'); vo=vo.astype(np.float64)
vo/= np.abs(vo).max() or 1
if len(vo)<N: vo=np.pad(vo,(0,N-len(vo)))
vo=vo[:N]
envv=lp(np.abs(vo),6.0)
envv/=envv.max() or 1
duck=1-0.62*np.clip(envv*3.2,0,1)
music*=duck
sfx*=1-0.35*np.clip(envv*3.2,0,1)

bed=music*0.34 + sfx*0.50
k=0.80/max(np.abs(bed).max(),1e-9)
bed*=k
# the same film without the score: voice and effects only. The effects keep exactly the
# level they have in the scored mix (same scale factor k), so the two versions match.
bare=sfx*0.50*k
# gentle stereo: the bed widens, the voice stays dead centre
dl=int(.012*SR)
def widen(x):
    return np.stack([x,np.concatenate([np.zeros(dl),x[:-dl]])*.96],1)
wv.write('bed.wav',SR,(np.clip(widen(bed),-1,1)*32767).astype(np.int16))
wv.write('bed_nomusic.wav',SR,(np.clip(widen(bare),-1,1)*32767).astype(np.int16))
print('bed.wav + bed_nomusic.wav written',round(len(bed)/SR,2),'s',
      ' peaks',round(float(np.abs(bed).max()),3),round(float(np.abs(bare).max()),3))
