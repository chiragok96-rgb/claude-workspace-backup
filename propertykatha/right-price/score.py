# python3 score.py film  -> audio/film_mus.wav, audio/film_fx.wav      One score for the mixed film; every hit lands on the picture.
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM=sys.argv[1];A=FM=='3d';DUR=json.load(open('film.json'))['dur'];MX=Mix(DUR);R=np.random.default_rng(7)
n_=[18,12,8,16,12,16,12,18,12,16,20,6,10];b_=[0,5.8,9.68,12.34,17.74,21.99,27.63,31.91,37.84,41.64,46.7,53.43,55.5,DUR]
SEG=[(b_[i],b_[i+1],n_[i]) for i in range(13)]
def T(s,b):a,z,n=SEG[s];return a+(z-a)*b/n
def L(s,b,l):return T(s,b+l)-T(s,b)
OC={'harp':0,'piano':0,'pianos':0};I={}
def ins(n):
    if n not in I:I[n]=Inst(*SETS[n],oct=OC.get(n,1))
    return I[n]
PAN=dict(cello=.28,celloF=.28,cpizz=.3,cspic=.3,vln=-.32,vlnF=-.32,vpizz=-.35,vtrem=-.3,vla=.12,bass=.15,harp=-.42,flute=.1,flutes=.1,horn=-.15,piano=.05,pianos=.05,glock=.4,mar=-.3)
def P(n,m,t,d=None,v=.5,rel=.3,att=0.,bus='mus'):MX.add(bus,ins(n).note(m+(.08 if n=='harp' else 0),d,1.,rel,att),t+R.normal()*.004,v,PAN.get(n,0))
Pc='Percussion/'
def H(f,t,g=.5,pan=0,bus='mus',d=None,rate=1.):
    x=rd(V+f if not f.startswith('/') else f);x=x/(np.abs(x).max()+1e-9)
    if rate!=1:n=int(len(x)/rate);p=np.arange(n)*rate;i=np.minimum(p.astype(int),len(x)-2);fr=(p-i)[:,None];x=x[i]*(1-fr)+x[i+1]*fr
    if d:x=x[:int(d*SR)].copy();r=min(len(x),int(.25*SR));x[-r:]*=np.linspace(1,0,r)[:,None]
    MX.add(bus,x,t,g,pan)
def swell(t,g=.3,f='susCymb1-cresc-Median_v1.wav'):
    x=rd(V+Pc+f);k=np.argmax(F(np.abs(x).max(1),8,'low'));H(Pc+f,t-k/SR,g,-.2)
def gliss(t,d,up=True,g=.3,sc=(0,2,4,7,9),root=62,oc=2):
    n=[root+12*o+s for o in range(oc) for s in sc]+[root+12*oc];n=n if up else n[::-1]
    for i,m in enumerate(n):P('harp',m,t+d*(i/len(n))**.85,None,g*(.5+.5*i/len(n)))
N_={c:i for i,c in enumerate(['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'])}
def M(s):return N_[s[:-1]]+12*(int(s[-1])+1)
CH=dict(Dm=(38,[50,57,62,65]),Dm9=(38,[50,57,64,65]),Bb=(34,[50,53,58,65]),Gm=(43,[50,55,58,62]),C=(36,[48,55,60,64]),CE=(40,[48,55,60,67]),F=(41,[53,57,60,65]),A=(33,[49,52,57,64]),A5=(33,[52,57]),Am=(33,[48,52,57,64]),D5=(38,[50,57]),D=(38,[50,57,62,66]),G=(43,[50,55,59,62]),GD=(38,[50,55,59,62]),Bm=(35,[50,54,59,66]),D0=(38,[50,57,64]))
def chords(sec):
    ev=[(s,b,c) for s,l in sec.items() for b,c in l];ev.sort();o=[]
    for i,(s,b,c) in enumerate(ev):t=T(s,b);e=T(*ev[i+1][:2]) if i+1<len(ev) else DUR;o.append((t,e,c,s,b))
    return o
