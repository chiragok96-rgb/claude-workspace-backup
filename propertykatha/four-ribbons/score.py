# python3 score.py film  -> audio/film_mus.wav, audio/film_fx.wav.   Four owners = four notes; the chord is only complete when all four ribbons are tied together.
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM='film';DUR=json.load(open('film.json'))['dur'];MX=Mix(DUR);R=np.random.default_rng(11)
b_=[0,4.97,7.95,9.15,12.5,19.2,25.2,29.2,37.2,41.0,48.6,53.2,DUR];n_=[7,4,2,5,9,8,6,11,5,10,6,7]
SEG=[(b_[i],b_[i+1],n_[i]) for i in range(12)]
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
CS=chords({0:[(0,'A5'),(1.5,'Am'),(3.6,'F'),(5.3,'Dm')],1:[(0,'E7'),(2,'Am'),(3,'E')],2:[(0,'A5')],3:[(0,'F'),(2.5,'C'),(4,'G')],4:[(0,'Am'),(2,'F'),(4.5,'C'),(6.5,'G')],5:[(0,'F'),(2.5,'Dm'),(4.5,'Am'),(6,'Gs'),(7,'G')],6:[(0,'C'),(2.5,'G'),(4.3,'Am')],7:[(0,'F'),(2,'C'),(4,'G'),(6,'Am'),(8,'F'),(9.6,'G')],8:[(0,'Dm'),(1.6,'E7'),(3.6,'E')],9:[(0,'Am'),(1.2,'F'),(3,'C'),(5,'G'),(7,'F'),(8.6,'G')],10:[(0,'C'),(2,'G'),(3.6,'Fmaj'),(5,'G')],11:[(0,'F'),(1.4,'G'),(2.6,'C')]})
LV={0:.66,1:.62,2:.7,3:.60,4:.62,5:.70,6:.70,7:.62,8:.72,9:.74,10:1.,11:.95}
for t,e,c,s,b in CS:
    r,v=CH[c];g=LV[s];w=(SEG[s][1]-SEG[s][0])/SEG[s][2]
    for q,m in enumerate(v):P(['cello','vla','vln','vln'][q%4],m,t-.05,e-t+.25,(.17 if s in(0,1,2,8,10,11) else .125)*g,.55,.22)
    if s!=2:P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.28*g,.4,.06)
    kk=int(round((e-t)/w*2));up=[z+12 for z in v]+[v[0]+24]
    for i in range(kk):
        x=t+i*w/2
        if s==2 or (s==11 and x>56.0):continue
        if s in(0,3,4):
            if x>.5:P('harp',up[[0,2,1,3][i%4]%len(up)],x,None,.17 if s else .14)
        elif s in(1,8):P('cspic',v[0],x,.18,.17+.05*(x-SEG[s][0])/(SEG[s][1]-SEG[s][0]));(i%2==0) and P('vpizz',up[(i)%len(up)],x,None,.18)
        else:
            if i%8==0:P('cpizz',r if r>=36 else r+12,x,None,.42*g+.05)
            elif i%8==5:P('cpizz',(r if r>=36 else r+12)+7,x,None,.22*g)
            P('harp',up[[0,2,1,3,2,1][i%6]%len(up)],x,None,.17*g);i%2 and P('mar',up[(i*3)%len(up)],x,None,.12*g)
            if s==10:P('cspic',v[0],x,.2,.2)
