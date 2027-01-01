"""python3 tools/sfx.py out.wav   Every sound in the film, built from noise and resonance, placed on the picture. Stereo 48 kHz. All times are film seconds."""
import numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;D=40.1667;N=int(D*SR)+SR;out=np.zeros((N,2));wet=np.zeros((N,2));G=np.random.default_rng(7)
def n(d): return G.standard_normal(int(d*SR))
def T(d): return np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,min(b,SR/2.1)],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2): return sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
def env(d,a,r,c=1.5):
    t=T(d);return np.minimum(1,t/max(a,1e-4))*np.clip((d-t)/max(r,1e-4),0,1)**c
def nm(x): return x/(np.abs(x).max()+1e-9)
def put(x,t,g=1,pan=0,rv=.15,pan2=None):
    i=int(t*SR);
    if i<0: x=x[-i:];i=0
    x=x[:N-i];p=np.linspace(pan,pan if pan2 is None else pan2,len(x));L=np.cos((p+1)*np.pi/4);R=np.sin((p+1)*np.pi/4);s=np.stack([x*L,x*R],1)*g;out[i:i+len(x)]+=s;wet[i:i+len(x)]+=s*rv
def slow(d,hz,lo=0,hi=1):  # smooth random control
    k=max(4,int(d*hz)+4);return lo+(hi-lo)*np.interp(np.linspace(0,k-1,int(d*SR)),np.arange(k),G.random(k))
def sweep(x,f0,f1,q=.5,st=40):  # moving band on noise
    L=len(x);o=np.zeros(L);w=L//st;h=np.hanning(2*w)
    for i in range(st+1):
        a=(i-1)*w;b=a+2*w;s=max(a,0);e=min(b,L)
        if e-s<64: continue
        f=f0*(f1/f0)**(i/st);y=bp(x[s:e],f*(1-q*.6),f*(1+q));o[s:e]+=y*h[s-a:e-a]
    return o
# ---- instruments
def whoosh(t,d,f0,f1,g,pan=-.5,pan2=.5,pk=.6):
    x=sweep(n(d),f0,f1,.7);u=T(d)/d;e=np.where(u<pk,(u/pk)**2.2,((1-u)/(1-pk))**1.6);put(nm(x*e),t,g,pan,.3,pan2)
def scratch(t,d,g,rate=11,pan=0):  # pencil on paper: grains that follow the strokes
    u=T(d);st=.35+.65*np.abs(np.sin(np.pi*rate*u+slow(d,6,0,2)))**.7;x=bp(n(d),2200,7600)*.8+bp(n(d),700,1500)*.5;g0=.6+.4*(G.random(len(u))>.35);put(nm(x*st*g0*env(d,.01,.04)),t,g,pan,.08)
def brush(t,d,g,pan=0,pan2=0):  # wet bristles
    x=bp(n(d),500,3200)*slow(d,26,.45,1)+bp(n(d),180,520)*.7*slow(d,12,.2,1);put(nm(x*env(d,.05,.12)),t,g,pan,.12,pan2)
def drip(t,f,g,pan=0,d=.16):  # drop in water
    u=T(d);x=np.sin(2*np.pi*(f*u+f*1.9*u*u))*np.exp(-u*30);x[:200]+=n(200/SR)*.25;put(nm(x),t,g,pan,.45)
def tear(t,d,g,lo=900,pan=0):  # paper fibres: dense random snaps whose rate follows the pull
    L=int(d*SR);r=slow(d,18,.15,1)**1.5;im=(G.random(L)<r*.020)*G.standard_normal(L)*2.2;x=bp(im+.10*n(d)*r,lo,9500)*1.2+bp(im,260,900)*.9;put(nm(x*env(d,.008,.05)),t,g,pan,.14)
