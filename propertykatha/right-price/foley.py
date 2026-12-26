# Synthesised foley colours shared with the Ten Years film (stone, riser, boom, crack ...).
import numpy as np, sys, json, os
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;DUR=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'film.json')))['dur'];N=int(SR*DUR);rng=np.random.default_rng(23);BUS={'fx':np.zeros((N,2)),'mus':np.zeros((N,2))};cur='fx'
def add(s,t0,g=1.,pan=0.):
    i=int(t0*SR)
    if i<0:s=s[-i:];i=0
    n=min(len(s),N-i)
    if n<=0:return
    a=(np.clip(pan,-1,1)+1)*np.pi/4;BUS[cur][i:i+n,0]+=s[:n]*g*np.cos(a)*1.414;BUS[cur][i:i+n,1]+=s[:n]*g*np.sin(a)*1.414
tt=lambda d:np.arange(int(d*SR))/SR
F=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x)
lp=lambda x,f:F(x,f,'low');hp=lambda x,f:F(x,f,'high');bp=lambda x,a,b:F(x,[a,b],'band')
nz=lambda d:rng.standard_normal(int(d*SR));hz=lambda m:440*2**((m-69)/12)
def hann(d,p=1.):return np.sin(np.linspace(0,np.pi,int(d*SR)))**p
# --- instruments
def thud(f=60,d=.5,k=10,click=.5,cf=1800):
    t=tt(d);return np.sin(2*np.pi*f*(t+.012*(1-np.exp(-t*45))))*np.exp(-t*k)+click*lp(nz(d),cf)*np.exp(-t*70)*.8
def slam(big=1.):
    t=tt(1.5);b=np.sin(2*np.pi*46*(t+.02*(1-np.exp(-t*38))))*np.exp(-t*4.6)*1.25;m=np.sin(2*np.pi*118*t)*np.exp(-t*15)*.5;w=bp(nz(1.5),350,2600)*np.exp(-t*42)*1.3;r=lp(nz(1.5),420)*np.exp(-t*6)*.5;return (b+m+w+r)*big
def paper(d=.6,a=900,b=5200,p=1.6):
    x=bp(nz(d),a,b);cr=1+.8*np.repeat(rng.random(int(d*70)+1),SR//70)[:len(x)];return x*hann(d,p)*cr*.13
def whoosh(d=.8,f0=250,f1=1600,p=2.):
    n=int(d*SR);x=nz(d);o=np.zeros(n);k=12
    for i in range(k):
        c=f0*(f1/f0)**np.sin(np.pi*(i+.5)/k);w=np.exp(-((np.linspace(0,k,n)-i-.5)/.9)**2);o+=bp(x,c*.6,min(c*1.7,20000))*w
    return o*hann(d,p)*.16
def tick(f=3400,g=1.):t=tt(.05);return (np.sin(2*np.pi*f*t)*.35+bp(nz(.05),2200,7500)*.8)*np.exp(-t*190)*g
def wood(f=420,d=.12):t=tt(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*2.7*t))*np.exp(-t*48)*.6+bp(nz(d),700,3000)*np.exp(-t*110)*.4
def metal(fs,d=.7,k=8):t=tt(d);return sum(np.sin(2*np.pi*f*t+rng.random()*6)*np.exp(-t*(k+i*2.4))/(1+i*.45) for i,f in enumerate(fs))*.3
coin=lambda:metal([3150+rng.random()*300,5240+rng.random()*350,7420,9100],.45,13)
bell=lambda m,d=2.6:metal([hz(m),hz(m)*2.756,hz(m)*5.4],d,1.9)
def shimmer(d,lo=84,up=True):
    o=np.zeros(int((d+1.2)*SR));sc=[0,2,4,7,9,12,14,16,19,21,24];n=int(d*13)
    for i in range(n):
        u=i/n;m=lo+sc[int((u if up else 1-u)*10.99)]+(12 if rng.random()>.7 else 0);b=bell(m,1.2)*(.25+.35*rng.random());j=int((u*d+rng.random()*.05)*SR);o[j:j+len(b)]+=b[:len(o)-j]
    return o*.35
def steps(ts,g=.16,pan=0,f=300):
    for i,t in enumerate(ts):add(wood(f+rng.random()*60,.1),t,g*(.8+.4*rng.random()),pan)
def noiseline(t0,d,a,b,g,p=1.,pan=0.):add(bp(nz(d),a,b)*hann(d,p),t0,g,pan)
# --- extra colours for this film
def riser(d,a=200,b=3200,p=2.6):
    n=int(d*SR);x=nz(d);o=np.zeros(n);k=14
    for i in range(k):
        c=a*(b/a)**(i/(k-1));w=np.exp(-((np.linspace(0,k-1,n)-i)/1.0)**2);o+=bp(x,c*.65,min(c*1.6,20000))*w
    return o*np.linspace(0,1,n)**p*.3
def boom(f=38,d=2.4,k=2.2):t=tt(d);return np.sin(2*np.pi*f*(t+.03*(1-np.exp(-t*22))))*np.exp(-t*k)+lp(nz(d),180)*np.exp(-t*4)*.35
def stone(f=170):t=tt(.4);return np.sin(2*np.pi*f*t)*np.exp(-t*26)*.6+np.sin(2*np.pi*f*.42*t)*np.exp(-t*14)*.8+bp(nz(.4),500,2600)*np.exp(-t*60)*.5
def crack(d=.5):
    x=np.zeros(int(d*SR));
    for i in range(16):
        j=int((rng.random()**1.6)*d*.85*SR);b=bp(nz(.03),900,6500)*np.exp(-tt(.03)*170);x[j:j+len(b)]+=b[:len(x)-j]*(.4+rng.random())
    return x*.6+np.pad(stone(120)[:len(x)],(0,max(0,len(x)-len(stone(120)))))[:len(x)]*.7
def grit(d=.9):x=bp(nz(d),700,4200)*(rng.random(int(d*SR))>.985)*3;return lp(x,5200)*hann(d,.7)*.9+bp(nz(d),300,1500)*hann(d,1.4)*.05
def chain(d=.35,n=14):
    x=np.zeros(int((d+.25)*SR))
    for i in range(n):
        b=metal([1900+rng.random()*1600,3900+rng.random()*1500,6400],.12,34)*(.4+.6*rng.random());j=int(i/n*d*SR);x[j:j+len(b)]+=b[:len(x)-j]
    return x*.55
def hinge(d=1.1):t=tt(d);f=96+34*np.sin(2*np.pi*.8*t)+10*np.sin(2*np.pi*3.1*t);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.abs(np.sin(2*np.pi*11*t)));return bp(x,320,1500)*hann(d,.8)*.14
def flap(d=.8,r=13):t=tt(d);return bp(nz(d),350,3800)*(np.abs(np.sin(np.pi*r*t))**5)*hann(d,.6)*.32
def bowl(m=74,d=3.6):
    t=tt(d);f=hz(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*1.003*t)+.35*np.sin(2*np.pi*f*2.71*t)*np.exp(-t*1.4))*np.minimum(1,t/.25)*np.exp(-t*.85)*.22
def key_(f=1900):t=tt(.05);return (np.sin(2*np.pi*f*t)*.4+bp(nz(.05),1500,6000)*.6)*np.exp(-t*120)
def crickets(d):
    t=tt(d);x=np.zeros_like(t)
    for f,r,p in ((4300,2.3,0),(4720,1.9,.4),(3900,1.3,.7)):x+=np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*26*t)>0)*(((t*r+p)%1)<.42)
    return lp(x,7000)*np.minimum(1,np.minimum(t/.5,(d-t)/.5))*.02
