# The Four Keys: builds and animates the whole film, saves assets/film.blend.   python3 film.py
import bpy,sys,os,math,json,random,time
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
bpy.ops.wm.read_factory_settings(use_empty=True)
import numpy as np
from kit import *;import kit,world as W,grainfx as G;from actor import *;import actor
FJ=json.load(open(H+'/film.json'));DUR=FJ['dur'];NF=int(round(DUR*FPS));sc=bpy.context.scene;sc.render.fps=FPS;sc.frame_start=1;sc.frame_end=NF;T0=time.time();MD=A+'/made/'
PLE={k:empty('P_'+k,None,W.pol(W.R0,i*W.STEP),i*W.STEP) for k,i in W.PL.items()};TH={k:i*W.STEP for k,i in W.PL.items()}
def pw(k,x,y,z=None,fl=0):
    a=TH[k];p=W.pol(W.R0,a);X=p.x+x*math.cos(a)-y*math.sin(a);Y=p.y+x*math.sin(a)+y*math.cos(a);return V((X,Y,(float(W.hgt(X,Y)) if not fl else .08) if z is None else z))
def K(o,p,t,v,ip='BEZIER',idx=-1):
    if idx>=0:getattr(o,p)[idx]=v
    else:setattr(o,p,v)
    o.keyframe_insert(p,index=idx,frame=fr(t));ad=o.id_data if hasattr(o,'id_data') and o.id_data is not None else o
    if ip!='BEZIER':
        for f in fcs(ad):
            if f.data_path.endswith(p) and (idx<0 or f.array_index==idx):
                for q in f.keyframe_points:
                    if abs(q.co.x-fr(t))<.01:q.interpolation=ip
def show(o,a,b=999):
    for q in [o]+list(o.children_recursive):
        q.hide_render=a>0;K(q,'hide_render',0,a>0,'CONSTANT')
        if a>0:K(q,'hide_render',a,False,'CONSTANT')
        if b<DUR:K(q,'hide_render',b,True,'CONSTANT')
# ================= people
A_={n:Actor(n,i+3) for i,n in enumerate(('elder','sister','brother','seller','buyer','clerk','lawyer'))};el,si,br,se,bu,ck,lw=A_.values()
def at(a,t,k,x,y,rz=0,fl=0):a.at(t,pw(k,x,y,None,fl),TH[k]+rz)
def lk(n,yaw,pitch=0,base='stand'):
    f=lambda s:(POSES[base](s),look(s,yaw,pitch));f.__name__=f'{base}_{n}_{yaw}_{pitch}';return f
def tw(a,n,k,sd,w,pole,fwd,palm,cu,th,lk_=(0,0,0),lean=0,pin=0):
    "reach a point of a place with one hand, whatever the person's stance"
    def f(s):
        look(s,*lk_)
        if lean:B.turn(s.r,'spine04',Q((1,0,0),R_(lean)));B.turn(s.r,'spine02',Q((1,0,0),R_(lean*.6)))
        m=(M.Translation(f.base)@Euler((0,0,f.rz)).to_matrix().to_4x4()).inverted();g=m@V(w);q=s.r.pose.bones;sv={b:q[b].matrix_basis.copy() for b in s.bones};tg=g.copy()
        for it in range(5 if pin else 1):                  # with pin: the fingertips themselves land on the point
            for b in s.bones:q[b].matrix_basis=sv[b]
            bpy.context.view_layer.update();B.ik(s.r,sd,tg,pole);B.hand(s.r,sd,fwd,palm);B.curl(s.r,sd,cu,th);bpy.context.view_layer.update()
            if pin:c_=q['finger2-3.'+sd].tail if pin==3 else (q['finger1-3.'+sd].tail+q['finger3-2.'+sd].tail+q['finger2-2.'+sd].tail)/3 if pin==2 else (q['finger1-3.'+sd].tail+q['finger2-3.'+sd].tail)/2;tg+=(g-c_)
    f.__name__='tw_'+n;return f
def base(f,k,x,y,rz=0,fl=0):f.base=pw(k,x,y,None,fl);f.rz=TH[k]+rz;return f
# ---- 0-9 the gate
GX=dict(el=-1.05,si=-.64,br=-.24,se=.52,bu=1.27);GY=-.35  # the owners stand with their backs to us, facing their own gate
at(el,0,'gate',GX['el'],GY+.10,PI-.10);at(si,0,'gate',GX['si'],GY-.14,PI-.04);at(br,0,'gate',GX['br'],GY+.12,PI+.05);at(se,0,'gate',GX['se'],GY,PI-.62);at(bu,0,'gate',GX['bu'],GY+.06,-PI+.80)
lg=lambda n,yaw,b='keymid':lk(n,yaw,4,b)
for a,d,y in((el,.0,-34),(si,.05,-30),(br,.1,-26)):
    a.seq((0,'keyhi' if a is el else 'keylow'),(.05+d*8.4,'keyhi' if a is el else 'keylow'),(.42+d*8.4,'keyhi'),(1.7+d*4,'keyhi'),(2.4+d*3,'keymid'),(2.75+d,'keymid'),(3.45+d,lg('hv',y)),(4.15+d,lg('hv',y)),(4.75+d,'keylow'),(9.2,'keylow'))
