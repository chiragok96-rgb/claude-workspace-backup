# Sound for "Ten years, one missing pillar": foley made to the picture, plus a separate very soft piano bed. 48 kHz stereo.
import numpy as np, sys
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;DUR=79.8;N=int(SR*DUR);rng=np.random.default_rng(23);BUS={'fx':np.zeros((N,2)),'mus':np.zeros((N,2))};cur='fx'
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
# --- air of each place
t=tt(DUR);add(lp(nz(DUR),260),0,.045,-.3);add(lp(nz(DUR),240),0,.045,.3)
def bed(t0,t1,a,b,g,pan=0.):
    d=t1-t0;x=bp(nz(d),a,b);e=np.minimum(1,np.minimum(tt(d)/.6,(d-tt(d))/.6));add(x*e*(1+.4*np.sin(2*np.pi*.23*tt(d))),t0,g,pan)
add(crickets(2.9),0,.9,-.3);add(crickets(3.3),9.5,.6,.3);add(crickets(6.0),49.9,.9,-.2)
bed(9.4,12.9,300,1500,.04);bed(2.7,4.8,150,600,.05);bed(16.3,18.4,120,420,.06);bed(25.1,35.2,90,320,.06);bed(35.0,37.4,260,1100,.08,.2);bed(37.2,42.1,90,300,.06);bed(45.1,50,240,1000,.06,-.2);bed(55.8,57.6,300,1500,.035);bed(63.6,65.2,300,1500,.03);bed(65.1,67.6,200,900,.07);bed(67.6,69.6,300,1500,.03);bed(76,79.8,300,1500,.03)
def bird(t0,f=3200,pan=.5,g=.035):
    for k in range(rng.integers(2,5)):
        d=.07+.05*rng.random();x=tt(d);fr=f*(1+.22*np.sin(np.pi*x/d*(1+rng.random())));add(np.sin(2*np.pi*np.cumsum(fr)/SR)*hann(d),t0+k*.13,g,pan)
for q in (10.0,11.4,12.2,56.1,56.9,63.8,64.6,68.0,69.1,76.6,77.7,78.6,79.3):bird(q,2900+rng.random()*900,rng.random()*1.6-.8)
W=lambda t0,g=.5,d=.75,a=200,b=1200:add(whoosh(d,a,b),t0-d*.55,g,.15)
# --- joins: each one breathes with the move of the lens
W(2.74,.75,.9,160,1700);W(4.68,.55,.7);noiseline(5.75,.75,300,3800,.16,1.1);add(crack(.5),5.8,.18,.3);W(7.28,.5,.7);W(9.55,.7,.95,120,1500);W(12.75,.5,.75);W(16.35,.65,.9,140,1600);W(18.33,.6,.85,160,1700);W(21.85,.55,.7);W(23.42,.45,.6);W(25.15,.7,1.0,80,700);W(27.4,.4,.8,120,600);W(35.1,.5,.8);W(37.3,.5,.65);W(42.05,.8,1.0,150,2200);noiseline(44.85,.8,300,2600,.04,1.2);W(49.95,.5,.8);W(51.6,.5,.9,120,800);noiseline(55.55,.9,400,3000,.045,1.2);W(57.5,.45,.7);W(61.5,.45,.75);W(63.72,.5,.75);W(65.2,.55,.8,120,900);W(67.8,.7,1.0,200,2400);noiseline(69.2,.7,400,2800,.07,1.2);W(72.6,.45,.8);noiseline(75.75,.8,400,3000,.07,1.2)
# --- 1 home, crack
add(crack(.55),.86,.55,.4);add(grit(.9),.95,.5,.4);add(crack(.7),1.76,.8,.4);add(boom(41,1.6,3),1.78,.55,.3);add(grit(1.),1.85,.6,.4);steps([2.12,2.2],.12,.3)
# --- 2 notice
add(paper(.4,700,4200),2.95,.8);[(add(wood(210,.18),q,.95),add(thud(88,.35,14,1.1,2600),q,.6)) for q in (3.0,3.3)];steps([2.85,3.07,3.29],.2,.4);add(stone(110),3.62,.25,-.6);add(stone(104),3.98,.22,-.5);steps([3.86],.2,.3)
# --- 3 the slam
add(riser(.62,180,2600),4.44,.8);add(whoosh(.3,300,2200),4.8,.8);add(slam(1.25),5.06,1.2);add(boom(34,2.6,2.0),5.06,.95);add(grit(1.),5.12,.8);[add(stone(140+30*i),5.3+i*.09,.16,(i%2)-.5) for i in range(5)];x=tt(1.3);add(np.sin(2*np.pi*3100*x)*np.exp(-x*3.4),5.12,.022)
# --- 4 registry
add(whoosh(.3,300,1300),6.3,.5);add(thud(74,.5,10,.9),6.55,.95);add(wood(260),6.555,.6);add(shimmer(.6,84),6.6,.22);steps([6.95],.2,-.4)
# --- 5 three stones, then nothing
[add(stone(f),q,.62,p) for q,f,p in ((7.42,150,-.4),(7.8,168,-.1),(8.16,188,.2))];add(boom(36,2.0,2.2),8.52,1.1);add(crack(.6),8.5,.55,.3);add(grit(1.1),8.6,.6,.3)
def heart(q,g=.8):
    x=tt(.35);h=np.sin(2*np.pi*50*(x+.01*(1-np.exp(-x*40))))*np.exp(-x*13);add(h,q,g);add(h,q+.17,g*.62)
