# python3 score.py film  -> audio/film_mus.wav, audio/film_fx.wav.   The walking tune: a small song in plucked pairs, left foot and right foot. It breaks when the door falls shut, finds its step again behind the word No, and comes home whole.
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM='film';FJ=json.load(open('film.json'));DUR=FJ['dur'];MX=Mix(DUR);R=np.random.default_rng(17)
LN=json.load(open('film.json'))['L'];WD=json.load(open('film.json'))['wide'];AN=json.load(open('film.json')).get('A',{})
def v(i,u=0.):
    s,e=LN[i];A=AN.get(str(i))
    if not A:return s+(e-s)*u
    if u<=A[0][0]:return A[0][1]+(u-A[0][0])*(e-s)
    if u>=A[-1][0]:return A[-1][1]+(u-A[-1][0])*(e-s)
    return float(np.interp(u,[a for a,_ in A],[b for _,b in A]))

HIT=v(0,.86);NO=v(2,0.)+.06;OP=v(3,.74);SE=v(4,.88);LP=v(5,.34);NM=LN[10][0]+FJ['nm'];HN=v(10,FJ['hn']);FO=v(10,FJ['fo']);SHR=v(9,.80);N3=[v(8,.54),v(8,.62),v(8,.70)];CA=v(8,.80)
# 0 the order | 1 the shut door, the question | 2 No | 3 his father's name | 4 the book, the home | 5 the lamp, the court | 6 the two tags | 7 the three beds | 8 the call | 9 the whole island | 10 home
b_=[0,HIT,NO-.08,LN[3][0]-.3,LN[4][0]-.3,LN[5][0]-.3,LN[6][0]-.35,LN[7][0]-.35,LN[8][0]-.35,WD[0]+.1,LN[10][0]-.1,DUR]
SEG=[(b_[i],b_[i+1],max(2,round((b_[i+1]-b_[i])/(.66 if i==8 else .76)))) for i in range(11)]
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
CH=dict(G=(43,[50,55,59,62]),Gadd=(43,[50,55,57,62]),Em=(40,[52,55,59,64]),Em9=(40,[47,54,55,59]),E5=(40,[47,52]),C=(36,[48,55,60,64]),Cadd=(36,[52,55,62,64]),D=(38,[50,57,62,66]),D4=(38,[50,57,62,67]),Am7=(33,[52,55,60,64]),Bm=(35,[50,54,59,62]))
def chords(sec):
    ev=[(s,b,c) for s,l in sec.items() for b,c in l];ev.sort();o=[]
    for i,(s,b,c) in enumerate(ev):t=T(s,b);e=T(*ev[i+1][:2]) if i+1<len(ev) else DUR;o.append((t,e,c,s,b))
    return o
def line(n,s,notes,v=.5,rel=.35,att=.03,grace=0,leg=.06):
    for b,m,l in notes:
        m=M(m);t=T(s,b);d=L(s,b,l)
        if grace and R.random()<grace:P(n,m+2,t-.07,.06,v*.6,.05)
        P(n,m,t,d+leg,v*(.9+.2*R.random()),rel,att)
