# Dhoti, saree, pallu and gamucha: woven cloth dropped on the body by Blender's cloth solver, then bound to the skeleton.
import bpy,math,numpy as np,bmesh,os
from mathutils import Vector as V,kdtree
from mathutils.bvhtree import BVHTree
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));TX=H+'/assets/made';os.makedirs(TX,exist_ok=True)
def img(n,a):
    f=f'{TX}/{n}.png';Image.fromarray(a.clip(0,255).astype('uint8')).save(f);i=bpy.data.images.load(f);i.pack();return i
def fabric(n,im,rough=.85,weave=900,sheen=.25,uvs=1,trans=.0):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];N=nt.nodes.new;L=nt.links.new;t=N('ShaderNodeTexImage');t.image=im;t.extension='REPEAT';L(t.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=rough;p.inputs['Sheen Weight'].default_value=sheen;p.inputs['Specular IOR Level'].default_value=.15
    w=N('ShaderNodeTexWave');w.inputs['Scale'].default_value=weave/6.3;tc=N('ShaderNodeTexCoord');L(tc.outputs['UV'],w.inputs[0]);bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.001;L(w.outputs[1],bp.inputs['Height']);L(bp.outputs[0],p.inputs['Normal']);return m
s2=lambda c:(np.array(c)**(1/2.2)*255)
def grain(a,k=5,seed=1):
    r=np.random.default_rng(seed);h,w=a.shape[:2];return a+(r.normal(0,k,(h,1,1))+r.normal(0,k,(1,w,1))+r.normal(0,k*.7,(h,w,1)))
def woven(n,c,border,bw=.035):
    h,w=1024,1024;a=np.ones((h,w,3))*s2(c);v=(np.arange(h)/h)[:,None,None];b=(1-v<bw)|((1-v>bw*1.35)&(1-v<bw*1.6));a=np.where(b,s2(border),a);return fabric(n,img(n,grain(a,4)))
def gamucha(n):
    h,w=1024,512;a=np.ones((h,w,3))*s2((.62,.045,.03));y,x=np.mgrid[0:h,0:w]
    for q in(x%64<9,y%64<9):a=np.where(q[...,None],a*.55+.45*s2((.85,.8,.68)),a)
    a=np.where(((x<26)|(x>w-26))[...,None],s2((.86,.8,.66)),a);return fabric(n,img(n,grain(a,7)),rough=.92)
def sambalpuri(n):
    "ikat field with a temple border: u runs along the cloth, v from hem (0) to top (1)"
    h,w=1024,2048;im=Image.new('RGB',(w,h),tuple(int(q) for q in s2((.035,.12,.075))));d=ImageDraw.Draw(im);gold=tuple(int(q) for q in s2((.72,.42,.10)));red=tuple(int(q) for q in s2((.42,.035,.025)));iv=tuple(int(q) for q in s2((.78,.70,.52)))
    for j in range(0,9):
        for i in range(0,16):
            x=i*128+(64 if j%2 else 0);y=60+j*84
            d.polygon([(x,y-18),(x+22,y),(x,y+18),(x-22,y)],outline=iv);d.polygon([(x,y-8),(x+10,y),(x,y+8),(x-10,y)],fill=gold)
    B=h-190;d.rectangle((0,B,w,h),fill=red);d.rectangle((0,B+8,w,B+16),fill=gold);d.rectangle((0,h-40,w,h-12),fill=gold)
    for i in range(0,w,64):
        d.polygon([(i,B),(i+32,B-54),(i+64,B)],fill=red);d.polygon([(i+20,B-6),(i+32,B-30),(i+44,B-6)],fill=gold);d.polygon([(i+32,B+40),(i+56,B+84),(i+32,B+128),(i+8,B+84)],fill=iv);d.polygon([(i+32,B+58),(i+46,B+84),(i+32,B+110),(i+18,B+84)],fill=red)
    im=im.filter(ImageFilter.GaussianBlur(1.6));a=np.asarray(im).astype(float);r=np.random.default_rng(4);sh=r.integers(-3,4,h)      # ikat threads bleed sideways
    a=np.stack([np.roll(a[i],sh[i],0) for i in range(h)]);return fabric(n,img(n,grain(a,6)),rough=.62,sheen=.35)
def collider(coll):
    o=bpy.data.objects.new('_coll',coll);bpy.context.scene.collection.objects.link(o)
    k=o.modifiers.new('c','COLLISION');o.collision.thickness_outer=.004;o.collision.cloth_friction=12;o.collision.damping=.6;return o
def run(o,pin,frames,coll,quality=7,stiff=12,bend=.4,mass=.25,selfc=True,air=1.5,pressure=None):
    sc=bpy.context.scene;sc.frame_start=1;sc.frame_end=frames+2;co=collider(coll);g=o.vertex_groups.new(name='pin')
    for i,w in pin.items():g.add([i],w,'REPLACE')
    m=o.modifiers.new('cl','CLOTH');s=m.settings;s.quality=quality;s.mass=mass;s.air_damping=air;s.tension_stiffness=stiff;s.compression_stiffness=stiff;s.shear_stiffness=stiff*.5;s.bending_stiffness=bend;s.vertex_group_mass='pin';s.pin_stiffness=5;m.collision_settings.distance_min=.004;m.collision_settings.collision_quality=3;m.collision_settings.use_self_collision=selfc;m.collision_settings.self_distance_min=.004
    m.point_cache.frame_end=frames+2
    for f in range(1,frames+1):sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);o.modifiers.clear();o.data=me;o.vertex_groups.clear();bpy.data.objects.remove(co);sc.frame_set(1)
