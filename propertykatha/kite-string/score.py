# python3 score.py film  -> audio/film_mus.wav, audio/film_fx.wav.   The kite's song: three notes that climb and a long glide. It snaps when the string is cut, one thread of it is left in the storm, "No" lifts it again, and it is whole when every kite is in the air.
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM='film';FJ=json.load(open('film.json'));DUR=FJ['dur'];MX=Mix(DUR);R=np.random.default_rng(23);LN=FJ['L'];WD=FJ['wide']
X=lambda i,w,d=0.:FJ['X'][str(i)][w]+d
v=lambda i,u=0.:LN[i][0]+(LN[i][1]-LN[i][0])*u
CU=X(0,'sold',.10);SG=X(0,'sold',.34);RG=X(1,'done',.10);NO=X(2,'no');OW=X(2,'own');YO=X(2,'your');N2=X(2,'not',.10);YR=X(3,'year');NT=X(3,'not',.02);RO=X(4,'buyer',.14);RE=X(4,'got',.35);ON=X(4,'only');MR=X(5,'married');YS=X(5,'yours');BL=X(6,'quiet',.02);SP=X(6,'give',.02);PT=X(7,'part');CS_=X(7,'case');SHR=X(8,'share');NM=X(9,'pk',-.52);HN=X(9,'pk',.06);FO=X(9,'follow',.04)
# 0 the kite flies | 1 cut, storm | 2 No, three shares | 3 Supreme Court | 4 what did he get | 5 the daughter | 6 speak up | 7 the court divides | 8 the whole island | 9 home
b_=[0,CU,NO-.06,LN[3][0]-.3,LN[4][0]-.25,LN[5][0]-.3,LN[6][0]-.35,LN[7][0]-.35,WD[0]+.1,LN[9][0]-.1,DUR]
SEG=[(b_[i],b_[i+1],max(2,round((b_[i+1]-b_[i])/.62))) for i in range(10)]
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
CH=dict(F=(41,[53,57,60,65]),Fadd=(41,[53,57,60,67]),C=(36,[48,55,60,64]),C4=(36,[48,55,60,65]),Bb=(34,[50,53,58,65]),Bbadd=(34,[50,53,60,65]),Dm=(38,[50,57,62,65]),Dm9=(38,[50,57,60,64]),Gm=(43,[50,55,58,62]),Gm7=(43,[50,53,58,62]),Am=(33,[52,57,60,64]),D5=(38,[50,57]),A7=(33,[49,55,57,64]))
def chords(sec):
    ev=[(s,b,c) for s,l in sec.items() for b,c in l];ev.sort();o=[]
    for i,(s,b,c) in enumerate(ev):t=T(s,b);e=T(*ev[i+1][:2]) if i+1<len(ev) else DUR;o.append((t,e,c,s,b))
    return o
def line(n,s,notes,v=.5,rel=.35,att=.03,grace=0,leg=.06):
    for b,m,l in notes:
        m=M(m);t=T(s,b);d=L(s,b,l)
        if grace and R.random()<grace:P(n,m+2,t-.07,.06,v*.6,.05)
        P(n,m,t,d+leg,v*(.9+.2*R.random()),rel,att)