PR_={0:['Em9','Cadd','Em9'],1:['E5','Am7'],2:['Em','C','D'],3:['G','Bm','C'],4:['C','D','G','Em','Cadd','G'],5:['Em9','Am7','C','D'],6:['G','C','Am7','D4'],7:['C','G','Am7','D','G'],8:['Em','Am7','C','D'],9:['C','D','G','Em'],10:['C','D','Gadd','G']}
CS=chords({s:[(SEG[s][2]*i/len(c),x) for i,x in enumerate(c)] for s,c in PR_.items()})
LV={0:.58,1:.36,2:.66,3:.58,4:.84,5:.62,6:.58,7:.74,8:.56,9:1.,10:.95}
for t,e,c,s,b in CS:
    r,vo=CH[c];g=LV[s];w=(SEG[s][1]-SEG[s][0])/SEG[s][2]
    for q,m in enumerate(vo):P(['cello','vla','vln','vln'][q%4],m,t-.05,e-t+.3,(.18 if s in(4,7,9,10) else .11)*g,.6,.3)
    if s!=1:P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.24*g,.4,.06)
    kk=int(round((e-t)/w*2));up=[q+12 for q in vo]+[vo[0]+24];lo=r if r>=36 else r+12
    for i in range(kk):
        x=t+i*w/2
        if s==1 or (s==0 and x>HIT-.45) or (s==10 and x>DUR-2.2) or (s==3 and OP-.55<x<OP-.02) or (s==5 and x<LP):continue      # nothing walks while the door is shut or the lamp bends
        if s==0:
            if i%3==0:P('pianos',up[(i//3)%len(up)],x,None,.20*g)
            continue
        if s==8 and x<N3[0]-.1:P('cspic',lo,x,.14,(.17 if i%4==0 else .10)*g*1.4);continue
        # left foot, right foot: low pluck, then its answer a little higher
        if i%4==0:P('cpizz',lo,x,None,.34*g)
        elif i%4==2:P('cpizz',lo+7,x,None,.20*g)
        if i%4 in(1,3):P('vpizz',up[(i*2+1)%len(up)],x,None,.15*g)
        if s in(4,7,9,10):P('harp',up[(i*3)%len(up)],x,None,.14*g)
        if s in(6,9) and i%2:P('mar',up[(i*3)%len(up)],x,None,.09*g)
TUNE=[('G4',1),('B4',.5),('D5',1),('E5',.5),('D5',1.5),('B4',.5),('A4',1),('C5',.5),('B4',1),('A4',.5),('G4',2)]      # the walking song, ten beats
def tune(n,s,vol,o=0,frm=0,cnt=99,b0=0.,k=1.,end=99):
    b=b0
    for m,l in TUNE[frm:frm+cnt]:
        if b>=min(end,SEG[s][2]-.2):break
        line(n,s,[(b,m[:-1]+str(int(m[-1])+o),min(l*k,SEG[s][2]-b))],vol,.3,.02,.15 if n=='flute' else 0,.04);b+=l*k
fit=lambda s:SEG[s][2]/10.
tune('pianos',0,.30,0,0,5,0,SEG[0][2]/6.);line('celloF',1,[(SEG[1][2]*.34,'B2',1.3),(SEG[1][2]*.66,'E3',1.4)],.34)
[P(n,m,NO-.02,1.5,.34 if n!='horn' else .26,.5,.01) for n,m in(('celloF',52),('vlnF',71),('vlnF',76),('horn',52))];line('celloF',2,[(2,'E3',1),(3,'G3',1),(4,'A3',1.5)],.34)
tune('flute',3,.26,0,0,4,0,.9);line('celloF',3,[(SEG[3][2]*.55,'C3',1.4)],.30)
tune('vlnF',4,.36,0,0,11,0,fit(4));tune('celloF',4,.30,-1,0,11,0,fit(4))
line('celloF',5,[(.2,'E3',1.4),(SEG[5][2]*.24,'D3',1.0)],.32);line('horn',5,[(SEG[5][2]*.42,'G3',1.3),(SEG[5][2]*.62,'B3',1.0),(SEG[5][2]*.80,'D4',1.4)],.36);tune('vlnF',5,.26,0,2,3,SEG[5][2]*.44)
tune('flute',6,.28,0,6,5,0,1.0);line('celloF',6,[(SEG[6][2]*.55,'A2',1.4),(SEG[6][2]*.80,'D3',1.4)],.30)
# three heirs, three instruments, one after the other, then together
for n_,u_,o_ in(('vlnF',.40,0),('flute',.50,0),('celloF',.60,-1)):b_0=(v(7,u_)-SEG[7][0])/(SEG[7][1]-SEG[7][0])*SEG[7][2];tune(n_,7,.30,o_,0 if u_<.45 else 2 if u_<.55 else 6,5,b_0,.8)
line('celloF',7,[(0,'C3',2),(SEG[7][2]*.2,'G2',1.4)],.30)
[P('vtrem',m,v(8,.0)+q*(v(8,.5)-v(8,0))/3,1.1,.05+.012*q,.35) for q in range(3) for m in((59,64),(60,64),(57,64))[q]];[(P('glock',m,t+.03,None,.16),P('harp',m-12,t+.03,None,.36)) for m,t in zip((79,83,86),N3)];line('horn',8,[((CA-SEG[8][0])/(SEG[8][1]-SEG[8][0])*SEG[8][2],'D4',1.4)],.30)
for n_,g_2,o_ in(('vlnF',.44,0),('flute',.32,0),('celloF',.34,-1)):tune(n_,9,g_2,o_,0,11,0,fit(9))
line('horn',9,[(0,'G3',2),(SEG[9][2]/2,'D4',2)],.38)
line('celloF',10,[(0,'C3',1.5),(SEG[10][2]*.25,'D3',1.5),(SEG[10][2]*.5,'G3',1.5),(SEG[10][2]*.72,'G2',2.4)],.34);line('vlnF',10,[(SEG[10][2]*.25,'A4',1.5),(SEG[10][2]*.5,'B4',1.5),(SEG[10][2]*.72,'D5',2.4)],.34)
for i,m in enumerate((74,79,83,86)):P('glock',m,NM+.1+i*.16,None,.15);P('harp',m-12,NM+.1+i*.16,None,.34)
[P('harp',m,HN+.04+.045*i,None,.20) for i,m in enumerate((62,64,67,69,71,74,76,79,81,83,86,88,91))]
P('glock',91,FO+.06,None,.16);P('glock',86,FO+.60,None,.13);[P('harp',m,min(FO+1.4,DUR-1.4)+i*.05,None,.28) for i,m in enumerate((43,50,55,59,62,67,71,74,79))]
G_={4:.45,7:.45,9:.70}
for s,(a,z_,n) in enumerate(SEG):
    if s not in G_:continue
    for i in range(n*2):
        t=T(s,i/2);q=i%16;g=G_[s]
        if q in(0,6,8,14):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(3 if q==0 else 2,1+i%2),t,g*(.36 if q==0 else .22),.15)
        if q in(4,12):H(Pc+'Conga-HitN_v%d_rr%d_Sum.wav'%(2 if q==12 else 1,1+i%2),t,g*.22,-.15)
        if q in(2,3,7,10,11,15):H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.07+.05*R.random()),.3)
