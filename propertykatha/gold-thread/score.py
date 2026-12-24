# python3 score.py 3d|paper  -> audio/<film>_mus.wav, audio/<film>_fx.wav      Two scores on one tempo map; every hit lands on the picture.
import sys,os,glob,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM=sys.argv[1];A=FM=='3d';DUR=55.4;MX=Mix(DUR);R=np.random.default_rng(7)
SEG=[(0,2.75,8),(2.75,9.0,20),(9.0,14.6,18),(14.6,18.2,12),(18.2,22.6,14),(22.6,27.65,16),(27.65,33.02,18),(33.02,38.3,18),(38.3,43.0,16),(43.0,48.86,20),(48.86,52.2,12),(52.2,55.4,8)]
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
if A:
    CS=chords({0:[(0,'Dm9'),(4,'Bb')],1:[(0,'D5'),(4,'Gm'),(8,'Bb'),(11,'C'),(14,'Dm'),(17,'A')],2:[(0,'F'),(4,'CE'),(7,'Bb'),(10,'Dm'),(14,'A5')],3:[(0,'Bb'),(4,'F'),(8,'C')],4:[(0,'Dm'),(4,'Bb'),(7,'F'),(10,'C')],5:[(0,'D'),(4,'Bb'),(7,'C'),(11,'Dm'),(14,'Am')],6:[(0,'Gm'),(4,'Dm'),(8,'A'),(11,'F'),(15,'C')],7:[(0,'F'),(3,'C'),(5,'Dm'),(9,'Gm'),(12,'Bb'),(15,'F')],8:[(0,'Dm'),(4,'Gm'),(7,'A'),(10,'Bb'),(14,'A')],9:[(0,'F'),(4,'C'),(7,'Bb'),(10,'F'),(14,'C'),(17,'Bb')],10:[(0,'C'),(4,'D'),(7,'G'),(10,'A')],11:[(0,'D'),(3,'GD'),(5,'D')]})
    LV={0:.30,1:.42,2:.42,3:.5,4:.5,5:.62,6:.5,7:.48,8:.36,9:.6,10:.8,11:.72}
    for t,e,c,s,b in CS:
        r,v=CH[c];g=LV[s];q=.45 if (s==7 and 5<=b<9) else 1
        for k,m in enumerate(v):P(['cello','vla','vla','vln'][k%4],m if k<3 else m+0,t-.06,e-t+.25,.17*g*q,.55,.22)
        P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.30*g*q,.4,.06)
        if s in(0,2,3,8,10,11) or (s==7 and b<5):P('piano',r+12 if r<38 else r,t,e-t+.6,.34*g,.8)
    # piano / harp figure: broken chords on the eighths
    PT=[0,2,1,3,2,1,3,2]
    for t,e,c,s,b in CS:
        r,v=CH[c];n=SEG[s][2];w=(SEG[s][1]-SEG[s][0])/n;k=int(round((e-t)/w));up=[x+12 for x in v]+[v[0]+24]
        for i in range(k):
            tt_=t+i*w
            if (s==1 and b<4) or (s==7 and 5<=b<9):continue
            a=up[PT[i%8]%len(up)];I_=.20+.10*(i%2==0)
            if s in(0,3,8,11):P('pianos' if s!=11 else 'piano',a,tt_,w*2.4,I_*.95,.5)
            elif s in(2,10):P('harp',a,tt_,None,I_*1.3)
            elif s in(1,4,5,6,7,9):
                P('vpizz',a,tt_,None,I_*.72);
                if s in(5,6,9) and i%2==0:P('cspic',v[0]-12*(i%4==2),tt_,.25,.26)
                if s==4:P('cpizz',r+12*(i%4==2),tt_,None,.30*(i%2==0)+.05)
    line('piano',0,[(0,'A4',1),(1,'D5',1),(2,'F5',1),(3,'E5',2),(5,'D5',1),(6,'C5',1),(7,'Bb4',1)],.42,.8,0)
    line('vln',1,[(4,'G4',2),(6,'Bb4',2),(8,'D5',3),(11,'E5',3),(14,'F5',3),(17,'E5',3)],.24);line('horn',1,[(14,'D4',3),(17,'C#4',3)],.2)
    line('flute',2,[(0,'A5',3),(3,'C6',1),(4,'G5',2),(6,'E5',1),(7,'D5',1),(8,'F5',2)],.36);line('celloF',2,[(10,'F4',2),(12,'E4',1),(13,'D4',1),(14,'C#4',2.6)],.36)
    line('celloF',3,[(0,'D4',2),(2,'F4',2),(4,'A4',3),(7,'G4',1),(8,'E4',2),(10,'G4',2)],.46);line('glock',3,[(8,'E6',1),(10,'G6',1)],.07)
    line('flute',4,[(0,'D5',1),(1,'F5',1),(2,'A5',1),(3,'F5',1),(4,'D5',2),(6,'F5',1),(7,'A5',2),(9,'C6',1),(10,'G5',3.6)],.34)
    line('horn',5,[(0,'F#4',2),(2,'A4',2),(4,'D5',3),(7,'E5',2)],.36);line('vlnF',5,[(4,'D5',3),(7,'E5',2),(9,'G5',2),(11,'F5',3),(14,'E5',2)],.26)
    line('celloF',6,[(0,'Bb3',4),(4,'A3',4),(8,'E4',3)],.4);line('piano',6,[(11,'A4',1),(12,'C5',1),(13,'F5',2),(15,'E5',2)],.42,.8,0)
    line('vlnF',7,[(0,'A5',3),(3,'G5',2)],.28);line('celloF',7,[(9,'D4',3),(12,'F4',3),(15,'A4',3)],.36);line('glock',7,[(0,'F5',2),(0,'A5',2)],.10)
    line('flutes',8,[(0,'A4',3),(3,'F4',1),(4,'D5',3),(7,'C#5',3)],.32);line('piano',8,[(10,'D5',1),(11,'F5',1),(12,'Bb5',2),(14,'A5',1.6)],.40,.5,0)
    line('vlnF',9,[(0,'A4',2),(2,'C5',2),(4,'G4',3),(7,'D5',3),(10,'C5',2),(12,'F5',2),(14,'E5',3),(17,'D5',3)],.30);line('horn',9,[(10,'A4',4),(14,'G4',3),(17,'F4',3)],.26)
    for n,v in(('vlnF',.42),('flute',.26)):line(n,10,[(0,'E5',2),(2,'G5',2),(4,'F#5',3),(7,'B5',3),(10,'A5',2)],v)
    line('horn',10,[(0,'G4',4),(4,'A4',3),(7,'D5',3),(10,'C#5',2)],.36)
    for n,v in(('vlnF',.34),('piano',.5)):line(n,11,[(0,'D5',1),(1,'F#5',1),(2,'A5',1),(3,'B5',2),(5,'A5',2.6)],v,.9)
    line('celloF',11,[(0,'F#4',3),(3,'G4',2),(5,'F#4',2.6)],.3)
    line('cello',1,[(0,'D2',3.4)],.4);[P('vtrem',m,2.78,1.2,.16,.4) for m in(74,77,81)];[P('vtrem',m,26.0,4.6,.07,.6) for m in(69,74)];[P('vtrem',m,38.4,2.6,.05,.6) for m in(74,77)]
    tm='Timpani/Timpani';H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',2.75,.55);H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',2.75,.75);H(Pc+tm+'2_Hit_v4_rr2_Sum.wav',22.6,.6);H(Pc+'BDrumNewhit_v7_rr2_Sum.wav',22.6,.7);H(Pc+'BDrumNewhit_v5_rr1_Sum.wav',33.02,.4);H(Pc+'BDrumNewhit_v6_rr1_Sum.wav',48.86,.7);H(Pc+tm+'2_Hit_v3_rr1_Sum.wav',48.86,.45);H(Pc+'BDrumNewhit_v5_rr2_Sum.wav',52.2,.4)
    for s,l in((4,range(0,14)),(5,range(4,16)),(6,range(0,11)),(9,range(0,20)),(10,range(0,12))):
        for i in l:
            q=i%8;t=T(s,i)
            if q in(0,3,6):H(Pc+'Tumba-HitN_v2_rr%d_Sum.wav'%(1+i%2),t,.20 if s!=4 else .3,.2)
            if q in(2,5,7):H(Pc+'Conga-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t,.12 if s!=4 else .2,-.2)
            if s==4 and q%2:H(Pc+'Quinto-Tap1_v1_rr1_Sum.wav',t,.14,.3)
    swell(22.55,.34);swell(49.85,.3);swell(48.84,.14,'susCymb1-cresc-Short_v1.wav');H(Pc+'cymbal-crash1_pp_rr1.wav',22.6,.3);H(Pc+'cymbal-crash1_pp_rr2.wav',48.88,.2)
    gliss(4.1,1.4,True,.26,(0,2,3,7,8),55);gliss(12.2,.8,True,.28,(0,3,5,7,10),50);gliss(20.25,.75,True,.3,(0,2,4,7,9),53);gliss(32.0,.7,True,.24,(0,2,4,7,9),53);gliss(49.75,.8,True,.34,(0,2,4,7,9),50);gliss(52.9,.9,True,.24)
    for i,m in enumerate((50,57,62,66,69,74,78,81)):P('harp',m,T(11,5)+i*.045,None,.3)
    P('glock',M('D6'),T(11,5)+.38,None,.12);P('glock',M('A6'),54.02,None,.13);H(Pc+'BellTree_Stroke1_v1_Sum.wav',52.35,.07,.4)
else:
    dr={0:[(0,'D5'),],1:[(0,'D5'),(4,'D'),(8,'Bm'),(11,'D5'),(14,'Bm'),(17,'A5')],2:[(0,'D'),(4,'G'),(7,'D'),(10,'Dm'),(14,'D5')],3:[(0,'Bm'),(4,'D'),(8,'A5')],4:[(0,'D'),(4,'G'),(7,'D'),(10,'Bm')],5:[(0,'D'),(4,'G'),(7,'A5'),(11,'Dm'),(14,'F')],6:[(0,'Gm'),(4,'Dm'),(8,'A5'),(11,'D'),(15,'G')],7:[(0,'D'),(3,'A5'),(5,'D5'),(9,'Bm'),(12,'G'),(15,'D')],8:[(0,'Dm'),(4,'F'),(7,'A5'),(10,'G'),(14,'A5')],9:[(0,'D'),(4,'Bm'),(7,'G'),(10,'D'),(14,'Bm'),(17,'G')],10:[(0,'A5'),(4,'D'),(7,'G'),(10,'A5')],11:[(0,'D'),(3,'G'),(5,'D')]};CS=chords(dr)
    LV={0:.5,1:.5,2:.6,3:.45,4:.85,5:.7,6:.55,7:.55,8:.3,9:.85,10:1.0,11:.8}
    # drone, like a tanpura: plucked fifth, octave, octave, root
    t=0.;w=.62;i=0
    while t<54.6:
        a=[57,62,62,50][i%4]
        if not(2.7<t<3.9):P('harp',a,t,None,.17);P('cpizz',a if a>45 else a,t,None,.08)
        t+=w;i+=1
    P('cello',38,0,2.7,.10,.4,.4)
    for t,e,c,s,b in CS:
        r,v=CH[c];g=LV[s];q=.3 if (s==7 and 5<=b<9) else 1
        for k,m in enumerate(v):P(['cello','vla','vln','vln'][k%4],m,t-.05,e-t+.25,.115*g*q,.5,.25)
        n=SEG[s][2];w=(SEG[s][1]-SEG[s][0])/n;kk=int(round((e-t)/w))
        for i in range(kk):
            x=t+i*w
            if (s==1 and b<4) or (s==7 and 5<=b<9):continue
            if i%4==0:P('cpizz',r if r>=36 else r+12,x,None,.42*g+.08)
            elif i%4==3 and g>.5:P('cpizz',(r if r>=36 else r+12)+7,x,None,.24*g)
            up=[z+12 for z in v];
            if g>=.5:P('vpizz',up[(i*2+1)%len(up)],x+w/2,None,.13*g)
            if s in(2,4,5,9,10):P('mar',up[(i*3)%len(up)],x,None,.15*g)
    fl=lambda s,n,v=.42:line('flute',s,n,v*.84,.22,.015,.35,.02)
    fl(0,[(0,'A5',1),(1,'B5',1),(2,'A5',1),(3,'F#5',1),(4,'E5',1),(5,'F#5',1),(6,'D5',2)])
    line('mar',1,[(4,'D4',1),(5,'E4',1),(6,'F#4',1),(7,'A4',1),(8,'B4',1),(9,'D5',1),(10,'E5',1)],.34);fl(1,[(8,'B5',2),(10,'A5',1),(11,'F#5',2.6),(14,'A5',1),(15,'F#5',1),(16,'E5',1),(17,'D5',3)],.36)
    fl(2,[(0,'F#5',1),(1,'A5',1),(2,'B5',2),(4,'D6',1),(5,'B5',1),(6,'A5',1),(7,'F#5',2),(9,'E5',1)]);line('celloF',2,[(10,'D4',1),(11,'F4',1),(12,'G4',1),(13,'F4',1),(14,'D4',2.6)],.36)
    line('celloF',3,[(0,'B3',2),(2,'D4',2),(4,'F#4',3),(7,'E4',1),(8,'D4',2),(10,'E4',2)],.4);line('harp',3,[(0,'D5',2),(2,'F#5',2),(4,'A5',3),(7,'B5',1),(8,'A5',2),(10,'E5',2)],.34)
    fl(4,[(0,'D5',.5),(.5,'E5',.5),(1,'F#5',1),(2,'A5',.5),(2.5,'F#5',.5),(3,'E5',1),(4,'F#5',.5),(4.5,'A5',.5),(5,'B5',1),(6,'A5',1),(7,'D6',2),(9,'B5',1),(10,'A5',1),(11,'F#5',1),(12,'A5',2)],.46)
    line('horn',5,[(0,'F#4',2),(2,'A4',2)],.36);fl(5,[(4,'B5',1),(5,'A5',1),(6,'F#5',1),(7,'E5',1),(8,'F#5',1),(9,'A5',2),(11,'A4',1),(12,'C5',1),(13,'D5',1),(14,'C5',2)],.4)
    line('celloF',6,[(0,'G3',2),(2,'F3',2),(4,'D3',4),(8,'A3',3)],.38);fl(6,[(11,'D5',1),(12,'F#5',1),(13,'A5',2),(15,'B5',1),(16,'A5',1),(17,'F#5',1)],.38)
    fl(7,[(0,'A5',2),(2,'F#5',1),(3,'E5',2)],.4);[P('mar',M(m),T(7,9+i),None,.36) for i,m in enumerate(['D4','E4','F#4','A4','B4','D5','E5','F#5','A5'])];[P('glock',M(m),T(7,9+i),None,.07) for i,m in enumerate(['D5','E5','F#5','A5','B5','D6','E6','F#6','A6'])]
    line('flutes',8,[(0,'A4',2),(2,'C5',1),(3,'D5',1),(4,'F5',2),(6,'D5',1),(7,'C5',3)],.34);line('harp',8,[(10,'D5',1),(11,'F#5',1),(12,'E5',2)],.4)
    fl(9,[(0,'F#5',.5),(.5,'A5',.5),(1,'B5',1),(2,'A5',1),(3,'F#5',1),(4,'E5',1),(5,'F#5',1),(6,'A5',1),(7,'B5',3),(10,'D6',1),(11,'B5',1),(12,'A5',2),(14,'F#5',1),(15,'A5',1),(16,'B5',1),(17,'D6',3)],.44)
    fl(10,[(0,'B5',1),(1,'A5',1),(2,'F#5',1),(3,'E5',1),(4,'F#5',1),(5,'A5',1),(6,'B5',1),(7,'D6',2),(9,'B5',1),(10,'A5',2)],.48);line('vlnF',10,[(4,'F#5',3),(7,'B5',3),(10,'A5',2)],.24);line('vlnF',11,[(0,'A4',3),(3,'B4',2),(5,'A4',2.6)],.2,.8)
    fl(11,[(0,'A5',1),(1,'B5',1),(2,'A5',1),(3,'F#5',1),(4,'E5',1),(5,'D5',2.6)],.44)
    # hand drums and anklet bells
    D={0:.35,1:.4,2:.5,3:.0,4:1.,5:.7,6:.45,7:.5,8:.0,9:.85,10:1.,11:.55}
    for s,(a,z,n) in enumerate(SEG):
        for i in range(n*2):
            b=i/2;t=T(s,b);q=i%16;g=D[s]
            if g==0 or(s==1 and b<4) or(s==2 and b>=14) or(s==6 and 8<=b<11) or(s==7 and 5<=b<9) or(s==11 and b>5):continue
            if q in(0,6,10):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(3 if q==0 else 2,1+i%2),t,g*(.42 if q==0 else .30),.15)
            if q in(4,12,14):H(Pc+'Conga-HitN_v%d_rr%d_Sum.wav'%(2 if q==12 else 1,1+i%2),t,g*.26,-.15)
            if q in(2,3,7,8,11,15) and g>.45:H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.10+.08*R.random()),.3)
            if q%4==0 and s in(4,9,10):H('Miscellania Raw/Misc 2/sleighbell1_hit_quiet.wav',t,.12*g,-.3)
            if q%2==0 and s in(5,9,10):H('VSCO 1 Percussion/varWood/maraca%d.wav'%(1+i%4),t,.05*g,.4)
    H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',2.75,.7);H(Pc+'Tumba-HitN_v3_rr1_Sum.wav',2.75,.6);H(Pc+'BDrumNewhit_v6_rr1_Sum.wav',22.6,.6);H(Pc+'BDrumNewhit_v5_rr1_Sum.wav',48.86,.5);swell(49.85,.2);H(Pc+'gongHit_p.wav',22.6,.22,d=3.)
    [P('vtrem',m,2.78,1.1,.13,.4) for m in(74,77,81)];gliss(4.2,1.2,True,.24);gliss(20.25,.75,True,.3);gliss(49.75,.8,True,.32);gliss(52.9,.9,True,.24)
    for i,m in enumerate((50,57,62,66,69,74,78,81)):P('harp',m,T(11,5)+i*.045,None,.3)
    P('glock',M('A6'),54.02,None,.13)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.55;mus=verb(mus,.17,d=2.4 if A else 1.7,seed=3)