def line(n,s,notes,v=.5,rel=.35,att=.03,grace=0,leg=.06):
    for b,m,l in notes:
        m=M(m);t=T(s,b);d=L(s,b,l)
        if grace and R.random()<grace:P(n,m+2,t-.07,.06,v*.6,.05)
        P(n,m,t,d+leg,v*(.9+.2*R.random()),rel,att)
CS=chords({0:[(0,'D5'),(1,'Dm'),(6,'Bb'),(11,'Gm'),(15,'A5')],1:[(0,'Dm'),(4,'Bb'),(8,'A5')],2:[(0,'Bb'),(4,'C')],3:[(0,'Gm'),(4,'Bb'),(8,'C'),(10.5,'D')],4:[(0,'D5'),(4,'Bm'),(8,'G')],5:[(0,'D'),(4,'G'),(8,'Bm'),(12,'A5')],6:[(0,'D'),(4,'G'),(8,'A5')],7:[(0,'Bm'),(5,'G'),(9,'D'),(14,'A5')],8:[(0,'Bm'),(3,'G'),(5.4,'D')],9:[(0,'G'),(5,'D'),(10,'Bm'),(13,'A5')],10:[(0,'D'),(4,'G'),(8,'Bm'),(12,'G'),(16,'A5')],11:[(0,'G'),(3,'A5')],12:[(0,'D'),(4,'G'),(6,'D')]})
LV={0:.62,1:.42,2:.5,3:.72,4:.55,5:.7,6:.75,7:.62,8:.85,9:.75,10:.7,11:1.,12:.9}
for t,e,c,s,b in CS:
    r,v=CH[c];g=LV[s];w=(SEG[s][1]-SEG[s][0])/SEG[s][2]
    for q,m in enumerate(v):P(['cello','vla','vln','vln'][q%4],m,t-.05,e-t+.25,(.17 if s<4 or s in(8,11,12) else .115)*g,.55,.22)
    P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.28*g,.4,.06)
    kk=int(round((e-t)/w));up=[z+12 for z in v]+[v[0]+24]
    for i in range(kk):
        x=t+i*w;rr_=r if r>=36 else r+12
        if s in(0,1,2):
            if x>.6:P('harp',up[[0,2,1,3][i%4]%len(up)],x,None,.17 if s else .13)
        elif s==3:P('vpizz',up[(i*2)%len(up)],x,None,.20);P('cspic',v[0],x,.2,.16+.012*(b+i))
        else:
            if i%4==0:P('cpizz',rr_,x,None,.40*g+.06)
            elif i%4==3:P('cpizz',rr_+7,x,None,.22*g)
            P('vpizz',up[(i*2+1)%len(up)],x+w/2,None,.12*g);P('mar',up[(i*3)%len(up)],x,None,.16*g)
            if s in(8,11,12) and i%2==0:P('cspic',v[0],x,.22,.24)
