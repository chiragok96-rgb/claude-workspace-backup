# python3 score.py film  -> audio/film_mus.wav, audio/film_fx.wav.   The old tree's tune: flute alone, torn by the fall, hummed low under the storm, whole on strings when the island is seen in one circle.
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM='film';DUR=json.load(open('film.json'))['dur'];MX=Mix(DUR);R=np.random.default_rng(11)
LN=json.load(open('film.json'))['L'];WD=json.load(open('film.json'))['wide'];AN=json.load(open('film.json')).get('A',{})
def v(i,u=0.):
    s,e=LN[i];A=AN.get(str(i))
    if not A:return s+(e-s)*u
    if u<=A[0][0]:return A[0][1]+(u-A[0][0])*(e-s)
    if u>=A[-1][0]:return A[-1][1]+(u-A[-1][0])*(e-s)
    return float(np.interp(u,[a for a,_ in A],[b for _,b in A]))

HIT=v(0,.44);RW=3.95;RS=LN[4][0]-.05;SF=v(3,.48);CUT=v(5,.90);PU=(v(9,.49),v(9,.69));P2=v(10,.46);GV=v(10,.70);SHR=v(12,.35);NM=LN[13][0]-.66;FO=v(13,.46);PR=v(13,.80)
b_=[0,HIT,RW,LN[2][0]-.2,LN[3][0]-.25,RS,LN[5][0]-.3,LN[7][0]-.35,v(8,.30),LN[9][0]-.3,LN[10][0]-.3,WD[0]+.1,LN[12][0]-.1,DUR]
SEG=[(b_[i],b_[i+1],max(2,round((b_[i+1]-b_[i])/(.62 if i in(4,10) else .80)))) for i in range(13)]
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
CH.update(Bb=(34,[53,58,62,65]),Gm=(43,[50,55,58,62]),A7=(33,[49,55,57,64]),Dm9=(38,[50,57,60,64]),D5=(38,[50,57]))
PR_={0:['Dm9','Bb'],1:['D5'],2:['Bb','C'],3:['Dm','Bb','F','C'],4:['Dm','Bb','A7'],5:['F','C'],6:['F','Dm','Bb','C'],7:['Dm','A7'],8:['F','Bb','Dm','C'],9:['F','Dm','Bb','Gm','F','C'],10:['Dm','Gm','Bb','A7'],11:['F','C','Dm','Bb'],12:['F','Bb','C','F']}
CS=chords({s:[(SEG[s][2]*i/len(c),x) for i,x in enumerate(c)] for s,c in PR_.items()})
LV={0:.55,1:.4,2:.6,3:.62,4:.62,5:.66,6:.66,7:.56,8:.66,9:.70,10:.62,11:1.,12:.95}
for t,e,c,s,b in CS:
    r,vo=CH[c];g=LV[s];w=(SEG[s][1]-SEG[s][0])/SEG[s][2]
    for q,m in enumerate(vo):P(['cello','vla','vln','vln'][q%4],m,t-.05,e-t+.3,(.17 if s in(0,4,7,10,11,12) else .11)*g,.6,.25)
    if s!=1:P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.25*g,.4,.06)
    kk=int(round((e-t)/w*2));up=[q+12 for q in vo]+[vo[0]+24]
    for i in range(kk):
        x=t+i*w/2
        if s in(1,7) or (s==0 and x>HIT-.9) or (s==12 and x>DUR-2.2):continue      # nothing plucks while the tree falls or hangs over the home
        if s in(4,10):P('cspic',r+12 if r<40 else r,x,.14,(.17 if i%4==0 else .10)*g*1.5);continue   # storm and penalty: low moving strings only
        if i%8==0:P('cpizz',r if r>=36 else r+12,x,None,.34*g)
        elif i%8==5:P('cpizz',(r if r>=36 else r+12)+7,x,None,.18*g)
        P('harp' if s not in(3,8) else 'pianos',up[[0,2,1,3,2,1][i%6]%len(up)],x,None,.17*g)
        if i%2 and s in(5,6,9,11):P('mar',up[(i*3)%len(up)],x,None,.10*g)