HO=pw('gate',.90,-.50,1.17)                             # where the key changes hands
gv=base(tw(se,'give','gate','R',HO+V((-.075,.0,.03)),(-.8,.3,-1),(-.20,-.95,-.10),(.25,-.25,-.92),PIN[0],PIN[1],(-10,20,3)),'gate',GX['se'],GY,PI-.62)
rc=base(tw(bu,'recv','gate','R',HO+V((.085,.03,-.065)),(-.5,.3,-1),(.12,-.97,.10),(.1,.05,1),(12,16,20,24),(4,6),(6,20,2)),'gate',GX['bu'],GY+.06,-PI+.80)
se.seq((0,'keylow'),(1.31,'keylow'),(1.68,'keyhi'),(2.15,'keyhi'),(3.2,gv),(3.95,gv),(4.7,lk('s',8,4)),(9.2,lk('s',8,4)));bu.seq((0,lk('b',4,2,'join')),(2.3,lk('b',4,2,'join')),(3.2,rc),(3.85,rc),(4.5,'took'))
KS=1.9;LX=.2025;LK=pw('gate',LX,1.45-.09,1.035);bx,by=.74,.95;gl_=lambda *v:tuple(Q((0,0,1),1.75)@V(v));
bu.walk(4.45,5.75,pw('gate',GX['bu'],GY+.06),pw('gate',bx,by),TH['gate']-PI+.80,arm='took',rz1=TH['gate']-1.75)
un=base(tw(bu,'unlock','gate','R',pw('gate',LX+.004,1.45-.09-.018*1.5-.045*KS*.92-.052*KS,1.035-.0265*1.5+.004),(-.1,.2,-1),gl_(-.90,.34,-.05),gl_(-.18,-.45,-.86),PIN[0],PIN[1],(-10,22,0),17,1),'gate',bx,by,-1.75);pu=base(tw(bu,'pull','gate','R',pw('gate',.305,1.365,1.10),(-.2,.3,-1),gl_(-.35,.72,.55),gl_(-.80,-.45,-.1),(30,36,40,44),(16,12),(-14,14,0),13,1),'gate',bx,by,-1.75);pu2=base(tw(bu,'pull2','gate','R',pw('gate',.305,1.33,1.10),(-.2,.3,-1),gl_(-.35,.72,.55),gl_(-.80,-.45,-.1),(34,40,44,48),(16,12),(-14,10,0),7,1),'gate',bx,by,-1.75)
bu.seq((5.85,'took'),(6.3,un),(6.95,un),(7.55,pu),(7.90,pu),(8.02,pu2),(8.25,pu),(9.3,pu))
at(se,6.6,'gate',3,-60)
# ---- 12-19 the heap
HX=(-.92,-.44,.04,.55)
for a,x in zip((el,si,br,se),HX):at(a,11.2,'heap',x,.62,-x*.12)
el.seq((11.2,'join'),(19.6,'join'))
psi=base(tw(si,'no','heap','L',pw('heap',-.20,.16,.94),(.7,.2,-1),(.10,-.16,.98),(.45,-.88,-.12),(4,5,8,12),(2,4),(30,14,3),3),'heap',-.44,.62,.44*.12);pbr=base(tw(br,'no','heap','R',pw('heap',.03,.17,.95),(-.6,.2,-1),(.06,-.16,.98),(.40,-.90,-.12),(4,5,8,12),(2,4),(30,14,3),3),'heap',.04,.62,-.04*.12)
si.seq((11.2,'join'),(13.75,'join'),(14.4,psi),(15.6,psi),(16.4,'join'),(19.6,'join'));br.seq((11.2,'join'),(13.85,'join'),(14.5,pbr),(15.6,pbr),(16.4,'join'),(19.6,'join'))
rh=base(tw(se,'toheap','heap','R',pw('heap',.27,.10,.80),(-.6,.3,-.6),(-.50,-.70,-.42),(.1,.1,-1),(14,18,22,26),(8,8),(-18,22,4),17,3),'heap',.55,.62,-.55*.12);MY0,MY1=.06,-.22
m0=base(tw(se,'mana0','heap','R',pw('heap',.665,MY0+.12,.80),(-.6,.3,-.8),(.05,-.90,-.40),(.45,-.1,-.88),(16,18,20,22),(10,6),(-4,30,4),10),'heap',.55,.62,-.55*.12);m1=base(tw(se,'mana1','heap','R',pw('heap',.665,MY1+.12,.80),(-.6,.3,-.8),(.05,-.92,-.35),(.45,-.1,-.88),(16,18,20,22),(10,6),(-4,30,4),20),'heap',.55,.62,-.55*.12)
se.seq((11.2,'join'),(12.9,'join'),(13.75,rh),(14.45,rh),(15.35,'join'),(15.7,'join'),(16.35,m0),(16.6,m0),(17.35,m1),(17.8,m1),(18.6,lk('m',-8,34)),(19.6,lk('m',-8,34)))
# ---- 19-25 three lamps, three remaining owners
for a,x in zip((el,si,br),(-.50,0,.50)):at(a,19.75,'lamps',x,.62 if x else .44,-x*.15);a.seq((19.75,'keylow'),(21.9,'keylow'))
el.seq((22.6,lk('l',0,22,'keylow')),(25.0,lk('l',0,22,'keylow')));si.seq((19.75,lk('l',0,38,'keylow')),(25.0,lk('l',0,38,'keylow')));br.seq((23.4,lk('l',0,22,'keylow')),(25.0,lk('l',0,22,'keylow')))
# ---- 25-29 the registry office
TZ=.92+.08;ckp=(.0,-.36);at(ck,0,'office',*ckp,0,1);SP=pw('office',.075,-.80,TZ+.004)
def st(n,dz,yaw=-6,p=50):return base(tw(ck,n,'office','R',SP+V((0,0,.086+dz)),(-.8,.25,-.5),(.22,-.95,-.10),(.96,.22,.06),(58,66,70,66),(30,26),(yaw,p,7),8,2),'office',*ckp,0,1)
sU,sD=st('up',.17),st('dn',0.0);ck.seq((0,sU),(26.55,sU),(27.0,sD),(27.22,sD),(27.75,sU),(28.6,lk('c',0,6,'offer')),(DUR,lk('c',0,6,'offer')))
# ---- 29-41 two jars (the younger brother pours)
JT=.96;JZ=JT+.125;JX=.185;JR=.082;JH=.27;jp=(0,.50);LIP=.115
at(br,28.0,'jars',*jp)
def po(n,sd,up,yaw,p=20):
    x=-1 if sd=='R' else 1;return base(tw(br,n,'jars',sd,pw('jars',x*(JX+.135),.10,JZ+JH+up),(x*.8,.2,-.7),(-x*.35,-.90,.10),(-x*.92,.32,.0),(26,28,30,32),(26,14),(yaw,p,3),4),'jars',*jp)
rest=lambda s:(arm(s,'R',(-.28,-.36,1.0),(-.7,.3,-1),(.1,-.95,.0),(.95,.1,0),(26,28,30,32),(26,14)),arm(s,'L',(.28,-.36,1.0),(.7,.3,-1),(-.1,-.95,0),(-.95,.1,0),(26,28,30,32),(26,14)),look(s,0,16));rest.__name__='rest2'
def two(n,ur,ul,yaw,p=20):
    def f(s):
        look(s,yaw,p,3);m=(M.Translation(f.base)@Euler((0,0,f.rz)).to_matrix().to_4x4()).inverted()
        for sd,u,x in(('R',ur,-1),('L',ul,1)):
            w=pw('jars',x*(JX+.135),.10,JZ+JH+u) if u is not None else pw('jars',x*(JX+.175),.13,JT+.062);B.ik(s.r,sd,m@w,(x*.8,.2,-.7));B.hand(s.r,sd,(-x*.35,-.90,.10),(-x*.92,.32,0));B.curl(s.r,sd,(26,28,30,32),(26,14))
    f.__name__='two_'+n;return base(f,'jars',*jp)
q0=two('0',None,None,0,18);qR=two('R',.13,None,-16,20);qL=two('L',None,.13,16,20);br.seq((28.0,q0),(29.7,q0),(30.35,qR),(31.75,qR),(32.45,qL),(35.2,qL),(35.8,two('c',None,None,12,24)),(36.6,two('c2',None,None,-12,24)),(37.6,q0),(38.2,qL),(40.6,qL),(41.4,q0))
# ---- 41-49 the lawyer
at(lw,0,'lawyer',0,-.36,0,1);at(el,40.6,'lawyer',.70,-1.62,PI+.42);at(si,40.6,'lawyer',-.72,-1.66,PI-.40)
DP=pw('lawyer',.20,-.90,TZ+.02);pg=base(tw(el,'giveP','lawyer','L',DP+(pw('lawyer',.10,-.20,0)-pw('lawyer',0,0,0))+V((0,0,.05)),(.5,.4,-1),(-.45,-.88,-.12),(-.1,.1,-1),(20,26,40,46),(24,14),(8,14,2),8),'lawyer',.70,-1.62,PI+.42);ph_=base(tw(el,'holdP','lawyer','L',pw('lawyer',.50,-1.34,1.12),(.5,.4,-1),(-.35,-.90,.1),(-.1,.1,-1),(20,26,40,46),(24,14),(4,8,0),0),'lawyer',.70,-1.62,PI+.42)
el.seq((40.6,ph_),(42.35,ph_),(43.2,pg),(43.5,pg),(44.2,lk('e',6,4,'join')),(45.6,lk('e',6,4,'join')),(46.0,lk('e',6,14,'join')),(46.4,lk('e',6,4,'join')),(49.0,lk('e',6,4,'join')));si.seq((40.6,lk('w',-8,4,'join')),(44.6,lk('w',-8,4,'join')),(47.0,lk('w',-8,4,'join')),(47.35,lk('w',-8,15,'join')),(47.75,lk('w',-8,4,'join')),(49.0,lk('w',-8,4,'join')))
def lh(n,R_xy,L_xy=(.27,-.735),up=0,yaw=0,p=24,Lz=.020):
    w=pw('lawyer',*R_xy,TZ+.004+up)                      # where the nib touches
    def a(q):
        look(q,yaw,p,6);B.turn(q.r,'spine04',Q((1,0,0),R_(7)));B.turn(q.r,'spine02',Q((1,0,0),R_(4)))
        g=(M.Translation(a.base)@Euler((0,0,a.rz)).to_matrix().to_4x4()).inverted()@V(w);k=q.r.pose.bones;sv={b_:k[b_].matrix_basis.copy() for b_ in q.bones};tg=g+V((-.03,.09,.07))
        for it in range(5):
            for b_ in q.bones:k[b_].matrix_basis=sv[b_]
            bpy.context.view_layer.update();B.ik(q.r,'R',tg,(-.8,.3,-.6));B.hand(q.r,'R',(.2,-.9,-.3),(.55,.1,-.8));B.curl(q.r,'R',(30,40,50,56),(20,8));c,d=B.tripod(q.r,'R');tg+=g-(c-d*.034)
    b=tw(lw,n+'L','lawyer','L',pw('lawyer',*L_xy,TZ+Lz),(.8,.3,-.6),(-.12,-.96,-.20),(.0,.12,-1),(10,12,14,17),(6,8),(yaw,p,6),0,3)
    def f(s_):
        for q in(a,b):q.base,q.rz=f.base,f.rz
        a(s_);b(s_)
    f.__name__='lh_'+n;return base(f,'lawyer',0,-.36,0,1)
