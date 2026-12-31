# python3 score.py film  -> audio/film_mus.wav, audio/film_fx.wav.   One lullaby (mother's tune): alone on cello, broken at NO, whole again on the full strings when the family stands under the sari.
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM='film';DUR=json.load(open('film.json'))['dur'];MX=Mix(DUR);R=np.random.default_rng(11)
DL=json.load(open('film.json'))['dl'];z=lambda t:t+DL
b_=[0,6.8,8.4,10.7,16.9,24.6,30.7,34.9,43.6,53.8,68.0,75.2,80.0,DUR];n_=[8,2,3,7,9,7,5,10,12,16,8,6,7]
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
CH=dict(Am=(33,[52,57,60,64]),F=(41,[53,57,60,65]),C=(36,[48,55,60,64]),G=(43,[50,55,59,62]),Dm=(38,[50,57,62,65]),E=(40,[52,56,59,64]),E7=(40,[50,56,59,64]),A5=(33,[52,57]),Fmaj=(41,[52,57,60,65]),Cadd=(36,[52,55,62,64]),Gs=(43,[50,55,60,62]))
def chords(sec):
    ev=[(s,b,c) for s,l in sec.items() for b,c in l];ev.sort();o=[]
    for i,(s,b,c) in enumerate(ev):t=T(s,b);e=T(*ev[i+1][:2]) if i+1<len(ev) else DUR;o.append((t,e,c,s,b))
    return o
def line(n,s,notes,v=.5,rel=.35,att=.03,grace=0,leg=.06):
    for b,m,l in notes:
        m=M(m);t=T(s,b);d=L(s,b,l)
        if grace and R.random()<grace:P(n,m+2,t-.07,.06,v*.6,.05)
        P(n,m,t,d+leg,v*(.9+.2*R.random()),rel,att)
CS=chords({0:[(0,'Am'),(2,'F'),(4,'Dm'),(6,'E')],1:[(0,'A5')],2:[(0,'F'),(1.5,'G')],3:[(0,'Am'),(2,'F'),(3.5,'C'),(5,'Dm'),(6,'E')],4:[(0,'F'),(2,'C'),(4,'G'),(5.5,'Am'),(7,'G')],5:[(0,'Am'),(2,'G'),(4,'F'),(5.6,'G')],6:[(0,'C'),(1.8,'F'),(3.4,'G')],7:[(0,'C'),(2,'G'),(4,'Am'),(5.5,'F'),(7,'C'),(8.6,'G')],8:[(0,'Am'),(3,'F'),(5,'C'),(7,'G'),(8.5,'F'),(10,'G')],9:[(0,'C'),(2,'F'),(4,'G'),(6,'Am'),(8,'F'),(10,'C'),(12,'Dm'),(14,'G')],10:[(0,'F'),(2,'Dm'),(4,'E7'),(6,'G')],11:[(0,'C'),(1.6,'G'),(3,'Fmaj'),(4.6,'G')],12:[(0,'F'),(1.5,'G'),(3,'C')]})
LV={0:.62,1:.5,2:.55,3:.52,4:.66,5:.62,6:.64,7:.70,8:.62,9:.66,10:.72,11:1.,12:.95}
for t,e,c,s,b in CS:
    r,v=CH[c];g=LV[s];w=(SEG[s][1]-SEG[s][0])/SEG[s][2]
    for q,m in enumerate(v):P(['cello','vla','vln','vln'][q%4],m,t-.05,e-t+.3,(.18 if s in(0,3,10,11,12) else .125)*g,.6,.25)
    if s!=1:P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.26*g,.4,.06)
    kk=int(round((e-t)/w*2));up=[q+12 for q in v]+[v[0]+24]
    for i in range(kk):
        x=t+i*w/2
        if s==1 or (s==12 and x>DUR-2.2) or (s==0 and 2.4<x) or (s==8 and t<46.4):continue   # the harp stops when the sari is pulled away; the empty cradle is almost silent
        if s in(0,2,3):P('pianos' if s==3 or s==0 else 'harp',up[[0,2,1,3][i%4]%len(up)],x,None,.20 if x>.4 else .26)
        else:
            if i%8==0:P('cpizz',r if r>=36 else r+12,x,None,.38*g+.05)
            elif i%8==5:P('cpizz',(r if r>=36 else r+12)+7,x,None,.20*g)
            P('harp',up[[0,2,1,3,2,1][i%6]%len(up)],x,None,.17*g);i%2 and s in(9,11) and P('mar',up[(i*3)%len(up)],x,None,.10*g)
            if s==11:P('cspic',v[0],x,.2,.18)