fl=lambda s,n,v=.42:line('flute',s,n,v*.86,.22,.015,.35,.02)
FOUR=('A4','C5','E5','G5')
for i,m in enumerate(FOUR):P('glock',M(m)+12,.30+i*.42,None,.15);P('harp',M(m),.30+i*.42,None,.36)          # one note for each owner
line('celloF',0,[(2.2,'A3',1.6),(3.8,'C4',1.5),(5.3,'D4',1.6)],.44);line('celloF',1,[(0,'E4',2),(2,'C4',1),(3,'B3',.95)],.46);[P('vtrem',m,6.6+.0*i,1.3,.13,.25) for i,m in enumerate((68,71,76))]
line('celloF',3,[(0,'C4',2.4),(2.5,'E4',1.5),(4,'D4',1)],.40);fl(3,[(1.0,'A5',1.4),(2.5,'G5',2.4)],.32)
line('celloF',4,[(0,'E4',2),(2,'F4',1.2),(3.2,'A4',1.3),(4.5,'G4',2),(6.5,'D4',2.4)],.42);fl(4,[(4.6,'E5',1),(5.6,'G5',1),(6.6,'B5',2.2)],.34)
line('vlnF',5,[(0,'C5',2.4),(2.5,'D5',2),(4.5,'E5',1.5),(6,'G5',2)],.34);line('horn',5,[(4.5,'A3',1.5),(6,'D4',2)],.30)
for i,m in enumerate(('E6','G6','C7')):P('glock',M(m),22.62+i*.5,None,.2);P('harp',M(m)-12,22.62+i*.5,None,.36)
fl(6,[(0,'G5',1),(1,'E5',.7),(1.7,'C5',.8),(2.5,'D5',1.7),(4.3,'E5',1.6)],.42)
fl(7,[(0,'A5',1),(1,'C6',1),(2,'G5',1.9),(6,'E5',1),(7,'A5',1),(8,'C6',1.5),(9.6,'B5',1.3)],.40);line('vlnF',7,[(4,'D5',2),(6,'C5',2),(8,'A4',1.6),(9.6,'B4',1.3)],.28)
line('celloF',8,[(0,'F4',1.6),(1.6,'E4',2),(3.6,'G#4',1.4)] if 0 else [(0,'F4',1.6),(1.6,'E4',2),(3.6,'E4',1.4)],.46);[P('vtrem',m,39.4,1.5,.15,.35) for m in(68,71,76)]
line('celloF',9,[(0,'A3',1.2),(1.2,'C4',1.8),(3,'E4',2),(5,'D4',2),(7,'F4',1.6),(8.6,'G4',1.4)],.44);fl(9,[(3,'G5',1.2),(4.2,'E5',.8),(5,'B5',1.9),(7,'A5',1.6),(8.6,'D6',1.3)],.40);line('vlnF',9,[(3,'C5',2),(5,'B4',2),(7,'C5',1.6),(8.6,'D5',1.4)],.28)
for n,v in(('vlnF',.44),('flute',.34)):line(n,10,[(0,'E5',1),(1,'G5',1),(2,'B5',1.6),(3.6,'A5',1.4),(5,'D6',1)],v)
line('horn',10,[(0,'G4',2),(2,'D4',1.6),(3.6,'C4',1.4),(5,'D4',1)],.42);line('vlnF',11,[(0,'C5',1.4),(1.4,'D5',1.2),(2.6,'E5',4)],.36);line('horn',11,[(2.6,'G4',3.6)],.28)
for i,m in enumerate(('C5','E5','G5','C6')):P('glock',M(m)+12,55.4+i*.15,None,.17);P('harp',M(m),55.4+i*.15,None,.42)      # all four together: the chord closes
[P('harp',m,56.35+i*.05,None,.30) for i,m in enumerate((48,55,60,64,67,72,76,79,84))]
G_={0:.36,1:.50,3:.40,4:.42,5:.6,6:.8,7:.72,9:.75,10:1.,11:.6}
for s,(a,z,n) in enumerate(SEG):
    if s not in G_:continue
    for i in range(n*2):
        t=T(s,i/2);q=i%16;g=G_[s]
        if s==11 and t>56:continue
        if q in(0,6,10):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(3 if q==0 else 2,1+i%2),t,g*(.40 if q==0 else .28),.15)
        if q in(4,12,14):H(Pc+'Conga-HitN_v%d_rr%d_Sum.wav'%(2 if q==12 else 1,1+i%2),t,g*.24,-.15)
        if q in(2,3,7,8,11,15):H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.09+.07*R.random()),.3)
        if q%4==0:H('Miscellania Raw/Misc 2/sleighbell1_hit_quiet.wav',t,.10*g,-.3)