TUNE=[('F5',1),('G5',.5),('A5',1.5),('C6',1),('A5',.5),('G5',1.5),('F5',.5),('D5',1.5)]      # the old tree
def tune(n,s,vol,o=0,frm=0,cnt=99,b0=0.,k=1.,end=99):
    b=b0
    for m,l in TUNE[frm:frm+cnt]:
        if b>=min(end,SEG[s][2]-.2):break
        line(n,s,[(b,m[:-1]+str(int(m[-1])+o),min(l*k,SEG[s][2]-b))],vol,.3,.02,.2 if n=='flute' else 0,.04);b+=l*k
tune('flute',0,.34,0,0,3);tune('celloF',2,.38,-2,4);tune('celloF',3,.36,-2,0,8,0,1.1);tune('flute',3,.26,0,0,5,SEG[3][2]*.55)
[P('vtrem',m,SEG[4][0]+q*1.1,1.2,.05+.008*q,.35) for q in range(5) for m in((57,62) if q%2 else (58,62))];tune('celloF',4,.30,-3,0,4,1,1.6)
tune('flute',5,.38,0,0,4);tune('flute',6,.34,0,0,8,1,1.15);tune('celloF',6,.32,-2,2,6,SEG[6][2]*.58)
[P('vtrem',m,v(7,.0)+q*.95,1.0,.05+.012*q,.35) for q in range(4) for m in((57,64),(58,65),(57,62),(61,64))[q]];tune('celloF',7,.26,-3,5,3,1,1.8)
tune('flute',8,.32,0,0,8,1,1.2);tune('celloF',9,.36,-2,0,8,0,1.3);tune('vlnF',9,.26,-1,0,5,SEG[9][2]*.55,1.2);line('horn',9,[(SEG[9][2]*.72,'C4',2),(SEG[9][2]*.86,'E4',2)],.26)
line('horn',10,[(1,'D3',3),(5,'Bb2',2.5)],.28)
for n_,g_2,o_ in(('vlnF',.44,0),('flute',.32,0),('celloF',.34,-2)):tune(n_,11,g_2,o_,0,8,0,SEG[11][2]/8.)
line('horn',11,[(0,'A3',2),(SEG[11][2]/2,'F3',2)],.38);tune('vlnF',12,.34,0,3,2);line('celloF',12,[(0,'F3',2),(2,'D3',2),(4,'E3',2),(6,'F3',3.4)],.34);line('vlnF',12,[(2.2,'D5',1.8),(4,'E5',2),(6,'F5',3.4)],.34)
for i,t in enumerate((RS+1.0,RS+1.4,v(9,.03),PU[1]+.2,v(9,.90)+.15)):P('glock',(84,89,81,84,89)[i],t,None,.16);P('harp',(72,77,69,72,77)[i],t,None,.36)
for i,m in enumerate((77,81,84,89)):P('glock',m,NM+.1+i*.16,None,.15);P('harp',m-12,NM+.1+i*.16,None,.36)
[P('harp',m,LN[13][0]+.04+.045*i,None,.20) for i,m in enumerate((65,67,69,72,74,77,79,81,84,86,89,91,93))]
P('glock',89,FO+.06,None,.18);P('glock',84,FO+.64,None,.14)
[P('harp',m,min(PR+1.3,DUR-1.5)+i*.05,None,.28) for i,m in enumerate((41,48,53,57,60,65,69,72,77))]
G_={5:.45,6:.40,9:.45,11:.70}
for s,(a,z_,n) in enumerate(SEG):
    if s not in G_:continue
    for i in range(n*2):
        t=T(s,i/2);q=i%16;g=G_[s]
        if q in(0,6,10):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(3 if q==0 else 2,1+i%2),t,g*(.38 if q==0 else .26),.15)
        if q in(4,12,14):H(Pc+'Conga-HitN_v%d_rr%d_Sum.wav'%(2 if q==12 else 1,1+i%2),t,g*.22,-.15)
        if q in(2,3,7,8,11,15):H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.08+.06*R.random()),.3)