def crack(t,g,f=900,pan=0,d=.5):  # ice
    u=T(d);x=np.zeros(len(u))
    for k in range(9):
        a=int(G.random()*.10*SR*(k>0));q=u[:len(u)-a];ff=f*(.6+2.6*G.random());x[a:]+=np.sin(2*np.pi*ff*q*(1-.25*q))*np.exp(-q*(28+50*G.random()))*(.4+G.random())
    x+=hp(n(d),2500)*np.exp(-u*55)*1.0;put(nm(x),t,g,pan,.5)
def boom(t,g,f=58,d=1.1,pan=0):
    u=T(d);x=np.sin(2*np.pi*(f*u+f*.5*(1-np.exp(-u*22))/22*1.0))*np.exp(-u*4.2)+lp(n(d),160)*np.exp(-u*9)*1.4;put(nm(x*env(d,.004,.3)),t,g,pan,.25)
def iron(t,g,f=190,pan=0,d=1.5):  # heavy plate: inharmonic modes
    u=T(d);x=np.zeros(len(u))
    for m,a in zip([1,1.58,2.24,2.92,3.76,5.1,6.7],[1,.8,.7,.5,.42,.3,.2]): x+=a*np.sin(2*np.pi*f*m*u+G.random()*6)*np.exp(-u*(2.2+m*1.3))
    x[:900]+=lp(n(900/SR),2500)*2*np.exp(-T(900/SR)*220);put(nm(x),t,g,pan,.4)
def chain(t,d,g,pan=0,rate=26):
    k=int(d*rate)
    for i in range(k):
        a=t+d*(i+G.random()*.8)/k;f=1700+2600*G.random();u=T(.09);x=(np.sin(2*np.pi*f*u)+.7*np.sin(2*np.pi*f*1.47*u)+.5*np.sin(2*np.pi*f*.53*u))*np.exp(-u*60);put(x,a,g*(.35+.65*G.random()),pan+.3*(G.random()-.5),.25)
def glass(t,f,g,pan=0,d=1.1):  # small warm bell
    u=T(d);x=np.sin(2*np.pi*f*u)*np.exp(-u*5)+.35*np.sin(2*np.pi*f*2.76*u)*np.exp(-u*11)+.18*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*22);put(nm(x*env(d,.002,.3)),t,g,pan,.5)
def knock(t,g,f=420,pan=0):  # chisel in wood
    u=T(.13);x=(np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*2.3*u))*np.exp(-u*55)+bp(n(.13),1500,6000)*np.exp(-u*90)*.9;put(nm(x),t,g,pan,.2)
def tick(t,g,hi=1,pan=0):
    u=T(.07);f=2300 if hi else 1750;x=(np.sin(2*np.pi*f*u)+.5*np.sin(2*np.pi*f*1.9*u))*np.exp(-u*110)+hp(n(.07),3000)*np.exp(-u*240)*.9;put(nm(x),t,g,pan,.3)
def bed(t,x,g,a=.4,r=.4,pan=0): put(nm(x)*env(len(x)/SR,a,r,1),t,g,pan,.1)
def wave(t,d,g,pan=0,pan2=0,pk=.55):
    u=T(d)/d;e=np.where(u<pk,(u/pk)**1.8,((1-u)/(1-pk))**1.3);x=lp(n(d),700)*1.1+bp(n(d),900,5200)*.55*e+hp(n(d),5000)*.18*(u>pk*.9)*e;put(nm(x*e),t,g,pan,.15,pan2)
def splash(t,d,g,pan=0):
    u=T(d);x=bp(n(d),500,4200)*np.exp(-u*7)*slow(d,40,.3,1)+lp(n(d),420)*np.exp(-u*10)*1.4;put(nm(x*env(d,.006,.1)),t,g,pan,.3)
    for i in range(6): drip(t+.10+G.random()*d*.6,500+900*G.random(),g*.35,pan+.5*(G.random()-.5))