tm='Timpani/Timpani'
for t,g in((8.0,.95),(49.5,.5),(27.02,.35)):H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',t,g);H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',t,g*.7)
for i in range(6):H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',37.4+i*.6,.14+.05*i)
swell(7.95,.30);swell(23.6,.14);swell(49.5,.32);swell(40.2,.22);H(Pc+'cymbal-crash1_pp_rr1.wav',49.5,.26)
AM=(0,2,4,7,9);gliss(9.3,1.0,True,.24,AM,60);gliss(19.1,1.0,True,.26,AM,60);gliss(41.1,.9,True,.24,AM,60);gliss(48.7,1.0,True,.36,AM,60);gliss(53.0,1.1,False,.24,AM,60)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.5;mus=verb(mus,.18,d=2.1,seed=3)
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
# gate: four ribbons, one is handed over, the crown comes down, NO
bed(0,58,900,2600,.006,-.4);[bird(q,2900+R.random()*900,R.random()*1.6-.8) for q in(.5,3.4,5.6,10.4,13.2,18.6,30.2,34.0,48.9,51.6,54.2,56.6)]
bed(0,8.9,250,1600,.012);[rib(.1+.42*i,.5,.20,(-.5,-.2,.2,.5)[i],8+i) for i in range(4)]
steps([1.98,2.20,2.42,2.64,2.86],.40,.4);W(2.75,.35,.8);Kn('cloth_1',2.7,.35,.2);rib(3.05,.6,.42,.25,10);Kn('cloth_3',3.4,.45,.3);snap(3.58,.22,.3);Kn('metal_pot_1',3.62,.12,.3);W(5.2,.4,1.0);rib(4.9,.7,.34,.35,9)
fx(Y.shimmer(2.0,84,False),5.25,.26,.25);fx(Y.riser(1.5,200,2600),6.4,.40);bel(7.55,.10,.25,2)
fx(Y.slam(1.),7.95,.85);[snap(7.95+.035*i,.75,p) for i,p in enumerate((-.45,-.15,.15))];fx(Y.metal([1180,2290,3710,5200],1.1,4.5),8.0,.55,.3);[fx(Y.metal([1350+90*i,2650,4300],.35,12),8.38+.17*i,.22-.04*i,.55) for i in range(4)]
# book
fly(9.4);pap(9.7,.65,.1,1,.9);fx(Y.paper(.8),9.65,.45);Kn('book_place_1',10.35,.55);pop_(10.45,.35,0,420);fx(Y.shimmer(.7,86),10.55,.18);rib(10.6,.7,.22,0,8)
# consent
fly(12.72);Kn('book_place_2',13.25,.4);[(Kn('cloth_%d'%(1+i),13.55+.25*i,.45,p),fx(Y.wood(330+40*i,.1),13.85+.25*i,.22,p)) for i,p in enumerate((-.4,0,.4))];rib(14.3,.8,.18,-.3,7)
# the wheel
fly(16.1);fx(Y.hinge(.9),16.55,.20);fx(Y.stone(150),16.95,.4);W(17.1,.35,.7);fx(Y.shimmer(.7,86),17.15,.20,.2);pop_(17.55,.3,.2)
# lanterns
fly(19.5);[(fx(Y.bp(Y.nz(.35),500,3800)*Y.hann(.35,.5),t-.05,.40,p),fx(Y.boom(90,.5,9),t+.1,.34,p),bel(t+.12,.17,p,i)) for i,(t,p) in enumerate(((21.0,-.4),(21.9,0),(22.8,.4)))];fx(Y.crickets(4.6),20.2,.5)
# office
fly(25.2);pap(25.75,.35,0,2);rib(25.8,.5,.15);W(26.75,.45,.5,300,1800);fx(Y.thud(88,.45,12,.9),27.0,1.);Kn('book_place_3',27.0,.9);fx(Y.wood(260,.2),27.01,.6);pap(27.78,.3,.1,3)
# two lengths against one ruler
def unroll(a,b,p,g=.32):d=b-a;x=Y.bp(Y.nz(d),500,3600)*(.55+.45*np.sin(2*np.pi*17*Y.tt(d)))*np.minimum(1,np.minimum(Y.tt(d)/.1,(d-Y.tt(d))/.12));fx(x,a,g*.32,p);[fx(Y.tick(2600+500*R.random(),.5),a+d*(i+.5)/9,g*.5,p) for i in range(9)]
fly(29.4);Kn('metal_latch',30.15,.35);unroll(30.4,31.4,-.35);pop_(31.45,.55,-.35);unroll(32.2,33.2,.35);fx(Y.riser(1.1,260,2600),33.45,.20,.3);unroll(33.4,34.6,.35,.42);pop_(34.65,.65,.35,430);fx(Y.thud(75,.4,12,.5),35.3,.6);bel(35.3,.12,0,1);fx(Y.metal([310,466],.7,6),35.3,.28)
W(37.45,.45,.8);fx(Y.riser(.9,240,3000),36.9,.32);fx(Y.boom(46,1.4,3.4),37.75,.55);snap(38.05,.5,.1);pop_(38.05,.6,.1,380);[Kn('cloth_%d'%(1+i),37.9+.1*i,.35,(-.4,-.1,.4)[i]) for i in range(3)];bed(38.0,41.0,2200,6500,.030,.35)
# lawyer
fly(41.5);W(42.65,.3,.6);pap(42.5,.45,-.3,2);Kn('book_place_2',43.0,.5,-.2);pap(43.8,.45,.3,1);Kn('book_place_1',44.3,.5,.2);fx(Y.hinge(1.2),44.7,.14);fx(Y.metal([880,1760,2640],1.2,3.5),46.0,.24);bel(46.05,.13,0,0);pop_(45.15,.4,-.2);pop_(45.6,.4,.2,600)
# the whole island, home, the bow
W(49.0,.8,1.7,140,1300);rib(49.2,1.4,.40,-.4,9);rib(49.6,1.4,.40,.4,10);bed(49.2,53.2,150,900,.035);W(53.3,.65,1.5);rib(53.4,1.0,.3,0,10);pop_(54.75,.5,0,470);fx(Y.shimmer(.6,86),54.75,.20);rib(55.2,.6,.4,0,14);pop_(55.45,.65,0,560);snap(55.62,.3);Kn('metal_click',56.9,.75);fx(Y.tick(2900,1.),56.9,.5);bel(56.92,.14,0,3)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