heart(8.95,.7);heart(9.4,.5)
# --- 6 field
steps([10.82,11.24,12.31],.12,.3);noiseline(10.0,2.4,900,3600,.025,.8,.3)
# --- 7 letter
[add(tick(2400,1.4),q,.6) for q in (13.15,13.27)];x=tt(1.8);add(np.sin(2*np.pi*100*x)*np.minimum(1,x/.2)*np.exp(-x*1.6),13.3,.05);add(paper(.8,700,5200,1.),13.65,.8,.2);add(shimmer(1.0,81),13.8,.32);add(bell(81,2.6),14.5,.24,.1);add(paper(.45),15.9,.6);add(shimmer(.5,84,False),15.95,.16)
# --- 8 record room
steps([16.45,16.65,16.85],.3,-.3,220);add(metal([1200,2600,4100],.3,16),16.95,.12);noiseline(16.95,1.2,120,300,.08);add(boom(44,1.4,3),17.42,.55);add(bell(63,2.0),17.45,.2)
# --- 9,10 void
heart(18.7,.75);heart(19.32,.75);[(add(paper(.26,1200,7000),19.72+i*.15,.75,.5-.12*i),add(tick(2600),19.72+i*.15,.12,.4)) for i in range(5)];add(riser(.5,200,2400),20.44,.55);add(slam(1.1),20.95,1.15);add(boom(37,2.0,2.4),20.95,.7);add(wood(220,.2),21.0,.3)
# --- 11 ten steps, ten notes
steps([21.98+i*.112 for i in range(10)],.30,0,330)
# --- 12 land leaves
noiseline(23.5,1.35,30,130,.75,.7);add(crack(.6),23.55,.8);add(boom(33,2.2,1.8),23.6,.9);add(grit(1.2),23.7,.9);add(thud(70,.6,8,.8),24.03,.6,-.3);add(crack(.4),24.0,.4,-.3);noiseline(24.2,.8,120,700,.2,1.2,.3)
# --- 13-16 hall, door one
for q,p in ((25.95,-.5),(26.35,.5)):add(boom(52,1.6,3),q,.6,p);add(stone(95),q,.5,p)
add(chain(.25,8),26.38,.25,.5);add(hinge(1.15),27.35,1.,-.1);add(thud(60,.6,8,.4),28.5,.55);steps([28.95,29.1],.1,-.2);steps([29.95,30.2,30.45,30.7,30.95],.24,.3,360);[add(coin(),31.0+.05*i+rng.random()*.03,.16,-.3+.05*i) for i in range(7)];add(whoosh(.28,300,1300),31.36,.5);add(wood(300,.2),31.6,.95);add(metal([620,1500,2700],.35,13),31.6,.35);add(wood(280,.15),31.72,.4);steps([31.9],.25,.2)
add(paper(.7,700,5000,1.),32.4,.8,.3);add(thud(82,.4,12,.8),33.35,.75);add(bell(78,3),33.36,.26);add(shimmer(.9,86),33.38,.3);add(whoosh(.5,200,1500),34.1,.6);add(wood(340,.15),34.62,.5);steps([34.7,34.94],.2,.1,360)
# --- 17 area
noiseline(35.35,1.3,1500,6500,.05,.8);add(shimmer(1.1,79),35.4,.2);add(thud(80,.4,12,.7),36.1,.55);add(boom(42,1.6,2.6),36.12,.45)
# --- 18,19 door two
steps([37.4,37.65,37.9],.22,.3,360);add(chain(.3,16),37.7,.95,-.3);add(chain(.3,16),37.96,.95,.3);add(whoosh(.3,300,1500),38.45,.55);add(slam(.7),38.78,.8);add(metal([420,980,1730,2900],.8,7),38.78,.7);add(chain(.4,12),38.82,.5);steps([39.08],.28,.2);[add(coin(),38.9+i*.11,.14,.1+.1*i) for i in range(7)]
add(paper(.55,700,5000),40.4,.8,.4);add(thud(95,.4,12,1.2,3000),41.0,.95);add(metal([520,1240,2300],.6,9),41.0,.5);add(chain(.35,12),41.02,.7);add(paper(.6,900,5200),41.1,.8,-.2);add(thud(130,.25,20,.5),41.62,.35)
# --- 20 Odisha
add(riser(1.65,120,2600,2.0),42.3,.55);[add(stone(120+i*14),42.5+i*.115,.20,-.7+i*.115) for i in range(13)];add(boom(33,3.0,1.5),43.95,1.05);add(shimmer(1.2,79),43.95,.3)
# --- 21,22 2023 against 1956
add(flap(.75,12),45.35,.9,.4);add(paper(.4),46.0,.9);add(thud(120,.3,18,.6),46.1,.4);add(flap(1.6,9),46.5,.25);add(shimmer(1.2,81),46.4,.2);add(whoosh(1.3,220,1900,1.3),47.75,1.05,-.2);add(flap(1.0,15),48.0,1.,-.4);add(boom(36,2.4,2.0),48.62,1.0);add(stone(84),48.62,.8);add(grit(.7),48.65,.3)
# --- 23-25 family, hand, glass
x=tt(2.7);add(np.sin(2*np.pi*(41+5*x)*x)*np.minimum(1,x/2.2)**2*np.minimum(1,(2.7-x)/.35),51.4,.42);noiseline(51.4,2.4,90,380,.18,1.3);[(add(coin(),52.35+i*.2,.34,-.3+.3*i),add(coin(),52.47+i*.2,.12,-.3+.3*i)) for i in range(3)];add(bowl(74),53.55,.6);add(shimmer(1.0,81),53.6,.3);add(whoosh(.9,300,1800),53.75,.5);add(bowl(81,3.0),54.55,.45);add(metal([1760,3520,5900],1.6,3.2),54.63,.22);steps([55.3,55.7],.1)
# --- 26 morning
steps([55.98,56.2,56.42],.22,-.3);[add(coin(),56.35+i*.05,.14,.2) for i in range(7)];add(whoosh(.24,300,1300),56.46,.5);add(wood(300,.2),56.68,.95);add(metal([620,1500,2700],.35,13),56.68,.3);add(wood(280,.15),56.8,.4);steps([57.02],.2)
# --- 27-29 desk
noiseline(57.65,.55,1500,5200,.07,.9,-.2);noiseline(58.1,.65,1500,5200,.07,.9);add(tick(2700,1.3),58.78,.45);add(bell(83,2.2),58.8,.18);add(paper(.4),59.75,.5)
for q,p in ((59.98,-.35),(60.4,.35)):add(paper(.25),q-.12,.8,p);add(thud(140,.25,20,.7),q+.03,.5,p);add(bp(nz(.28),1600,6200)*hann(.28,.35),q+.1,.17,p)
add(thud(170,.25,22,1.),61.98,.6);add(tick(3000,1.4),61.98,.4);add(whoosh(.3,400,1700),62.72,.3);add(thud(185,.25,22,1.),63.06,.55);add(bell(80,1.6),63.08,.14)
# --- 30-32
steps(np.arange(63.7,65.0,.23),.26,.0,310);add(paper(.5,300,1800),65.6,.5);noiseline(65.4,1.9,250,900,.10,1.,-.3);add(metal([900,2100,3300],.4,10),66.3,.10,.1);add(metal([1100,2500,3900],.4,10),67.3,.35);add(paper(.6),67.2,.7);add(hinge(.8),67.3,.55);add(shimmer(.9,79),67.4,.35)
noiseline(67.75,.75,60,260,.5,1.3,.3);add(riser(.7,200,2200),67.8,.4);add(slam(.8),68.5,.95);add(boom(40,2.6,1.9),68.5,.85);add(stone(110),68.5,.9,.2);add(bell(74,3.4),68.52,.3);add(shimmer(1.2,86),68.55,.35);steps([68.98,69.06,69.14,69.38],.12,.2)
# --- 33-36
for i in range(4):add(paper(.3),69.72+i*.42,.85,-.4 if i%2==0 else .4);add(thud(150+15*i,.2,24,.6),69.96+i*.42,.4)
[add(key_(1800+200*i),q,.5) for i,q in enumerate((72.86,73.06))];add(tick(2300,1.3),73.6,.4);add(whoosh(.4,600,3200),73.62,.6,.3);add(bell(88,1.2),73.72,.18)
for m,q in ((83,74.3),(90,74.42)):add(bell(m,1.6),q,.24)
[add(tt(.18)*0+np.sin(2*np.pi*165*tt(.18))*hann(.18,.5),q,.10) for q in (74.3,74.52)];add(paper(.8,900,6000),74.45,.95,.3);[add(tick(3000,1.2),75.2+i*.12,.25,.3) for i in range(3)]
add(shimmer(1.1,82),76.1,.24);steps([78.4,78.5],.12);x=tt(.12);add(np.sin(2*np.pi*1250*x)*np.exp(-x*55),78.55,.24)
# --- music: soft piano, a bamboo flute, low strings, a slow pulse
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