def grid(name,P,uv,mat,close=False):
    nu,nv=len(P),len(P[0]);bm=bmesh.new();vs=[[bm.verts.new(P[i][j]) for j in range(nv)] for i in range(nu)];L=bm.loops.layers.uv.new('UVMap')
    for i in range(nu if close else nu-1):
        for j in range(nv-1):
            k=(i+1)%nu;f=bm.faces.new((vs[i][j],vs[k][j],vs[k][j+1],vs[i][j+1]))
            for lp,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))):lp[L].uv=uv(a,b)
    me=bpy.data.meshes.new(name);bm.to_mesh(me);me.materials.append(mat);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);return o,nu,nv
def finish(o,b,r,legs=False):
    "bind to the skeleton: take the weights of the nearest skin"
    kd=kdtree.KDTree(len(b.data.vertices))
    for v in b.data.vertices:kd.insert(v.co,v.index)
    kd.balance();gn={g.index:g.name for g in b.vertex_groups};ok={x.name for x in r.data.bones};acc=[]
    for v in o.data.vertices:
        w={}
        for co,i,d in kd.find_n(v.co,10):
            k=1/(d+.01)
            for g in b.data.vertices[i].groups:
                n=gn.get(g.group)
                if n in ok:w[n]=w.get(n,0)+g.weight*k
        for n in list(w):
            if n.startswith(('lowerarm','upperarm','wrist','finger','meta')):w[n]=0     # hanging hands must not drag cloth
        for n in list(w):
            if n.startswith(('upperarm','lowerarm','wrist','finger','metacarpal')):w['spine02']=w.get('spine02',0)+w.pop(n);continue
            if n.startswith(('clavicle','shoulder')):w['spine01']=w.get('spine01',0)+w[n]*.85;w[n]*=.15
        t=sum(w.values())
        if t<1e-6:w={'spine01':1};t=1
        acc.append({n:x/t for n,x in w.items() if x/t>.02})
    if legs:pass
    gs={}
    for i,w in enumerate(acc):
        for n,x in w.items():
            if n not in gs:gs[n]=o.vertex_groups.new(name=n)
            gs[n].add([i],x,'REPLACE')
    m=o.modifiers.new('Armature','ARMATURE');m.object=r;s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=1;so=o.modifiers.new('t','SOLIDIFY');so.thickness=.0016;so.offset=1;o.parent=r;o['wear']=1
def ring(coll,z,n,pad=.012,body=lambda v:True,band=.02):
    pts=np.array([v.co[:] for v in coll.vertices if abs(v.co.z-z)<band and abs(v.co.x)<.27]);c=np.array([0,pts[:,1].mean()]);d=pts[:,:2]-c;rad=np.zeros(n)
    dirs=np.array([[math.sin(2*math.pi*i/n),-math.cos(2*math.pi*i/n)] for i in range(n)]);rad=np.max(d@dirs.T,axis=0)+pad;return c,dirs,rad                       # support function: a tight convex belt