fl=lambda s,n,v=.42:line('flute',s,n,v*.86,.22,.015,.35,.02)
MA=[(0,'A4',1.1),(1,'C5',.6),(1.6,'D5',.5),(2,'E5',1.6),(3.6,'D5',.5),(4,'C5',1),(5,'A4',1),(6,'B4',1.4)]   # mother's lullaby
dn=lambda n,k=1:[(b,m[:-1]+str(int(m[-1])-k),l) for b,m,l in n]
line('celloF',0,dn(MA),.50)
[P('vtrem',m,2.3+q*.9,1.0,.05+.016*q,.35) for q in range(5) for m in((57,64) if q<3 else (56,64,68))];[P('cspic',45 if q%4 else 40,2.4+q*.44,.16,.10+.012*q) for q in range(10)]   # quiet dispute under the two questions
line('celloF',2,[(0,'C4',1.5),(1.5,'B3',1.4)],.40)
fl(3,[(b*1.0,m,l) for b,m,l in MA if b<6.5],.40);line('vlnF',3,[(3.5,'G4',1.5),(5,'F4',1),(6,'E4',1)],.22)
fl(4,[(1,'A5',1),(2,'G5',1.8),(5.5,'E5',1.4),(7,'D5',1.8)],.34);line('celloF',4,[(0,'C4',2),(2,'E4',2),(4,'D4',1.5),(5.5,'C4',1.5),(7,'B3',2)],.38)
for i,(m,t) in enumerate(zip(('E6','G6','C7'),(20.45,21.5,22.1))):P('glock',M(m),t,None,.20);P('harp',M(m)-12,t,None,.40)
fl(5,[(0,'A4',.9),(1,'C5',.5),(1.5,'D5',.5),(2,'E5',1.8),(4,'G5',.8),(4.8,'E5',.8),(5.6,'D5',1.4)],.52)
for i,(m,t) in enumerate(zip(('G5','A5','C6'),(32.0,32.7,33.35))):P('glock',M(m)+12,t,None,.15);P('harp',M(m),t,None,.38)
line('celloF',7,[(0,'E4',2),(2,'D4',2),(4,'C4',1.5),(5.5,'A3',1.5),(7,'E4',1.6),(8.6,'D4',1.4)],.44);line('vlnF',7,[(7,'G5',1.6),(8.6,'B5',1.4)],.30)
for i,(m,t) in enumerate(zip(('E5','G5','C6'),(35.45,36.15,36.75))):P('glock',M(m)+12,t,None,.15);P('harp',M(m),t,None,.40)
line('celloF',8,[(b*1.0,m,l) for b,m,l in dn(MA) if b<6.5],.42);fl(8,[(7,'B5',1.4),(8.5,'A5',1.4),(10,'D6',1.8)],.36);line('vlnF',8,[(8.5,'C5',1.5),(10,'D5',2)],.30)
line('celloF',9,[(0,'E4',2),(2,'F4',2),(4,'D4',2),(6,'C4',2),(8,'A3',2),(10,'E4',2),(12,'F4',2),(14,'D4',2)],.40);fl(9,[(4,'G5',1.6),(8,'C6',1.6),(12,'A5',1.6),(14.4,'B5',1.4)],.28)
for i,t in enumerate((58.75,61.6,63.3,65.15)):P('glock',(88,86,84,83)[i],t,None,.17);P('harp',(76,74,72,71)[i],t,None,.38)
line('vlnF',10,[(0,'C5',2),(2,'D5',2),(4,'E5',2),(6,'G5',2)],.36);line('horn',10,[(4,'B3',2),(6,'D4',2)],.30)
for n,v in(('vlnF',.46),('flute',.34)):line(n,11,[(0,'A4',.6),(.6,'C5',.4),(1,'D5',.6),(1.6,'E5',1.3),(3,'D5',.6),(3.6,'C5',.9),(4.6,'D5',1.4)],v)
line('horn',11,[(0,'E4',1.6),(1.6,'D4',1.4),(3,'C4',1.6),(4.6,'D4',1.4)],.40);line('vlnF',12,[(0,'C5',1.5),(1.5,'D5',1.5),(3,'E5',3.4)],.36);line('horn',12,[(3,'G4',3)],.26);line('celloF',12,[(0,'A3',1.5),(1.5,'B3',1.5),(3,'C4',3.4)],.34)
for i,m in enumerate(('A4','C5','D5','E5','G5')):P('glock',M(m)+12,83.0+i*.17,None,.15);P('harp',M(m),83.0+i*.17,None,.38)
[P('harp',m,84.25+i*.05,None,.28) for i,m in enumerate((48,55,60,64,67,72,76,79,84))]
G_={5:.62,9:.30,11:.70}   # drums only where the picture asks: the village, the list, the whole island
for s,(a,z_,n) in enumerate(SEG):
    if s not in G_:continue
    for i in range(n*2):
        t=T(s,i/2);q=i%16;g=G_[s]
        if s==12 and t>83.6:continue
        if q in(0,6,10):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(3 if q==0 else 2,1+i%2),t,g*(.40 if q==0 else .28),.15)
        if q in(4,12,14):H(Pc+'Conga-HitN_v%d_rr%d_Sum.wav'%(2 if q==12 else 1,1+i%2),t,g*.24,-.15)
        if q in(2,3,7,8,11,15):H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.09+.07*R.random()),.3)
        if q%4==0:H('Miscellania Raw/Misc 2/sleighbell1_hit_quiet.wav',t,.10*g,-.3)