# ---------------------------------------------------------------- foley (same clock as the picture)
fx=lambda x,t,g=1.,pan=0.:MX.add('fx',np.asarray(x),t,g,pan)
def Kn(n,t,g=.4,pan=0.,rate=1.,d=None):H(KE+n+'.ogg',t,g,pan,'fx',d,rate)
def steps(ts,g=.22,pan=0.):[Kn('footstep_%d'%(i*3%10),q,g*(.8+.4*R.random()),pan,.9+.2*R.random()) for i,q in enumerate(ts)]
def pap(t,g=.5,pan=0.,k=1,rate=1.):Kn('book_flip_%d'%k,t,g,pan,rate)
bells=sorted(glob.glob(V+'Miscellania Raw/Misc 2/NepaleseBells/fx1_short*.wav'));bel=lambda t,g=.12,p=0.,i=0:H(bells[i%len(bells)],t,g,p,'fx',1.6)
W=lambda t,g=.5,d=.75,a=200,b=1300,p=0.:fx(Y.whoosh(d,a,b),t-d*.55,g*1.6,p)
sl=lambda t,g=.25,r=1.:H(V+'Miscellania Raw/Misc 2/sleighbell1_hit_%d.wav'%(1+int(t*7)%3),t,g,0,'fx',.8,r)
bird=lambda t0,f=3200,p=.5,g=.05:[fx(np.sin(2*np.pi*np.cumsum(f*(1+.22*np.sin(np.pi*Y.tt(.09)/.09*1.5)))/SR)*Y.hann(.09),t0+k*.13,g,p) for k in range(3)]
air=Y.lp(Y.nz(DUR),300);fx(air,0,.02,-.3);fx(Y.lp(Y.nz(DUR),260),0,.02,.3)
def bed(a,b,lo,hi,g,p=0.):d=b-a;x=Y.bp(Y.nz(d),lo,hi);e=np.minimum(1,np.minimum(Y.tt(d)/.5,(d-Y.tt(d))/.5));fx(x*e*(1+.4*np.sin(2*np.pi*.3*Y.tt(d))),a,g,p)
for q in(.25,1.6,9.6,10.7,11.6,18.7,19.6,23.0,24.6,46.6,47.6,50.3,51.2,52.9,54.3):bird(q,2900+R.random()*900,R.random()*1.6-.8)
bed(0,2.6,250,1200,.05);bed(9.2,12.1,300,1800,.05);bed(23.6,27.6,200,900,.09);bed(26,30.8,120,500,.13);bed(38.3,41,90,300,.13);bed(45.9,48,250,1100,.05);bed(49.9,55.3,300,1500,.035)
# 1 plot on a thread, coins
Kn('creak_1',.05,.22,-.2);Kn('creak_2',1.5,.18,.2);steps([.05,.4,.75],.25,-.4 if A else .4);Kn('handle_coins',.75,.5,-.3 if A else .3);W(2.6,.55,.6,300,2600)
# 2 the snap
fx(Y.riser(.5,220,3000),2.25,.7);H(V+'VSCO 1 Percussion/varWood/slapstick2.wav',2.74,.45,0,'fx');fx(Y.boom(36,2.2,2.2),2.75,.8);fx(Y.slam(.8),2.75,.5);fx(Y.crack(.6),2.8,.55,.3);fx(Y.grit(1.),2.95,.8 if A else .2)
if not A:[Kn('cloth_%d'%(1+i%4),2.8+i*.09,.3,(i%3-1)*.6,1.5) for i in range(6)]
# 3 map
if A:fx(Y.whoosh(1.0,160,900),3.45,.9)
else:Kn('knife_slice',3.55,.4);fx(Y.paper(.55,900,7000,1.),3.55,1.3);[Kn('book_place_%d'%(1+i),4.35+i*.3,.55,(i-1)*.4) for i in range(3)];[fx(Y.tick(1800+i*150),4.95+i*.07,.13) for i in range(8)]
fx(Y.shimmer(1.4,81),4.1,.22)
# 4 law book
W(6.1,.5,.6,200,1500)
Kn('book_open',6.25,.9);pap(6.5,.7,-.2,2);fx(Y.thud(82,.4,12,.7),6.9,.5)
if A:[(Kn('book_place_1',6.95+i*.18,.55),fx(Y.stone(130+30*i),7.0+i*.18,.3)) for i in range(2)]
else:[(pap(6.55+i*.2,.6,(i-1)*.4,1+i,1.2),Kn('book_place_2',6.95+i*.2,.4)) for i in range(3)]
Kn('metal_pot_1',7.2,.14,0,1.3);[bel(7.35+i*.42,.10*(1-i*.25),0,3) for i in range(3)]
# 5 land: stitches, sign
W(8.95,.55,.9,160,1500)
for i in range(16):t=9.55+1.85*i/16;fx(Y.tick(2600+i*60),t,.16,-.6+i*.08)
Kn('book_place_3' if not A else 'chop',9.87,.6,-.3);fx(Y.thud(110,.3,18,.7),9.87,.45,-.3)
# 6 the wall of threads
for i in range(24):t=12.25+i*.045;P('harp',[50,53,55,57,60][i%5]+12*(i//10),t,None,.13,bus='fx')
steps([12.0,12.38,12.76,13.1],.38,-.3);H(V+Pc+'gongHit_p.wav',13.45,.10,0,'fx',1.6);[P('cpizz',m,13.45,None,.5,bus='fx') for m in(38,45)];fx(Y.boom(48,1.2,3.4),13.45,.5);steps([13.85,14.2],.22,-.4);Kn('cloth_belt',13.6,.2)
# 7 Constitution page
W(14.6,.5,.7,140,1200)
if A:fx(Y.paper(1.6,1200,6000,1.),14.85,.55);H(V+'VSCO 1 Percussion/varWood/maraca_shake.wav',15.2,.03,0,'fx')
else:Kn('door_open_1',14.75,.35,0,1.2);pap(14.85,.8,-.4,1,.8);pap(14.95,.7,.4,3,.8);Kn('book_place_2',15.7,.4)
bel(15.6,.13,.2,5);fx(Y.shimmer(1.1,83),15.6,.2)
# 8 the ring dance: anklets on the beat
W(18.15,.4,.6,300,2400)
for i in range(5):
    t=18.35+i*.46;sl(t,.26);sl(t+.23,.13);[Kn('footstep_%d'%((i*2+j)%10),t+j*.03,.24,(j-1)*.5,.85) for j in range(3)]
# 9 canopy
W(20.28,.5,.7,140,1100);fx(Y.flap(.7,11),20.25,.9);Kn('cloth_3',20.3,.6);Kn('cloth_1',20.55,.5,.3);[bel(20.75+i*.11,.09,(i%2)-.5,i) for i in range(7)];steps([21.3,21.62],.16)
# 10 the law stands
if A:fx(Y.whoosh(.5,120,900),22.1,.9);fx(Y.grit(1.),22.65,.8)
else:Kn('knife_slice_2',21.9,.35);pap(22.05,.9,0,2,.7)
fx(Y.stone(90),22.6,.9);fx(Y.boom(34,2.4,2.),22.6,.8);Kn('book_place_1',22.6,.9,0,.6);Kn('cloth_belt_2',22.75,.35);fx(Y.thud(95,.4,12,1.),23.1,.7);Kn('book_place_3',23.1,.45,0,.8)
# 11 the border
if A:fx(Y.whoosh(.9,200,1100),23.35,1.)
else:pap(23.45,.8,0,1,.75);[fx(Y.tick(1500+i*70),23.5+i*.05,.12,(i%5-2)*.3) for i in range(12)]
for i in range(12):fx(Y.tick(2500+i*60),23.9+i*.1,.15,-.6+i*.1)
steps([24.1,24.44,24.78,25.12],.3,.3);bel(24.4,.12,.3,8)
# 12-13 canyon
for q,f in((25.98,100),(27.62,86)):fx(Y.crack(.8),q-.02,.7,-.2);fx(Y.stone(f),q,.8);fx(Y.grit(1.1),q+.05,.7);fx(Y.boom(40,2.,2.4),q,.7);H(V+'Miscellania Raw/Misc 1/brick_scrape.wav',q+.05,.16,.2,'fx',1.)
if not A:pap(25.95,.5,-.5,2,.7);pap(27.6,.5,.5,3,.7)
Kn('creak_3',26.6,.4,0,.9);Kn('creak_2',28.4,.4,0,.8);W(27.75,.5,.9,120,700)
for q in(26.95,28.85):Kn('cloth_belt',q,.4);P('cpizz',45 if q<28 else 43,q,None,.35,bus='fx');bel(q,.05,0,2)
steps([27.0,27.25],.2,-.3);steps([28.65,28.95,29.2],.2,-.3)
# 14 office windows
W(30.8,.5,.6,200,1500)
if not A:[(pap(30.5+i*.16,.6,(i-1)*.4,1+i,1.1),Kn('book_place_1',30.85+i*.16,.4)) for i in range(3)]
[(Kn('metal_click',30.66+i*.13,.22,(i%2)-.5,1.2),fx(Y.tick(2200),30.66+i*.13,.12)) for i in range(5)];steps([30.75,31.08,31.4,31.72],.3,.1);Kn('door_open_2',31.75,.4)
# 15 letter
W(32.1,.6,.7,300,2400);pap(32.0,.8,.2,1);pap(32.35,.6,-.2,3,1.1);fx(Y.whoosh(.35,300,1500),32.68,.6);Kn('book_place_2',33.02,.9,0,.7);fx(Y.thud(78,.45,11,1.),33.02,.9);[bel(33.1+i*.09,.08,.2*i-.2,3+i) for i in range(3)]
# 16 pen
if A:W(34.1,.4,.6)
else:pap(33.95,.7,0,2,.8)
[fx(Y.tick(2500 if i%2 else 2100),33.95+i*.5+.2,.22,.4) for i in range(3)];Kn('metal_click',34.3,.12,.3,1.5);fx(Y.tick(1700),34.8,.3,.2)
# 17 coins on the scale
W(35.5,.35,.5);Kn('metal_pot_2',35.6,.12,0,1.2)
for i in range(28):fx(Y.coin(),35.75+i*.062,.16+.004*i,.35+.1*R.normal())
Kn('handle_coins_2',36.3,.35,.4);Kn('creak_1',36.6,.12);fx(Y.metal([520,1240,2300],.8,6),37.5,.12);bel(37.55,.13,0,6)
# 18 empty hall
W(38.3,.5,.7,140,1000)
for i,q in enumerate([38.35,38.7,39.05,39.35]):steps([q],.42,.4-.1*i);steps([q+.19],.13,-.3);steps([q+.38],.06,.2)
fx(Y.bowl(62,3.2),39.4,.28);Kn('cloth_2',39.95,.3,.3)
# 19 envelope, coins, knot
pap(40.8,.7,.3,3);Kn('book_place_1',41.3,.5);[fx(Y.coin(),q,.5,p) for q,p in((41.42,-.4),(41.6,0),(41.8,.4))]
Kn('cloth_belt_2',41.6,.35);Kn('belt_handle_1',42.0,.4);Kn('cloth_belt',42.36,.6,0,1.3);fx(Y.thud(130,.25,20,.6),42.42,.6);P('cpizz',50,42.42,None,.5,bus='fx')
# 20 register and lens
W(43.0,.4,.6,300,2200)
Kn('book_open' if not A else 'book_flip_1',42.95,.7);pap(43.2,.5,.2,2);[Kn('cloth_%d'%k,q,.22,0,1.3) for k,q in((1,43.5),(2,44.05),(4,44.55))];Kn('metal_click',43.35,.2);bel(45.15,.12,-.2,9);fx(Y.tick(3000),45.15,.25)
# 21 plank
W(46.0,.4,.6,300,2200);fx(Y.flap(.9,12),45.9,1.,.2);Kn('chop',46.85,.6);fx(Y.wood(300,.2),46.85,1.);Kn('book_place_3',46.86,.5);Kn('cloth_belt',46.95,.4);steps([47.1,47.35,47.6],.32,-.2);steps([47.2,47.45,47.7],.26,.2);bel(47.0,.1,0,4)
# 22 wax
if A:W(48.05,.4,.6)
else:Kn('knife_slice',47.8,.35);fx(Y.paper(.5,900,7000,1.),47.8,1.)
for i in range(7):fx(Y.tick(700+i*60,.8),48.36+i*.075,.22,.2)
fx(Y.whoosh(.3,300,1400),48.6,.6);Kn('book_place_1',48.86,1.,.1,.6);fx(Y.thud(70,.55,9,1.),48.86,1.);fx(Y.metal([420,980,1730,2900],.8,7),48.88,.14);bel(48.95,.12,.1,0)
# 23 the whole world
W(49.8,.6,.8,200,2200)
if not A:[(pap(49.45+.15*i,.45,(i%3-1)*.5,1+i%3,1.1),Kn('book_place_%d'%(1+i%3),49.75+.17*i,.3,(i%3-1)*.5)) for i in range(8)]
fx(Y.shimmer(1.3,81),50.0,.24);[bel(50.2+i*.23,.07,(i%3-1)*.5,i) for i in range(6)]
# 24 follow
if A:fx(Y.whoosh(.9,200,1100),51.75,.9)
else:pap(51.85,.8,0,1,.75)
bel(52.4,.14,0,10);Kn('cloth_belt_2',53.0,.35);Kn('cloth_belt',53.6,.35,0,1.2);fx(Y.shimmer(.8,86),52.95,.2);fx(Y.tick(1500,1.2),54.02,.5);Kn('metal_click',54.02,.25,0,1.4);steps([54.2,54.5] if A else [54.3],.1)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