tm='Timpani/Timpani'
for t,g in((HIT,.50),(NO,.42),(WD[0]+.9,.38)):H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',t,g);H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',t,g*.55)
swell(WD[0]+.9,.22);H(Pc+'cymbal-crash1_pp_rr1.wav',WD[0]+1.0,.15);FA=(0,2,4,7,9);gliss(OP,.9,True,.24,FA,55);gliss(LP,1.0,True,.18,FA,55);gliss(WD[0]-.1,1.0,True,.22,FA,55)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.5;g_=np.ones(MX.n)
for h_,lo,ln_ in((HIT,.12,1.0),):
    a_,b_2,c_=[int(q*SR) for q in(h_+.3,h_+.55,h_+.55+ln_)];g_[a_:b_2]*=np.linspace(1,lo,b_2-a_);g_[b_2:c_]*=np.linspace(lo,1,c_-b_2)
mus=mus*g_[:,None];mus=verb(mus,.18,d=2.1,seed=7)
# ---------------------------------------------------------------- foley
fx=lambda x,t,g=1.,pan=0.:MX.add('fx',np.asarray(x),t,g,pan)
def Kn(n,t,g=.4,pan=0.,rate=1.,d=None):H(KE+n+'.ogg',t,g,pan,'fx',d,rate)
def steps(ts,g=.22,pan=0.):[Kn('footstep_%d'%(i*3%10),q,g*(.8+.4*R.random()),pan,.9+.2*R.random()) for i,q in enumerate(ts)]
def pap(t,g=.5,pan=0.,k=1,rate=1.):Kn('book_flip_%d'%k,t,g,pan,rate)
bells=sorted(glob.glob(V+'Miscellania Raw/Misc 2/NepaleseBells/fx1_short*.wav'));bel=lambda t,g=.12,p=0.,i=0:H(bells[i%len(bells)],t,g,p,'fx',1.6)
W=lambda t,g=.5,d=.75,a=200,b=1300,p=0.:fx(Y.whoosh(d+.45,a*.6,min(b,1500)*.6),t-(d+.45)*.5,g*1.25,p)
sl=lambda t,g=.25,r=1.:H(V+'Miscellania Raw/Misc 2/sleighbell1_hit_%d.wav'%(1+int(t*7)%3),t,g,0,'fx',.8,r)
bird=lambda t0,f=3200,p=.5,g=.05:[fx(np.sin(2*np.pi*np.cumsum(f*(1+.22*np.sin(np.pi*Y.tt(.09)/.09*1.5)))/SR)*Y.hann(.09),t0+k*.13,g,p) for k in range(3)]
def bed(a,b,lo,hi,g,p=0.):d=b-a;x=Y.bp(Y.nz(d),lo,hi);e=np.minimum(1,np.minimum(Y.tt(d)/.5,(d-Y.tt(d))/.5));fx(x*e*(1+.4*np.sin(2*np.pi*.3*Y.tt(d))),a,g,p)
clank=lambda t,g=.4,p=0.:(fx(Y.chain(.4,12),t,g,p),fx(Y.metal([410,960,1690],.4,12),t,g*.25,p))
pop_=lambda t,g=.5,p=0.,f=520:(fx(Y.wood(f,.10),t,g,p),fx(Y.thud(150,.2,24,.3),t,g*.6,p))
rib=lambda t,d=.7,g=.35,p=0.,r=11:(fx(Y.flap(d,r),t,g,p),fx(Y.paper(d,700,4200),t,g*.6,p))
def snap(t,g=.6,p=0.):fx(Y.bp(Y.nz(.09),900,7000)*np.exp(-Y.tt(.09)*70),t,g,p);fx(Y.thud(170,.18,28,.4),t,g*.6,p)
def fly(t,d=1.1,g=.6):W(t,g,d,180,1500);rib(t-.35,.8,g*.55,-.3,12);rib(t-.05,.8,g*.55,.35,14)
def coin(t,g=.2,p=0.):fx(Y.metal([2300+700*R.random(),4100,6200],.22,16),t,g,p)
def key(t,g=.35,p=0.):clank(t,g,p);fx(Y.metal([1750,3120,4700],.5,9),t+.02,g*.5,p)
lamp=lambda t,g=.4,p=0.:fx(Y.bp(Y.nz(.35),500,3800)*Y.hann(.35,.5),t,g,p)
def air(t,d,f,g,p=(0,0),sh=(.5,1.6),flut=0.,q=.7):   # moving air: f = pitch path in Hz, p = pan from/to, sh = where the peak sits and how sharp, flut = cloth beats per second
    n=int(d*SR);u=np.linspace(0,1,n);x=Y.nz(d);o_=np.zeros(n);k=14;fp=np.interp((np.arange(k)+.5)/k,np.linspace(0,1,len(f)),f)
    for i in range(k):o_+=Y.bp(x,fp[i]*(1-q*.55),min(fp[i]*(1+q),16000))*np.exp(-((u*k-i-.5)/.85)**2)
    o_/=np.sqrt((o_**2).mean())+1e-9;e=np.where(u<sh[0],(u/sh[0]),((1-u)/(1-sh[0])))**sh[1];o_*=e*(1-.55*(flut>0)*(.5+.5*np.sin(2*np.pi*flut*u*d+1.5*np.sin(5*u))));pn=p[0]+(p[1]-p[0])*u;a=(pn+1)*np.pi/4;MX.add('fx',np.stack([o_*np.cos(a),o_*np.sin(a)],1)*1.414*g,t,1.,0.) if ST2 else MX.add('fx',o_*g,t,1.,float(np.mean(pn)))