def creak(t,d,g,f=130,pan=0):  # wood or steel under load: slipping saw
    u=T(d);ph=np.cumsum(f*(1+.5*slow(d,7,-1,1)))/SR;x=np.zeros(len(u));idx=np.where(np.diff(np.floor(ph))>0)[0];x[idx]=.6+.4*G.random(len(idx));x=bp(x,350,1100)*1.4+bp(x,1200,2600)*.6;put(nm(x*env(d,.12,.2)),t,g,pan,.3)
# ---- the film
# 1 sky, pencil on paper
d=2.3;bed(-.02,bp(n(d),250,1100)*slow(d,2,.5,1),.13,.05,.5)
for t,f in((.16,1),(.38,1.1)):  # two far gulls
    u=T(.24);put(nm(np.sin(2*np.pi*np.cumsum(1500*f+500*np.sin(np.pi*u/.24))/SR)*env(.24,.03,.1)*(1+.4*np.sin(2*np.pi*55*u))),t,.05,.5,.9)
scratch(.68,.48,.30,9,-.1);scratch(1.30,.27,.30,10,-.2);whoosh(1.46,.86,260,1900,.36,0,0,.78)
# 2 she is drawn, and steps out
scratch(2.04,.56,.30,10,-.15);scratch(2.62,.38,.20,15,.2);scratch(3.08,.30,.28,10,0);whoosh(2.94,.34,500,2600,.20,.2,.1,.5)
for i,f in enumerate((1046,1318,1568,2093)): glass(3.06+i*.055,f,.085,.2)
tear(3.05,.16,.10)
# red brush across the frame
brush(3.66,.58,.42,-.7,.7)
# 3 sign painting
for t,e,a,b in((4.10,.5,-.5,-.1),(4.80,.5,0,.5),(5.42,.48,-.5,-.1),(6.02,.48,0,.5)): brush(t,e,.33,a,b)
for t in(4.75,5.55,5.95,6.3,6.62): drip(t,420+300*G.random(),.07,G.random()-.5)
bed(3.9,lp(n(3.2),500)*slow(3.2,1.2,.3,1),.09,.5,.6)
whoosh(6.72,.60,900,260,.26,0,0,.85);splash(7.18,.55,.34)
# 4 the page tears
bed(7.3,bp(n(3.5),180,700)*slow(3.5,1.5,.4,1),.10,.5,.5)
scratch(7.50,.44,.18,8,-.1);scratch(8.52,.40,.15,8,-.1)
tear(8.50,.14,.50);tear(8.80,.17,.50);tear(9.12,.16,.52);tear(9.24,.45,.20,1300);tear(9.75,.24,.34);tear(10.10,.22,.22)
for t,f in((8.56,1300),(8.86,1000),(9.18,850),(9.80,1100)): crack(t,.17,f,.2*(G.random()-.5))
scratch(9.88,.30,.15,8,.2);creak(9.3,.8,.07,95);tear(10.34,.52,.60,600);whoosh(10.38,.62,300,1600,.30,0,0,.75)
# 5 rain
d=3.15;r=hp(n(d),1400)*.5+bp(n(d),500,2600)*.5;im=(G.random(int(d*SR))<.0016)*G.standard_normal(int(d*SR));r=nm(r)*.55+nm(bp(im,900,6000))*.8;bed(10.5,r,.24,.45,.5)
u=T(2.0);put(nm(lp(n(2.0),110)*slow(2.0,5,.1,1)*env(2.0,.25,1.4)),10.9,.26,-.3,.4)
scratch(10.98,.5,.20,7);scratch(12.40,.28,.19,7);scratch(12.88,.28,.19,7)
for i in range(4): put(nm(lp(n(.07),900)*np.exp(-T(.07)*60)),11.40+i*.12,.14,-.3,.2)
put(nm(bp(n(.22),300,1600)*env(.22,.02,.15)),11.80,.14,-.2)
drip(13.06,300,.34,0,.3);boom(13.08,.14,70,.8)
# 6 cold sea
d=3.7;bed(13.1,lp(n(d),420)*slow(d,1.6,.25,1)+bp(n(d),700,1700)*.16*slow(d,3,0,1),.20,.4,.5)
for t in(13.7,14.25,15.9): drip(t,480+260*G.random(),.07,.5*(G.random()-.5))
splash(14.52,.5,.20,.2);splash(15.06,.6,.25,0)
for t,g in((13.5,.10),(13.78,.07),(15.1,.12),(15.38,.08),(15.75,.11),(16.03,.07)): boom(t,g,62,.25)   # heart
whoosh(16.25,.62,240,900,.20,0,0,.6)
# 7 windows light one after another, then his years fly to her
d=3.5;bed(16.6,lp(n(d),360)*slow(d,1.4,.3,1),.15,.4,.5);creak(16.9,1.1,.06,70,-.3);creak(18.3,1.2,.07,62,.3)
P=[784,880,988,1175,1318,1568,1760,1976]
for t0,k in((16.80,6),(17.42,6),(18.44,8)):
    for i in range(k): tick(t0+i*.055,.07,1,-.6+1.2*i/k);glass(t0+i*.055,P[i%8],.045,-.6+1.2*i/k,.7)