PR_={0:['F','Bbadd'],1:['D5','Dm9','Gm7'],2:['Bb','C','F'],3:['Dm','Bb','Gm','C4'],4:['Gm7','C4'],5:['F','Am','Bb','C'],6:['Dm','Bb','Gm7','C4'],7:['Bb','C4'],8:['F','C','Dm','Bb'],9:['Bb','C4','Fadd','F']}
CS=chords({s:[(SEG[s][2]*i/len(c),x) for i,x in enumerate(c)] for s,c in PR_.items()})
LV={0:.72,1:.36,2:.74,3:.62,4:.54,5:.80,6:.62,7:.70,8:1.,9:.92}
for t,e,c,s,b in CS:
    r,vo=CH[c];g=LV[s];w=(SEG[s][1]-SEG[s][0])/SEG[s][2]
    for q,m in enumerate(vo):P(['cello','vla','vln','vln'][q%4],m,t-.05,e-t+.3,(.19 if s in(2,5,8,9) else .13)*g,.6,.3)
    if s!=1:P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.22*g,.4,.06)
    up=[q+12 for q in vo]+[vo[0]+24];lo=r if r>=36 else r+12;kk=int(round((e-t)/w*3))
    for i in range(kk):        # three light steps to a beat: the line hums in the wind
        x=t+i*w/3
        if s==1 or (s==0 and x>CU-.06) or (s==9 and x>DUR-2.2) or (s==3 and (abs(x-YR)<.35 or abs(x-NT)<.35)) or (s==4 and x<RE and i%3):continue
        if i%3==0:P('cpizz',lo+(7 if i%6 else 0),x,None,(.30 if i%6==0 else .18)*g)
        if s in(0,2,5,8,9):P('harp',up[[0,2,1,3,2,4][i%6]%len(up)],x,None,(.17 if i%3==0 else .11)*g)
        elif i%3!=1:P('vpizz',up[(i*2)%len(up)],x,None,.12*g)
        if s in(6,7) and i%3==0:P('cspic',lo+12,x,.14,.13*g)
TUNE=[('C5',.5),('F5',.5),('A5',1.5),('G5',.5),('F5',.5),('G5',.5),('A5',.5),('D5',1.5),('C5',.5),('Bb4',.5),('C5',1),('F5',2)]      # climb, and glide: ten beats
def tune(n,s,vol,o=0,frm=0,cnt=99,b0=0.,k=1.,end=99):
    b=b0
    for m,l in TUNE[frm:frm+cnt]:
        if b>=min(end,SEG[s][2]-.2):break
        line(n,s,[(b,m[:-1]+str(int(m[-1])+o),min(l*k,SEG[s][2]-b))],vol,.3,.02,.15 if n=='flute' else 0,.04);b+=l*k
