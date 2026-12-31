"""Original music for the auto radio and the title, written for this game: played on real CC0 tabla strokes plus modelled flute, muhuri, plucked strings, harmonium and tanpura.
usage: python 16_music.py <tabla wav dir> <out dir>"""
import sys,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt,sosfiltfilt,lfilter,fftconvolve
IN,OUT=sys.argv[1:3]; SR=32000; rng=np.random.default_rng(11); TAU=2*np.pi
def rd(k): x,sr=sf.read(f'{IN}/{k}.wav'); x=x.mean(1) if x.ndim>1 else x; g=np.gcd(sr,SR); x=resample_poly(x,SR//g,sr//g); i=np.nonzero(np.abs(x)>np.abs(x).max()*.03)[0][0]; x=x[max(0,i-40):]; return x/np.abs(x).max()
def flt(x,lo=None,hi=None,n=2):
    if lo: x=sosfilt(butter(n,lo,'high',fs=SR,output='sos'),x)
    if hi: x=sosfilt(butter(n,hi,'low',fs=SR,output='sos'),x)
    return x
def pit(x,r): n=int(len(x)/r); return np.interp(np.arange(n)*r,np.arange(len(x)),x)
TB={n:[rd(k) for k in ks] for n,ks in dict(ge=['130404','130406','130410'],na=['130421','130422'],tun=['130416','130419'],te=['130418'],tas=['130426','130430'],dhe=['130407']).items()}
DEG=dict(S=0,r=1,R=2,g=3,G=4,m=5,M=6,P=7,d=8,D=9,n=10,N=11)
def notes(s): # "S2 R1 G'3 -2" -> (semitones or None, length)
    o=[]
    for t in s.replace('|',' ').split():
        if t[0]=='-': o.append((None,float(t[1:] or 1))); continue
        p=DEG[t[0]]; t=t[1:]
        while t and t[0] in "',": p+=12 if t[0]=="'" else -12; t=t[1:]
        o.append((p,float(t or 1)))
    return o
class Mix:
    def __init__(s,sec): s.n=int(sec*SR); s.d=np.zeros((2,s.n)); s.w=np.zeros((2,s.n))
    def add(s,x,t,v=1,pan=0,wet=.2): # everything wraps, so the piece loops without a seam
        i=int(t*SR)%s.n; l,r=np.cos((pan+1)*np.pi/4)*v*1.2,np.sin((pan+1)*np.pi/4)*v*1.2; p=0
        while p<len(x): m=min(len(x)-p,s.n-i); q=x[p:p+m]; s.d[0,i:i+m]+=q*l; s.d[1,i:i+m]+=q*r; s.w[0,i:i+m]+=q*l*wet; s.w[1,i:i+m]+=q*r*wet; p+=m; i=0
    def done(s,f,room=1.6,br=72,lvl=.17):
        k=int(room*SR); o=[]
        for c in(0,1): ir=rng.standard_normal(k)*np.exp(-np.arange(k)/SR*6.9/room); ir=flt(ir,220,4200); ir/=np.sqrt((ir**2).sum()); y=np.fft.irfft(np.fft.rfft(s.w[c])*np.fft.rfft(ir,s.n),s.n); o.append(s.d[c]+y*1.1)
        x=np.stack(o,1); x-=x.mean(0); x*=lvl/np.sqrt((x**2).mean()); x=np.tanh(x*1.15)/1.15; x*=.93/max(.93,np.abs(x).max()); sf.write(f'{OUT}/{f}.wav',x,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',f'{OUT}/{f}.wav','-c:a','libmp3lame','-b:a',f'{br}k',f'{OUT}/{f}.mp3'],check=True); os.remove(f'{OUT}/{f}.wav'); print(f,round(s.n/SR,1),'s',os.path.getsize(f'{OUT}/{f}.mp3')//1000,'kB')
def line(ns,u,glide=.055,vib=.16,orn=True):
    """pitch and loudness curves of a sung or blown line"""
    n=int(sum(l for _,l in ns)*u*SR)+1; f=np.zeros(n); a=np.zeros(n); t=0; last=None
    for k,(p,l) in enumerate(ns):
        i,j=int(t*SR),int((t+l*u)*SR); t+=l*u; m=j-i
        if p is None: a[i:j]=0; f[i:j]=last or 0; last=None if last is None else last; continue
        q=np.full(m,float(p)); s=last if last is not None else p; g=min(m,int(glide*SR*(1.5 if abs(s-p)>4 else 1))); q[:g]=s+(p-s)*(1-np.cos(np.linspace(0,np.pi,g)))/2
        if orn and l*u>.22 and k%3==1: c=int(.05*SR); q[g:g+c]+=np.sin(np.linspace(0,np.pi,len(q[g:g+c])))*2 # a quick touch of the note above
        x=np.arange(m)/SR; q+=vib*np.sin(TAU*5.3*x)*np.clip((x-.22)/.3,0,1); f[i:j]=q; e=np.ones(m); r=min(m//2,int(.028*SR)); e[:r]=np.linspace(.35 if last is not None else 0,1,r); e*=1-.22*np.clip(x/(l*u),0,1); nx=ns[k+1][0] if k+1<len(ns) else None; r=min(m//2,int((.05 if nx is None else .02)*SR)); e[-r:]*=np.linspace(1,0 if nx is None else .45,r); a[i:j]=e; last=p
    return f,a
def ph(f,sa): return np.cumsum(TAU*sa*2**(f/12)/SR)
def flute(ns,u,sa): f,a=line(ns,u,.07,.22); p=ph(f,sa); b=flt(rng.standard_normal(len(p)),900,5200); w=np.sin(p+.10*np.sin(TAU*5*np.arange(len(p))/SR)); return (w+.34*np.sin(2*p+.5)+.13*np.sin(3*p)+.05*np.sin(4*p)+b*.055*(1+.8*np.sin(p)))*a*.5
def muhuri(ns,u,sa):
    f,a=line(ns,u,.045,.30); p=ph(f,sa); fr=sa*2**(f/12); o=np.zeros(len(p))
    for h in range(1,15): g=fr*h; am=(np.exp(-((g-1250)/480)**2)+.75*np.exp(-((g-2700)/700)**2)+.18/h)*(g<11000); o+=am*np.sin(h*p+h*.7)
    return np.tanh(o*1.1)*a*.45
def harm(ps,l,sa,v=.3): t=np.arange(int(l*SR))/SR; o=np.zeros(len(t)); 
def harm(ps,l,sa):
    t=np.arange(int(l*SR))/SR; o=np.zeros(len(t))
    for p in ps:
        for d in(-.004,.004):
            f=sa*2**(p/12)*(1+d)
            for h in range(1,10): o+=np.sin(TAU*f*h*t+h*h)/h**.9*(.6 if h%2==0 else 1)*np.exp(-((f*h)/2600)**2)
    r=int(.06*SR); e=np.ones(len(t)); e[:r]=np.linspace(0,1,r); e[-r*2:]*=np.linspace(1,0,r*2); return o*e*.12
def pluck(f,l,b=.5,g=.996,buzz=0):
    n=int(l*SR); N=SR/f-.5; k=int(N); fr=N-k; x=np.zeros(n); e=rng.uniform(-1,1,k); x[:k]=lfilter([1-b*.6],[1,-b*.6],e); a=np.zeros(k+3); a[0]=1; a[k]-=g*.5*(1-fr); a[k+1]-=g*.5; a[k+2]-=g*.5*fr; y=lfilter([1.],a,x); y=y-lfilter([.02],[1,-.98],y)
    if buzz: y=y+buzz*flt(np.maximum(y,0)**2*np.sign(y),1200,7000)*2
    r=min(n//3,int(.08*SR)); y[-r:]*=np.linspace(1,0,r); return y/(np.abs(y).max()+1e-9)
def tanpura(m,sa,period,v=.13):
    T=m.n/SR; k=round(T/period); period=T/k
    for i in range(k):
        for j,(p,pn) in enumerate(((-5,-.3),(0,.2),(0,.35),(-12,-.1))): m.add(pluck(sa*2**(p/12)*(1+(j-1.5)*.0007),period*1.5,.75,.9988,.5),i*period+j*period/4,v,pn,.4)
def manj(l=.9,o=1): t=np.arange(int(l*SR))/SR; return sum(a*np.sin(TAU*f*t)*np.exp(-t*d) for f,a,d in((2637,1,5),(4180,.6,7),(5630,.45,9),(7210,.3,12)))*(1 if o else np.exp(-t*30))*.4
def jhanj(l=.5): t=np.arange(int(l*SR))/SR; return flt(rng.standard_normal(len(t)),4200)*np.exp(-t*9)*.35
def bass(f,l): t=np.arange(int(l*SR))/SR; e=np.minimum(t/.008,1)*np.exp(-t*2.2)*np.clip((l-t)/.04,0,1); return np.tanh((np.sin(TAU*f*t)+.45*np.sin(TAU*2*f*t)+.18*np.sin(TAU*3*f*t))*1.4)*e*.7
def clap(): n=int(.16*SR); t=np.arange(n)/SR; e=sum(np.where(t>d,np.exp(-(t-d)*(90 if d<.02 else 32)),0) for d in(0,.010,.021)); return flt(rng.standard_normal(n)*e,900,5200)*.5
def dhol(k,v=1):
    if k=='D': x=pit(TB['ge'][rng.integers(3)],.72); t=np.arange(int(.42*SR))/SR; y=np.sin(TAU*(64*t+18*(1-np.exp(-t*22))/22*3))*np.exp(-t*9); n=max(len(x),len(y)); return np.tanh((np.pad(x,(0,n-len(x)))*.6+np.pad(y,(0,n-len(y)))*1.1)*1.5)*v
    if k=='t': return np.tanh(pit(TB['tas'][rng.integers(2)],1.12)*1.6)*.75*v
    if k=='k': return pit(TB['te'][0],1.3)*.7*v
    return pit(TB['na'][0],.94)*.8*v
def tab(k,r=.9): return pit(TB[k][rng.integers(len(TB[k]))],r)
hz=lambda s:440*2**((s-69)/12)
os.makedirs(OUT,exist_ok=True)
# 1 --- Sambalpuri dance: 6/8, dhol, tasha, jhanj and muhuri in call and answer with flute
u=60/128/3; BAR=6*u; A="S2 S1 R2 G1 | P3 G2 R1 | S2 R1 G2 P1 | G3 R3 | S2 S1 R2 G1 | P2 D1 P2 G1 | R2 G1 R2 S1 | S5 -1"; B="P2 D1 S'2 S'1 | D2 S'1 D2 P1 | G2 P1 D2 P1 | G2 R1 G3 | P2 D1 S'2 R'1 | S'2 D1 P2 G1 | R2 G1 P2 G1 | R2 S1 S2 -1"; C="S'3 S'2 R'1 | D3 D2 S'1 | P3 P2 D1 | G3 -3 | G2 P1 D2 S'1 | P2 D1 P2 G1 | R1 G1 R1 S2 D,1 | S5 -1"
form=[None,None,A,A,B,A,'D',C,C,B,A,A]; m=Mix(len(form)*8*BAR); sa=hz(62)
for i,F in enumerate(form):
    t0=i*8*BAR
    for b in range(8):
        t=t0+b*BAR; pat='D.tk.t D..t.t' if i!=6 else 'D.tktk DkttDk'; pat=pat.replace(' ',''); q=pat if b%2==0 else 'DtkD.t'+'..'; hits=(('D.tk.t','D.tD.t') if i!=6 else ('DktkDt','tkDktt'))[b%2]
        if b==7: hits='DDtDtt'
        for j,c in enumerate(hits):
            if c!='.': m.add(dhol(c,.95 if j in(0,3) else .7),t+j*u+rng.normal(0,.003),.62 if c=='D' else .40,-.08 if c=='D' else .25,.12)
        for j in range(6):
            if i>0 and (j%3!=1 or b%4==3): m.add(dhol('k',.5),t+j*u+u/2*(j==5)+rng.normal(0,.002),.20,-.45,.12)
        for j in(0,3): m.add(jhanj(.35 if j else .6),t+j*u,.16 if i else .08,.5,.2)
        if i>1: r=[0,0,-3,-5,0,-3,-5,0][b]; m.add(bass(sa/2*2**(r/12)/1,3*u*.95),t,.30,0,.03); m.add(bass(sa/2*2**((r+7)/12),2*u*.9),t+3*u,.20,0,.03)
        if i in(4,7,8,9,11): m.add(clap(),t+3*u,.35,-.2,.3)
    if F and F!='D': ns=notes(F); lead=i%4 in(2,0) or i in(7,11); m.add(muhuri(ns,u,sa*2 if i in(9,) else sa) if lead else flute(ns,u,sa*2),t0,.34 if lead else .42,.05 if lead else -.15,.28); (m.add(flute(ns,u,sa*2),t0,.20,-.3,.35) if i in(8,11) else None)
m.done('r1',1.2)
# 2 --- Odissi evening: tanpura, flute alone, then mardala in a slow cycle of eight
u=60/76/2; M=lambda s:notes(s); sa=hz(61); cyc=16*u; P=["-2 G2 m2 P6 -2 m1 G1","R3 G1 m2 G2 R2 S4 -2","N,2 S2 R2 G4 R2 S2 -2","S2 G2 m2 P2 N3 S'5","S'2 N1 D1 P2 m2 G2 m1 G1 R2 S2","G2 P2 N2 S'6 R'2 S'2","S'1 N1 D2 P3 m1 G2 R1 G1 m2 P2","m2 G2 R2 N,2 S6 -2"]; form=[0,1,2,3,4,5,6,7,3,4,5,7]; m=Mix(len(form)*cyc); tanpura(m,sa,3.4)
for i,k in enumerate(form):
    t0=i*cyc; m.add(flute(M(P[k]),u,sa*2),t0,.55,.05,.5)
    if i>=2:
        pat=['ge . na te ge . na . tun . na te ge te na .','ge . na te ge na te na tun . te na ge ge na te'][i%2].split()
        if i%4==3: pat='ge te na te tun te na te ge ge na te dhe . dhe .'.split()
        for j,c in enumerate(pat):
            if c!='.': m.add(tab(c,.80),t0+j*u+rng.normal(0,.004),(.55 if c=='ge' else .34)*(1.15 if j%8==0 else .9),.12 if c!='ge' else -.05,.25)
        for j in(0,8): m.add(manj(1.4),t0+j*u,.13,.4,.5)
        for j in(4,12): m.add(manj(.3,0),t0+j*u,.10,.4,.4)
    if i>=5:
        for j,p in enumerate([0,7,12,16,12,7,11,7]): m.add(pluck(sa*2**((p if i%2 else [0,7,12,17,12,9,12,7][j])/12),1.4,.4,.996,.3),t0+j*2*u,.15,-.4,.35)
m.done('r2',2.6)
# 3 --- town beat: plucked riff, harmonium, bass, claps, tabla fills
u=60/104/4; sa=hz(57); CH=[(0,[0,4,7]),(-3,[-3,0,4]),(5,[0,5,9]),(-5,[-1,2,7])]; RF=[0,None,7,4,None,7,9,7,None,4,2,None,4,2,0,None]; H1="G4 P2 P2 D4 P4 | G2 P2 G2 R2 S6 -2 | m4 D2 D2 S'4 D4 | P2 D2 P2 m2 G4 R4"; H2="S'4 S'2 N2 D4 P4 | D2 S'2 D2 P2 G6 -2 | m2 P2 D4 S'2 D2 P4 | P2 m2 G2 R2 S6 -2"; form=[0,0,1,1,2,2,3,1,1,2,2,3]; m=Mix(len(form)*4*16*u)
for i,k in enumerate(form):
    for b in range(4):
        t=(i*4+b)*16*u; r,ch=CH[b]
        for j,p in enumerate(RF):
            if p is not None and k!=3: m.add(pluck(sa*2*2**((p+(0 if b in(0,3) else ch[0] if b==1 else 5))/12)*(1 if p<5 or b!=3 else .9439),.55,.3,.992,.25),t+j*u,.26,-.35 if j%2 else .3,.25)
        if k: 
            for j in(0,6,8,14): m.add(bass(sa/2*2**(r/12),(.9 if j in(0,8) else .4)*4*u*.9),t+j*u,.40,0,.02)
            for j in(0,8,10) if b%2 else(0,8): m.add(dhol('D'),t+j*u,.55,0,.06)
            for j in(4,12): m.add(clap(),t+j*u,.55,.05,.25)
            for j in range(16): m.add(jhanj(.08 if j%4!=2 else .2),t+j*u+(u*.12 if j%2 else 0),.13 if j%2==0 else .07,.35,.05)
        for j,c in enumerate(['na','.','.','te','tun','.','na','.','.','te','na','.','ge','.','na','te'] if b<3 else ['na','te','tun','te','na','na','te','na','tun','te','na','te','ge','ge','na','na']):
            if c!='.': m.add(tab(c,1.0),t+j*u,.26,.2,.15)
        m.add(harm([c+12 for c in ch],16*u*.98,sa/1),t,.16 if k!=3 else .24,-.1,.3)
    if k in(1,2,3): ns=notes(H1 if k==1 else H2); m.add((flute if k!=2 else muhuri)(ns,u,sa*2),i*4*16*u,.42 if k!=2 else .28,.05,.35)
m.done('r3',1.1)
# title --- conch over the lake, slow drums, flute, then the whole band
sa=hz(62); u=60/84/2; L=16*u; m=Mix(10*L); tanpura(m,sa,3.0,.10); t=np.arange(int(5.2*SR))/SR
def conch(l=5.2): t=np.arange(int(l*SR))/SR; f=sa*(1+.035*np.exp(-t*5))*(1+.003*np.sin(TAU*4.4*t)); p=np.cumsum(TAU*f/SR); e=np.minimum(t/.35,1)*np.clip((l-t)/.8,0,1)**.7; return sum(np.sin(h*p)/h**1.15 for h in range(1,9))*e*.30+flt(rng.standard_normal(len(t)),300,1800)*e*.02
m.add(conch(),.3,.7,0,.8); m.add(conch(4.2),6*L,.55,.2,.8)
Q=["S4 R2 G2 P6 -2","D4 P2 G2 R6 -2","S2 R2 G4 P2 D2 S'4","D2 P2 G2 R2 S6 -2","S'4 R'2 S'2 D6 -2","P2 D2 S'2 D2 P6 -2","G2 P2 D2 S'2 R'4 S'2 D2","P2 G2 R2 G2 S6 -2"]
for i in range(10):
    t0=i*L
    if i: m.add(flute(notes(Q[(i-1)%8]),u,sa*2),t0,.50,.05,.5)
    if i>=5: m.add(muhuri(notes(Q[(i-1)%8]),u,sa),t0,.16,-.25,.45)
    for j,c in enumerate('D..D..D.D..Dt.tt' if i>=3 else 'D.......D.......'):
        if c!='.': m.add(dhol(c),t0+j*u,(.75 if c=='D' else .4)*(.7+.05*i),0,.35)
    if i>=4:
        for j,c in enumerate('k.tkk.tkk.tkkttk'):
            if c!='.': m.add(dhol(c,.6),t0+j*u,.28,.35,.2)
        for j in(0,4,8,12): m.add(jhanj(.6),t0+j*u,.13,-.4,.35)
    if i>=2:
        r=[0,-3,5,-5][i%4]; m.add(harm([r+12,r+16 if r in(0,5,-5) else r+15,r+19],L*.99,sa/2),t0,.20,0,.4); m.add(bass(sa/2*2**(r/12),L*.48),t0,.42,0,.1); m.add(bass(sa/2*2**(r/12),L*.48),t0+L/2,.36,0,.1)
    for j in(0,8): m.add(manj(1.6),t0+j*u,.12,.45,.6)
m.done('theme',2.4)
