# python3 score.py film  -> audio/film_mus.wav, audio/film_fx.wav.   The water's tune: a harp and flute that run down like water, stop dead when the gate falls, search upstream, and come home full when every field is green.
import sys,os,glob,json,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from band import *;import foley as Y
FM='film';FJ=json.load(open('film.json'));DUR=FJ['dur'];MX=Mix(DUR);R=np.random.default_rng(11)
LN=json.load(open('film.json'))['L'];WD=json.load(open('film.json'))['wide'];AN=json.load(open('film.json')).get('A',{})
def v(i,u=0.):
    s,e=LN[i];A=AN.get(str(i))
    if not A:return s+(e-s)*u
    if u<=A[0][0]:return A[0][1]+(u-A[0][0])*(e-s)
    if u>=A[-1][0]:return A[-1][1]+(u-A[-1][0])*(e-s)
    return float(np.interp(u,[a for a,_ in A],[b for _,b in A]))

HIT=v(0,.90);RB=v(6,.80);ST=v(5,.80);NM=LN[10][0]+FJ['nm'];HN=v(10,FJ['hn']);FO=v(10,FJ['fo']);SHR=v(9,.80);LA=v(7,.50);LB=v(7,1.)+.15
# 0 before the gate falls | 1 emptiness | 2 the question | 3 his own well | 4 the ancestors | 5 the deed, the court | 6 Supreme Court | 7 the lamps | 8 the chest | 9 the whole island | 10 home
b_=[0,HIT,LN[2][0]-.35,LN[3][0]-.3,LN[4][0]-.3,LN[5][0]-.3,LN[6][0]-.35,LN[7][0]-.35,LN[8][0]-.35,WD[0]+.1,LN[10][0]-.1,DUR]
SEG=[(b_[i],b_[i+1],max(2,round((b_[i+1]-b_[i])/(.66 if i in(5,7) else .78)))) for i in range(11)]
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
CH.update(Cadd9=(36,[55,60,62,64]),Am9=(33,[52,59,60,64]),G4=(43,[50,55,60,62]),Em=(40,[52,55,59,64]),A5=(33,[52,57]),Dm7=(38,[50,57,60,65]))
PR_={0:['Am9','F'],1:['A5','Am9'],2:['Dm7','Am9','E'],3:['C','F','G','C'],4:['F','G','C','Am','F','G'],5:['Am','Dm','E'],6:['F','C','Dm','Am'],7:['Am','Em','F','E'],8:['F','C','G','Am'],9:['F','G','C','Am'],10:['F','G','Cadd9','C']}
CS=chords({s:[(SEG[s][2]*i/len(c),x) for i,x in enumerate(c)] for s,c in PR_.items()})
LV={0:.62,1:.40,2:.52,3:.66,4:.84,5:.60,6:.70,7:.52,8:.68,9:1.,10:.95}
for t,e,c,s,b in CS:
    r,vo=CH[c];g=LV[s];w=(SEG[s][1]-SEG[s][0])/SEG[s][2]
    for q,m in enumerate(vo):P(['cello','vla','vln','vln'][q%4],m,t-.05,e-t+.3,(.17 if s in(4,6,9,10) else .11)*g,.6,.25)
    if s not in(1,):P('bass',r if r>=33 else r+12,t-.03,e-t+.1,.25*g,.4,.06)
    kk=int(round((e-t)/w*2));up=[q+12 for q in vo]+[vo[0]+24]
    for i in range(kk):
        x=t+i*w/2
        if s in(1,7) or (s==0 and x>HIT-.45) or (s==10 and x>DUR-2.2) or (s==6 and abs(x-RB)<.5):continue   # silence after the gate; only lamps and low strings in the dark
        if s==5:P('cspic',r+12 if r<40 else r,x,.14,(.17 if i%4==0 else .10)*g*1.5);continue
        if s==2:
            if i%2==0:P('cpizz',(r if r>=36 else r+12)+(7 if i%4 else 0),x,None,.26*g)
            if i%4==3:P('pianos',up[i%len(up)],x,None,.15*g)
            continue
        if i%8==0:P('cpizz',r if r>=36 else r+12,x,None,.34*g)
        elif i%8==5:P('cpizz',(r if r>=36 else r+12)+7,x,None,.18*g)
        o_=sorted(up,reverse=True);P('harp' if s!=8 else 'pianos',o_[i%len(o_)],x,None,.17*g)          # broken chords run down, as water does
        if i%2 and s in(3,9):P('mar',up[(i*3)%len(up)],x,None,.10*g)