tm='Timpani/Timpani'
for t,g in((6.82,.62),(75.6,.42)):H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',t,g);H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',t,g*.7)
swell(75.5,.22);H(Pc+'cymbal-crash1_pp_rr1.wav',75.6,.18)
AM=(0,2,4,7,9);gliss(z(70.9),1.2,True,.26,AM,60);gliss(75.0,1.0,True,.24,AM,60)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.5;g_=np.ones(MX.n);a_,b_2,c_=[int(q*SR) for q in(7.05,7.5,8.35)];g_[a_:b_2]=np.linspace(1,.12,b_2-a_);g_[b_2:c_]=np.linspace(.12,1,c_-b_2);mus=mus*g_[:,None];mus=verb(mus,.18,d=2.1,seed=3)   # one held breath after NO
# ---------------------------------------------------------------- foley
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
clank=lambda t,g=.4,p=0.:(fx(Y.chain(.4,12),t,g,p),fx(Y.metal([410,960,1690],.4,12),t,g*.25,p))
pop_=lambda t,g=.5,p=0.,f=520:(fx(Y.wood(f,.10),t,g,p),fx(Y.thud(150,.2,24,.3),t,g*.6,p))
rib=lambda t,d=.7,g=.35,p=0.,r=11:(fx(Y.flap(d,r),t,g,p),fx(Y.paper(d,700,4200),t,g*.6,p))
def snap(t,g=.6,p=0.):fx(Y.bp(Y.nz(.09),900,7000)*np.exp(-Y.tt(.09)*70),t,g,p);fx(Y.thud(170,.18,28,.4),t,g*.6,p)
def fly(t,d=1.1,g=.6):W(t,g,d,180,1500);rib(t-.35,.8,g*.55,-.3,12);rib(t-.05,.8,g*.55,.35,14)
def coin(t,g=.2,p=0.):fx(Y.metal([2300+700*R.random(),4100,6200],.22,16),t,g,p)
def key(t,g=.35,p=0.):clank(t,g,p);fx(Y.metal([1750,3120,4700],.5,9),t+.02,g*.5,p)
lamp=lambda t,g=.4,p=0.:fx(Y.bp(Y.nz(.35),500,3800)*Y.hann(.35,.5),t,g,p)
bed(0,DUR-.6,900,2600,.006,-.4);[bird(q,2900+R.random()*900,R.random()*1.6-.8) for q in(.7,9.3,25.4,27.2,30.6,36.9,44.6,50.6,55.0,z(66.6),76.0,78.0,81.6)]
def air(t,d,f,g,p=(0,0),sh=(.5,1.6),flut=0.,q=.7):   # moving air: f = pitch path in Hz, p = pan from/to, sh = where the peak sits and how sharp, flut = cloth beats per second
    n=int(d*SR);u=np.linspace(0,1,n);x=Y.nz(d);o_=np.zeros(n);k=14;fp=np.interp((np.arange(k)+.5)/k,np.linspace(0,1,len(f)),f)
    for i in range(k):o_+=Y.bp(x,fp[i]*(1-q*.55),min(fp[i]*(1+q),16000))*np.exp(-((u*k-i-.5)/.85)**2)
    o_/=np.sqrt((o_**2).mean())+1e-9;e=np.where(u<sh[0],(u/sh[0]),((1-u)/(1-sh[0])))**sh[1];o_*=e*(1-.55*(flut>0)*(.5+.5*np.sin(2*np.pi*flut*u*d+1.5*np.sin(5*u))));pn=p[0]+(p[1]-p[0])*u;a=(pn+1)*np.pi/4;MX.add('fx',np.stack([o_*np.cos(a),o_*np.sin(a)],1)*1.414*g,t,1.,0.) if ST2 else MX.add('fx',o_*g,t,1.,float(np.mean(pn)))