fit=lambda s:SEG[s][2]/10.
at_=lambda s,t:(t-SEG[s][0])/(SEG[s][1]-SEG[s][0])*SEG[s][2]
tune('flute',0,.36,0,0,6,0,SEG[0][2]/4.2);tune('vlnF',0,.18,-1,0,6,0,SEG[0][2]/4.2)
[P('flute',m,CU+.10+.20*i,.24,.26-.04*i,.25) for i,m in enumerate((81,77,74,69,65))]                          # the kite falls out of the song
line('celloF',1,[(SEG[1][2]*.30,'D3',1.6),(SEG[1][2]*.56,'C3',1.2),(SEG[1][2]*.76,'Bb2',1.6)],.36);[P('vtrem',m,t,1.5,.06,.4) for t,m in((CU+.9,62),(CU+2.0,65),(X(1,'now'),64),(X(1,'now'),58))];P('flute',74,X(1,'now',.1),1.2,.16,.5,.1)
[P(n,m,NO-.02,1.6,g,.5,.01) for n,m,g in(('celloF',53,.34),('vlnF',69,.32),('vlnF',77,.30),('horn',53,.26))];tune('vlnF',2,.34,0,0,9,1.0,.78);tune('flute',2,.22,0,0,9,1.0,.78)
line('horn',3,[(at_(3,YR),'D4',1.8),(at_(3,X(3,'part')),'Bb3',1.6),(at_(3,X(3,'whole')),'G3',1.4)],.34);line('celloF',3,[(.2,'D3',1.6),(at_(3,X(3,'said')),'F3',1.4),(at_(3,X(3,'one')),'G3',1.2),(at_(3,X(3,'whole')),'C3',1.6)],.34);tune('vlnF',3,.20,-1,2,5,at_(3,X(3,'said')),.9)
line('pianos',4,[(at_(4,X(4,'what')),'Bb4',.5),(at_(4,X(4,'what'))+.5,'A4',.5),(at_(4,RE)+.1,'G4',1.),(at_(4,ON),'C5',.5),(at_(4,ON)+.5,'D5',.5),(at_(4,ON)+1.,'E5',1.)],.26);line('celloF',4,[(.3,'G2',1.6),(at_(4,ON),'C3',1.4)],.28)
tune('flute',5,.24,0,0,5,0,.85);tune('vlnF',5,.38,0,0,12,0,fit(5));tune('celloF',5,.32,-1,0,12,0,fit(5))
line('celloF',6,[(0,'D3',1.6),(SEG[6][2]*.27,'Bb2',1.4),(SEG[6][2]*.52,'G2',1.4),(SEG[6][2]*.77,'C3',1.6)],.32);tune('vlnF',6,.24,-1,2,7,at_(6,X(6,'first')),.72)
tune('vlnF',7,.30,0,0,6,.3,.9);tune('celloF',7,.28,-1,0,6,.3,.9);line('horn',7,[(at_(7,PT),'F4',1.6)],.28)
for n_,g_2,o_ in(('vlnF',.46,0),('flute',.34,0),('celloF',.34,-1)):tune(n_,8,g_2,o_,0,12,0,fit(8))
line('horn',8,[(0,'A3',1.6),(SEG[8][2]/2,'D4',1.6)],.36)
line('celloF',9,[(0,'Bb2',1.5),(SEG[9][2]*.25,'C3',1.5),(SEG[9][2]*.5,'F3',1.5),(SEG[9][2]*.72,'F2',2.4)],.32);line('vlnF',9,[(SEG[9][2]*.12,'D5',1.),(SEG[9][2]*.27,'G5',1.5),(SEG[9][2]*.5,'A5',1.2),(SEG[9][2]*.66,'F5',2.6)],.32)
for i,m in enumerate((77,81,84,89)):P('glock',m,NM+.1+i*.16,None,.13);P('harp',m-12,NM+.1+i*.16,None,.32)
[P('harp',m,HN+.04+.045*i,None,.20) for i,m in enumerate((60,62,65,67,69,72,74,77,79,81,84,86,89))]
P('glock',89,FO+.06,None,.14);P('glock',84,FO+.60,None,.12);[P('harp',m,min(FO+1.3,DUR-1.3)+i*.05,None,.26) for i,m in enumerate((41,48,53,57,60,65,69,72,77))]
G_={0:.30,2:.42,5:.40,7:.44,8:.72}
for s,(a,z_,n) in enumerate(SEG):
    if s not in G_:continue
    for i in range(n*3):        # a light hand drum in threes
        t=T(s,i/3);q=i%6;g=G_[s]
        if t>CU-.05 and s==0:continue
        if q==0:H(Pc+'Tumba-HitN_v3_rr%d_Sum.wav'%(1+i%2),t,g*.32,.15)
        if q==3:H(Pc+'Conga-HitN_v2_rr%d_Sum.wav'%(1+i%2),t,g*.20,-.15)
        if q in(2,4,5):H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.07+.05*R.random()),.3)