TUNE=[('E5',1),('D5',.5),('C5',.5),('D5',1),('G5',1.5),('E5',.5),('D5',1),('C5',2)]      # the water
def tune(n,s,vol,o=0,frm=0,cnt=99,b0=0.,k=1.,end=99):
    b=b0
    for m,l in TUNE[frm:frm+cnt]:
        if b>=min(end,SEG[s][2]-.2):break
        line(n,s,[(b,m[:-1]+str(int(m[-1])+o),min(l*k,SEG[s][2]-b))],vol,.3,.02,.2 if n=='flute' else 0,.04);b+=l*k
tune('flute',0,.34,0,0,4);line('celloF',1,[(SEG[1][2]*.30,'E3',1.2),(SEG[1][2]*.58,'D3',.8),(SEG[1][2]*.78,'C3',1.4)],.36)
tune('flute',2,.24,0,0,3,1,1.3);line('celloF',2,[(SEG[2][2]*.62,'B2',1),(SEG[2][2]*.8,'E3',1.3)],.32)
tune('flute',3,.34,0,0,8,0,SEG[3][2]/8.);tune('vlnF',4,.34,0,0,8,0,SEG[4][2]/8.);tune('celloF',4,.34,-2,0,8,0,SEG[4][2]/8.);line('horn',4,[(SEG[4][2]*.62,'G3',1.6),(SEG[4][2]*.82,'C4',1.6)],.32)
line('celloF',5,[(.5,'A2',2),(SEG[5][2]*.4,'D3',1.6),(SEG[5][2]*.75,'E3',2)],.32);[P('vtrem',m,v(5,.44)+q*.9,1.0,.05+.01*q,.35) for q in range(3) for m in((57,60),(57,62),(56,62))[q]]
line('horn',6,[(.3,'C4',2),(SEG[6][2]*.3,'E4',1.6)],.34);tune('flute',6,.30,0,3,5,SEG[6][2]*.42,1.05);tune('celloF',6,.28,-2,0,4,0,1.3)
[P('vtrem',m,v(7,.0)+q*(v(7,1)-v(7,0))/4,1.2,.05+.012*q,.35) for q in range(4) for m in((57,64),(55,64),(57,65),(56,64))[q]];line('celloF',7,[(0,'A2',2.2),(SEG[7][2]*.5,'F2',1.6),(SEG[7][2]*.76,'E2',2)],.36)
tune('flute',8,.32,0,0,8,1,SEG[8][2]/9.);line('celloF',8,[(SEG[8][2]*.5,'G3',2),(SEG[8][2]*.8,'A3',1.6)],.32)
for n_,g_2,o_ in(('vlnF',.44,0),('flute',.32,0),('celloF',.34,-2)):tune(n_,9,g_2,o_,0,8,0,SEG[9][2]/8.)
line('horn',9,[(0,'F3',2),(SEG[9][2]/2,'G3',2)],.38)
line('celloF',10,[(0,'F3',1.6),(SEG[10][2]*.25,'G3',1.6),(SEG[10][2]*.5,'E3',1.6),(SEG[10][2]*.72,'C3',2.4)],.34);line('vlnF',10,[(SEG[10][2]*.25,'D5',1.6),(SEG[10][2]*.5,'G5',1.6),(SEG[10][2]*.72,'E5',2.4)],.34)
for i,m in enumerate((76,79,84,88)):P('glock',m,NM+.1+i*.16,None,.15);P('harp',m-12,NM+.1+i*.16,None,.36)
[P('harp',m,HN+.04+.045*i,None,.20) for i,m in enumerate((64,67,69,72,74,76,79,81,84,86,88,91,93))]
P('glock',88,FO+.06,None,.18);P('glock',84,FO+.64,None,.14);[P('harp',m,min(FO+1.5,DUR-1.5)+i*.05,None,.28) for i,m in enumerate((36,43,48,52,55,60,64,67,72,76))]
G_={3:.45,4:.55,9:.70}
for s,(a,z_,n) in enumerate(SEG):
    if s not in G_:continue
    for i in range(n*2):
        t=T(s,i/2);q=i%16;g=G_[s]
        if q in(0,6,10):H(Pc+'Tumba-HitN_v%d_rr%d_Sum.wav'%(3 if q==0 else 2,1+i%2),t,g*(.38 if q==0 else .26),.15)
        if q in(4,12,14):H(Pc+'Conga-HitN_v%d_rr%d_Sum.wav'%(2 if q==12 else 1,1+i%2),t,g*.22,-.15)
        if q in(2,3,7,8,11,15):H(Pc+'Quinto-Tap1_v1_rr%d_Sum.wav'%(1+i%2),t+R.normal()*.004,g*(.08+.06*R.random()),.3)