tm='Timpani/Timpani'
for t,g in((HIT,.58),(SF,.34),(P2,.48),(WD[0]+.9,.38)):H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',t,g);H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',t,g*.6)
swell(WD[0]+.9,.22);H(Pc+'cymbal-crash1_pp_rr1.wav',WD[0]+1.0,.16);FA=(0,2,4,7,9);gliss(RS,1.25,True,.26,FA,65);gliss(WD[0]-.1,1.0,True,.22,FA,65)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.5;g_=np.ones(MX.n)
for h_,lo,ln_ in((HIT,.12,1.0),(SF,.3,.8),(P2,.15,.9)):
    a_,b_2,c_=[int(q*SR) for q in(h_+.3,h_+.55,h_+.55+ln_)];g_[a_:b_2]*=np.linspace(1,lo,b_2-a_);g_[b_2:c_]*=np.linspace(lo,1,c_-b_2)
mus=mus*g_[:,None];mus=verb(mus,.18,d=2.1,seed=3)   # one held breath after NO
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
bed(0,DUR-.6,900,2600,.006,-.4);[bird(q,2900+R.random()*900,R.random()*1.6-.8) for q in(.7,v(1,.6),v(2,.8),v(4,.3),v(5,.2),v(6,.8),v(8,.5),v(9,.35),v(11,.6),v(12,.2),v(13,.9))]
def air(t,d,f,g,p=(0,0),sh=(.5,1.6),flut=0.,q=.7):   # moving air: f = pitch path in Hz, p = pan from/to, sh = where the peak sits and how sharp, flut = cloth beats per second
    n=int(d*SR);u=np.linspace(0,1,n);x=Y.nz(d);o_=np.zeros(n);k=14;fp=np.interp((np.arange(k)+.5)/k,np.linspace(0,1,len(f)),f)
    for i in range(k):o_+=Y.bp(x,fp[i]*(1-q*.55),min(fp[i]*(1+q),16000))*np.exp(-((u*k-i-.5)/.85)**2)
    o_/=np.sqrt((o_**2).mean())+1e-9;e=np.where(u<sh[0],(u/sh[0]),((1-u)/(1-sh[0])))**sh[1];o_*=e*(1-.55*(flut>0)*(.5+.5*np.sin(2*np.pi*flut*u*d+1.5*np.sin(5*u))));pn=p[0]+(p[1]-p[0])*u;a=(pn+1)*np.pi/4;MX.add('fx',np.stack([o_*np.cos(a),o_*np.sin(a)],1)*1.414*g,t,1.,0.) if ST2 else MX.add('fx',o_*g,t,1.,float(np.mean(pn)))
