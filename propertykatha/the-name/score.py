# Sound for "The name that won't stick": foley made to the picture, plus a separate very soft piano bed. 48 kHz stereo.
import numpy as np, sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;DUR=66.3;N=int(SR*DUR);rng=np.random.default_rng(11);BUS={'fx':np.zeros((N,2)),'mus':np.zeros((N,2))};cur='fx'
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
# --- quiet room under everything, wind in the open scenes, birds in the morning
t=tt(DUR);room=lp(nz(DUR),260);add(room,0,.05,-.3);add(lp(nz(DUR),240),0,.05,.3)
def bed(t0,t1,a,b,g,pan=0.):
    d=t1-t0;x=bp(nz(d),a,b);e=np.minimum(1,np.minimum(tt(d)/.6,(d-tt(d))/.6));add(x*e*(1+.4*np.sin(2*np.pi*.23*tt(d))),t0,g,pan)
bed(0,2.3,300,1200,.03);bed(15.2,22.6,180,700,.06,-.2);bed(35,38.8,220,900,.05,.2);bed(49,51.6,300,1500,.035);bed(61.9,66.3,300,1500,.03)
def bird(t0,f=3200,pan=.5,g=.05):
    for k in range(rng.integers(2,5)):
        d=.07+.05*rng.random();x=tt(d);fr=f*(1+.22*np.sin(np.pi*x/d*(1+rng.random())));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*hann(d),t0+k*.13,g,pan)
for q in (39.1,40.7,49.1,49.9,50.7,62.5,63.8,65.1):bird(q,2900+rng.random()*900,rng.random()*1.6-.8,.035)
# --- the picture, moment by moment
add(shimmer(.9,86),.0,.16);steps([.62,.94],.22);add(whoosh(.75,120,600),1.3,.8);noiseline(1.35,.6,80,300,.12);add(paper(.4),1.75,.5,-.3)
add(whoosh(.3,300,1200),1.98,.5);add(thud(72,.6,9,.8),2.22,.95);add(wood(260),2.225,.7)
add(whoosh(.8),2.75,.6,.2);noiseline(2.8,.75,50,160,.35);add(thud(52,.7,7,.2),3.46,.45);steps([3.05,3.3,3.55],.2,-.1)
add(whoosh(.7),4.1,.6);noiseline(4.3,.55,50,170,.25);add(whoosh(.42,250,1900),4.66,1.);add(slam(1.2),5.08,1.15);[add(coin(),5.12+.05*i+rng.random()*.03,.13,(i%2)*1.2-.6) for i in range(6)];add(coin(),5.5,.12,.6)
add(whoosh(.7,200,800),5.9,.55,.2);add(paper(.75,500,2600,1.),6.25,.5,.5);add(metal([1900,4200],.35,16),6.55,.12)
for q in (7.15,7.95,8.75):
    x=tt(.35);h=np.sin(2*np.pi*52*(x+.01*(1-np.exp(-x*40))))*np.exp(-x*13);add(h,q,.75);add(h,q+.2,.5)