def flute(t0,notes,g=.5,pan=.15):
    for m,s,d in notes:
        x=tt(d);f=hz(m)*(1+.006*np.sin(2*np.pi*5.1*x)*np.clip((x-.25)/.4,0,1)-.035*np.exp(-x*22));p=2*np.pi*np.cumsum(f)/SR
        e=np.minimum(1,x/.09)*np.minimum(1,(d-x)/.22);y=np.sin(p)+.28*np.sin(2*p+.4)+.09*np.sin(3*p)+bp(nz(d),hz(m)*.9,hz(m)*3.2)*.10
        add(y*e*.30,t0+s,g,pan)
def cello(t0,m,d,g=.3,pan=-.2):
    x=tt(d);v=1+.004*np.sin(2*np.pi*5.3*x)*np.clip((x-.4)/.6,0,1);y=np.zeros_like(x)
    for det in (-.003,0,.0028):
        p=np.cumsum(hz(m)*v*(1+det))/SR;y+=2*(p%1)-1
    y=lp(y,min(900,hz(m)*6));add(y*np.clip(np.minimum(x/.6,(d-x)/.7),0,1)*.16,t0,g,pan)
def pulse(t0,t1,m,st,g=.3):
    i=0;q=t0
    while q<t1:
        x=tt(.5);add((np.sin(2*np.pi*hz(m)*x)+.3*np.sin(4*np.pi*hz(m)*x))*np.exp(-x*9)*np.minimum(1,x/.008),q,g*(1 if i%4==0 else .6));q+=st;i+=1