fl=lambda s,n,v=.42:line('flute',s,n,v*.86,.22,.015,.35,.02)
line('celloF',0,[(1.2,'D4',2.8),(4,'F4',2),(6,'D4',2),(8,'Bb3',3),(11,'G3',2),(13,'Bb3',2),(15,'A3',3)],.44);fl(1,[(0,'A4',2),(2,'D5',2),(4,'F5',3),(7,'E5',1),(8,'E5',3.6)],.36)
line('vlnF',2,[(0,'F4',2),(2,'Bb4',2),(4,'C5',2),(6,'E5',2)],.26);line('horn',3,[(0,'G3',4),(4,'D4',4),(8,'E4',2.5),(10.5,'F#4',5)],.36);line('vlnF',3,[(0,'Bb4',4),(4,'D5',4),(8,'G5',2.5),(10.5,'A5',2.5),(13,'F#5',2.6)],.32)
pt=[62,64,66,69,71];[P('mar',pt[i%5]+12*(i//5),13.7+2.2*(i/22)**.8,None,.16+.012*i) for i in range(16)];[P('glock',m,15.92+i*.05,None,.12) for i,m in enumerate((74,78,81,86))]
fl(4,[(0,'D5',1),(1,'F#5',1),(2,'A5',2),(4,'B5',2),(6,'A5',1),(7,'F#5',1),(8,'G5',2),(10,'B5',2)],.38);TH=[(0,'A5',1),(1,'B5',1),(2,'A5',1),(3,'F#5',1),(4,'G5',2),(6,'B5',1),(7,'A5',1),(8,'F#5',2),(10,'D5',2),(12,'E5',3)];fl(5,TH,.44)
fl(6,[(0,'F#5',1),(1,'A5',1),(2,'D6',2),(4,'B5',2),(6,'G5',2),(8,'A5',3)],.44);line('celloF',7,[(0,'B3',2),(2,'D4',3),(5,'G4',2),(7,'B4',2),(9,'A4',3),(12,'F#4',2),(14,'E4',4)],.42);fl(7,[(9,'F#5',1),(10,'A5',1),(11,'B5',1),(12,'A5',2),(14,'E5',1),(15,'F#5',1),(16,'A5',2)],.34)
for t,m in((32.9,'D6'),(33.7,'F#6'),(34.3,'B6')):P('glock',M(m),t,None,.12)
line('vlnF',8,[(0,'D5',3),(3,'E5',2.4),(5.4,'F#5',2.6),(8,'A5',4)],.36);line('horn',8,[(5.4,'D4',3),(8.4,'F#4',3.6)],.36);fl(9,[(0,'B5',2),(2,'A5',1),(3,'G5',2),(5,'F#5',1),(6,'A5',3),(10,'D6',2),(12,'B5',1),(13,'A5',3)],.42);line('horn',9,[(5,'A3',5),(10,'D4',5)],.24)
fl(10,[(0,'F#5',1),(1,'A5',1),(2,'B5',2),(4,'D6',1),(5,'B5',1),(6,'G5',2),(8,'F#5',2),(10,'D5',2),(12,'G5',2),(14,'B5',2),(16,'A5',3.6)],.42);line('vlnF',10,[(12,'D5',4),(16,'E5',4)],.24)
for n,v in(('vlnF',.42),('flute',.34)):line(n,11,[(0,'B5',2),(2,'D6',1),(3,'E6',3)],v)
line('horn',11,[(0,'G4',3),(3,'A4',3)],.4);fl(12,[(0,'D6',1),(1,'A5',1),(2,'B5',1),(3,'A5',1),(4,'G5',1),(5,'B5',1),(6,'A5',3.4)],.46);line('vlnF',12,[(0,'F#5',4),(4,'G5',2),(6,'F#5',3.4)],.34)
# hand drums and anklet bells, from the moment the world turns to paper
D={5:.7,6:.9,7:.6,8:.9,9:.85,10:.75,11:.9,12:.7}
for s,(a,z,n) in enumerate(SEG):
    if s==3:
        for i in range(21):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(1+(i>8)+(i>16),1+i%2),T(3,i/2),.10+.014*i,.1)
    if s not in D:continue
    for i in range(n*2):
        t=T(s,i/2);q=i%16;g=D[s]
        if s==12 and i>13:continue
        if q in(0,6,10):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(3 if q==0 else 2,1+i%2),t,g*(.42 if q==0 else .30),.15)
        if q in(4,12,14):H(Pc+'Conga-HitN_v%d_rr%d_Sum.wav'%(2 if q==12 else 1,1+i%2),t,g*.26,-.15)
        if q in(2,3,7,8,11,15):H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.10+.08*R.random()),.3)
        if q%4==0:H('Miscellania Raw/Misc 2/sleighbell1_hit_quiet.wav',t,.11*g,-.3)