add(whoosh(.7),9.3,.55,.2);steps([9.25,9.5,9.72],.2);add(shimmer(.7,82),9.9,.2)
add(whoosh(.65),10.9,.5,.2);add(paper(.8,300,2200,1.),10.8,.6);add(paper(.45,1800,7000),11.32,.5);add(thud(150,.25,22,.4),11.88,.45);steps([12.62],.25,.3)
for q in np.arange(11.0,12.7,.25):add(tick(3000 if int(q*4)%2 else 3600),q,.10,.4)
add(whoosh(.65),12.3,.5,.2)
x=bp(nz(1.05),2600,8000)*(.35+.65*np.abs(np.sin(2*np.pi*6.8*tt(1.05))))*hann(1.05,.4);add(x,12.92,.075,.1);add(shimmer(1.1,84),13.0,.2)
add(shimmer(1.1,86,False),14.45,.26);noiseline(14.45,1.5,700,4200,.085,1.3,.3);noiseline(15.3,1.2,300,1500,.12,1.4)
add(whoosh(1.3,100,900,1.4),15.35,1.);add(paper(.5),15.7,.6,-.4);[add(wood(150+20*i,.2),15.85+i*.075,.22,(i%2)-.5) for i in range(9)];add(thud(58,.6,8,.2),16.15,.35);add(shimmer(1.6,79),16.4,.12);steps(np.arange(16.65,18.4,.26),.13)
noiseline(16.85,.6,50,170,.25);[add(tick(2400,1.3),q,.6) for q in (18.0,18.13,18.25)];x=tt(1.6);add(np.sin(2*np.pi*100*x)*np.minimum(1,x/.2)*np.exp(-x*1.6),18.2,.05);add(paper(.7),18.6,.7)
add(whoosh(1.3,180,1300),19.4,.8,.3);noiseline(19.2,.7,50,170,.22);add(paper(.5),20.2,.35,.5);[add(tick(2400,1.3),q,.6,.2) for q in (21.18,21.31,21.43)];add(bell(74,2.4),21.25,.22,.1)
noiseline(22.0,.65,50,170,.35);add(whoosh(.6),21.95,.5);add(paper(.5),22.1,.5);add(thud(66,.6,8,1.,1400),22.66,1.);add(paper(.3),22.66,.9);add(paper(.3),22.97,.8);noiseline(22.95,.9,250,900,.05,1.,-.3)
add(whoosh(.68),23.65,.5,.2);add(paper(.9,1200,6500,1.),24.42,.95,.1);add(paper(.6),24.8,.5,.4);add(shimmer(.5,84),25.2,.15)
add(whoosh(.65,200,800),26.2,.5);add(paper(.5),26.4,.6,-.3);steps([26.95,27.2,27.45],.22,-.3);[add(tick(3000 if i%2 else 3600),27.6+i*.5,.22,.1) for i in range(4)];add(thud(48,.6,7,.1),27.05,.35)
add(whoosh(.68),28.95,.5,.2);add(paper(.5),28.8,.6,-.4);add(paper(.5),29.0,.6,.4)
for q in (29.44,29.86):add(bp(nz(.34),1600,6200)*hann(.34,.35),q,.13,-.2 if q<29.6 else .25)
add(whoosh(.65),30.2,.5);add(paper(.5),30.5,.7,-.4);add(thud(95,.35,14,1.3,3500),30.98,.85);add(thud(55,.8,6.5,.7),31.4,.95);steps([30.65,30.92],.2,.5)
add(whoosh(.68),31.7,.45,.2)
for q in (31.98,32.32):noiseline(q,.4,500,1700,.12,.7);x=tt(.35);add(bp(np.sign(np.sin(2*np.pi*(95+40*x)*x)),400,1500)*hann(.35),q,.05)
[add(paper(.4),31.98+i*.2,.65,(-.6,.6)[i%2]) for i in range(6)];[add(tick(3300 if i%2 else 3900),32.3+i*max(.1,.17),.28,.3) for i in range(9)]
add(whoosh(.68),33.5,.5);add(whoosh(.35,250,1700),33.8,.9);add(slam(1.0),34.12,1.1);add(wood(210,.25),34.5,.7,.3);add(metal([1450,2300,3900],.5,10),34.52,.2,.3);add(wood(230,.2),34.72,.35,.3)
add(whoosh(.7,150,600),34.9,.6,.2);add(thud(50,.8,6,.1),35.62,.4);steps([35.3,35.6,35.9,36.2],.2,-.2)
add(whoosh(.7),36.4,.5,.2);noiseline(36.35,.65,50,170,.28);add(wood(330,.2),37.3,.6);steps([36.95,37.2],.2,.3);[add(coin(),37.85+i*.14,.10,.2+i*.08) for i in range(8)];noiseline(37.8,1.1,1200,4200,.07,.8,.5);steps([38.05,38.3,38.6],.18,.6)
# morning
add(whoosh(1.1,300,2600,1.3),38.2,.8);add(shimmer(1.,79),38.7,.2);add(paper(.6),38.7,.5,-.4)
for i in range(3):noiseline(38.72+i*.17,.62,500,1500,.07,.7,.4-.3*i);add(metal([880,2100,3300],.35,16),39.52+i*.17,.32,-.4+.4*i);add(wood(300,.12),39.52+i*.17,.4,-.4+.4*i)
steps([40.3],.22,.3);add(whoosh(.65),39.95,.45,.2);add(wood(240,.15),40.75,.45)
add(bell(88,.8),41.4,.10);x=tt(.12);add(np.sin(2*np.pi*1250*x)*np.exp(-x*55)+wood(500,.12)*.6,43.08,.38);add(whoosh(.45,500,2600),43.3,.45,.3);add(bell(81,1.2),43.75,.2);add(bell(88,1.2),43.86,.16);steps([43.55,43.8,44.02],.2,-.5)
for q in (45.85,46.02):x=tt(.25);add(np.sin(2*np.pi*300*x)*np.exp(-x*20),q,.42)
add(paper(.6,300,1800),45.55,.7,.4);add(thud(80,.4,12,.5),46.2,.35,.3)
add(whoosh(.68),47.35,.45,.2);add(paper(.6),47.3,.5);add(paper(.85,1000,6000),48.05,1.,.2);noiseline(48.3,.9,250,900,.05)
add(whoosh(.8),48.9,.55,.2);steps(np.arange(49.1,50.75,.3),.0);[add(bp(nz(.12),500,2600)*np.exp(-tt(.12)*32),q,.16) for q in np.arange(49.2,50.75,.3)]
add(whoosh(.6),51.0,.45,.2);add(tick(5200,1.5),50.95,.6);noiseline(51.0,.55,700,2800,.09,.8);add(whoosh(.35,250,1500),51.48,.6);add(thud(78,.6,9,.9),51.8,.95)
add(whoosh(.6),52.2,.45,.2);add(paper(.6),52.1,.6);add(shimmer(1.4,84),52.98,.42);add(bp(nz(1.1),2600,8000)*(.35+.65*np.abs(np.sin(2*np.pi*6*tt(1.1))))*hann(1.1,.4),53.0,.05);add(bell(86,3),54.15,.3);steps([54.55,54.9],.24,-.2)
add(whoosh(.55,150,700),54.95,.7,.2);[add(tick(3000 if i%2 else 3600),55.3+i*.22,.34,.3) for i in range(3)];add(thud(60,.5,9,.5),55.95,.5)
add(whoosh(.6),56.15,.5,.2);add(paper(.6),56.0,.6);add(paper(.7,500,2600,1.),56.6,.45,.4);add(metal([1900,4200],.4,14),57.2,.14);add(bell(81,1.6),57.35,.18)
add(whoosh(.68),58.85,.45,.2);add(thud(75,.4,12,.8),59.3,.5);noiseline(60.35,.62,1500,6500,.11,.8,.2);add(tick(2600,1.4),60.98,.6,.2);add(thud(190,.15,30,.4),60.97,.3)
add(whoosh(1.0,250,1800,1.4),61.5,.75,.2);noiseline(62.35,.9,60,220,.25);add(thud(62,.6,8,.2),63.25,.4);add(shimmer(.8,84),62.9,.22);steps([63.1,63.35],.16,.2);add(bell(86,2.6),63.6,.18);x=tt(.12);add(np.sin(2*np.pi*1250*x)*np.exp(-x*55),64.75,.22);steps([64.8],.2,.2)
# --- very soft piano, sparse on purpose
cur='mus'
def pn(m,d=4.,v=1.):
    t=tt(d);f=hz(m);s=np.zeros_like(t)
    for k in range(1,8):
        for det in (-.0004,.0005):s+=(.5/k**1.55)*np.exp(-t*(.55+.42*k)*(1+max(0,(m-60))/50))*np.sin(2*np.pi*f*k*np.sqrt(1+.0003*k*k)*(1+det)*t+rng.random()*6)
    return (s*np.minimum(1,t/.006)+lp(nz(d),900)*np.exp(-t*60)*.03)*np.minimum(1,(d-t)/.4)*v