ST2=True
crk=lambda t,g=.3,p=0.,r=1.:Kn('creak_%d'%(1+int(t*3)%3),t,g,p,r)
leaves=lambda t,d=1.2,g=.05,p=0.:air(t,d,(3000,4200,3000),g,(p-.3,p+.3),(.45,1.3),8,.5)
def payal(t,g=.10,p=0.):sl(t,g,1.0+.12*R.random());sl(t+.03,g*.5,1.25)          # ankle bells, far and soft
def tread(ts,g=.16,p=(0,0),bell=True):           # bare feet: a soft pat, and the anklet with every second one
    n=max(1,len(ts)-1)
    for i,q in enumerate(ts):
        pn=p[0]+(p[1]-p[0])*i/n+(.12 if i%2 else -.12);fx(Y.thud(105+14*(i%2),.16,26,.22),q,g*1.5,pn);Kn('footstep_%d'%(i*3%10),q,g*.5,pn,.8)
        if bell and i%2==0:payal(q+.01,g*.42,pn)
slabT=lambda t,g=.5,p=0.:(fx(Y.stone(88),t,g,p),fx(Y.thud(70,.35,12,.5),t,g,p))
[bird(q,2900+R.random()*900,R.random()*1.6-.8) for q in(.4,v(3,.25),v(4,.3),v(4,.7),v(7,.15),v(7,.8),WD[0]+1.6,WD[1]+.5,v(10,.3))]
JOURNEY=[ # one sound for every move of the camera, chosen from what passes it
 (v(1,.62),lambda t:tread([t+.05+.19*i for i in range(8)],.15,(-.3,.4))),                                                      # the prints set off: bare feet and an anklet
 (v(2,1.0),lambda t:(air(t,1.3,(200,330,240),.046,(-.2,.3),(.5,1.7)),crk(t+.55,.14,.3,.9))),                                   # low breath, an old door far off
 (v(3,1.0),lambda t:(pap(t+.10,.34,-.2,3),pap(t+.45,.24,.2,1,1.1),air(t,.9,(2200,3400),.016,(-.3,.4),(.6,1.4)))),              # pages
 (v(4,1.0),lambda t:(air(t,1.5,(430,640,420),.028,(.4,-.3),(.55,1.6)),fx(Y.bowl(67,3.),t+.4,.11,-.1))),                        # evening air, one long bell
 (v(5,1.0),lambda t:(key(t+.2,.16,-.2),key(t+.55,.11,.2),air(t,1.1,(900,1500,1000),.016,(-.3,.3),(.5,1.4)))),                  # keys on a ring
 (v(6,1.0),lambda t:(leaves(t+.05,1.4,.040,.1),air(t,1.2,(2600,3900,2900),.020,(.4,-.4),(.45,1.3),9,.5))),                     # wind in young rice
 (v(7,1.0),lambda t:(fx(Y.lp(Y.nz(1.5),160)*Y.hann(1.5,1.2),t,.32,0),air(t,1.4,(260,190,140),.036,(.3,-.3),(.5,2.0)))),        # the light goes, something heavy turns
 (WD[0]-.35,lambda t:air(t,2.3,(180,420,900,1600),.078,(-.2,.2),(.55,1.5),3)),                                                # up to the whole island
 (WD[1]-1.1,lambda t:(air(t,1.4,(1200,700,320),.026,(.3,-.1),(.4,1.4),0),tread([t+.35+.21*i for i in range(6)],.13,(.3,0))))] # and the steps come home