tm='Timpani/Timpani'
for t,g in((CU+.02,.40),(NO,.42),(YR,.44),(NT,.48),(WD[0]+.9,.38)):H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',t,g);H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',t,g*.55)
swell(WD[0]+.9,.22);swell(NO,.16);H(Pc+'cymbal-crash1_pp_rr1.wav',WD[0]+1.0,.15);FA=(0,2,4,7,9);gliss(NO-.05,.9,True,.22,FA,53);gliss(MR+.05,.9,True,.18,FA,53);gliss(WD[0]-.1,1.0,True,.22,FA,53)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.5;g_=np.ones(MX.n)
a_,b_2,c_=[int(q*SR) for q in(CU+.02,CU+.14,CU+.9)];sil=np.ones(MX.n);sil[a_:b_2]=np.linspace(1,.18,b_2-a_);sil[b_2:c_]=np.linspace(.18,1,c_-b_2)   # the music is cut with the string
mus=mus*sil[:,None];mus=verb(mus,.18,d=2.1,seed=7)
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
def water(d,dens=55,f=(420,1900),body=.5,hiss=.25,seed=1):      # water made of thousands of small bubbles, each a short note that bends up, over a soft low rush
    q=np.random.default_rng(seed);n=int(d*SR);o=np.zeros(n+SR)
    for _ in range(int(d*dens)):
        t0=q.random()*d;fr=f[0]*(f[1]/f[0])**(q.random()**1.3);L_=.018+.05*q.random();t=Y.tt(L_*3);b=np.sin(2*np.pi*fr*(t+1.6*t*t))*np.exp(-t/L_*1.6)*np.minimum(1,t/.002);i=int(t0*SR);o[i:i+len(b)]+=b*(.15+.85*q.random()**2)
    o=o[:n]/(np.abs(o).max()+1e-9);r=Y.bp(Y.nz(d),240,900);h=Y.bp(Y.nz(d),1500,5200);r/=r.std();h/=h.std();return o*.8+r*.05*body*2*(1+.3*np.sin(2*np.pi*.21*Y.tt(d)))+h*.035*hiss*2
def stream(a,b,g,p=0.,fi=.4,fo=.5,**k):
    d=b-a;e=np.minimum(1,np.minimum(Y.tt(d)/fi,(d-Y.tt(d))/fo)).clip(0);x=water(d,**k)*e;y=water(d,**{**k,'seed':k.get('seed',1)+50})*e;n=min(len(x),len(y));MX.add('fx',np.stack([x[:n]*(1-.5*max(p,0)),y[:n]*(1+.5*min(p,0))],1)*g,a,1.,0.)

def cloth(t,d=1.,g=.3,p=(0,0),r=11):           # a kite's paper and ribbon beating in the wind
    rib(t,d,g*.55,p[0]*.5+p[1]*.5,r);air(t,d,(1500,2600,1700),g*.05,p,(.45,1.3),r*.8,.6)
def snip(t,g=.5,p=0.):Kn('knife_slice',t-.05,g*.5,p,1.25);fx(Y.metal([3100,5200,7400],.16,22),t,g*.28,p);snap(t+.01,g*.55,p)
def gav(t,g=.6,p=0.):Kn('chop',t,g*.9,p,.72);fx(Y.wood(170,.34),t,g*.9,p);fx(Y.thud(74,.6,8,.8),t,g*1.05,p);fx(Y.wood(330,.14),t+.01,g*.35,p)
def bellb(t,g=.3,p=-.3):fx(Y.metal([523,1046,1318,1568,2093,2790],2.6,1.5),t,g,p);fx(Y.metal([262,784],2.8,1.3),t,g*.6,p);fx(Y.tick(2600),t,g*.3,p)
[bird(q,2900+R.random()*900,R.random()*1.6-.8) for q in(.35,1.55,NO+.5,X(2,'bhai'),v(4,.5),v(5,.15),v(5,.95),WD[0]+1.6,WD[1]+.6,DUR-1.5)]
JOURNEY=[ # one sound for every move of the camera, chosen from what the kite is doing
 (LN[0][1]-.15,lambda t:(cloth(t,1.3,.34,(-.1,.8),15),air(t+.1,1.3,(900,500,260),.050,(.2,.6),(.35,1.6),0,.6))),                     # cut loose: it tumbles away
 (LN[1][1]-.10,lambda t:(air(t,1.6,(260,520,1100,1700),.066,(-.5,.4),(.62,1.5),3),cloth(t+.55,.9,.30,(-.2,.2),13))),                # a gust tears it out of the tree
 (LN[2][1]-.10,lambda t:(cloth(t+.05,1.2,.20,(-.4,.4),9),air(t,1.3,(2200,3100,2300),.018,(-.4,.4),(.5,1.4)))),                       # ribbons, high and light
 (NT+.42,lambda t:(air(t,1.2,(190,320,230),.044,(.3,-.3),(.5,1.7)),leaves(t+.2,1.0,.028,-.1))),                                     # low air between the pillars
 (LN[4][1]-.10,lambda t:(air(t,1.5,(420,620,420),.026,(.4,-.3),(.55,1.6)),fx(Y.bowl(65,3.),t+.35,.10,-.1))),                         # evening, one long bowl
 (LN[5][1]-.10,lambda t:(cloth(t,1.0,.16,(-.3,.3),8),tread([t+.1+.2*i for i in range(6)],.12,(-.2,.3)))),                           # her steps
 (LN[6][1]-.02,lambda t:(pap(t+.05,.30,-.2,3),pap(t+.35,.22,.2,1,1.1),air(t,1.0,(1500,2400,1600),.022,(-.3,.4),(.6,1.4)))),          # papers go with her
 (WD[0]-.30,lambda t:(air(t,2.4,(180,420,900,1600),.078,(-.2,.2),(.55,1.5),3),cloth(t+.8,1.4,.22,(-.5,.5),10))),                    # up, with every kite
 (WD[1]-1.0,lambda t:(air(t,1.5,(1500,800,300),.040,(.4,-.1),(.45,1.5),2),cloth(t+.5,1.0,.18,(.3,.2),9)))]                           # down the string, home