LR=(.31,-.62);P1=lh('1',(-.17,-.835),LR);P2=lh('2',(-.05,-.835),LR,yaw=2);P3=lh('3',(-.11,-.80),LR,.05);P4=lh('4',(-.16,-.875));P5=lh('5',(-.03,-.875),yaw=2);P6=lh('6',(.05,-.84),up=.05,yaw=5);P7=lh('7',(.13,-.835),yaw=8);P8=lh('8',(.24,-.835),yaw=10);P9=lh('9',(.14,-.88),yaw=8);P10=lh('10',(.22,-.88),yaw=10)
lw.seq((0,P1),(42.0,P1),(42.8,P2),(43.2,P3),(43.8,P3),(44.3,P4),(45.2,P5),(45.4,P5),(45.75,P6),(46.1,P7),(46.9,P8),(47.3,P9),(48.1,P10),(DUR,P10))
for t in np.arange(44.3,48.2,.17):
    b=lw.r.pose.bones['jaw'];b.rotation_quaternion=Q((1,0,0),R_(random.Random(int(t*50)).uniform(0,5.5)));b.keyframe_insert('rotation_quaternion',frame=fr(t))
# ---- 53-58 all four together again
EX=((el,GX['el'],-.06),(si,GX['si'],-.02),(br,GX['br']+.04,.03),(se,GX['se'],.05))
for q,(a,x,r) in enumerate(EX):
    at(a,50.2,'gate',x,GY,PI+r);a.seq((50.2,'keymid'),(53.7+.12*q,'keymid'),(54.15+.12*q,'keyhi'),(55.3+.1*q,'keyhi'),(56.05+.1*q,'keymid'));a.walk(56.15+.1*q,DUR+.35+.1*q,pw('gate',x,GY),pw('gate',(-.84,-.40,.10,.64)[q],GY+(1.75,1.25,1.8,1.6)[q]),TH['gate']+PI+r,arm='keymid',steps=3,rz1=TH['gate']+PI)
at(bu,11.5,'gate',0,-60);at(se,19.9,'gate',3,-60)
for a,(p,q) in zip(A_.values(),((0,DUR),)*7):a.life(p,q)
print('PEOPLE',round(time.time()-T0,1),flush=True)
for a in(el,si,br,se):[a.smile(t,v) for t,v in((0,.9),(2.4,.9),(3.6,-.5 if a is not se else 1.),(12,-.2),(50,-.2),(51,1.2),(DUR,1.2))]
bu.smile(0,.7);bu.smile(4.,1.3);bu.smile(7.8,.6);bu.smile(8.1,-.8);lw.smile(0,.4);ck.smile(0,.3)
# ================= things carried in hands: baked frame by frame from the hands themselves
ky={c:key(None,c,KS) for c in('white','green','yellow','red')};stamp=empty('stamp');lathe('sh',[(.004,.128),(.013,.124),(.0165,.112),(.013,.096),(.0085,.080),(.009,.060),(.0145,.040),(.021,.030),(.030,.026),(.031,.010),(.029,.004),(.029,0)][::-1],MT('wood'),stamp);lathe('rb',[(.0275,0),(.0275,.005)],mat('rub',(.12,.01,.01),.7),stamp,(0,0,-.004))
lota={}
for s_,c in(('R',(.52,.32,.10)),('L',(.52,.32,.10))):
    e=empty('lota'+s_);lathe('lo',[(.026,0),(.032,.003),(.049,.020),(.054,.042),(.049,.064),(.034,.080),(.031,.088),(.043,.098),(.040,.098),(.028,.089),(.030,.080),(.045,.063),(.049,.042),(.044,.022),(.001,.012)],MT('brass'),e,(0,0,-.05),seg=48);lota[s_]=e
pen=empty('pen');lathe('pb',[(.0006,0),(.0022,.010),(.0040,.022),(.0048,.030),(.0050,.075),(.0050,.138),(.0040,.142),(.001,.143)],mat('pen',(.012,.012,.014),.22),pen,seg=24);lathe('pr',[(.0053,.074),(.0053,.079)],MT('gold'),pen,seg=24);box('pc',.0018,.0016,.040,MT('gold'),pen,(0,-.0058,.118))
patta=sheet('patta',MD+'patta.png',.235,.332,None,curl=.004,seed=5)
def ori(x,up=(0,0,1)):x=V(x).normalized();u=V(up);y=(u.cross(x)).normalized();z=x.cross(y);return M((x,y,z)).transposed().to_quaternion()
L_=lambda k,v:(Euler((0,0,TH[k])).to_matrix()@V(v))
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(max(0,min(1,(t-a)/(b-a))))
def mixkeys(ks,t):
    if t<=ks[0][0]:return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<=b:return x.slerp(y if x.dot(y)>=0 else -y,ss(a,b,t)) if isinstance(x,Q) else x+(y-x)*ss(a,b,t)
    return ks[-1][1]