json.dump([float(t) for t,_ in JOURNEY],open('audio/journey.json','w'))
for t_,f_ in JOURNEY:f_(t_)
# 1 the trunk is pushed out and bumps down the steps; the door
for i,u in enumerate((.147,.253,.36)):fx(Y.thud(96-8*i,.28,16,.6),v(0,u),.34-.05*i,.05+.2*i);Kn('book_place_%d'%(1+i),v(0,u),.24,.05+.2*i,.8);clank(v(0,u)+.02,.05,.2*i)
crk(HIT-.62,.26,-.2,.9);crk(HIT-.28,.22,.2,1.15);Kn('chop',HIT,.50,0);fx(Y.slam(1.),HIT,.42);fx(Y.thud(62,.6,8,.8),HIT,.58);fx(Y.wood(150,.3),HIT,.45,.1);slabT(HIT+.12,.30,.35);slabT(HIT+.42,.16,.35)
steps([HIT+.25,HIT+.5],.12,-.3);fx(Y.crickets(max(1.,LN[2][0]-HIT-.6)),HIT+.5,.10)
# 2 No: the walls stand up, the words break on them, twice
[slabT(NO+.05*i,.36,p) for i,p in((0,-.4),(1,.4))];fx(Y.grit(.8),NO+.1,.20,0);[slabT(v(2,.62)+.1*i,.22,p) for i,p in((0,-.5),(1,.5))];bel(v(2,.10)+.05,.10,0,2);tread([v(2,.10)+.15+.13*i for i in range(3,7)],.11,(.1,.2),False)
# 3 the name plate, then the door
Kn('metal_latch',v(3,.18),.16,0);crk(v(3,.20),.10,0,1.5);Kn('metal_latch',OP-.06,.22,0);crk(OP,.34,0,.85);air(OP,1.0,(500,900,1300),.022,(-.1,.1),(.4,1.4))
# 4 the book, the house, the seal
pap(v(4,0)-.25,.34,0,2);rib(v(4,.06),.6,.16,0,9);pop_(v(4,.06)+.35,.22,0,300);tread([v(4,.20)+.16*i for i in range(7)],.11,(0,0));crk(v(4,.56),.20,0,.95);Kn('book_place_3',SE,.62);fx(Y.thud(92,.35,12,.9),SE,.55)
# 5 wind on the lamp, the flame comes back, light runs along the pillars
air(v(5,0)-.1,max(.8,LP-v(5,0)+.1),(700,1500,900),.030,(-.6,.5),(.5,1.2),5);lamp(LP,.28,0);[fx(Y.tick(900+70*i,.5),v(5,.46)+.10*i,.10,p) for i in range(4) for p in(-.12*i-.05,.12*i+.05)];Kn('metal_latch',v(5,.72)+.1,.16,.4)
# 6 a small bell; the key; the tag that goes back
bel(v(6,.10),.13,.05,1);bel(v(6,.10)+.24,.08,.05,1);key(v(6,.42),.22,-.3);rib(v(6,.70),.4,.14,.3,9);rib(v(6,.84),.8,.20,.35,7);pop_(v(6,.84)+.9,.16,.4,360)
# 7 a sheet with no will on it; three beds rise, one for each; the line
pap(v(7,.20),.30,.3,1);rib(v(7,.385),.5,.18,.3,10);[(pop_(v(7,u)+.14,.30,p,f_),fx(Y.grit(.5),v(7,u),.14,p)) for u,p,f_ in((.40,-.45,392),(.50,0,440),(.60,.45,494))];fx(Y.shimmer(.7,79),v(7,.72),.14,0);[fx(Y.tick(1300+150*i,.6),v(7,.72)+.14+.12*i,.10,-.2+.4*i) for i in range(2)]
# 8 stone words again; one, eight, one; it rings; they slide away
slabT(v(8,.36),.20,.5);slabT(v(8,.36)+.12,.14,.5);[fx(Y.key_(1500+180*i),t,.34,-.3+.3*i) for i,t in enumerate(N3)];[pop_(t,.24,-.3+.3*i,500+60*i) for i,t in enumerate(N3)]
ring_=lambda t,g:fx((np.sin(2*np.pi*440*Y.tt(.36))+np.sin(2*np.pi*554*Y.tt(.36)))*Y.hann(.36,.5)*(.6+.4*np.sin(2*np.pi*22*Y.tt(.36))),t,g,0)
ring_(CA+.05,.05);ring_(CA+.50,.04);fx(Y.grit(.6),CA+.1,.14,.5);steps([v(8,.66)+.1,v(8,.66)+.35],.10,.5)
# 9-10 two great prints, the ring turns to gold; share; the name; follow: small gold steps run round the button
[fx(Y.thud(82,.3,14,.3),WD[0]+.75+.2*i,.30,-.15+.3*i) for i in range(2)];[sl(WD[0]+.95+.18*i,.05,1.+.05*i) for i in range(6)]
[(pop_(SHR+i*.10,.24,-.45+.15*i,430+45*i),pap(SHR+.05+i*.10,.15,-.45+.15*i,1+i%3,1.3)) for i in range(7)];pop_(NM+.15,.38,0,470);[fx(Y.tick(1500+60*i,.6),NM+.14+i*.028,.10,-.4+.065*i) for i in range(13)]
fx(Y.shimmer(.9,84),HN+.02,.20,-.1);pop_(FO+.02,.50,0,520);[fx(Y.tick(1000+22*i,.5),FO-.08+.030*i,.07,.4*np.sin(i/24*6.28)) for i in range(24)];fx(Y.shimmer(1.0,86),FO+.1,.20,.1);payal(FO+.72,.10,0)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
