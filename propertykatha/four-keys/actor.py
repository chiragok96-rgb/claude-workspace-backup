# People: pose library and keyframing. Units are in the person's own height, facing -Y.
import bpy,math,os,random
from mathutils import Vector as V,Matrix as M,Quaternion as Q
import body as B
from kit import *
FPS=24
fr=lambda t:t*FPS+1
R_=math.radians
SKIP=('toe','tongue','special','levator','risorius','temporalis','oris','breast')
def fcs(o):
    a=o.animation_data.action
    try:return [f for l in a.layers for s in l.strips for b in s.channelbags for f in b.fcurves]
    except AttributeError:return list(a.fcurves)
class Actor:
    def __init__(s,n,seed=1):
        s.n=n;s.rg=random.Random(seed)
        with bpy.data.libraries.load(f'{A}/cast/{n}_s.blend') as(a,b):b.objects=a.objects
        for o in b.objects:link(o)
        s.obs=list(b.objects);s.r=bpy.data.objects[n+'_rig'];s.body=bpy.data.objects[n];s.h=s.r.data.bones['head'].tail_local.z/1.72;s.r.rotation_mode='XYZ';B.reset(s.r);s.bones=[b.name for b in s.r.pose.bones if not b.name.startswith(SKIP) and not b.name.startswith(('orbicularis','oculi','jaw'))];s.last={};s.cache={};s.blinks=[]
        s.undress()
        import hair;hair.grow(s)
        if n in('elder','sister'):s.lay()
        if n=='sister':s.jewels()
        for o in s.obs:
            if o.type=='MESH':
                for m in o.modifiers:
                    if m.type=='SUBSURF':m.levels=0
    def undress(s):
        "take away whatever lies under a garment, so nothing can ever show through the cloth"
        from mathutils.bvhtree import BVHTree;import numpy as np,bmesh
        T=lambda o:BVHTree.FromPolygons([v.co[:] for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
        G=[o for o in s.obs if o.type=='MESH' and any(k in o.name for k in('shirt','suit','pants','dhoti','saree'))];tr=[(T(o),any(k in o.name for k in('dhoti','saree'))) for o in G]
        def cut(o,cov,rings):
            nb=[[] for _ in o.data.vertices]
            for e in o.data.edges:p,q=e.vertices;nb[p].append(q);nb[q].append(p)
            for _ in range(rings):cov=np.array([cov[i] and all(cov[j] for j in nb[i]) for i in range(len(cov))])
            g=bmesh.new();g.from_mesh(o.data);g.verts.ensure_lookup_table();bmesh.ops.delete(g,geom=[g.verts[i] for i in np.nonzero(cov)[0]],context='VERTS');g.to_mesh(o.data);g.free();return int(cov.sum())
        c=[]
        for v in s.body.data.vertices:
            k=False
            for t,wide in tr:
                if wide and abs(v.co.x)>.24:continue
                k=k or t.ray_cast(v.co+v.normal*.0003,v.normal,.25 if wide else .06)[0] is not None or t.ray_cast(v.co,-v.normal,.014)[0] is not None
            c.append(k and v.co.z<1.55*s.h)
        r=[cut(s.body,np.array(c),2)]
        for o in s.obs:
            if o.type=='MESH' and 'shoes' in o.name:r.append(cut(o,np.array([v.co.z>.135 for v in o.data.vertices]),0))
        up=[o for o in G if 'polo' in o.name];lo=[o for o in G if any(k in o.name for k in('pants','dhoti'))]
        if up and lo:                                     # trousers end just above the hem of the shirt
            hem=float(np.percentile([v.co.z for v in up[0].data.vertices if abs(v.co.x)<.12],3));lo[0].data=lo[0].data.copy();r.append(cut(lo[0],np.array([v.co.z>hem+.035 for v in lo[0].data.vertices]),0))
        print('UNDRESS',s.n,r)
    def lay(s):
        "rest the shoulder cloth on the garments: let the free end hang straight, and keep every point outside what is under it"
        from mathutils.bvhtree import BVHTree;import numpy as np
        c=[o for o in s.obs if o.name.endswith(('gamucha','pallu'))][0];U=[BVHTree.FromPolygons([v.co[:] for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons]) for o in s.obs if o.type=='MESH' and (o is s.body or any(k in o.name for k in('shirt','dhoti','saree')))]
        P=np.array([v.co[:] for v in c.data.vertices])
        if c.name.endswith('pallu'):
            bk=(P[:,1]>-.03)&(P[:,2]<1.26)&(P[:,0]>.02)
            for z in np.arange(.3,1.28,.02):
                m=bk&(abs(P[:,2]-z)<=.01);k=max(0,min(1,(1.26-z)/.10))
                if m.any():P[m,0]+=(.105-P[m,0].mean())*k;P[m,1]=np.maximum(P[m,1],.05)+.05*k
        nb=[[] for _ in P]
        for e in c.data.edges:a,b=e.vertices;nb[a].append(b);nb[b].append(a)
        for it in range(8):
            for i,p in enumerate(P):
                for t in U:
                    h=t.find_nearest(V(p),.12)
                    if h[0] is not None:
                        g=(V(p)-h[0]).dot(h[1]);K_=.011
                        if g<K_ and (V(p)-h[0]).length<.09:p+=np.array(h[1])*(K_-g)
            if it<6:P=np.array([.55*P[i]+.45*P[nb[i]].mean(0) if nb[i] else P[i] for i in range(len(P))])
        c.data.vertices.foreach_set('co',P.astype(np.float32).ravel());c.data.update()
        for g in ('clavicle.L','clavicle.R'):pass
    def pin_to(s,o,bone):
        b=s.r.data.bones[bone];bpy.context.view_layer.update();w=o.matrix_world.copy();o.parent=s.r;o.parent_type='BONE';o.parent_bone=bone;o.matrix_parent_inverse=(s.r.matrix_world@s.r.pose.bones[bone].matrix@M.Translation((0,b.length,0))).inverted();o.matrix_basis=w;s.obs.append(o)
    def jewels(s):
        "gold ear drops, and red and gold bangles"
        hd=s.r.data.bones['head'].head_local;vs=[v.co for v in s.body.data.vertices if hd.z+.015<v.co.z<hd.z+.075];g=MT('gold')
        for x in(1,-1):
            e=max((v for v in vs if abs(v.y-hd.y)<.05),key=lambda v:v.x*x-.6*(v.z-hd.z));o=lathe('ear',[(.0008,0),(.0022,-.002),(.0012,-.005),(.0055,-.012),(.0066,-.017),(.0030,-.018),(.0008,-.021)],g,None,tuple(e+V((x*.001,-.001,-.001))),seg=20);s.pin_to(o,'head')
        for sd in'LR':
            a,b=s.r.data.bones['lowerarm02.'+sd].head_local,s.r.data.bones['wrist.'+sd].head_local;d=(b-a).normalized();q=d.to_track_quat('Z','Y')
            for i in range(6):
                c=a.lerp(b,.60)+d*(i*.0052);rr=[(v.co-c) for v in s.body.data.vertices if abs((v.co-c).dot(d))<.012 and (v.co-c).length<.06];ce=c+sum(rr,V())/max(1,len(rr));L_=sorted((v+c-ce).length for v in rr);R=min(.0345,L_[int(len(L_)*.8)]+.0040)
                o=tube('ban',arc(R,0,2*PI,40,lambda u,w_:(u,w_,0))[:-1],.0019,g if i in(0,5,2) else mat('bangle',(.42,.015,.02),.25,coat=.6),None,8,True);o.location=ce;o.rotation_euler=q.to_euler();s.pin_to(o,'lowerarm02.'+sd)
    def stance(s):
        "weight on one leg, hip and shoulders tilted against each other, the way people really stand"
        sd,k=STANCE.get(s.n,('L',.7));x=1 if sd=='L' else -1;r=s.r;ft={q:(r.data.bones['foot.'+q].head_local.copy(),r.data.bones['toe3-1.'+q].head_local-r.data.bones['foot.'+q].head_local) for q in'LR'}
        B.turn(r,'root',Q((0,1,0),R_(2.6*k*x)))
        for q in'LR':
            f=q==sd;t=ft[q][0]+(V((x*.050*k,-.075*k,0)) if f else V((0,0,0)));B.ik(r,q,t,(x*.25 if f else 0,-1,0),('upperleg01','lowerleg01','foot'));d=Q((0,0,1),R_(x*13*k))@ft[q][1] if f else ft[q][1];B.aim(r,'foot.'+q,'toe3-1.'+q,d)
        B.turn(r,'spine05',Q((0,1,0),R_(-2.2*k*x)));B.turn(r,'spine03',Q((0,1,0),R_(-2.6*k*x))@Q((0,0,1),R_(2*k*x)));B.turn(r,'spine01',Q((0,1,0),R_(1.2*k*x)));B.turn(r,'head',Q((0,1,0),R_(2.4*k*x)))
        for q,y in(('L',1),('R',-1)):B.turn(r,'upperarm01.'+q,Q((1,0,0),R_(-5*(1 if q==sd else -.4))));B.turn(r,'lowerarm01.'+q,Q((1,0,0),R_(-9 if q==sd else -4)))
    def smile(s,t,v):
        for b,d in FACE:
            for sd in'LR':
                n=b+'.'+sd;p=s.r.pose.bones[n];w=V((d[0]*(1 if sd=='L' else -1),d[1],d[2]))*v;p.location=s.r.data.bones[n].matrix_local.to_3x3().inverted()@w;p.keyframe_insert('location',frame=fr(t))
    def P(s,x,y,z):return V((x,y,z))*s.h
    def quats(s,fn):
        k=fn if isinstance(fn,str) else fn.__name__
        if k not in s.cache:
            B.reset(s.r);s.stance();(POSES[fn] if isinstance(fn,str) else fn)(s);s.cache[k]={b:s.r.pose.bones[b].matrix_basis.to_quaternion() for b in s.bones}
        return s.cache[k]
    def pose(s,t,fn):
        q=s.quats(fn)
        for b,v in q.items():
            l=s.last.get(b);v=v.copy()
            if l and l.dot(v)<0:v.negate()
            s.last[b]=v;p=s.r.pose.bones[b];p.rotation_quaternion=v;p.keyframe_insert('rotation_quaternion',frame=fr(t),group=b)
    def seq(s,*ks):
        for t,f in ks:s.pose(t,f)
    def at(s,t,w,rz,hold=True):
        s.r.location=w;s.r.rotation_euler.z=rz;s.r.keyframe_insert('location',frame=fr(t));s.r.keyframe_insert('rotation_euler',index=2,frame=fr(t))
        if hold:
            for f in fcs(s.r):
                if f.data_path in('location','rotation_euler'):
                    k=min(f.keyframe_points,key=lambda k:abs(k.co.x-fr(t)));k.interpolation='CONSTANT'
    def walk(s,t0,t1,p0,p1,rz,arm='stand',steps=None,rz1=None):
        "real steps: the planted foot stays where it is on the ground"
        p0,p1=V(p0),V(p1);D=(p1-p0).length;n=steps or max(1,round(D/.62));rz1=rz if rz1 is None else rz1;N=int((t1-t0)*FPS/1.5)
        for i in range(N+1):
            u=i/N;e=u*u*(3-2*u);p=p0.lerp(p1,e);ph=e*n;s.at(t0+(t1-t0)*u,p,rz+(rz1-rz)*e,False);B.reset(s.r);POSES[arm](s);st=D/n;d=(p1-p0).normalized();c,sn=math.cos(-rz-(rz1-rz)*e),math.sin(-rz-(rz1-rz)*e);ld=V((d.x*c-d.y*sn,d.x*sn+d.y*c,0))
            for k,sd in enumerate('LR'):
                # each foot lands every second step
                q=(ph+k)/2;m=math.floor(q);f=q-m;x0=2*m-k-.0;swing=max(0,min(1,(f-.5)*2));sw=swing*swing*(3-2*swing)
                pos=max(0,min(n,(2*m-k)+ .0+ sw*2+ .5));off=(pos-ph)*st;off=max(-st*1.0,min(st*1.0,off));w=math.sin(math.pi*u)**.4 if 0<u<1 else 0;off*=w;lift=.09*math.sin(math.pi*swing)*w
                ft=s.r.data.bones['foot.'+sd].head_local+ld*off+V((0,0,lift));B.ik(s.r,sd,ft,(0,-1,.0),('upperleg01','lowerleg01','foot'));tl=.5*math.sin(math.pi*min(1,swing*1.2))*w
                f0=B.seg(s.r,'foot.'+sd,'toe3-1.'+sd);rest=s.r.data.bones['toe3-1.'+sd].head_local-s.r.data.bones['foot.'+sd].head_local;tgt=rest.copy();tgt.z-=tl*.12;B.aim(s.r,'foot.'+sd,'toe3-1.'+sd,tgt)
                a='R' if sd=='L' else 'L'
                if arm=='stand':B.turn(s.r,'upperarm01.'+a,Q((1,0,0),off/st*.38))
            for b in s.bones:
                v=s.r.pose.bones[b].matrix_basis.to_quaternion();l=s.last.get(b)
                if l and l.dot(v)<0:v.negate()
                s.last[b]=v;p_=s.r.pose.bones[b];p_.rotation_quaternion=v;p_.keyframe_insert('rotation_quaternion',frame=fr(t0+(t1-t0)*u),group=b)
        for f in fcs(s.r):                                # stand still once arrived
            if f.data_path in('location','rotation_euler'):min(f.keyframe_points,key=lambda k:abs(k.co.x-fr(t1))).interpolation='CONSTANT'
    def life(s,t0,t1):
        "breathing, small weight shifts, blinking"
        for f in fcs(s.r):
            for b,k in(('spine03',.006),('spine01',.008),('neck02',.010),('head',.012),('upperarm01.L',.006),('upperarm01.R',.006),('spine05',.003)):
                if f'"{b}"' in f.data_path and 'quaternion' in f.data_path and f.array_index>0:
                    m=f.modifiers.new('NOISE');m.scale=s.rg.uniform(34,60);m.strength=k*2;m.phase=s.rg.uniform(0,900);m.depth=0
        r=s.r;B.reset(r);lids=[]
        for sd in'LR':
            e=r.pose.bones['eye.'+sd].head.copy()
            for b,a in(('orbicularis03.',LID),('orbicularis04.',-LID*.22)):
                B.turn(r,b+sd,Q((1,0,0),a),e);p=r.pose.bones[b+sd];lids.append((p,p.matrix_basis.to_translation(),p.matrix_basis.to_quaternion()))
        for p,l,q in lids:p.location=l*REST;p.rotation_quaternion=Q().slerp(q,REST);p.keyframe_insert('location',frame=0);p.keyframe_insert('rotation_quaternion',frame=0)
        B.reset(r);t=t0+s.rg.uniform(.6,1.8)
        while t<t1:
            for p,l,q in lids:
                for dt,w in((-.10,REST),(-.03,1),(.03,1),(.15,REST)):p.location=l*w;p.rotation_quaternion=Q().slerp(q,w);p.keyframe_insert('location',frame=fr(t+dt));p.keyframe_insert('rotation_quaternion',frame=fr(t+dt))
            t+=s.rg.uniform(2.2,4.2)
    def pinch(s,sd):
        p=s.r.pose.bones;return s.r.matrix_world@((p['finger1-3.'+sd].tail+p['finger2-3.'+sd].tail)/2)
STANCE=dict(elder=('L',.75),sister=('R',.7),brother=('R',1.),seller=('L',1.),buyer=('L',.9),clerk=('R',.6),lawyer=('L',.8))
FACE=(('levator05',(.0035,.0010,.0045)),('oris03',(.0030,.0012,.0040)),('oris07',(.0030,.0010,.0035)),('risorius03',(.0030,.0,.0050)),('risorius02',(.0010,-.0015,.0025)))
LID=R_(30);REST=.24
def look(s,yaw,pitch=0,lean=0,eyes=.35):
    "turn neck, head and eyes together; + yaw = to the person's left (+X), + pitch = down"
    for b,k in(('spine02',.10),('spine01',.10),('neck01',.18),('neck02',.17),('head',.45)):B.turn(s.r,b,Q((0,0,1),R_(yaw)*k)@Q((1,0,0),R_(pitch)*(k if b in('neck01','neck02','head') else 0)))
    for sd in'LR':B.turn(s.r,'eye.'+sd,Q((0,0,1),R_(yaw)*eyes*.5)@Q((1,0,0),R_(pitch)*eyes*.5))
    if lean:B.turn(s.r,'spine04',Q((1,0,0),R_(lean)))
def arm(s,sd,tgt,pole=None,fwd=(0,-1,0),palm=None,cu=12,th=(14,10)):
    x=1 if sd=='L' else -1;B.ik(s.r,sd,s.P(*tgt),pole or (x*.45,.35,-1));B.hand(s.r,sd,fwd,palm or (-x,0,0));B.curl(s.r,sd,cu,th)
PIN=((38,58,66,70),(40,16))
def hold(s,sd='R',up=1.20,fw=.30,out=.17):
    "a key held up between finger and thumb, in front of the chest"
    x=1 if sd=='L' else -1;arm(s,sd,(x*out,-fw,up),(x*.6,.25,-1),(-x*.22,-.62,.62),(-x*.95,-.2,.12),PIN[0],PIN[1])
    if s.n=='elder':arm(s,'L',(.055,.225,.95),(.8,.5,-.3),(-.9,.1,-.35),(.1,.95,0),(24,30,36,40),(16,12))
    if s.n=='sister':arm(s,'L',(-.03,-.225,1.07),(.8,.25,-1),(-.96,-.2,.05),(.05,.85,-.45),(22,26,30,32),(12,10))
def soft(s,sd):
    x=1 if sd=='L' else -1;B.turn(s.r,'upperarm01.'+sd,Q((1,0,0),R_(-3)))
def p_stand(s):pass
def p_key(s):hold(s);look(s,0,4)
def p_keyup(s):hold(s,up=1.36,fw=.31,out=.20);look(s,0,0)
def p_keyL(s):hold(s);look(s,38,2,0)
def p_keyR(s):hold(s);look(s,-38,2,0)
def p_keyhi(s):hold(s,up=1.70,fw=.24,out=.29);look(s,0,-4)
def p_keymid(s):hold(s,up=1.44,fw=.22,out=.36);look(s,0,0)
def p_keylow(s):hold(s,up=1.02,fw=.27);look(s,0,6)
def p_give(s):arm(s,'L',(.34,-.44,1.10),(.5,.3,-1),(.55,-.80,.12),(-.45,-.25,-.85),PIN[0],PIN[1]);look(s,42,10,3)
def p_reach(s):arm(s,'R',(-.30,-.44,1.02),(-.5,.3,-1),(-.55,-.82,.10),(.10,.0,1),(14,18,22,26),(4,6));look(s,-40,12,3)
def p_took(s):arm(s,'R',(-.20,-.36,1.08),(-.5,.3,-1),(-.1,-.75,.45),(.95,.0,.2),PIN[0],PIN[1]);look(s,-14,22,2)
def p_unlock(s):arm(s,'R',(-.36,-.20,1.03),(-.3,.5,-1),(-.98,-.12,.02),(.12,-.75,-.55),PIN[0],PIN[1]);look(s,-58,16,2)
def p_push(s):arm(s,'R',(-.34,-.22,1.18),(-.3,.4,-1),(-.55,-.35,.75),(-.85,.0,-.35),(10,12,15,18),(8,6));look(s,-52,8,5)
def p_stop(s):arm(s,'L',(.20,-.42,1.26),(.6,.2,-1),(.05,-.18,.98),(.15,-.98,-.15),(4,5,8,12),(2,4));look(s,30,10)
def p_stopR(s):arm(s,'R',(-.20,-.42,1.26),(-.6,.2,-1),(-.05,-.18,.98),(-.15,-.98,-.15),(4,5,8,12),(2,4));look(s,-30,10)
def p_reachdown(s):arm(s,'L',(.24,-.52,.98),(.5,.3,-1),(.05,-.90,-.42),(-.2,.3,-.93),(16,20,24,28),(10,10));look(s,14,24,8)
def p_join(s):
    for sd,x in(('L',1),('R',-1)):arm(s,sd,(x*.035,-.27,.98),(x*.8,.2,-1),(-x*.62,-.55,-.45),(-x*.35,.25,-.9),(26,30,34,38),(14,12))
    look(s,0,6)
def p_worry(s):
    p_join(s);look(s,-24,14)
def p_down(s):look(s,0,22,2)
def p_lookL(s):look(s,34,4)
def p_lookR(s):look(s,-34,4)
def p_chin(s):arm(s,'R',(-.075,-.215,1.40),(-.5,-.2,-1),(.20,-.05,.95),(.35,.85,.2),(52,64,72,76),(18,14));arm(s,'L',(-.07,-.24,1.02),(.8,.2,-1),(-.95,-.2,.1),(0,.5,-.85),(28,30,34,36),(14,12));look(s,-4,18)
def p_stampup(s):arm(s,'R',(-.13,-.44,1.20),(-.7,.3,-.7),(.12,-.80,-.55),(.25,.55,-.80),(50,54,58,62),(34,20));arm(s,'L',(.17,-.46,.985),(.6,.3,-1),(-.15,-.95,-.10),(0,.1,-1),(6,6,7,9),(6,4));look(s,-8,30,7)
def p_stampdn(s):arm(s,'R',(-.105,-.50,1.055),(-.7,.3,-.7),(.12,-.80,-.55),(.25,.55,-.80),(50,54,58,62),(34,20));arm(s,'L',(.17,-.46,.985),(.6,.3,-1),(-.15,-.95,-.10),(0,.1,-1),(6,6,7,9),(6,4));look(s,-8,32,9)
def p_offer(s):arm(s,'R',(-.22,-.40,1.08),(-.7,.3,-1),(-.30,-.90,.12),(.25,.1,.95),(8,11,15,19),(-4,2));look(s,-20,8,2)
def p_offerL(s):arm(s,'L',(.22,-.40,1.08),(.7,.3,-1),(.30,-.90,.12),(-.25,.1,.95),(8,11,15,19),(-4,2));look(s,22,8,2)
def p_point(s):arm(s,'R',(-.10,-.46,1.02),(-.7,.3,-1),(.10,-.88,-.42),(.35,.2,-.9),(4,62,70,74),(36,24));look(s,-6,28,6)
def p_nod(s):p_join(s);look(s,0,20)
POSES={k[2:]:v for k,v in list(globals().items()) if k.startswith('p_')}
