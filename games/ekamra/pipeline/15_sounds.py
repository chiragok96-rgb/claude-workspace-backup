"""Street, temple and animal sounds cut from public-domain (CC0) recordings of FSD50K.  usage: python 15_sounds.py <wav dir> <out snd dir>"""
import sys,os,subprocess,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfiltfilt,fftconvolve
IN,OUT=sys.argv[1:3]; SR=32000; os.makedirs(OUT,exist_ok=True); rng=np.random.default_rng(3)
def rd(k,a=0,b=None):
    x,sr=sf.read(f'{IN}/{k}.wav'); x=x.mean(1) if x.ndim>1 else x; x=x[int(a*sr):int(b*sr) if b else None]; g=np.gcd(sr,SR); return resample_poly(x,SR//g,sr//g)
def flt(x,lo=None,hi=None):
    if lo: x=sosfiltfilt(butter(2,lo,'high',fs=SR,output='sos'),x)
    if hi: x=sosfiltfilt(butter(3,hi,'low',fs=SR,output='sos'),x)
    return x
def fade(x,a=.004,b=.03): n,m=int(a*SR),int(b*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n); x[-m:]*=np.linspace(1,0,m)**1.5; return x
def norm(x,p=.8): return x/(np.abs(x).max()+1e-9)*p
def rms(x,r): return x/(np.sqrt((x**2).mean())+1e-9)*r
def loop(x,n,xf=1.2):
    """seamless loop of n seconds: material repeated with equal-power joins, then the tail folded into the head"""
    k=int(xf*SR); N=int(n*SR)+k; o=np.zeros(N+len(x)); w=np.ones(len(x)); w[:k]=np.sin(np.linspace(0,np.pi/2,k)); w[-k:]=np.cos(np.linspace(0,np.pi/2,k)); p=0
    while p<N: o[p:p+len(x)]+=x*w; p+=len(x)-k
    o=o[k:N+k] if p>N+k else o[:N]; t=np.linspace(0,np.pi/2,k); h=o[:N].copy(); h[:k]=h[:k]*np.sin(t)+o[N-k:N]*np.cos(t); return h[:N-k]
def verb(x,t=1.2,wet=.25,lp=3500): ir=rng.standard_normal(int(t*SR))*np.exp(-np.arange(int(t*SR))/SR*6.9/t); ir=flt(ir,150,lp); ir/=np.sqrt((ir**2).sum()); y=fftconvolve(x,ir); y[:len(x)]+=0; d=np.zeros(len(y)); d[:len(x)]=x; return d*(1-wet*.4)+y*wet
J={}
def out(n,x,br=48,st=None):
    p=f'{OUT}/{n}'; sf.write(p+'.wav',np.clip(x if st is None else np.stack([x,st],1),-1,1),SR); subprocess.run(['ffmpeg','-v','error','-y','-i',p+'.wav','-ac','1' if st is None else '2','-c:a','libmp3lame','-b:a',f'{br}k',p+'.mp3'],check=True); os.remove(p+'.wav'); J[n]=os.path.getsize(p+'.mp3')
def ons(x,thr=.25,gap=.25):
    e=np.convolve(np.abs(x),np.ones(200)/200,'same'); m=e.max()*thr; L=[];last=-9e9
    for i in np.nonzero(e>m)[0]:
        if i-last>gap*SR: L.append(i)
        last=i
    return L
# --- one-shots
for i,(k,a,b) in enumerate([('233127',.75,2.6),('233133',.8,2.3),('177253',.6,2.4),('177253',4.1,6.0)]): out(f'cow{i+1}',norm(fade(verb(flt(rd(k,a,b),70),.5,.15),.03,.2),.7))
for i,(k,a,b) in enumerate([('170015',1.0,1.8),('420448',0,.7),('410555',4.5,5.6)]): out(f'dog{i+1}',norm(fade(verb(flt(rd(k,a,b),120),.5,.2),.01,.12),.75))
for i,(k,a,b) in enumerate([('200333',.1,1.1),('200333',4.7,5.4),('385913',4.4,5.6)]): out(f'goat{i+1}',norm(fade(flt(rd(k,a,b),150),.02,.12),.6))
x=flt(rd('353799'),60); o=ons(x,.22,.35)[:6]
for i,a in enumerate(o): out(f'step{i+1}',norm(fade(x[max(0,a-300):a+int(.24*SR)],.003,.09),.7))
x=rd('413292'); o=[a for a in ons(x,.2,.5)][:12]; e=sorted(o,key=lambda a:-np.abs(x[a:a+4000]).max())[:5]
for i,a in enumerate(e): y=fade(x[max(0,a-250):a+int(.22*SR)],.002,.08); t=np.arange(len(y))/SR; out(f'punch{i+1}',norm(y*.8+np.sin(2*np.pi*(78*t-60*t*t))*np.exp(-t*24)*np.abs(y).max()*.9,.85))
for i,k in enumerate(('346692','346694','346695')): y=flt(rd(k,.3,1.15),45); out(f'fall{i+1}',norm(fade(y,.01,.2),.85))
x=rd('346299'); a=ons(x,.35,.6)[0]; out('crash1',norm(fade(x[a-600:a+int(1.7*SR)],.004,.5),.9)); y=rd('411526',.2,.75); z=rd('173009'); n=min(len(z),int(.7*SR)); out('bonk1',norm(fade(flt(z[:n],60)+.5*np.pad(norm(rd('172000',.5,1.0),1)*.4,(0,n))[:n],.003,.2),.9))
for i,(k,a,b) in enumerate([('214336',0,.9),('172000',.35,1.3)]): out(f'pot{i+1}',norm(fade(flt(rd(k,a,b),250,7000),.004,.25),.8))
b1=flt(rd('148849'),200); out('bell1',norm(fade(verb(b1,2.2,.35),.004,.6),.7)); h=rd('200318'); a=ons(h,.4,.4); out('bell2',norm(fade(verb(h[a[0]-100:a[0]+int(2*SR)],1.8,.3),.004,.7),.6)); out('bell3',norm(fade(verb(rd('147898',0,2.4),1.6,.25),.01,.7),.55))
out('door1',norm(fade(rd('173009'),.003,.1),.7)); out('door2',norm(fade(rd('411526',4.2,4.9),.02,.1),.6)); out('splash1',norm(fade(rd('417752',.2,2.6),.01,.6),.8))
for i,(k,a,b) in enumerate([('394071',1.8,8.5),('399326',4.5,13)]): out(f'thunder{i+1}',norm(fade(flt(rd(k,a,b),25,2500),.05,2),.85),40)
# --- loops
N=16; m1=loop(rd('244947'),N); m2=loop(rd('23640'),N); m3=loop(rd('360702'),N); far=lambda x:flt(x,140,1500); cr=np.zeros(N*SR)
for t,k,a,b,v in((2.1,'389609',.2,1.4,.5),(9.3,'389609',2.8,4.4,.35),(12.7,'389609',.2,1.0,.3)): y=norm(fade(flt(rd(k,a,b),400,5000),.02,.1),v); i=int(t*SR); cr[i:i+len(y)]+=y[:len(cr)-i]
hn=np.zeros(N*SR)
for t,f,l,v in((1.0,430,.12,.5),(1.22,430,.3,.5),(5.4,523,.5,.3),(7.9,392,.10,.4),(8.1,392,.10,.4),(8.3,392,.22,.4),(13.6,466,.35,.35)): # far horns, as in every Indian street
    n=int(l*SR); q=np.arange(n)/SR; y=sum(np.sign(np.sin(2*np.pi*g*q))*.5 for g in(f,f*1.26)); y=fade(y,.012,.04); i=int(t*SR); hn[i:i+n]+=y*v
hn=verb(flt(hn,300,1500),1.1,.6)[:N*SR]; st=rms(far(m1),.05)+rms(far(m2),.05)+rms(flt(m3,100,900),.035)+hn*.05+cr*.05; out('amb_street',st*1.6,40)
bd=loop(flt(rd('414710',.4,7),500,9000),N,.8); out('amb_birds',rms(bd,.05)+cr*.22,40)
out('amb_night',rms(loop(flt(rd('395207'),900,9000),N),.05)+rms(loop(flt(rd('248103'),200),N),.02),40)
out('amb_rain',rms(loop(rd('415236'),N),.08)+rms(flt(loop(rd('398737',1,20),N),150,6000),.05),48)
tb=loop(verb(rd('271626'),2.5,.4)[:int(7.4*SR)],N,.9); out('amb_temple',rms(flt(tb,180,6500),.07)+rms(far(m2),.02),48)
print({k:round(v/1e3) for k,v in J.items()},round(sum(J.values())/1e6,2),'MB'); json.dump(sorted(J),open(OUT+'/fx.json','w'))