for i in range(34): glass(19.10+.95*(i/34)**.8+.02*G.random(),P[G.integers(8)]*(1+(i>16)),.030,.8*(G.random()-.5),.6)
whoosh(19.15,1.08,350,2400,.26,.5,0,.8)
# 8 morning on the beach
d=3.5;bed(20.0,lp(n(d),800)*slow(d,.9,.35,1)+bp(n(d),1500,4200)*.22*slow(d,.9,.2,1),.20,.3,.3)
for t,f in((20.35,1),(20.62,1.08),(21.5,.96)):
    u=T(.26);put(nm(np.sin(2*np.pi*np.cumsum(1350*f+600*np.sin(np.pi*u/.26))/SR)*env(.26,.03,.12)*(1+.5*np.sin(2*np.pi*60*u))),t,.055,-.5,.7)
for t,e in((20.19,.26),(20.56,.34),(21.90,.30),(22.55,.30)): x=bp(n(e),900,4200)*slow(e,30,.2,1)*env(e,.02,.1);put(nm(x),t,.22,-.1)
for i in range(18): put(nm(bp(n(.08),300,1500)*np.exp(-T(.08)*45)),20.45+i*.14,.055,.4*np.sin(i))
wave(22.72,1.25,.46,.8,-.7,.5)
# 9 the tree grows, the words are cut, the seasons pass
creak(23.12,.62,.12,60);whoosh(23.1,.55,180,700,.14,0,0,.6)
for t0,e,k in((23.66,.34,5),(24.30,.44,6),(25.38,.52,7)):
    for i in range(k): knock(t0+e*i/k,.19*(.8+.4*G.random()),380+90*G.random(),-.3+.6*i/k)
for t,f in((23.95,3200),(24.1,3700),(24.22,3400),(24.5,3000)):  # bird
    u=T(.09);put(nm(np.sin(2*np.pi*np.cumsum(f+900*np.sin(2*np.pi*11*u))/SR)*env(.09,.01,.04)),t,.045,.6,.5)
d=1.1;x=hp(n(d),1800)*slow(d,45,.1,1)+bp(n(d),400,1500)*.5;put(nm(x*env(d,.35,.5)),24.52,.30,.8,.15,-.8)
d=1.4;put(nm(hp(n(d),2400)*slow(d,14,.0,1)**2*env(d,.3,.5)),25.4,.07,.2)
# 10 ink
for t in(26.24,26.34,26.42,26.50,26.57,26.66): drip(t,170+150*G.random(),.24,1.2*(G.random()-.5),.3)
def ooze(t,d,g):
    x=lp(n(d),260)*slow(d,9,.1,1)
    put(nm(x*env(d,.15,.3)),t,g)
    for i in range(int(d*9)): drip(t+G.random()*d,110+130*G.random(),g*.35,G.random()-.5,.22)