tm='Timpani/Timpani'
for t,g in((.35,.75),(15.9,.5),(39.55,.55),(54.0,.6)):H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',t,g);H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',t,g*.7)
[P('vtrem',m,.36,1.6,.17,.5) for m in(69,74,77)];swell(15.88,.26);swell(39.5,.2);swell(53.95,.3);H(Pc+'cymbal-crash1_pp_rr1.wav',54.0,.24)
gliss(9.75,1.0,True,.22,(0,3,5,7,10),50);gliss(20.3,1.75,True,.36);gliss(38.5,1.0,True,.3);gliss(52.75,1.2,True,.34);gliss(55.45,.7,True,.26)
for i,m in enumerate((50,57,62,66,69,74,78,81)):P('harp',m,T(12,6)+i*.045,None,.3)
P('glock',M('A6'),56.75,None,.13)
for t,m in zip((26.2,30.6,36.2,40.2,45.5),('D6','E6','F#6','A6','D7')):P('glock',M(m),t,None,.13)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.5;mus=verb(mus,.18,d=2.1,seed=3)
# ---------------------------------------------------------------- foley (same clock as the picture)
fx=lambda x,t,g=1.,pan=0.:MX.add('fx',np.asarray(x),t,g,pan)
def Kn(n,t,g=.4,pan=0.,rate=1.,d=None):H(KE+n+'.ogg',t,g,pan,'fx',d,rate)
def steps(ts,g=.22,pan=0.):[Kn('footstep_%d'%(i*3%10),q,g*(.8+.4*R.random()),pan,.9+.2*R.random()) for i,q in enumerate(ts)]
def pap(t,g=.5,pan=0.,k=1,rate=1.):Kn('book_flip_%d'%k,t,g,pan,rate)
bells=sorted(glob.glob(V+'Miscellania Raw/Misc 2/NepaleseBells/fx1_short*.wav'));bel=lambda t,g=.12,p=0.,i=0:H(bells[i%len(bells)],t,g,p,'fx',1.6)
W=lambda t,g=.5,d=.75,a=200,b=1300,p=0.:fx(Y.whoosh(d+.45,a*.6,min(b,1500)*.6),t-(d+.45)*.5,g*1.25,p)
sl=lambda t,g=.25,r=1.:H(V+'Miscellania Raw/Misc 2/sleighbell1_hit_%d.wav'%(1+int(t*7)%3),t,g,0,'fx',.8,r)
bird=lambda t0,f=3200,p=.5,g=.05:[fx(np.sin(2*np.pi*np.cumsum(f*(1+.22*np.sin(np.pi*Y.tt(.09)/.09*1.5)))/SR)*Y.hann(.09),t0+k*.13,g,p) for k in range(3)]
air=Y.lp(Y.nz(DUR),300);fx(air,0,.02,-.3);fx(Y.lp(Y.nz(DUR),260),0,.02,.3)
def bed(a,b,lo,hi,g,p=0.):d=b-a;x=Y.bp(Y.nz(d),lo,hi);e=np.minimum(1,np.minimum(Y.tt(d)/.5,(d-Y.tt(d))/.5));fx(x*e*(1+.4*np.sin(2*np.pi*.3*Y.tt(d))),a,g,p)
for q in(1.3,5.6,8.2,18.4,23.2,25.0,28.2,31.0,33.2,35.6,47.4,49.9,53.3,55.8,57.6):bird(q,2900+R.random()*900,R.random()*1.6-.8)
bed(0,9.6,120,600,.07);bed(5.5,9.8,300,1500,.05);bed(41.6,46.6,90,300,.07);bed(52.9,55.6,250,1500,.11)
def coins(a,b,n,g,p=0.,ease=1.):[fx(Y.coin(),a+(b-a)*(i/max(1,n-1))**ease,g*(.7+.5*R.random()),p+(R.random()-.5)*.3) for i in range(n)]
clank=lambda t,g=.4,p=0.:(fx(Y.chain(.4,12),t,g,p),fx(Y.metal([410,960,1690],.4,12),t,g*.25,p))
# 1 the land is torn out
Kn('creak_1',.02,.35,-.2);clank(.05,.35,.3);fx(Y.boom(34,2.4,2.),.35,.95);fx(Y.stone(80),.35,1.);fx(Y.crack(.7),.36,.6);fx(Y.grit(1.6),.42,.95);clank(.36,.6,.35);[fx(Y.stone(150+90*R.random()),.8+i*.21+.08*R.random(),.22,(R.random()-.5)*1.2) for i in range(14)];steps([.95,1.25,1.55],.28,-.4);Kn('creak_2',2.1,.22,.2);Kn('creak_3',4.6,.16,.2);clank(3.0,.16,.4)
coins(3.78,4.1,4,.42,-.2);Kn('handle_coins',3.95,.55,-.2);Kn('handle_coins_2',7.2,.3,-.2)
# 2 ten, then forty-two
W(9.45,.6,.9);coins(10.75,13.0,10,.42,-.35);Kn('book_place_1',12.55,.5,-.3);coins(13.8,15.8,38,.36,.25,.9);fx(Y.riser(1.9,200,2600),13.95,.35);Kn('book_place_2',14.75,.5,.3);fx(Y.shimmer(1.2,84),15.88,.32);coins(15.92,16.5,7,.25,.25,1.6)
# 3 five things, and the world turns to paper
W(17.55,.55,.8);[(fx(Y.thud(150,.18,24,.6),18.68+i*.38,.55),Kn('book_place_%d'%(1+i%3),18.68+i*.38,.45,(i%3-1)*.3)) for i in range(5)]
Kn('book_open',20.25,.8);[pap(20.5+n*.25,.5+.05*n,(n%3-1)*.5,1+n%3,1.15-.05*n) for n in range(7)];fx(Y.flap(1.9,11),20.4,1.);W(21.4,.6,1.4,250,1900);Kn('cloth_2',21.7,.4,.4);[bel(21.6+i*.17,.08,(i%2)-.5,i) for i in range(4)]
# 4-8 the checks
Kn('creak_2',22.5,.25);coins(23.5,25.4,10,.36,.3);Kn('creak_1',25.6,.2);Kn('book_place_1',25.65,.5,.3);fx(Y.metal([420,980,1730],.8,6),25.9,.12)
W(27.45,.5,.75);[(fx(Y.thud(95,.35,14,.8),t,.6,p),Kn('book_place_3',t,.5,p)) for t,p in((28.38,-.5),(29.08,.5))];coins(29.35,30.4,10,.4,-.05)
W(31.7,.5,.75);[(clank(t,.42,p),fx(Y.wood(300,.2),t+.03,.5,p),Kn('cloth_belt',t+.05,.25,p)) for t,p in((32.85,-.4),(33.65,.05),(34.25,.45))]
W(37.65,.5,.75);fx(Y.riser(.95,220,2600),38.55,.45);fx(Y.stone(70),38.6,.45);coins(39.35,39.8,12,.36,.35);fx(Y.boom(38,2.,2.4),39.55,.6);fx(Y.shimmer(1.1,84),39.55,.30);Kn('book_place_2',39.6,.5,.4);sl(39.75,.2)
W(41.4,.5,.75);[fx(Y.tick(2300 if i%2 else 1800,1.1),42.3+i*.175,.30,-.15) for i in range(17)];[(fx(Y.bowl(76,2.2),t,.34),coins(t-.1,t+.2,3,.36,.1),Kn('book_place_1',t-.05,.4,.4)) for t in(43.6,45.05)]
# 9 checklist
W(46.5,.55,.8);[(Kn('book_place_%d'%(1+i%3),47.35+i*.3,.5,-.2),fx(Y.wood(420,.12),47.35+i*.3,.5,-.2)) for i in range(5)];pap(48.78,.8,-.3,1);pap(48.95,.7,.3,2);Kn('book_place_3',49.63,.8,.3,.8);fx(Y.thud(110,.25,16,.8),49.63,.6,.2);Kn('cloth_1',50.95,.45,0,1.3);[fx(Y.key_(1700+130*(i%4)),51.36+i*.115,.62,(i-4)*.05) for i in range(9)];bel(52.5,.14,0,3)
# 10 the whole circle, home, follow
W(53.1,.7,1.5,160,1400);[bel(53.9+i*.2,.08,(i%3-1)*.5,i) for i in range(6)];W(55.35,.6,1.1);Kn('cloth_belt_2',55.6,.35);Kn('cloth_3',55.98,.4);bel(55.6,.14,0,10);fx(Y.shimmer(.8,86),56.0,.2);fx(Y.tick(1500,1.2),56.75,.6);Kn('metal_click',56.75,.3,0,1.4);sl(57.0,.14)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