def skirt(b,coll,r,name,top,bot,mat,pleat):
    n,nv=200,64;wz=np.linspace(top,bot,nv);hip=r.data.bones['upperleg01.L'].head_local.z-.03;P=[[None]*nv for _ in range(n)]
    R=[ring(coll,min(max(z,hip-.06),top),n,.010) for z in wz];amp,k=pleat
    for i in range(n):
        th=2*math.pi*i/n;fr=math.exp(-(min(th,2*math.pi-th)/.42)**2)
        for j in range(nv):
            c,d,rad=R[j];u=j/(nv-1);fl=.012+.045*u;w=math.sin(th*k*6)*.017*fr*min(1,u*6+.35)*amp+math.sin(th*11+1.3)*.0045*u*(1-fr);q=(rad[i]+fl*min(1,u*3)*.7+w+.010*fr);P[i][j]=(c[0]+d[i][0]*q,c[1]+d[i][1]*q,wz[j])
    o,nu,nv=grid(name,P,lambda a,bb:(a/n*2.2,1-bb/(nv-1)),mat,close=True)
    # v=0 at the hem in the art (image bottom)
    run(o,{i*nv+j:1. if j<2 else .6 for i in range(nu) for j in range(3)},46,coll);finish(o,b,r,True);return o
def strip(b,coll,r,name,kind,mat):
    "a length of cloth laid over the left shoulder"
    bv=BVHTree.FromPolygons([v.co[:] for v in coll.vertices],[p.vertices[:] for p in coll.polygons]);Jt=lambda n:r.data.bones[n].head_local
    sh=Jt('upperarm01.L');nk=Jt('neck01');wa=Jt('spine05').z+.05;sx=nk.x+(sh.x-nk.x)*(.50 if kind=='gamucha' else .60);dn=lambda x,y:(lambda h:h[0].z if h[0] else None)(bv.ray_cast(V((x,y,nk.z+.075)),V((0,0,-1))));top=max(z for z in(dn(sx+q,sh.y+k) for q in(-.02,0,.02) for k in(-.03,-.015,0,.015,.03)) if z)
    hw=max(v.co.x for v in coll.vertices if abs(v.co.z-wa)<.03)
    def surf(x,z,front):
        h=bv.ray_cast(V((x,-1 if front else 1,z)),V((0,1 if front else -1,0)));return h[0].y if h[0] else None
    if kind=='gamucha':
        half=.062;ks=[(sx-.0,'f',top-.42),(sx,'f',top-.05),(sx,'t',top),(sx,'b',top-.05),(sx+.0,'b',top-.40)];wid=22
        path=[];
        for z in np.linspace(top-.40,top-.035,34):path.append((sx-.012*(top-z)/.4,'f',z))
        for a in np.linspace(0,math.pi,14)[1:-1]:path.append((sx,'a',a))
        for z in np.linspace(top-.035,top-.36,30):path.append((sx,'b',z))
    else:
        half=.085;wid=34;path=[]
        for u in np.linspace(0,1,46):path.append((-hw*.72+(sx+hw*.72)*u**.85,'f',wa+.0+(top-.04-wa)*u))
        for a in np.linspace(0,math.pi,14)[1:-1]:path.append((sx,'a',a))
        for z in np.linspace(top-.04,top-.88,60):path.append((sx-.02,'b',z))
    P=[];lastf=surf(sx,top-.04,True) or -.05;lastb=surf(sx,top-.04,False) or .06
    for i,(x,k,z) in enumerate(path):
        row=[]
        for j in range(wid):
            s=(j/(wid-1)-.5)*2;fold=.006*math.sin(j*math.pi/ (2.2 if kind=='gamucha' else 2.6))
            if k=='a':
                yy=(lastf+lastb)/2-math.cos(z)*(lastb-lastf)/2*1.12;px=x+s*half*.80;zz=dn(px,yy);zz=(zz if zz and zz>top-.09 else top-.045)+.010;row.append((px,yy,zz+abs(fold)*.8));continue
            f=k=='f';dx,dz=s*half,0
            if kind=='pallu' and f:
                u=i/45;an=math.atan2(top-wa,sx+hw*.72);w=half*(1.75-.85*u);dx,dz=-math.sin(an)*s*w,math.cos(an)*s*w
            px,pz=x+dx,z+dz
            if kind=='pallu' and f:px=max(px,-hw+.012)
            if pz>top-.03:pz=top-.03
            y=surf(px,max(pz,.86),f);y=(y if y is not None else (lastf if f else lastb));row.append((px,y+(-1 if f else 1)*(.016+fold),pz))
        P.append(row)
    for _ in range(3):                                   # smooth the starting sheet
        A=np.array(P);A[1:-1]=.25*A[:-2]+.5*A[1:-1]+.25*A[2:];A[:,1:-1]=.25*A[:,:-2]+.5*A[:,1:-1]+.25*A[:,2:];P=A.tolist()
    n=len(P);o,nu,nv=grid(name,P,(lambda a,bb:(bb/(wid-1),a/(n-1)*2)) if kind=='gamucha' else (lambda a,bb:(a/(n-1)*1.1,bb/(wid-1))),mat)
    pin={}
    if kind=='pallu':
        for i in range(0,4):
            for j in range(wid):pin[i*nv+j]=1.
        for i in range(44,52):
            for j in range(0,wid):pin[i*nv+j]=.6
    else:
        for i in range(33,48):
            for j in range(3,19):pin[i*nv+j]=.9
    run(o,pin,40,coll,stiff=8,bend=.15,mass=.18)
    for _ in range(3):                                   # nothing underneath may show through
        for v in o.data.vertices:
            h=bv.find_nearest(v.co)
            if h[0] is not None:
                g=(v.co-h[0]).dot(h[1]);k=.0085
                if g<k and (v.co-h[0]).length<.05:v.co+=h[1]*(k-g)
    finish(o,b,r);return o