upk=ori((.12,-.1,1),(0,-1,.1));lowk=ori((.25,-.35,.9),(0,-1,.1));turnk=lambda a:ori(L_('gate',(0,1,0)),V((math.sin(a),0,math.cos(a))));flat=ori(L_('gate',(.9,-.35,-.1)))
red=[(0,upk),(2.5,upk),(3.3,flat),(3.9,flat),(4.5,ori((-.3,-.3,.9),(0,-1,.1))),(5.6,ori((-.6,.6,.3))),(6.15,turnk(0)),(6.5,turnk(0)),(6.8,turnk(.5)),(DUR,turnk(.5))];TILT={'R':[(0,0.),(30.35,.0),(30.6,1.78),(31.6,1.85),(31.85,0.)],'L':[(0,0.),(32.5,0.),(32.75,1.75),(35.0,1.85),(35.25,0.),(38.2,0.),(38.45,1.8),(40.4,1.9),(40.65,0.)]}
def rec(o,f,p,q):o.rotation_mode='QUATERNION';o.location=p;o.rotation_quaternion=q;o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
KTIP=.0535*KS
for i in range(NF):
    t=i/FPS;f=i+1;sc.frame_set(f)
    if t<9.3 or 19.5<t<25.3 or t>50.1:
        for a,c in((el,'white'),(si,'green'),(br,'yellow')):rec(ky[c],f,a.pinch('R'),upk)
    else:
        for c in('white','green','yellow'):rec(ky[c],f,V((0,0,-60)),upk)
    if t<9.6:
        pr=se.pinch('R');pb=bu.pinch('R');p=pr
        pm=bu.r.matrix_world@((bu.r.pose.bones['finger3-1.R'].head+bu.r.pose.bones['finger3-2.R'].tail)/2)+V((0,0,.018));p=p.lerp(pm,ss(3.55,3.85,t)).lerp(pb,ss(4.0,4.4,t));q=mixkeys(red,t);ins=pw('gate',LX,1.45-.09-.018*1.5-.045*KS*.92,1.035-.0265*1.5);k=ss(6.05,6.28,t);p=p.lerp(ins+V((0,-.045,0))*(1-ss(6.3,6.45,t)),k);rec(ky['red'],f,p,q)
    elif t>50.1:rec(ky['red'],f,se.pinch('R'),upk)
    else:rec(ky['red'],f,ky['red'].location.copy(),ky['red'].rotation_quaternion.copy())
    if 25<t<29.3:
        pb=ck.r.pose.bones;p=ck.r.matrix_world@((pb['finger1-3.R'].head+pb['finger3-2.R'].tail+pb['finger2-2.R'].tail)/3);h=ss(26.55,27.0,t)*(1-ss(27.22,27.75,t));tgt=SP+V((0,0,.004));z=V((p.x,p.y,p.z-.085));p=z.lerp(tgt,h**3) if h<1 else tgt;rec(stamp,f,p,Euler((0,0,TH['office'])).to_quaternion())
    if t>27.9:
        pb=br.r.pose.bones
        for s_,x in(('R',-1),('L',1)):
            p=br.r.matrix_world@((pb['finger1-2.'+s_].tail+pb['finger3-1.'+s_].tail+pb['finger4-1.'+s_].tail)/3);a=mixkeys(TILT[s_],t);rec(lota[s_],f,p,Euler((0,0,TH['jars'])).to_quaternion()@Q((0,1,0),-x*a))
    if 40.4<t<49.5:
        h=el.pinch('L');k=ss(43.15,43.5,t);d0=Euler((0,0,TH['lawyer']-.08)).to_quaternion();hq=d0@Q((1,0,0),.12);off=hq@V((-.03,.14,.0));rec(patta,f,(h+off).lerp(DP,k),hq.slerp(d0,k))
for i in range(int(40.4*FPS),int(49.6*FPS)):              # the lawyer's pen rests in the pinch and touches the paper
    f=i+1;sc.frame_set(f);p,d=B.grip(lw.r,'R');p,d=lw.r.matrix_world@p,(lw.r.matrix_world.to_3x3()@d).normalized();rec(pen,f,p-d*.034,d.to_track_quat('Z','Y'))
sc.frame_set(1);show(pen,40.4,49.6);show(stamp,24.5,30);show(patta,40.3)
for s_ in'RL':show(lota[s_],27.5,49.6)
print('HANDS',round(time.time()-T0,1),flush=True)
# ================= sets
g=PLE['gate'];gg=empty('gg',g,(0,1.45,0));W.pillars(gg);D={}
for s,n in((1,'large_iron_gate_right_door'),(-1,'large_iron_gate_left_door')):
    h=empty('hinge',gg,(s*1.43,0,0));e=scan('large_iron_gate',[n],h,(-s*1.43,0,0));D[s]=h
    for t,a in((0,0),(7.88,0),(7.96,.022),(8.06,-.010),(8.17,.008),(8.30,-.003),(8.45,0),(53.8,0),(56.6,1.46)):K(h,'rotation_euler',t,s*a*(1 if t<20 else 1),idx=2)
hd=empty('chain',gg,(0,-.055,1.10));chain(hd,[(x,-.022-.012*math.sin(PI*(x+.36)/.72),.035-.055*math.sin(PI*(x+.36)/.72)) for x in np.linspace(-.36,.36,15)],.040,.0044)
for s in(-1,1):chain(hd,[(s*.36,-.02,.035),(s*.38,.03,.035),(s*.36,.08,.03)],.040,.0044)
LS=[]
for i,(c,x) in enumerate(zip(('white','green','yellow','red'),(-.2025,-.0675,.0675,LX))):
    z=.035-.055*math.sin(PI*(x+.36)/.72);l,sh=padlock(hd,(x,-.034,z-.052),c,0,1.5);LS.append((l,sh));r=random.Random(i)
    for t,a in((0,0),(7.92,0),(7.99,.34+.1*r.random()),(8.16,-.20),(8.36,.13),(8.6,-.07),(8.85,.03),(9.1,0)):K(l,'rotation_euler',t,a,idx=0)
l,sh=LS[3];K(sh,'location',6.78,0.,idx=2);K(sh,'location',6.9,.020,idx=2);K(sh,'rotation_euler',6.88,0.,idx=2);K(sh,'rotation_euler',7.15,.75,idx=2);K(l,'location',6.8,l.location.z,idx=2);K(l,'location',6.93,l.location.z-.022,idx=2);show(hd,0,50.0)
# -- the Act
b=PLE['book'];tb=scan('wooden_table_02',par=b,s=1.08);TT=.80*1.08;bk=empty('bk',b,(0,-.04,TT+.085));bk.rotation_euler.x=.30;BW,BH,BT=.27,.381,.042
box('rest',.64,.42,.022,MT('wood'),bk,(0,0,-.030),b=.004);box('lip',.64,.022,.045,MT('wood'),bk,(0,-.212,-.010),b=.004)
for s in(-1,1):box('leg',.03,.36,.10,MT('wood'),bk,(s*.26,.03,-.085),(-.30,0,0),b=.003)
prof=lambda x:BT*(1-math.exp(-x/.020))*(1-.10*x/BW)-.0+.010*math.sin(PI*min(1,x/BW))
def page(n,tex,s):
    nx,ny=26,8;vs=[];uv=[]
    for j in range(ny+1):
        for i in range(nx+1):x=BW*i/nx;vs.append((s*x,(j/ny-.5)*BH,prof(x)));uv.append((x/BW if s>0 else 1-x/BW,j/ny))
    fs=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];m=mat(n,rough=.9,spec=.12,tex=tex);o=mesh(n,vs,fs,m,bk,uv=uv)
    e=[];k=0;v2=[];f2=[]                                  # the edges of all the other pages
    for (yy) in(-.5,.5):
        a=len(v2);[v2.extend([(s*BW*i/nx,yy*BH,-.004),(s*BW*i/nx,yy*BH,prof(BW*i/nx)-.0004)]) for i in range(nx+1)];f2+=[(a+2*i,a+2*i+2,a+2*i+3,a+2*i+1) for i in range(nx)]
    a=len(v2);v2+=[(s*BW,-.5*BH,-.004),(s*BW,.5*BH,-.004),(s*BW,.5*BH,prof(BW)-.0004),(s*BW,-.5*BH,prof(BW)-.0004)];f2.append((a,a+1,a+2,a+3));mesh('edge',v2,f2,MT('pages'),bk);return o