ST2=True
JOURNEY=[ # (start, sound) one line per move of the camera; kind and pitch follow what is passing
 (10.20,lambda t:air(t,1.25,(420,240,150),.050,(.3,-.3),(.45,1.8),5)),                                   # evening falls: low soft cloth, going down
 (16.35,lambda t:(air(t,.80,(900,1700,2600),.032,(-.3,.4),(.6,1.4)),pap(t+.45,.22,.2,3))),                # light returns: a thin page of air, going up
 (24.05,lambda t:air(t,1.50,(2600,3600,2900),.028,(.6,-.5),(.5,1.2),9,.5)),                               # sal trees: leaves only, no whoosh
 (30.25,lambda t:(air(t,.75,(700,480),.034,(-.5,.3),(.35,1.5)),steps([t+.25,t+.55],.16,.1))),             # a path: short breath and two steps
 (34.45,lambda t:(Kn('cloth_4',t+.15,.30,.2,.9),air(t,.65,(1300,900),.032,(.4,-.2),(.7,1.6),13))),        # the sari flicks past
 (43.05,lambda t:air(t,1.70,(210,160,130),.046,(0,0),(.5,2.2))),                                          # no children: only a low breath
 (53.45,lambda t:(air(t,.90,(500,1100),.024,(-.4,.3),(.65,1.4)),fx(Y.shimmer(.8,88),t+.35,.07,.2))),       # her own earnings: light, rising
 (58.30,lambda t:air(t,.55,(1500,2100),.011,(-.4,.4),(.5,1.3))),                                          # a glance to the right
 (z(65.35),lambda t:(air(t,1.35,(330,260,300),.048,(.5,0),(.55,1.7)),Kn('creak_2',t+.75,.10,.1,.8))),      # the heavy door comes near
 (75.10,lambda t:air(t,2.60,(170,420,900,1500),.090,(-.2,.2),(.55,1.5),3)),                               # up to the whole island: one long opening breath
 (79.75,lambda t:(air(t,1.60,(1200,600,260),.036,(.3,-.1),(.4,1.4),6),bel(t+1.3,.05,.2,2)))]              # and down home