tm='Timpani/Timpani'
for t,g in((HIT,.55),(ST,.30),(v(7,.12),.40),(WD[0]+.9,.38)):H(Pc+'BDrumNewhit_v7_rr1_Sum.wav',t,g);H(Pc+tm+'2_Hit_v4_rr1_Sum.wav',t,g*.6)
swell(WD[0]+.9,.22);H(Pc+'cymbal-crash1_pp_rr1.wav',WD[0]+1.0,.16);FA=(0,2,4,7,9);gliss(v(4,.0)-.3,1.5,False,.26,FA,60);gliss(v(4,.58),.9,False,.22,FA,60);gliss(RB,.9,False,.24,FA,60);gliss(WD[0]-.1,1.0,True,.22,FA,60)
mus=MX.b['mus'];mus=F(mus,38,'high');mus=mus+F(mus,2600,'high',1)*.5;g_=np.ones(MX.n)
for h_,lo,ln_ in((HIT,.10,1.0),):
    a_,b_2,c_=[int(q*SR) for q in(h_+.3,h_+.55,h_+.55+ln_)];g_[a_:b_2]*=np.linspace(1,lo,b_2-a_);g_[b_2:c_]*=np.linspace(lo,1,c_-b_2)
mus=mus*g_[:,None];mus=verb(mus,.18,d=2.1,seed=3)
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
def water(d,dens=55,f=(420,1900),body=.5,hiss=.25,seed=1):      # water made of thousands of small bubbles, each a short note that bends up, over a soft low rush
    q=np.random.default_rng(seed);n=int(d*SR);o=np.zeros(n+SR)
    for _ in range(int(d*dens)):
        t0=q.random()*d;fr=f[0]*(f[1]/f[0])**(q.random()**1.3);L_=.018+.05*q.random();t=Y.tt(L_*3);b=np.sin(2*np.pi*fr*(t+1.6*t*t))*np.exp(-t/L_*1.6)*np.minimum(1,t/.002);i=int(t0*SR);o[i:i+len(b)]+=b*(.15+.85*q.random()**2)
    o=o[:n]/(np.abs(o).max()+1e-9);r=Y.bp(Y.nz(d),240,900);h=Y.bp(Y.nz(d),1500,5200);r/=r.std();h/=h.std();return o*.8+r*.05*body*2*(1+.3*np.sin(2*np.pi*.21*Y.tt(d)))+h*.035*hiss*2
def stream(a,b,g,p=0.,fi=.4,fo=.5,**k):
    d=b-a;e=np.minimum(1,np.minimum(Y.tt(d)/fi,(d-Y.tt(d))/fo)).clip(0);x=water(d,**k)*e;y=water(d,**{**k,'seed':k.get('seed',1)+50})*e;n=min(len(x),len(y));MX.add('fx',np.stack([x[:n]*(1-.5*max(p,0)),y[:n]*(1+.5*min(p,0))],1)*g,a,1.,0.)