page('bookL',MD+'bookL.png',-1);page('bookR',MD+'bookR.png',1);box('cover',2*BW+.03,BH+.022,.007,MT('leather'),bk,(0,0,-.0085),b=.002)
nx=24;LF=[]
def leaf(ph,s0):
    P=[];x=z=0;ds=BW/nx
    for i in range(nx+1):
        u=i/nx;P.append((x,z));an=ph+(.95*math.sin(ph))*(u-.35)*(-1);
        x+=ds*math.cos(an);z+=ds*math.sin(an)
    return P
phs=[.03,.35,.8,1.3,1.8,2.3,2.8,PI-.03];vs=[];uv=[];ny=6
def lv(k):
    P=leaf(phs[k],1);o=[]
    for j in range(ny+1):
        for x,z in P:
            w=math.sin(phs[k]);o.append((x,(j/ny-.5)*BH*.995,max(z+prof(.0)+BT*.55,prof(abs(x))+.0012)))
    return o
v0=lv(0);uv=[(i/nx,j/ny) for j in range(ny+1) for i in range(nx+1)];lf=mesh('leaf',v0,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],mat('leafp',rough=.9,spec=.1,tex=MD+'bookL.png'),bk,uv=uv);lf.shape_key_add(name='b')
tl=[9.55+.95*u for u in np.linspace(0,1,len(phs))]
for k in range(1,len(phs)):
    q=lf.shape_key_add(name=f'k{k}');[setattr(q.data[i],'co',V(c)) for i,c in enumerate(lv(k))]
    for m_,vv in((k-1,0.),(k,1.),(k+1,0.)):
        if m_<len(phs):q.value=vv;q.keyframe_insert('value',frame=fr(tl[m_]))
for f in lf.data.shape_keys.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
    for p in f.keyframe_points:p.interpolation='LINEAR'
k=key(b,'red',1.3);k.location=(.30,-.27,TT+.006);k.rotation_euler=(0,0,.5);bs=scan('book_encyclopedia_set_01',par=b,loc=(-.50,.12,TT),rz=.0,s=1.0);bs.rotation_euler.z=.35;scan('brass_diya_lantern',['brass_diya_lantern'],b,(.44,.17,TT),s=1.1)
# -- the heap and the four measures
h_=PLE['heap'];HZ=.66;box('pl',2.05,.86,HZ,MT('laterite'),h_,(0,0,HZ/2-.02),b=.02);box('pt',2.13,.94,.05,MT('stone'),h_,(0,0,HZ-.035),b=.012);box('mt',1.94,.76,.006,MT('mat'),h_,(0,0,HZ-.006),b=.002);HZ-=.003;heap('heap',.385,.245,h_,(-.02,.02,HZ),15000)
MN=[]
for x,c in zip((-.80,-.555,.555,.80),('white','green','yellow','red')):
    e=empty('mn',h_,(x,MY0,HZ));mana(e,(0,0,0),1.0);heap('mh',.089,.030,e,(0,0,.124),900);t=tag(e,(-.052,-.093,.105),c,.075);MN.append(e)
    lathe('dc',[(.030,0),(.030,.0025),(.028,.0035)],MT('gold'),e,(0,-.0985,.068),(PI/2,0,0),32);q_=sheet('q',MD+'quarter.png',.044,.044,e,(0,-.1025,.067),(PI/2,0,0),curl=0);q_.data.materials[0]=mat('qm',rough=.6,tex=MD+'quarter.png',alpha=True)
e=MN[3];K(e,'location',16.6,MY0,idx=1);K(e,'location',17.35,MY1,idx=1);se_x=.80
# -- three lamps
l_=PLE['lamps'];LT=[]
for i,x in enumerate((-.36,0,.36)):
    y=-.12;box('ps',.27,.27,.70,MT('laterite'),l_,(x,y,.33),b=.012);box('pc',.33,.33,.05,MT('stone'),l_,(x,y,.70),b=.01);e=scan('vintage_oil_lamp',['vintage_oil_lamp'],l_,(x,y,.725),s=.62);fl=[o for o in e.children if 'flame' in o.name][0];fl.hide_render=True
    for q in e.children:
        if 'glass' in q.name:q.hide_render=True
    zl=.725+.466*.62;lathe('lgal',[(.012,-.012),(.016,-.010),(.0255,-.001),(.0275,.004),(.0275,.011),(.0255,.011),(.0250,.004),(.012,.002)],MT('brass'),l_,(x,y,zl),seg=48)
    pf=[(.0235,.002),(.0240,.014),(.0290,.026),(.0345,.042),(.0355,.054),(.0325,.070),(.0265,.088),(.0215,.108),(.0190,.130),(.0180,.155),(.0182,.172),(.0195,.180)];lathe('lch',pf+[(r-.0014,z)for r,z in reversed(pf)],clearglass(),l_,(x,y,zl),seg=64)
    fm=bpy.data.materials.get('flame') or mat('flame',(1,.42,.08),1,emit=26);f=lathe('fl',[(.001,0),(.007,.006),(.0085,.016),(.005,.034),(.001,.052)],fm,l_,(x,y,.725+.468*.62),seg=16);t=22.62+.5*i;f.scale=(.001,)*3;K(f,'scale',t,(.001,)*3);K(f,'scale',t+.12,(1.5,)*3);K(f,'scale',t+.3,(1,)*3)
    for q in range(24):K(f,'scale',t+.35+q*.16,(1,1,random.Random(q+i*50).uniform(.85,1.15)))
    pl=bpy.data.lights.new('lamp','POINT');pl.color=(1,.55,.22);pl.shadow_soft_size=.03;po_=link(bpy.data.objects.new('lamp',pl),l_);po_.location=(x,y-.03,.725+.36);po_.visible_glossy=False;po_.visible_transmission=False;po_.visible_camera=False;pl.energy=0;pl.keyframe_insert('energy',frame=fr(t));pl.energy=16;pl.keyframe_insert('energy',frame=fr(t+.15));pl.energy=9;pl.keyframe_insert('energy',frame=fr(t+.5))
    lathe('nd',[(.088,0),(.088,.005),(.082,.009),(.078,.006)],MT('gold'),l_,(x,y-.1355,.44),(PI/2,0,0),48);s=sheet('nn',mat('nn',rough=.6,tex=MD+f'n{i+1}.png',alpha=True),.12,.12,l_,(x,y-.1435,.44),(PI/2,0,0),curl=0)
# -- registry office, lawyer's chamber
for k,wl,bd in(('office','lime','board1'),('lawyer','ochre','board2')):
    o=PLE[k];v=empty('v',o,(0,-1.05,0));W.veranda(v,wl,bd);[bpy.data.objects.remove(q) for q in list(v.children) if k=='lawyer' and q.name.startswith(('bd','bs'))];scan('wooden_table_02',par=o,loc=(0,-.84,.08),s=1.15);sh_=scan('wooden_bookshelf_worn',par=o,loc=(-.62 if k=='office' else .72,.72,.08),rz=0,s=.98)
    a=bpy.data.lights.new('fill','AREA');a.size=1.6;a.energy=46;a.color=(1,.86,.68);fo=link(bpy.data.objects.new('fill',a),o);fo.location=(.5,-2.3,2.25);fo.rotation_euler=(V((0,-.5,1.2))-fo.location).to_track_quat('-Z','Y').to_euler();fo.visible_camera=False