ch(0,[38,57,62,66,69],.6);flute(.35,[(74,0,.55),(76,.5,.45),(78,.9,.8)],.34);ch(1.78,[37,49,56],.42,.02);cello(2.4,38,2.5,.55);pad(2.6,2.4,[38,45,46],.2)
ch(3.02,[34,46],.4,.01);ch(3.32,[33,45],.4,.01)
# after the slam: almost nothing
cello(5.5,26+12,2.0,.4);ch(6.56,[43,59,62,67],.52);add(pn(74,3,.35),6.85,.5,.2)
for q,m in ((7.42,50),(7.8,53),(8.16,57)):add(pn(m,2.6,.5),q)
ch(8.52,[34,41,46],.6,.01);cello(8.5,34,1.5,.55)
# family
ch(9.7,[43,55,59,62],.5);flute(9.85,[(74,0,.5),(79,.42,.95),(78,1.3,.42),(76,1.65,.42),(74,2.0,.95)],.5);ch(11.2,[40,55,59,64],.42);cello(9.7,43,3.1,.4)
# the paper chase
pulse(12.95,18.3,38,.44,.30)
for i,m in enumerate([62,65,69,74,69,65]*2):add(pn(m,1.8,.20),12.95+i*.44,.5,.25*(-1)**i)
ch(14.5,[38,57,62,65,69],.5);ch(16.4,[34,53,58],.42);cello(16.3,34,2.1,.5);ch(17.45,[33,45,52,55],.5,.02)
cello(18.3,33,2.6,.5);pad(18.4,2.4,[45,52,53],.2);ch(20.97,[33,40,45],.6,.01)
for i,m in enumerate([57,59,60,62,64,65,67,69,71,72]):add(pn(m,1.6,.36),21.98+i*.112,.5,-.3+.06*i)
cello(23.4,29,1.9,.7);ch(23.6,[29,41,48,53],.5,.02);flute(24.0,[(69,0,.45),(65,.42,.75)],.32)
# two rules
pulse(25.95,35.0,38,.52,.34);ch(25.95,[38,50],.5,.01);ch(26.35,[37,49],.45,.01);cello(25.4,38,2.6,.45)
ch(27.5,[34,53,58,62],.42);ch(29.05,[41,53,57,60],.4);ch(30.6,[36,52,55,60],.4);ch(31.6,[33,45,52],.42,.02);cello(28,46,3.2,.32);ch(33.36,[43,55,59,62,67],.55);add(pn(79,3,.3),33.6,.5,.2);ch(34.2,[38,54,57,62,66],.5);flute(33.9,[(74,0,.4),(78,.35,.8)],.3)
cello(35.1,34,2.4,.6);pad(35.0,2.6,[46,53,58],.22);ch(36.12,[34,46,53,61],.42);pulse(37.3,42.0,33,.52,.36);ch(37.75,[33,45,52],.4,.02);ch(38.78,[32,44,51],.6,.01);cello(38.7,32,2.3,.5);ch(41.0,[31,43,50],.55,.01)
# Odisha: the swell
cello(42.1,38,3.2,.75);cello(42.3,45,3.0,.65,.2);cello(42.7,50,2.6,.55,-.3);cello(43.1,57,2.2,.5,.3);pad(42.2,3.1,[50,57,62,65],.34)
for i,m in enumerate([50,53,57,62,65,69,74,77]):add(pn(m,3,.24+.03*i),42.45+i*.185,.5,-.4+.1*i)
ch(43.95,[26+12,45,50,57,62,65,69,74],.62,.025)
# hope, then stone
ch(45.4,[43,55,58,62],.4);ch(46.3,[41,57,60,65],.42);for_=[(65,46.5),(67,46.85),(69,47.2),(72,47.55)]
for m,q in for_:add(pn(m,2.4,.32),q,.5,.2)
cello(48.0,38,2.0,.6);ch(48.62,[26+12,38+7,50,57],.62,.01)
# why
ch(50.1,[43,55,58,62],.42,.12);flute(50.15,[(74,0,.45),(70,.42,.42),(69,.8,.95)],.48);cello(51.4,39,2.4,.62);pad(51.5,2.3,[39,45,51],.26);ch(53.6,[41,53,57,60,65],.45);ch(54.62,[43,55,59,62,67,71],.62);flute(54.0,[(74,0,.5),(76,.45,.4),(79,.8,1.2)],.42);cello(54.5,43,1.6,.4)
# morning: the same tune, now major and walking
P=[(56.0,[43,55,59,62,67]),(57.55,[38,54,57,62]),(59.1,[40,55,59,64]),(60.6,[36,52,55,60]),(62.0,[43,55,59,62]),(63.7,[38,54,57,62,69])]
for q,c in P:ch(q,c,.46);cello(q,c[0],1.7,.26)
for q,m in [(56.7,71),(58.8,74),(60.0,67),(60.42,71),(61.98,74),(63.06,78),(64.3,76)]:add(pn(m,3,.32),q,.5,.2)
ch(65.4,[40,52,55,59],.38,.14);cello(65.3,40,2.2,.45);flute(66.0,[(71,0,.5),(67,.45,.7)],.3);pad(67.2,1.5,[50,57,62,66],.3)
ch(68.5,[31+12,50,55,59,62,67,71,74],.78,.02);pad(68.4,2.2,[55,59,62,67],.28);cello(68.4,43,1.8,.5);flute(68.7,[(79,0,1.0)],.4)
for q,c in [(70.0,[36,52,55,64]),(71.3,[38,54,57,62]),(72.7,[40,55,59,64]),(74.3,[36,52,55,60,67])]:ch(q,c,.44);cello(q,c[0],1.5,.24)
for i in range(4):add(pn([67,71,74,79][i],2.2,.28),69.96+i*.42,.5,.2)
ch(76.15,[43,55,59,62,67,74],.66);pad(76.0,3.7,[43,55,62,67],.24);flute(76.3,[(74,0,.5),(79,.45,.9),(78,1.3,.4),(76,1.65,.4),(79,2.05,1.35)],.46);cello(76.1,43,3.6,.32);ch(78.2,[43,59,62,67,71],.4)
# --- small warm room, then write
def verb(x,rt,g):
    n=int(rt*SR);out=x.copy()
    for c in (0,1):
        ir=lp(rng.standard_normal(n),5200)*np.exp(-np.arange(n)/SR*6.9/rt);ir/=np.sqrt((ir**2).sum());out[:,c]+=fftconvolve(x[:,c],ir)[:N]*g
    return out
fx=verb(BUS['fx'],.75,.16);mu=verb(BUS['mus'],1.9,.35);e=np.ones(N);k=int(.45*SR);e[-k:]=np.linspace(1,0,k)**1.2
for n,x in (('fx',fx),('mus',mu)):
    p=np.abs(x).max();x=np.tanh(x/p*4.2)*.9 if n=='fx' else x/p*.9;wavfile.write(f'audio/{n}.wav',SR,(x*e[:,None]*32767).astype(np.int16));print(n,'peak before',round(p,2))