ST2=True
crk=lambda t,g=.3,p=0.,r=1.:Kn('creak_%d'%(1+int(t*3)%3),t,g,p,r)
def crash(t,g=1.):fx(Y.slam(1.),t,.42*g);fx(Y.thud(70,.6,8,.8),t,.55*g);fx(Y.bp(Y.nz(.9),500,5200)*np.exp(-Y.tt(.9)*5),t,.22*g,.1);[fx(Y.wood(260+500*R.random(),.09),t+.05+.55*R.random()**1.5,.20*g,R.random()*1.2-.6) for _ in range(16)];[Kn('book_place_%d'%(1+i%3),t+.3+.13*i,.22*g,R.random()-.5,1.3) for i in range(4)]
leaves=lambda t,d=1.2,g=.05,p=0.:air(t,d,(3000,4200,3000),g,(p-.3,p+.3),(.45,1.3),8,.5)
JOURNEY=[ # one sound for every move of the camera, chosen from what passes it
 (v(1,.35),lambda t:air(t,1.3,(2400,3400,2600),.026,(-.5,.5),(.5,1.2),9,.5)),            # leaves only
 (v(2,.50),lambda t:(air(t,.9,(520,820),.030,(-.4,.3),(.6,1.5)),steps([t+.25,t+.55,t+.85],.16,.2))),   # a path to the court
 (v(2,.97),lambda t:air(t,1.8,(150,260,520,900),.075,(.5,-.4),(.8,1.6))),                # the wind rises, low to high
 (v(3,.97),lambda t:air(t,1.2,(1500,800,420),.028,(-.3,.2),(.3,1.5),4)),                 # the wind dies
 (LN[4][1]+.05,lambda t:(pap(t+.25,.24,.2,3),air(t,.7,(1100,1900),.018,(-.3,.4),(.6,1.4)))), # a page
 (v(6,.96),lambda t:air(t,1.7,(230,170,130),.048,(.3,-.3),(.5,2.0))),                    # dusk: a low breath
 (v(8,.30),lambda t:(steps([t+.15,t+.45,t+.75,t+1.05],.20,-.1),air(t,.8,(700,450),.018,(.3,-.2),(.4,1.5)))),   # he walks there
 (v(8,.98),lambda t:fx(Y.stone(120),t+.2,.20,.1)),                                       # stone
 (v(9,.29),lambda t:air(t,1.0,(3400,2600),.022,(.4,-.4),(.4,1.3),11,.5)),                # leaves, falling
 (v(9,.735),lambda t:(pap(t+.1,.30,-.1,1,.9),pap(t+.45,.20,.2,2))),                       # the order is unfolded
 (v(9,.99),lambda t:air(t,1.4,(360,240,170),.046,(-.2,.1),(.6,1.8))),                    # the light turns red
 (v(10,.97),lambda t:air(t,2.3,(180,420,900,1600),.085,(-.2,.2),(.55,1.5),3)),           # up to the whole island
 (WD[1]-1.1,lambda t:(air(t,1.5,(1300,700,300),.034,(.3,-.1),(.4,1.4),6),bel(t+1.2,.05,.2,2)))]   # and down home
json.dump([float(t) for t,_ in JOURNEY],open('audio/journey.json','w'))
for t_,f_ in JOURNEY:f_(t_)
# 1 the fall, the rolling coin, time running back
crk(.25,.34,.4,.8);crk(HIT-1.1,.5,.3,.75);crk(HIT-.55,.55,.2,1.1);air(HIT-.6,.75,(500,1300),.06,(.4,-.2),(.85,1.6),12);crash(HIT,1.);leaves(HIT+.1,1.6,.05);steps([HIT-.7,HIT-.5,HIT-.3,HIT-.1],.26,-.4)
q_=v(0,.66);fx(Y.metal([620,1240,2300],.5,8),q_+.2,.10,.1);[coin(q_+.5+.36*i,.10,.3*(-1)**i) for i in range(4)]
fx(Y.riser(1.25,300,2600),RS,.22);leaves(RS+.1,1.2,.045);[fx(Y.wood(300+40*i,.07),RS+.15+.11*i,.14,R.random()-.5) for i in range(8)];crk(RS+1.2,.22,.3,1.2)
# 2 he sees it and walks away
crk(v(2,.06),.30,-.2,.8);Kn('metal_latch',v(2,.10),.14,0);steps([v(2,.33)+.33*i for i in range(7)],.26,.4);crk(v(2,.28),.24,-.2,.9)
# 3 court: coins answer the broken tiles
[coin(v(2,.70)+i*.055+R.random()*.01,.13+.05*R.random(),.3) for i in range(20)];fx(Y.hinge(.9),v(2,.72),.12);Kn('metal_pot_1',v(2,.70)+1.3,.18,.1);steps([v(2,.55)+.3*i for i in range(4)],.18,-.3)
# 4 storm
a_=v(2,.95);bed(a_,RS+.9,1800,6500,.020,.2);bed(a_+.3,RS+.7,130,520,.035,-.3);crk(SF-1.0,.45,.2,.8);crash(SF,.72);[coin(v(3,.64)+i*.10+.1,.10,-.2-.05*i) for i in range(11)];fx(Y.thud(48,1.6,2.2,.5),v(3,.13),.35,-.4)
# 5 two models