o=PLE['office'];rg=np.random.default_rng(2);cl=[mat('bst1',(.30,.035,.022),.9,bump=('noise',60,.4,.004)),mat('bst2',(.36,.20,.06),.9,bump=('noise',60,.4,.004)),MT('pages')]
for sx,bx_ in((-.62,1.),(.62,1.)):
    if sx>0:scan('wooden_bookshelf_worn',par=o,loc=(sx,.72,.08),s=.98)
    for lv_ in range(5):
        z=.08+.17+lv_*.385
        for q in range(5):
            x=sx-.50+q*.235+rg.uniform(-.01,.01);hh=rg.uniform(.13,.24);m=cl[int(rg.integers(2))];box('bn',.19,.30,hh,m,o,(x,.70,z+hh/2),(0,0,rg.uniform(-.05,.05)),b=.022);box('bp',.17,.012,hh*.8,MT('pages'),o,(x,.548,z+hh/2),b=.004)
            tube('tie',[(x-.098,.545,z+hh/2),(x,.538,z+hh/2),(x+.098,.545,z+hh/2)],.0035,MT('white'),o,6)
SL=o.matrix_world.inverted() if False else None
def loc(k,w):return (M.Translation(W.pol(W.R0,TH[k]))@Euler((0,0,TH[k])).to_matrix().to_4x4()).inverted()@V(w)
s0=loc('office',SP);CW,CH_=.235,.332;sheet('copy',MD+'copy.png',CW,CH_,o,(s0.x-.045,s0.y+.075,TZ+.0005),(0,0,0),curl=.0035,seed=3)
sl=sheet('seal',mat('seal',rough=.7,tex=MD+'seal.png',alpha=True),.066,.066,o,(s0.x,s0.y,TZ+.0048),(0,0,.12),curl=0);show(sl,27.06)
sheet('deed',MD+'deed.png',CW,CH_,o,(s0.x-.34,s0.y+.07,TZ+.0005),(0,0,.06),curl=.004,seed=4);lathe('pad',[(.052,0),(.052,.014),(.047,.016),(.047,.011),(.001,.011)],mat('pad',(.10,.012,.012),.6),o,(s0.x+.24,s0.y+.10,TZ),seg=40);k=key(o,'green',1.4);k.location=(s0.x+.25,s0.y-.055,TZ+.006);k.rotation_euler=(0,0,2.4);scan('book_encyclopedia_set_01',par=o,loc=(.47,-.70,TZ),s=.0001)
box('reg',.30,.40,.055,MT('leather'),o,(.44,-.72,TZ+.028),(0,0,-.12),b=.006);box('regp',.285,.385,.045,MT('pages'),o,(.436,-.728,TZ+.028),(0,0,-.12),b=.002)
o=PLE['lawyer'];sheet('deed2',MD+'copy.png',CW,CH_,o,(-.10,-.90,TZ+.0005),(0,0,.07),curl=.004,seed=6)
for lv_ in range(5):
    q=scan('book_encyclopedia_set_01',par=o,loc=(.72-.52,.66,.08+.17+lv_*.385),s=1.12);q2=scan('book_encyclopedia_set_01',par=o,loc=(.72+.02,.66,.08+.17+lv_*.385),s=1.12)
box('bkA',.17,.24,.05,MT('leather'),o,(.46,-.70,TZ+.025),(0,0,.2),b=.004);box('bkB',.165,.235,.04,cl[0],o,(.455,-.705,TZ+.07),(0,0,-.1),b=.004);k=key(o,'white',1.4);k.location=(-.36,-1.02,TZ+.006);k.rotation_euler=(0,0,.6);scan('brass_vase_02' if os.path.exists(A+'/ph/brass_vase_02') else 'brass_pot_02',par=o,loc=(-.44,-.66,TZ),s=.55)
# -- soft bounce light, like a reflector held beside the camera
for k,en,pos in(('lamps',95,(-1.8,-2.9,2.7)),('jars',120,(-1.5,-2.2,2.5)),('heap',45,(-1.8,-2.9,2.6)),('gate',14,(-1.6,-4.4,2.6)),('book',14,(-1.2,-1.6,2.4))):
    a=bpy.data.lights.new('fill','AREA');a.size=2.2;a.energy=en;a.color=(1,.90,.78);fo=link(bpy.data.objects.new('fill',a),PLE[k]);fo.location=pos;fo.rotation_euler=(V((0,.3,1.3))-fo.location).to_track_quat('-Z','Y').to_euler();fo.visible_camera=False;fo.visible_glossy=False
a=bpy.data.lights.new('kiss','AREA');a.size=.9;a.energy=9;a.color=(1,.90,.78);fo=link(bpy.data.objects.new('kiss',a),PLE['gate']);fo.location=(-.95,.15,1.75);fo.rotation_euler=(V((.15,1.36,1.05))-fo.location).to_track_quat('-Z','Y').to_euler();fo.visible_camera=False;fo.visible_glossy=False
# -- the two jars
j=PLE['jars'];scan('wooden_table_02',par=j,s=1.2);gref=empty('gref',j,(0,0,JZ))
def gmat(n,c):
    m=mat(n,c,.65);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;p=nt.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');tc.object=gref;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,1.0);L(tc.outputs['Object'],mp.inputs[0]);n0=N('ShaderNodeTexNoise');n0.inputs['Scale'].default_value=120;L(mp.outputs[0],n0.inputs['Vector']);ad=N('ShaderNodeVectorMath');ad.operation='MULTIPLY_ADD';L(n0.outputs['Color'],ad.inputs[0]);ad.inputs[1].default_value=(.004,.004,.010);L(mp.outputs[0],ad.inputs[2])
    v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=190;L(ad.outputs[0],v.inputs['Vector']);h=N('ShaderNodeSeparateColor');L(v.outputs['Color'],h.inputs[0]);a=N('ShaderNodeMath');a.operation='MULTIPLY';L(v.outputs['Distance'],a.inputs[0]);a.inputs[1].default_value=1.25;b_=N('ShaderNodeMath');b_.operation='SUBTRACT';b_.use_clamp=True;b_.inputs[0].default_value=1.12;L(a.outputs[0],b_.inputs[1]);k=N('ShaderNodeMath');k.operation='MULTIPLY_ADD';L(h.outputs[0],k.inputs[0]);k.inputs[1].default_value=.9;k.inputs[2].default_value=.65;k2=N('ShaderNodeMath');k2.operation='MULTIPLY';L(k.outputs[0],k2.inputs[0]);L(b_.outputs[0],k2.inputs[1]);x=N('ShaderNodeVectorMath');x.operation='SCALE';x.inputs[0].default_value=c;L(k2.outputs[0],x.inputs['Scale']);L(x.outputs[0],p.inputs['Base Color']);bu_=N('ShaderNodeBump');bu_.inputs['Distance'].default_value=.004;L(b_.outputs[0],bu_.inputs['Height']);L(bu_.outputs[0],p.inputs['Normal']);return m
gt=gmat('gcol',(.52,.32,.10));rt=gmat('rcol',(.42,.045,.022))
def lev(o,ks):
    for t,v in ks:K(o,'scale',t,max(v,.0001),idx=2)
def cyl(m,x):return lathe('gr',[(JR-.004,0),(JR-.004,1),(.001,1.0)],m,j,(x,0,JZ+.012),seg=56)
def topper(m,x,col):
    e=empty('tp',j,(x,0,JZ+.012));heap('t',JR-.013,.013,e,(0,0,-.002),800,col,0);return e