[bird(q,2900+R.random()*900,R.random()*1.6-.8) for q in(.5,v(3,.3),v(3,.8),v(4,.4),v(8,.5),v(8,.9),WD[0]+1.6,WD[1]+.5,v(10,.3))]
# water is the story: it pours, stops dead, trickles, is followed upstream, comes down the steps, is dammed, and runs free for everyone at the end
stream(0,HIT+.05,.34,0,.05,.05,dens=150,f=(300,2400),body=1.,hiss=.7,seed=1);stream(HIT-.05,LN[1][1]-.3,.05,-.6,.1,.5,dens=14,f=(300,700),body=.2,hiss=0,seed=2);[fx(Y.wood(900+260*R.random(),.05),q,.12,.2) for q in(v(1,.15),v(1,.55),v(1,.97))]
stream(LN[2][0]-.1,LN[3][0]+.1,.20,.1,.7,.6,dens=60,f=(380,1500),body=.6,hiss=.2,seed=3);stream(v(3,.50),LN[4][0]-.1,.26,.1,.12,.5,dens=120,f=(420,2400),body=.6,hiss=.4,seed=4)
stream(v(4,0)-.2,v(4,1.)+.1,.24,0,.8,.5,dens=150,f=(280,2000),body=1.1,hiss=.55,seed=5);stream(LN[5][0]+.6,v(5,.42),.16,-.2,.5,.12,dens=70,seed=6);stream(LN[7][0]-.2,LN[8][0],.05,.2,.6,.5,dens=22,f=(300,900),body=.6,hiss=0,seed=8)
stream(WD[0]+.3,WD[1]+.1,.20,0,1.,.6,dens=160,f=(500,2600),body=.7,hiss=.4,seed=9);stream(WD[1]-.2,DUR,.22,0,.6,.9,dens=110,f=(320,2200),body=.8,hiss=.45,seed=10)
JOURNEY=[ # one sound for every move of the camera, chosen from what passes it
 (v(1,.02),lambda t:air(t,1.6,(420,260,170),.040,(-.3,.4),(.35,1.5),3)),                                        # dry wind over cracked earth
 (v(1,1.0),lambda t:(steps([t+.15+.30*i for i in range(6)],.15,-.1),air(t+.1,1.3,(3000,4300,3200),.024,(-.4,.4),(.5,1.3),7,.5))),   # she walks away along the bank
 (v(2,1.0),lambda t:(crk(t+.1,.26,.2,1.15),crk(t+.5,.20,.1,1.3))),                                               # the rope wheel of the well
 (v(3,1.0),lambda t:(air(t,1.2,(240,420,760),.046,(.3,-.3),(.7,1.5)),bel(t+.5,.06,-.2,1))),                      # a deep breath towards the old steps
 (v(4,1.0),lambda t:(pap(t+.15,.34,.2,3),pap(t+.55,.22,-.2,1,1.1),air(t,.9,(2200,3400),.018,(-.3,.4),(.6,1.4)))),                         # a page
 (v(5,1.0),lambda t:(air(t,1.3,(420,700,500),.030,(-.4,.3),(.5,1.5)),fx(Y.bowl(62,3.),t+.35,.13,.1))),           # the long bell of the high court
 (v(6,1.0),lambda t:(fx(Y.lp(Y.nz(1.5),160)*Y.hann(1.5,1.2),t,.34,0),air(t,1.5,(230,170,130),.040,(.3,-.3),(.5,2.0)))),   # night comes, the stone wheel
 (v(7,1.0)+.1,lambda t:(air(t,1.2,(3000,4000,3200),.022,(.4,-.4),(.5,1.3),9,.5),[bel(t+.2+.22*i,.05,.3-.2*i,i) for i in range(3)])),   # leaves and small bells, morning
 (WD[0]-.35,lambda t:air(t,2.3,(180,420,900,1600),.080,(-.2,.2),(.55,1.5),3)),                                   # up to the whole island
 (WD[1]-1.1,lambda t:air(t,1.5,(1300,700,300),.034,(.3,-.1),(.4,1.4),6))]                                       # and down home