def moustache(b,r,name,col,size):
    "a few hundred real strands rooted in the upper lip"
    rng=np.random.default_rng(7);bv=BVHTree.FromPolygons([v.co[:] for v in b.data.vertices],[p.vertices[:] for p in b.data.polygons]);lm=[i for i,m in enumerate(b.data.materials) if m and 'lips' in m.name][0]
    lv={v for p in b.data.polygons if p.material_index==lm for v in p.vertices};co=np.array([b.data.vertices[i].co[:] for i in lv]);mid=co[abs(co[:,0])<.006];front=mid[mid[:,1]<mid[:,1].min()+.02];zt=front[:,2].max();hw=co[:,0].max();vs=[];fs=[]
    for k in range(int(1500*size)):
        x=rng.uniform(-1,1);px=x*hw*1.02;z=zt+.0015+rng.random()*(.0105-.005*abs(x)**1.5)-.0035*abs(x)**2;h=bv.ray_cast(V((px,-1,z)),V((0,1,0)))
        if not h[0] or abs(px)<.0012:continue
        n=h[1];d=(V((math.copysign(.55+.5*abs(x),px),0,-1+.35*abs(x)))+V(rng.normal(0,.16,3)));d=(d-d.dot(n)*n).normalized();L_=.0085*rng.uniform(.7,1.15)*size**.5;s_=d.cross(n)*.00036;p0=h[0]-n*.0003;p1=p0+d*L_*.55+n*.0013;p2=p0+d*L_+n*.0006;i=len(vs)
        vs+=[p0-s_,p0+s_,p1-s_*.9,p1+s_*.9,p2,p0+n*.0004,p1+n*.0005];fs+=[(i,i+1,i+3,i+2),(i+2,i+3,i+4),(i,i+5,i+6,i+2),(i+1,i+5,i+6,i+3)]
    me=bpy.data.meshes.new(name);me.from_pydata([v[:] for v in vs],[],fs);o=bpy.data.objects.new(name,me);bpy.context.scene.collection.objects.link(o);m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=.45;me.materials.append(m)
    g=o.vertex_groups.new(name='head');g.add(range(len(vs)),1,'REPLACE');a=o.modifiers.new('Armature','ARMATURE');a.object=r;o.parent=r