ooze(26.7,.5,.20);ooze(27.2,.45,.22);ooze(28.2,.75,.24)
for t in(26.73,27.47,28.35,28.81): scratch(t,.3,.10,7)
for i in range(7): put(nm(bp(n(.12),350,1300)*env(.12,.02,.08)),27.0+i*.34,.07,-.4)
d=1.0;u=T(d);put(nm(lp(n(d),220)*(u/d)**2*env(d,.3,.15)+.5*np.sin(2*np.pi*(95*u-32*u*u))*env(d,.3,.3)),29.1,.36)
# 11 iron under the sea
d=3.5;u=T(d);bed(29.7,lp(n(d),150)+.25*np.sin(2*np.pi*46*u),.20,.4,.5)
for i in range(16): drip(29.9+G.random()*2.9,260+420*G.random(),.045,1.4*(G.random()-.5),.12)
for t,f,g in((30.02,230,.26),(30.54,190,.31),(31.16,150,.38)): chain(t-.20,.20,.075,0,34);iron(t,g,f);boom(t,g*.9,54)
creak(31.45,.9,.11,80);boom(31.9,.08,60,.3);boom(32.15,.06,60,.25);boom(32.45,.08,60,.3)
for i,f in enumerate((523,659,784,1046,1318)): glass(32.25+i*.16,f,.055,.5-.1*i,1.2)
whoosh(32.56,.92,260,2100,.28,.3,0,.82)
# 12 the clock: too fast, caught, pushed back, slower and slower
t=33.05;gap=.085;k=0
while t<36.75: tick(t,.16 if t<34 else .19,k%2,.15*(-1)**k);gap=.085 if t<33.6 else gap+(.014 if t<34.3 else .055);t+=min(gap,.52);k+=1
iron(33.76,.10,310,.3,.7);creak(33.9,1.0,.13,105,.3);creak(35.0,1.2,.09,88,.3)
for t0,k in((33.47,2),(33.70,5),(34.12,5)):
    for i in range(k): glass(t0+i*.06,1568+80*i,.030,-.4+.06*i,.5)
for i in range(12): glass(34.6+i*.13,P[i%8]/2,.026,-.7+1.4*i/12,.8)
def bell(t,f,g):
    u=T(2.6);x=sum(a*np.sin(2*np.pi*f*m*u)*np.exp(-u*q) for m,a,q in((.5,.6,1.1),(1,1,1.5),(1.19,.5,2),(1.5,.4,2.3),(2,.6,2.8),(2.74,.3,4),(3.76,.2,6)));put(nm(x*env(2.6,.003,.8)),t,g,0,.5)
bell(36.42,392,.13);whoosh(36.25,.86,240,1200,.20,0,0,.75)
# 13 time is still
for i,t in enumerate((37.2,37.95,38.75,39.6)): tick(t,.11-.018*i,i%2)
scratch(37.14,.32,.15,8,-.3);scratch(37.55,.33,.15,8,.3);scratch(38.0,.5,.14,8,-.3);scratch(38.88,.45,.14,8,.3)
bell(37.16,523,.055);whoosh(39.15,1.0,240,1000,.16,.3,-.1,.6);bed(39.3,bp(n(.9),250,1100),.10,.5,.05)
# ---- a small room round everything
d=1.5;u=T(d);ir=np.stack([hp(lp(n(d),5200),250)*np.exp(-u*4.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));w=np.stack([fftconvolve(wet[:,i],ir[:,i])[:N] for i in(0,1)],1)
y=hp((out+w*.55).T,38).T[:int(D*SR)];y=np.tanh(y*1.1)/1.1
f=int(.02*SR);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None]
wavfile.write(sys.argv[1],SR,(y*32767*.95).astype(np.int16));print('peak',np.abs(y).max(),'rms dB',20*np.log10(np.sqrt((y**2).mean())))