def ch(t0,notes,v=.5,sp=.09,d=4.5):
    for i,m in enumerate(notes):add(pn(m,d,v*(1 if i==0 else .75)),t0+i*sp,.5,(m-62)/40)
def pad(t0,d,notes,v=.2):
    t=tt(d);s=sum(np.sin(2*np.pi*hz(m+dt)*t+rng.random()*6)*(1 if k==1 else .22)*1. for m in notes for dt in (-.05,.05) for k in (1,))/len(notes);add(s*np.clip(np.minimum(t/1.4,(d-t)/1.4),0,1),t0,v)
ch(0,[38,57,62,66,69],.6);ch(2.25,[35,54,62],.35);pad(3.0,2.1,[38,45],.16)
# silence after the refusal
pad(6.2,3.4,[35,42,47],.22);ch(7.1,[35,47,54],.35,.02)
ch(9.7,[43,59,62,66],.5);ch(11.3,[45,57,61,64],.45);ch(12.95,[38,57,62,66,74],.55);add(pn(78,3,.35),13.75,.5,.2)
ch(14.55,[34,53,58,61],.45,.12);pad(15.3,7.2,[38,45,50],.2);ch(16.2,[38,50,57],.4)
for i,m in enumerate([62,64,65,69,65,64]):add(pn(m,2.2,.24),17.0+i*.86,.5,.15)
ch(22.66,[34,46,53],.4,.02);ch(24.2,[43,55,58,62],.38);ch(26.45,[41,53,57,60],.36);ch(29.45,[34,53,58],.36);ch(31.4,[33,45,52],.42,.02);pad(31.8,2.4,[33,40,45],.2);ch(35.4,[38,50,53],.36,.15);ch(37.0,[36,48,55],.32)
P=[(39.0,[43,55,59,62,67]),(40.7,[38,54,57,62]),(43.4,[40,55,59,64]),(45.7,[36,52,55,60]),(47.95,[43,55,59,62]),(49.5,[38,54,57,62,69]),(51.5,[36,52,55,64]),(52.95,[43,55,59,62,67,71])]
for q,c in P:ch(q,c,.46)
for q,m in [(39.8,71),(41.5,69),(42.3,66),(44.2,67),(46.6,64),(48.6,71),(50.3,74),(54.15,79),(54.6,83)]:add(pn(m,3,.32),q,.5,.2)
pad(52.9,2.6,[55,59,62,67],.16);ch(57.0,[43,55,59,62],.4);ch(59.4,[40,55,59,64],.4);ch(61.0,[36,52,55,60],.4);ch(62.35,[43,55,59,62,67,74],.62);pad(62.3,4.0,[43,55,62,67],.2);add(pn(79,3.,.36),63.6,.5,.2);ch(64.75,[43,59,62,67,71],.36)
# --- small warm room, then write
def verb(x,rt,g):
    n=int(rt*SR);out=x.copy()
    for c in (0,1):
        ir=lp(rng.standard_normal(n),5200)*np.exp(-np.arange(n)/SR*6.9/rt);ir/=np.sqrt((ir**2).sum());out[:,c]+=fftconvolve(x[:,c],ir)[:N]*g
    return out
fx=verb(BUS['fx'],.75,.16);mu=verb(BUS['mus'],1.9,.35);e=np.ones(N);k=int(.45*SR);e[-k:]=np.linspace(1,0,k)**1.2
for n,x in (('fx',fx),('mus',mu)):
    p=np.abs(x).max();x=np.tanh(x/p*4.2)*.9 if n=='fx' else x/p*.9;wavfile.write(f'audio/{n}.wav',SR,(x*e[:,None]*32767).astype(np.int16));print(n,'peak before',round(p,2))