for t_,f_ in JOURNEY:f_(t_)
# gate: the sari is drawn away; the sign turns; NO
[bed(a,b,300,1700,.010) for a,b in((0,6.6),(8.6,16.6))];rib(.05,.7,.26,-.2,8);bel(.25,.10,0,1);steps([1.35,1.68,2.02,2.36],.36,.4);W(2.1,.42,1.5,180,1200,.1)
[rib(1.45+.42*i,.65,.42,-.3+.2*i,9+i) for i in range(4)];Kn('cloth_1',1.45,.45,-.4);Kn('cloth_3',2.2,.5,0);snap(3.12,.30,.3);key(3.2,.32,.4)
W(2.72,.28,.5);fx(Y.hinge(.5),2.48,.18);Kn('book_place_2',2.98,.75);fx(Y.thud(95,.4,12,.7),2.98,.6);fx(Y.riser(1.1,200,2300),5.68,.30)
fx(Y.slam(1.),6.80,.50);snap(6.86,.6,-.2);rib(6.86,.8,.5,-.1,13);Kn('cloth_2',6.95,.5,0);fx(Y.hinge(.4),6.84,.16);Kn('book_place_3',7.16,.7);key(7.4,.28,.4)
# lamp, blank will
lamp(11.95,.34,-.3);bel(12.0,.10,-.3,2);fx(Y.crickets(4.4),12.0,.32);pap(13.5,.5,.2,2);Kn('book_place_1',14.05,.4,.2);W(15.5,.35,.9,500,1400,.3);fx(Y.shimmer(1.4,80,False),15.3,.14,-.2);Kn('metal_pot_1',15.95,.10,.4)
# the law book
fx(Y.hinge(.8),16.95,.22);pap(17.0,.7,-.1,1,.85);pap(17.3,.5,.2,2);Kn('book_place_3',17.75,.75);fx(Y.thud(80,.45,11,.6),17.72,.7);[(pap(t-.02,.40,p,3),pop_(t+.22,.42,p,440+70*i)) for i,(t,p) in enumerate(((20.45,-.4),(21.5,0),(22.1,.4)))];rib(22.65,1.0,.34,0,8)
W(18.6,.22,.5,500,1500,.3);fx(Y.shimmer(.7,86),18.6,.18,.3)
# own custom: the book closes
bed(24.9,30.6,1600,4800,.012,.3);W(29.1,.28,.8);pap(28.75,.4,.3,1,.85);Kn('book_place_2',29.55,.6,.3);fx(Y.thud(90,.35,13,.5),29.55,.45,.3)
# signpost
[(Kn('book_place_%d'%(1+i),t+.30,.42,p,(1.,.93,1.07)[i]),fx(Y.wood(300+60*i,.14),t+.30,.42,p)) for i,(t,p) in enumerate(((31.73,-.3),(32.43,.3),(33.08,0)))]
# three equal falls; the child's child
[(rib(t,.7,.42,p,10+i),Kn('cloth_%d'%(1+i),t+.1,.5,p),fx(Y.thud(130,.2,22,.3),t+.55,.3,p)) for i,(t,p) in enumerate(((35.45,-.4),(36.15,0),(36.75,.4)))];bel(39.5,.14,0,0);steps([40.6+.2*i for i in range(7)],.26);fx(Y.shimmer(1.2,84),41.7,.22)
# empty cradle; the land goes home
[fx(Y.hinge(.55),43.9+.785*i*2,.10,-.1) for i in range(2)];fx(Y.stone(150),46.5,.35,-.3);rib(48.0,1.2,.30,-.2,9);key(49.9,.24,0);rib(51.1,1.1,.30,.2,10);key(52.55,.28,.3);pop_(52.65,.45,.3,520);fx(Y.shimmer(.7,86),52.7,.18,.3)
# coins, deed, seal; the key goes down the list
[coin(54.12+i*.05+R.random()*.02,.15+.05*R.random(),-.3+.03*i) for i in range(16)];pap(54.3,.45,-.1,2);fx(Y.riser(.35,260,2200),55.3,.12);Kn('book_place_3',55.68,.8);fx(Y.thud(88,.4,12,.9),55.68,.8)
[(key(t+.05,.34,-.35),Kn('metal_latch',t+.28,.32,-.2),pop_(t+.30,.34,0,480-30*i)) for i,t in enumerate((58.72,61.55,63.25,65.1))]
# door with two locks
[(W(t-.25,.22,.5,400,1500,.4),key(t-.05,.35,.2),Kn('metal_latch',t+.12,.55,.1),Kn('metal_click',t+.42,.8),fx(Y.metal([620,1240,2300],.4,12),t+.42,.22)) for t in(z(68.2),z(69.95))]
clank(z(70.95),.35,-.1);clank(z(71.08),.35,.1);fx(Y.hinge(1.3),z(70.8),.30);fx(Y.shimmer(1.6,82),z(71.0),.24)
# whole island, home, the bow
bed(76.4,79.8,150,700,.014);a,b=z(79.0),z(80.35);pop_(a+.18,.45,0,470);fx(Y.shimmer(.6,86),a+.18,.20);pop_(b+.2,.6,0,560);Kn('metal_click',z(81.7),.7);fx(Y.tick(2900,1.),z(81.7),.45);bel(z(81.72),.14,0,3)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