F=JH-.012
for x,c in((-JX,'white'),(JX,'red')):
    lathe('jar',[(JR,0),(JR,.006),(JR,JH-.01),(JR+.004,JH-.004),(JR+.004,JH),(JR-.0025,JH),(JR-.0025,.010),(.001,.010)],clearglass(),j,(x,0,JZ),seg=72);lathe('jb',[(JR+.012,0),(JR+.012,.008),(JR+.003,.013),(JR+.003,.018),(JR+.0005,.018),(JR+.0005,.0)],MT('brass'),j,(x,0,JZ),seg=72)
    lathe('pl',[(.001,0),(JR+.040,0),(JR+.040,.012),(JR+.030,.020),(JR+.026,.100),(JR+.036,.112),(JR+.036,.125),(.001,.125)],MT('wood'),j,(x,0,JT),seg=72)
    for q in(1,2,3):tube('mk',arc(JR+.0008,PI*1.35,PI*1.65,10,lambda a,b_:(a,b_,0)),.0009,MT('gold'),j,4,loc=(x,0,JZ+.012+F*q/4))
gl=cyl(gt,-JX);lv1=[(30.6,0),(31.75,.25)];lev(gl,[(t,v*F) for t,v in lv1]);gr=cyl(gt,JX);lv2=[(32.75,0),(33.75,.25)];lev(gr,[(t,v*F) for t,v in lv2]);rr=cyl(rt,JX);rr.location.z=JZ+.012+.25*F;lv3=[(33.95,0),(35.05,.25),(38.5,.25),(39.7,.75)];lev(rr,[(t,v*F) for t,v in lv3])
YL,RD=(.52,.32,.10),(.40,.04,.02);t1=topper(gt,-JX,YL);t2=topper(gt,JX,YL);t3=topper(rt,JX,RD)
for e,l_v,b0 in((t1,lv1,0),(t2,lv2,0),(t3,lv3,.25)):
    for t,v in l_v:K(e,'location',t,JZ+.010+(b0+v)*F,idx=2)
show(t1,30.7);show(t2,32.85,34.0);show(t3,34.0);show(gl,30.6);show(gr,32.75);show(rr,33.95);K(t3,'scale',39.6,(1,1,1));K(t3,'scale',40.4,(1.12,1.12,2.6))
for x,n in((-JX,'card1'),(JX,'card2')):
    e=empty('cd',j,(x,-.19,JT));e.rotation_euler.x=.0;box('cb',.265,.006,.139,MT('paper'),e,(0,0,.070),(-.30,0,0),b=.001);sheet('cs',MD+n+'.png',.26,.134,e,(0,-.0052,.070),(PI/2-.30,0,0),curl=0)
th=tube('thr',[(-JX+JR*.72,-JR*.76,JZ+.012+.25*F),(0,-JR*1.02,JZ+.010+.25*F),(JX+JR*.72,-JR*.80,JZ+.012+.25*F)],.0017,mat('thread',(.75,.05,.02),.6),j,8);th.data.bevel_factor_end=0;th.data.keyframe_insert('bevel_factor_end',frame=fr(35.55));th.data.bevel_factor_end=1;th.data.keyframe_insert('bevel_factor_end',frame=fr(36.35));show(th,35.55)
for x,y,r,c in((.40,-.10,1.0,'green'),(.42,-.20,.4,'yellow'),(.43,-.31,.8,'white')):k=key(j,c,1.3);k.location=(x,y-.02,JT+.006);k.rotation_euler=(0,0,r)
print('SETS',round(time.time()-T0,1),flush=True)
# ================= grain in the air
gm=lambda c:kit.grain_mesh(c).data.materials[0]
def itp(ks,b0=0):return lambda t:JZ+.012+F*(b0+float(np.interp(t,[a for a,_ in ks],[b for _,b in ks])))
def lip(s_,x):return pw('jars',x*(JX+.012),.03,JZ+JH+.075)
vr=lambda x:(pw('jars',-x*.08,0,0)-pw('jars',0,0,0))+V((0,0,-.25))
kit.grain_mesh(RD);kit.grain_mesh(YL)
G.stream('s1',gm(YL),900,30.55,31.65,lip('R',-1),vr(-1),itp(lv1));G.stream('s2',gm(YL),800,32.7,33.75,lip('L',1),vr(1),itp(lv2),seed=2);G.stream('s3',gm(RD),900,33.8,35.0,lip('L',1),vr(1),itp(lv3,.25),seed=3);G.stream('s4',gm(RD),1300,38.45,40.45,lip('L',1),vr(1),itp(lv3,.25),seed=4)
G.stream('s5',gm(RD),2600,39.55,40.95,(0,0,0),(0,0,0),None,(tuple(pw('jars',JX,0,JZ+JH+.004)),JR+.045,JR+.26,JT+.001),seed=5)
# ================= world
sunrz=float(os.environ.get('SUN','.62'));bg,_=W.world(sc,rz=sunrz);W.ground();ww=W.water();FD=W.field();W.fence();FR=W.trees();W.under();W.rocks()
ww.inputs['W'].default_value=0;ww.inputs['W'].keyframe_insert('default_value',frame=1);ww.inputs['W'].default_value=7;ww.inputs['W'].keyframe_insert('default_value',frame=NF)
for i,o in enumerate(FD):                                # wind in the paddy
    for j_,k in enumerate(('w1','w2')):
        kb=o.data.shape_keys.key_blocks[k]
        for q in range(0,int(DUR/.55)+2):kb.value=0;kb.slider_min=-1;t=q*.55;kb.value=.42+.40*math.sin(t*1.5+i*1.05+j_*1.6)+.16*math.sin(t*3.1+i*2);kb.keyframe_insert('value',frame=fr(t))
for i,o in enumerate(FR):
    e0=o.rotation_euler.copy();r=random.Random(i);a,b_=r.uniform(0,6),r.uniform(.9,1.4)
    for q in range(0,int(DUR/.6)+2):t=q*.6;K(o,'rotation_euler',t,(e0.x+.05*math.sin(t*b_+a),e0.y+.035*math.sin(t*b_*1.3+a*2),e0.z))
# ================= camera: one take
C=[ # t0,t1, place, camera a, looks at a, camera b, looks at b, f-stop
 (0,2.3,'gate',(.03,-5.35,1.62),(.03,0,1.74),(.10,-4.65,1.60),(.10,0,1.68),2.8),
 (3.05,4.35,'gate',(.34,-2.60,1.50),(.58,-.2,1.40),(.22,-2.30,1.47),(.55,-.2,1.36),1.6),
 (5.85,7.85,'gate',(.20,.10,1.29),(.075,1.36,1.235),(.26,.20,1.27),(.075,1.36,1.225),4.0),
 (8.0,8.95,'gate',(.26,.19,1.27),(.07,1.36,1.225),(.29,.02,1.31),(.07,1.36,1.24),4.0),
 (9.85,12.25,'book',(.02,-1.22,1.86),(.03,.0,1.10),(.115,-.74,1.76),(.115,.035,1.115),4.0),
 (13.2,15.75,'heap',(-.02,-1.52,1.92),(.02,.05,.79),(.03,-1.26,1.77),(.05,.05,.80),1.5,45,(0,.0,.88)),
 (16.45,18.95,'heap',(.56,-1.34,1.52),(.655,-.06,.76),(.63,-1.08,1.40),(.69,-.09,.77),1.0,50,(.80,-.24,.77)),
 (20.1,24.6,'lamps',(-.04,-2.32,1.42),(0,-.1,.50),(.03,-2.05,1.38),(0,-.1,.53),.7,45,(0,-.15,.86)),
 (25.45,25.75,'office',(0,-3.0,1.76),(0,-.5,2.72),(0,-2.95,1.76),(0,-.5,2.72),3.2,45,(0,-1.0,2.6)),
 (26.55,28.95,'office',(.05,-1.62,1.72),(.06,-.83,1.02),(.05,-1.42,1.68),(.045,-.845,1.01),2.6,50,(.06,-.80,1.03)),
 (29.95,34.9,'jars',(-.03,-1.10,2.08),(0,-.04,.93),(.02,-1.00,2.06),(0,-.04,.92),1.5,36,(0,-.06,1.18)),
 (35.75,37.15,'jars',(-.02,-.96,1.96),(0,-.05,.92),(.02,-.93,1.95),(0,-.05,.92),1.6,37,(0,-.08,1.17)),
 (38.0,40.95,'jars',(.08,-1.04,2.05),(.03,-.04,.93),(.11,-.96,2.02),(.045,-.04,.93),1.5,36,(.12,-.06,1.20)),
 (42.05,48.25,'lawyer',(-.06,-2.10,2.06),(.04,-.87,1.0),(.06,-1.70,1.94),(.05,-.90,1.0),1.7,50,(.05,-.84,1.01)),
 (49.75,52.5,None,(5.75,49.0,45.0),(0,0,1.5),(6.05,47.5,43.5),(0,0,1.5),16),
 (54.05,DUR,'gate2',(0,-5.55,1.60),(0,.2,1.95),(0,-5.0,1.56),(0,.2,1.90),2.8)]