json.dump([float(t) for t,_ in JOURNEY],open('audio/journey.json','w'))
for t_,f_ in JOURNEY:f_(t_)
# 1 open air, the reel ticks, the shears open and close; the sign lands
bed(0,CU+.2,350,1500,.006);cloth(.1,2.3,.13,(.2,.3),7);[fx(Y.tick(1900+120*(i%3),.5),.15+i*.105,.05,-.35) for i in range(22)];fx(Y.metal([2100,3900],.25,14),1.55,.10,-.1);snip(CU-.02,.75,-.1);fx(Y.shimmer(.5,76,False),CU+.03,.10,-.2)
Kn('chop',SG,.40,.4);fx(Y.thud(84,.4,12,.7),SG,.44,.4);fx(Y.grit(.5),SG+.05,.14,.4)
# 2 the storm, and the seal of the registry
rn=lambda a,b,g:bed(a,b,1400,6800,g);rn(LN[1][0]-.3,NO-.05,.020);bed(LN[1][0]-.2,NO+.1,120,420,.022,-.2);[fx(Y.tick(700+900*R.random(),.5),LN[1][0]+R.random()*3.2,.05*R.random(),R.random()*1.6-.8) for _ in range(60)]
def rumble(t,d,g):x=Y.lp(Y.nz(d),110);x/=np.abs(x).max();fx(x*np.minimum(1,Y.tt(d)/.12)*np.exp(-Y.tt(d)*1.5)*(1+.4*np.sin(2*np.pi*3.1*Y.tt(d))),t,g)
rumble(LN[1][0]+.05,2.2,.30);rumble(X(1,'over',.42),1.8,.26);Kn('book_place_3',RG,.66,-.3);fx(Y.thud(88,.4,11,.9),RG,.62,-.25);crk(X(1,'now',.2),.14,.2,.8);crk(X(1,'over',.1),.12,.25,1.1)
# 3 No: the sun; his block slides out; hers will not move
fx(Y.shimmer(.8,77),NO+.02,.15,0);[pop_(X(2,'bhai',.05),.26,-.4,420)];fx(Y.grit(1.0),OW,.24,-.4);air(OW,1.0,(150,240,170),.060,(-.4,-.4),(.4,1.2),0,.8);fx(Y.thud(76,.4,10,.8),X(2,'can',.25),.36,-.4)
[crk(YO-.02+.24*i,.17,-.1,.8+.12*i) for i in range(3)];fx(Y.thud(64,.45,9,.7),N2,.42,0);slabT(N2+.02,.24,0);fx(Y.shimmer(.5,72),YO+.1,.08,.1)
# 4 two strokes of the hammer; he lifts one edge and it falls back
gav(YR,.70);gav(NT,.78);pop_(X(3,'part',.06),.24,.1,392);tread([X(3,'said')+.22*i for i in range(9)],.09,(-.7,-.3),False);crk(X(3,'sharer',.1),.20,-.2,.75);crk(X(3,'whole',.05),.18,-.1,.95);fx(Y.grit(.8),X(3,'sharer',.15),.12,-.2);fx(Y.thud(58,.6,8,.9),NT-.01,.50,-.1);fx(Y.grit(.5),NT+.05,.16)
# 5 the land unrolls, stops with a knock; two more fields, three signs
cloth(RO,RE-RO+.1,.20,(0,0),18);air(RO,RE-RO+.1,(240,420,300),.050,(0,0),(.6,1.1),12,.7);fx(Y.thud(86,.35,12,.8),RE,.40);fx(Y.wood(240,.2),RE,.20)
[(leaves(ON+.05+.2*i,.8,.030,.2-.4*i),pop_(ON+.18+.25*i,.20,.35-.7*i,440+50*i)) for i in range(2)];pop_(X(4,'his',-.05),.28,-.3,392)
# 6 the river; her anklet; the string lights from one hand to the other
stream(LN[5][0]-.5,LN[6][0]+.5,.085,0,.7,.8,dens=42,f=(380,1500),hiss=.12);[payal(t,.07,p) for t,p in((X(5,'girl',.1),-.4),(MR+.1,.4),(MR+.5,.4))];fx(Y.shimmer(.9,77),MR+.1,.10,.2);fx(Y.shimmer(1.0,84),YS+.05,.14,0);pop_(YS+.08,.22,-.5,440)
# 7 the bell; the paper laid on the other paper; the seal
bellb(BL,.24);bellb(BL+.44,.15);bellb(BL+.88,.08);crk(BL-.16,.10,-.3,1.3);pap(X(6,'first',.2),.24,0,2);pap(X(6,'written',.05),.34,.2,1);fx(Y.thud(120,.2,20,.5),X(6,'objection',.14),.22,.3);Kn('book_place_3',SP,.62,.3);fx(Y.thud(92,.35,12,.9),SP,.55,.25)
# 8 the string draws two lines; four stones
air(PT-.25,.9,(700,1700,2600),.046,(-.6,.6),(.55,1.5),4);[fx(Y.metal([880*(1+.5*i),1760*(1+.5*i)],.7,6),PT+.02+.13*i,.12,-.2+.4*i) for i in range(2)];fx(Y.grit(.8),PT+.15,.18);[slabT(CS_+.06+.09*i,.22,(-.3,.3)[i%2]) for i in range(4)]
# 9 the kites go up one by one, more at Share; home; the name; the gold string runs round the button
[cloth(WD[0]+.5+.16*i,.5,.11,((-.7,.5,-.2,.7,0,-.5,.3)[i%7],)*2,12+i%3) for i in range(7)];[(pop_(SHR+i*.08,.22,-.5+.16*i,430+45*i),cloth(SHR+.04+i*.08,.5,.10,(-.5+.16*i,)*2,13)) for i in range(7)]
bed(WD[1]+.3,DUR-.2,350,1400,.004);pop_(NM+.15,.36,0,470);[fx(Y.tick(1500+60*i,.6),NM+.14+i*.028,.10,-.4+.065*i) for i in range(13)]
fx(Y.shimmer(.9,84),HN+.02,.18,-.1);pop_(FO+.02,.48,0,520);[fx(Y.tick(1000+22*i,.5),FO-.08+.030*i,.07,.4*np.sin(i/24*6.28)) for i in range(24)];fx(Y.shimmer(1.0,86),FO+.1,.18,.1);cloth(FO+.7,1.0,.10,(.3,.3),7)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