json.dump([float(t) for t,_ in JOURNEY],open('audio/journey.json','w'))
for t_,f_ in JOURNEY:f_(t_)
# 1 the gates
crk(.15,.26,-.3,.8);crk(.75,.22,-.2,.95);crk(HIT-.75,.34,.3,1.1);Kn('chop',HIT,.62,.15);fx(Y.slam(1.),HIT,.42);fx(Y.thud(66,.6,8,.8),HIT,.60);fx(Y.wood(170,.3),HIT,.5,.2);fx(Y.grit(.9),HIT+.1,.25,.2)
fx(Y.crack(.5)*.5,HIT+.9,.22,.3);fx(Y.crack(.4)*.5,HIT+1.5,.16,.1);pop_(HIT+.18,.18,.3,260);steps([HIT+.7+.28*i for i in range(4)],.16,-.3)
# 2 the fork: two signs swing round, then the question
for u in(.53,.65):rib(v(2,u),.4,.14,-.3 if u<.6 else .3,9);Kn('metal_latch',v(2,u)+.22,.12,-.3 if u<.6 else .3)
pop_(v(2,.80),.40,0,520);steps([v(2,.05)+.3*i for i in range(int((v(2,.5)-v(2,.05))/.3))],.15,-.3)
# 3 the well
[crk(v(3,.10)+i*.42,.16,.1,1.1+.1*(i%2)) for i in range(int((v(3,.44)-v(3,.10))/.42))];[coin(v(3,.16)+.02+i*.06,.13+.04*R.random(),.45) for i in range(14)];pop_(v(3,.22),.28,0,430)
for u in(.50,.64,.78):crk(v(3,u),.13,0,1.4)
# 4 the steps: three names, the sign, two mouths open at once, the equal sign
for i,u in enumerate((.02,.12,.22)):fx(Y.stone(170-22*i),v(4,u)+.2,.26,(-.3,.3,-.3)[i])
pop_(v(4,.32),.24,0,360);[pop_(v(4,.60),.24,p,480) for p in(-.5,.5)];pop_(v(4,.92),.36,0,560);steps([v(4,.30)+.3*i for i in range(5)],.12,.5)
# 5 the deed comes up through the water and shuts it; the stamp
fx(Y.stone(95),v(5,.18),.20);crk(v(5,.20),.24,0,.75);fx(Y.grit(1.2),v(5,.18),.22);fx(Y.thud(80,.4,12,.5),v(5,.43),.45);steps([v(5,.45)+.3*i for i in range(4)],.15,-.4);steps([v(5,.47)+.3*i for i in range(4)],.15,.4);pap(v(5,.60),.34,.3,2)
Kn('book_place_3',ST,.8);fx(Y.thud(88,.4,12,.9),ST,.75)
# 6 the slab lands; the cord comes loose
fx(Y.stone(90),v(6,.06),.5);fx(Y.thud(58,.6,7,.7),v(6,.06),.5);rib(v(6,.25),1.1,.20,-.1,7);pop_(v(6,.45),.24,0,520);pop_(v(6,.50),.20,0,400);rib(RB,1.0,.42,.1,8);air(RB,.9,(1600,2600,1200),.030,(0,.6),(.4,1.4));pop_(RB+.12,.34,.2,300)
# 7 twelve lamps, twelve soft breaths; a low drum that slows
fx(Y.crickets(v(7,1)-v(7,0)+.6),v(7,0)-.2,.20);[(lamp(LA+(LB-LA)*i/12.,.13 if i<8 else .07,.6*np.sin(i/12*6.28)),fx(Y.tick(1100-30*i,.5),LA+(LB-LA)*i/12.,.10 if i<8 else .05,.6*np.sin(i/12*6.28))) for i in range(12)];[fx(Y.thud(52,.7,6,.3),v(7,u),.34) for u in(.12,.36,.62)]
# 8 the chest
Kn('metal_latch',v(8,.12),.34,0);crk(v(8,.15),.42,0,.8);crk(v(8,.21),.26,.1,1.);pap(v(8,.27),.42,-.2,1,.9);pap(v(8,.38),.36,.3,2);steps([v(8,.0)+.28*i for i in range(4)],.14,.4);fx(Y.shimmer(.9,79),v(8,.80),.16,.1);pop_(v(8,.66),.18,.2,620)
# 9-10 the island, share, the name, follow
[(pop_(SHR+i*.10,.26,-.45+.15*i,430+45*i),pap(SHR+.05+i*.10,.16,-.45+.15*i,1+i%3,1.3)) for i in range(7)];pop_(NM+.15,.40,0,470);[fx(Y.tick(1500+60*i,.6),NM+.14+i*.028,.10,-.4+.065*i) for i in range(13)]
fx(Y.shimmer(.9,84),HN+.02,.22,-.1);pop_(FO+.02,.55,0,520);rib(FO-.1,.75,.22,0,11);fx(Y.shimmer(1.0,88),FO+.1,.24,.1);bel(FO+.06,.15,0,3)
f=verb(F(MX.b['fx'],35,'high'),.10,d=1.3,seed=5)
fade=np.ones(MX.n);k=int(.45*SR);fade[-k:]=np.cos(np.linspace(0,np.pi/2,k))**1.2
for n,x in(('mus',mus),('fx',f)):x=x*fade[:,None];wavfile.write(f'audio/{FM}_{n}.wav',SR,x.astype(np.float32));print(FM,n,'peak',np.abs(x).max().round(2),'rms',np.sqrt((x**2).mean()).round(4))