# 6 the saw, the bough, the lock
fx(Y.shimmer(1.,84),v(5,.36),.16,.1);s0=v(5,.63);[fx(Y.bp(Y.nz(.17),900+500*(i%2),4200)*Y.hann(.17,.5),s0+i*.21,.16,.05) for i in range(int((CUT-s0)/.21))]
crk(CUT-.1,.3,0,1.3);leaves(CUT,.7,.05,-.2);fx(Y.thud(110,.3,14,.6),CUT+.58,.5,-.3);Kn('book_place_2',CUT+.6,.4,-.3);steps([v(6,.06)+.3*i for i in range(3)],.2,-.1);rib(v(6,.46),.6,.2,.3,9);X_=v(6,.66);clank(X_,.22,.3);Kn('metal_latch',X_+.12,.26,.3)
# 7 it hangs over the home
fx(Y.crickets(v(7,1)-v(7,0)),v(7,0),.20);[(crk(v(7,u)-.05,.5,.3,.7),crk(v(7,u)+.25,.35,.1,1.),fx(Y.thud(60,.7,6,.4),v(7,u),.35)) for u in(.30,.72)]
# 8 axe in the stump, then the letter
X_=v(8,.10);Kn('chop',X_,.55,0);fx(Y.wood(210,.2),X_,.5);pop_(X_+.5,.34,.1,300);[fx(Y.tick(1700,.8),X_+.5+.12*i,.10,.1) for i in range(2)]
X_=v(8,.70);d_=v(8,.92)-X_;[fx(Y.bp(Y.nz(.16),1800,6000)*Y.hann(.16,.5),X_+i*.19,.055,.1*(-1)**i) for i in range(int(d_/.19))];pap(X_-.2,.35,0,2)
# 9 stone, ropes, the stamp
fx(Y.stone(90),v(9,0)-.25,.5);fx(Y.thud(62,.5,8,.6),v(9,.02)-.1,.4);fx(Y.shimmer(1.2,86),v(9,.08),.14,.2)
[rib(v(9,.37)+.25*i,.5,.28,.3-.2*i,12+i) for i in range(3)];[crk(PU[0]+.1+.6*i,.30,.1,.8+.1*i) for i in range(4)];pop_(PU[1]+.1,.4,-.2,340);pop_(PU[1]+.3,.4,.2,390)
X_=v(9,.90);Kn('book_place_3',X_,.8);fx(Y.thud(88,.4,12,.9),X_,.75)
# 10 ignored; the second stone; the gavel
pap(v(10,.24),.45,.1,1);rib(v(10,.25),.8,.28,.1,9);steps([v(10,.24)+.3*i for i in range(3)],.22,-.3);fx(Y.slam(1.),P2,.34);fx(Y.stone(80),P2,.55);fx(Y.thud(55,.8,6,.7),P2,.55)
fx(Y.wood(180,.25),GV,.7,.2);fx(Y.thud(100,.3,16,.6),GV,.6,.2);fx(Y.wood(180,.2),GV+.17,.25,.2)
# 11-14 the island, home, share, follow
bed(WD[0]+.8,WD[1]-.3,150,700,.014);[(pop_(SHR+i*.13,.26,-.45+.15*i,430+45*i),pap(SHR+.05+i*.13,.16,-.45+.15*i,1+i%3,1.3)) for i in range(7)];pop_(NM+.15,.40,0,470);[fx(Y.tick(1500+60*i,.6),NM+.14+i*.028,.10,-.4+.065*i) for i in range(13)]
# the name turns to gold letter by letter; then the button swells and the gold cord is drawn round it (no finger, no click)
fx(Y.shimmer(.9,84),LN[13][0]+.02,.22,-.1)
pop_(FO+.02,.55,0,520);rib(FO-.1,.75,.22,0,11);fx(Y.shimmer(1.0,89),FO+.1,.24,.1);bel(FO+.06,.15,0,3)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