def wc(k,p):
    if k is None:return p
    a=TH['gate'] if k=='gate2' else TH[k];X=p[0];r=math.hypot(W.R0-p[1],X);return (a+(2*PI if k=='gate2' else 0)+math.atan2(X,W.R0-p[1]),r,p[2])
S_=[(a,b,wc(k,c0),wc(k,g0) if k else (6.0,.01,g0[2]),wc(k,c1),wc(k,g1) if k else (6.1,.01,g1[2]),f) for a,b,k,c0,g0,c1,g1,f,*_ in C];LF_=[(c[8],pw(c[2],*c[9])) if len(c)>8 else (35,None) for c in C]
sm5=lambda u:u*u*u*(u*(6*u-15)+10)
def cart(p):return W.pol(p[1],p[0],p[2])
def cam_at(t):
    for i,s in enumerate(S_):
        if t<=s[1] or i==len(S_)-1:
            if t>=s[0]:u=(t-s[0])/(s[1]-s[0]);u=u if i else u;m=lambda a,b:tuple(x+(y-x)*u for x,y in zip(a,b));return cart(m(s[2],s[4])),cart(m(s[3],s[5])),s[6]
            p=S_[i-1];u=(t-p[1])/(s[0]-p[1]);e=sm5(u);big=abs(s[2][0]-p[4][0])>.3
            m=lambda a,b,e:tuple(x+(y-x)*e for x,y in zip(a,b));c=list(m(p[4],s[2],e));g=list(m(p[5],s[3],e))
            if big and s[2][1]<30 and p[4][1]<30:c[1]+=(1.2+.9*max(0,min(1,(11.2-p[4][1])/.8)))*math.sin(PI*e);c[2]+=.25*math.sin(PI*e);g[2]+=.42*math.sin(PI*e)
            if s[2][1]>30:c=list(m(p[4],s[2],sm5(u)));c[1]=p[4][1]+(s[2][1]-p[4][1])*sm5(u)**1.25;gg_=sm5(min(1,u*1.15));return cart(c),cart(p[5]).lerp(cart(s[3]),gg_),p[6]*(s[6]/p[6])**e
            if p[4][1]>30:return cart(c),cart(p[5]).lerp(cart(s[3]),sm5(min(1,u*1.1))),p[6]*(s[6]/p[6])**e
            return cart(c),cart(g),p[6]*(s[6]/p[6])**e
def lensfocus(t,c,g):
    "focal length and focus distance; without a focus point the focus sits on what the camera looks at"
    def d(i):
        f=LF_[i][1];fs=S_[i][6];return max(.3,(f-c).dot((g-c).normalized())) if f is not None else (g-c).length-(.15 if 2<fs<3.6 and not 5<t<9 else 0)
    for i,q in enumerate(S_):
        if t<=q[1] or i==len(S_)-1:
            if t>=q[0]:return LF_[i][0],d(i)
            e=sm5((t-S_[i-1][1])/(q[0]-S_[i-1][1]));return LF_[i-1][0]+(LF_[i][0]-LF_[i-1][0])*e,d(i-1)+(d(i)-d(i-1))*e
cd=bpy.data.cameras.new('cam');cam=link(bpy.data.objects.new('cam',cd));sc.camera=cam;cd.sensor_fit='VERTICAL';cd.sensor_height=36;cd.lens=35;cd.clip_start=.05;cd.clip_end=3000;cd.dof.use_dof=True;cam.rotation_mode='QUATERNION';lq=None
HIT=((8.0,.020),(27.02,.006),(40.0,.003))
for i in range(NF):
    t=i/FPS;c,g_,fs_=cam_at(t);dr=.0045 if fs_<10 else .15
    c=c+V((math.sin(t*.9)*dr+math.sin(t*2.1+1)*dr*.4,math.sin(t*.7+2)*dr,math.sin(t*1.1+.5)*dr*.8));g_=g_+V((math.sin(t*.8+3)*dr*.7,0,math.sin(t*1.3)*dr*.6))
    for h,a in HIT:
        if 0<=t-h<.5:g_=g_+V((math.sin((t-h)*70)*.5,0,math.cos((t-h)*62)))*a*math.exp(-(t-h)*9)
    q=(g_-c).to_track_quat('-Z','Y')
    if lq and lq.dot(q)<0:q.negate()
    lq=q.copy();cam.location=c;cam.rotation_quaternion=q;cam.keyframe_insert('location',frame=i+1);cam.keyframe_insert('rotation_quaternion',frame=i+1);cd.lens,cd.dof.focus_distance=lensfocus(t,c,g_);cd.keyframe_insert('lens',frame=i+1);cd.dof.keyframe_insert('focus_distance',frame=i+1);cd.dof.aperture_fstop=fs_;cd.dof.keyframe_insert('aperture_fstop',frame=i+1)
vs_=sc.view_settings;vs_.view_transform='AgX';vs_.look='AgX - Medium High Contrast'
EXP=[(0,.55),(9,.55),(9.8,.85),(12.3,.85),(13,.62),(24.6,.80),(25.5,1.35),(29,1.35),(30,1.0),(41,1.0),(41.9,1.3),(48.3,1.3),(49.6,1.15),(52.6,1.1),(54,.55),(DUR,.55)]
for t,v in EXP:vs_.exposure=v;vs_.keyframe_insert('exposure',frame=fr(t))
for o in bpy.data.objects:                               # only the camera and props blur; people stay crisp
    if o.type=='MESH' and any(m.type in('ARMATURE',) for m in o.modifiers):
        try:o.cycles.use_deform_motion=False
        except Exception:pass
    if o.name.startswith(('rice','s1','s2','s3','s4','s5')):o.cycles.use_deform_motion=False
import pickle;sc['streams']=1
pickle.dump([{k:v for k,v in s.items() if k in('n','te','p','v','sp','B','a','d')}|{'name':s['o'].name,'lv':None} for s in G.ST],open(A+'/streams.pkl','wb'))
json.dump(dict(s1=[lv1,0],s2=[lv2,0],s3=[lv3,.25],s4=[lv3,.25],JZ=JZ,F=F),open(A+'/streams.json','w'))
bpy.ops.wm.save_as_mainfile(filepath=A+'/film.blend',compress=False);print('SAVED',round(time.time()-T0,1),os.path.getsize(A+'/film.blend')//2**20,'MB')
