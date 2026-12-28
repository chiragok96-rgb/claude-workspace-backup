# Materials, scanned props and hand-built brass, paper, grain, palms. Metres, z up.
import bpy,bmesh,math,os,numpy as np
from mathutils import Vector as V,Matrix as M,Euler,Quaternion as Q
H=os.path.dirname(os.path.abspath(__file__));A=H+'/assets';PI=math.pi
def link(o,par=None):
    bpy.context.scene.collection.objects.link(o)
    if par:o.parent=par
    return o
def empty(n,par=None,loc=(0,0,0),rz=0):
    e=bpy.data.objects.new(n,None);link(e,par);e.location=loc;e.rotation_euler.z=rz;return e
_im={}
def image(f,data=False):
    k=(f,data)
    if k not in _im:
        i=bpy.data.images.load(f,check_existing=False);_im[k]=i
        if data:i.colorspace_settings.name='Non-Color'
    return _im[k]
def mat(n,col=(.5,.5,.5),rough=.6,metal=0,spec=.5,tex=None,scale=1,nor=None,nstr=1,rtex=None,tint=None,alpha=False,bump=None,emit=0,trans=0,sss=0,box=False,coat=0,double=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];N=nt.nodes.new;L=nt.links.new;I=p.inputs
    I['Base Color'].default_value=(*col,1);I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['Specular IOR Level'].default_value=spec;I['Coat Weight'].default_value=coat
    if emit:I['Emission Color'].default_value=(*col,1);I['Emission Strength'].default_value=emit
    if trans:I['Transmission Weight'].default_value=trans
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.4,.3,.15);I['Subsurface Scale'].default_value=.01
    if tex or nor or rtex or bump:
        tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(scale,)*3 if not hasattr(scale,'__len__') else scale;L(tc.outputs['Object' if box else 'UV'],mp.inputs[0])
        def T(f,d):
            t=N('ShaderNodeTexImage');t.image=image(f,d);L(mp.outputs[0],t.inputs[0])
            if box:t.projection='BOX';t.projection_blend=.25
            return t
        if tex:
            t=T(tex,False);c=t.outputs[0]
            if tint:
                x=N('ShaderNodeVectorMath');x.operation='MULTIPLY';L(c,x.inputs[0]);x.inputs[1].default_value=tint;c=x.outputs[0]
            L(c,I['Base Color'])
            if alpha:L(t.outputs[1],I['Alpha'])
        if rtex:L(T(rtex,True).outputs[0],I['Roughness'])
        if nor:
            nm=N('ShaderNodeNormalMap');nm.inputs[0].default_value=nstr;L(T(nor,True).outputs[0],nm.inputs[1]);L(nm.outputs[0],I['Normal'])
        if bump:                                   # (kind, scale, strength, distance)
            k,s,st,ds=bump;w=N('ShaderNodeTexNoise' if k=='noise' else 'ShaderNodeTexVoronoi');w.inputs['Scale'].default_value=s;L(tc.outputs['Object'],w.inputs[0]);b=N('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=ds;L(w.outputs[0],b.inputs['Height']);L(b.outputs[0],I['Normal'])
    return m
def ph(t,n,scale=1,tint=None,box=True,nstr=1):
    f=lambda k:f'{A}/tex/{t}_{k}.jpg';return mat(n,tex=f('diff'),nor=f('nor'),rtex=f('rough') if os.path.exists(f('rough')) else None,scale=scale,tint=tint,box=box,nstr=nstr)
_m={}
def MT(k):
    if k in _m:return _m[k]
    d=dict(brass=lambda:aged('brass',(.62,.37,.10),(.24,.13,.045),.26),brassold=lambda:aged('brassold',(.42,.25,.08),(.12,.07,.03),.42),steel=lambda:aged('steel',(.42,.41,.40),(.13,.09,.06),.34),iron=lambda:aged('iron',(.10,.095,.09),(.10,.045,.02),.5),
     wood=lambda:ph('dark_wood','wood',.9),table=lambda:ph('wood_table_001','table',.8,tint=(.8,.62,.5)),stone=lambda:ph('red_laterite_soil_stones','stone',.8,tint=(.95,.8,.7)),laterite=lambda:ph('cliff_side','laterite',.7,tint=(1.2,.62,.42)),lime=lambda:ph('plastered_wall_04','lime',.5,tint=(1.1,1.02,.88)),ochre=lambda:ph('plastered_wall_04','ochre',.5,tint=(.95,.60,.30)),redband=lambda:mat('redband',(.20,.035,.02),.85,bump=('noise',30,.2,.01)),
     leather=lambda:mat('leather',(.10,.022,.014),.45,bump=('noise',260,.25,.002),coat=.15),paper=lambda:mat('paper',(.72,.64,.50),.9,spec=.1),pages=lambda:mat('pages',(.62,.53,.38),.95,spec=.05,bump=('noise',400,.3,.001)),glass=lambda:glass(),gold=lambda:mat('gold',(.70,.42,.12),.25,1),
     red=lambda:mat('redthread',(.38,.02,.015),.8),yellow=lambda:mat('yellowthread',(.60,.32,.03),.8),green=lambda:mat('greenthread',(.05,.20,.06),.8),white=lambda:mat('whitethread',(.70,.66,.56),.8),mat=lambda:mat('mat',(.40,.27,.12),.9,bump=('noise',90,.5,.004)))
    _m[k]=d[k]();return _m[k]
def aged(n,c,d,r):
    "metal with dirt in patches and finger-worn shine"
    m=mat(n,c,r,1);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;p=nt.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=22;x.inputs['Detail'].default_value=6;L(tc.outputs['Object'],x.inputs[0]);k=N('ShaderNodeValToRGB');k.color_ramp.elements[0].position=.36;k.color_ramp.elements[1].position=.62;k.color_ramp.elements[0].color=(*d,1);k.color_ramp.elements[1].color=(*c,1);L(x.outputs[0],k.inputs[0]);L(k.outputs[0],p.inputs['Base Color'])
    q=N('ShaderNodeMapRange');q.inputs[1].default_value=.35;q.inputs[2].default_value=.65;q.inputs[3].default_value=min(.85,r+.28);q.inputs[4].default_value=r;L(x.outputs[0],q.inputs[0]);L(q.outputs[0],p.inputs['Roughness']);b=N('ShaderNodeBump');b.inputs['Strength'].default_value=.10;b.inputs['Distance'].default_value=.002;L(x.outputs[0],b.inputs['Height']);L(b.outputs[0],p.inputs['Normal']);return m
def glass():
    m=bpy.data.materials.new('glass');m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();N=nt.nodes.new;L=nt.links.new;o=N('ShaderNodeOutputMaterial');t=N('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.93,.96,.94,1);g=N('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.03;f=N('ShaderNodeFresnel');f.inputs[0].default_value=1.35;x=N('ShaderNodeMixShader');L(f.outputs[0],x.inputs[0]);L(t.outputs[0],x.inputs[1]);L(g.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0]);return m
def mesh(n,vs,fs,m=None,par=None,loc=(0,0,0),rot=(0,0,0),smooth=True,uv=None):
    me=bpy.data.meshes.new(n);me.from_pydata([tuple(v) for v in vs],[],fs);me.update()
    if uv is not None:
        u=me.uv_layers.new(name='UVMap').data
        for p in me.polygons:
            for l in p.loop_indices:u[l].uv=uv[me.loops[l].vertex_index]
    if m:me.materials.append(m)
    if smooth:
        for p in me.polygons:p.use_smooth=True
    o=link(bpy.data.objects.new(n,me),par);o.location=loc;o.rotation_euler=rot;return o
def bev(o,w=.004,s=2,ang=.6):b=o.modifiers.new('b','BEVEL');b.width=w;b.segments=s;b.limit_method='ANGLE';b.angle_limit=ang;b.harden_normals=False;return o
def box(n,sx,sy,sz,m,par=None,loc=(0,0,0),rot=(0,0,0),b=.004):
    x,y,z=sx/2,sy/2,sz/2;vs=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)];o=mesh(n,vs,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,par,loc,rot,False)
    return bev(o,b) if b else o
def lathe(n,pts,m,par=None,loc=(0,0,0),rot=(0,0,0),seg=48):
    vs=[];fs=[]
    for r,z in pts:vs+=[(r*math.cos(2*PI*i/seg),r*math.sin(2*PI*i/seg),z) for i in range(seg)]
    for j in range(len(pts)-1):fs+=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for i in range(seg)]
    fs+=[tuple(range(seg-1,-1,-1)),tuple((len(pts)-1)*seg+i for i in range(seg))];o=mesh(n,vs,fs,m,par,loc,rot);e=o.modifiers.new('e','EDGE_SPLIT');e.split_angle=.7;return o
def tube(n,pts,r,m,par=None,seg=8,closed=False,loc=(0,0,0),rot=(0,0,0),taper=None):
    c=bpy.data.curves.new(n,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=max(1,seg//4);c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for i,p in enumerate(pts):s.points[i].co=(*p,1);s.points[i].radius=taper(i/(len(pts)-1)) if taper else 1
    s.use_cyclic_u=closed;s.use_smooth=True;c.materials.append(m);o=link(bpy.data.objects.new(n,c),par);o.location=loc;o.rotation_euler=rot;return o
arc=lambda r,a0,a1,n,f:[f(r*math.cos(a0+(a1-a0)*i/n),r*math.sin(a0+(a1-a0)*i/n)) for i in range(n+1)]
def tag(par,loc,col,l=.07):
    "a tassel of dyed cotton thread: whose key this is"
    e=empty('tag',par,loc);rg=np.random.default_rng(3)
    tube('cord',[(0,0,0),(.002,0,-l*.25),(0,.001,-l*.5)],.0016,MT(col),e);lathe('knot',[(.001,0),(.0045,-.003),(.005,-.007),(.0035,-.012)][::-1],MT(col),e,(0,0,-l*.45),seg=14)
    for i in range(16):
        a=rg.random()*6.3;q=.0055*rg.random()**.5;tube('th',[(q*.5*math.cos(a),q*.5*math.sin(a),-l*.6),(q*math.cos(a)*1.2,q*math.sin(a)*1.2,-l*1.05-rg.random()*.006)],.0008,MT(col),e,4)
    return e
def key(par=None,col='red',s=1.):
    "old brass key, 9 cm: origin at the bow (where fingers hold it), shaft along +X"
    e=empty('key',par);m=MT('brass');b=empty('kb',e)
    tube('bow',arc(.0145,0,2*PI,28,lambda x,y:(x-.012,y*1.12,0))[:-1],.0029,m,b,10,True)
    lathe('coll',[(.003,0),(.0052,.001),(.0052,.004),(.0036,.005),(.0047,.007),(.0036,.009),(.0030,.010)],m,b,(.0035,0,0),(0,PI/2,0),24);tube('sh',[(.012,0,0),(.062,0,0)],.0030,m,b,12);lathe('tip',[(.0030,0),(.0030,.004),(.0015,.006)],m,b,(.0615,0,0),(0,PI/2,0),16)
    box('bit',.013,.0145,.0022,m,b,(.0535,-.0095,0),b=.0006);box('bit2',.0035,.006,.0024,m,b,(.0505,-.0185,0),b=.0004);box('bit3',.004,.0045,.0024,m,b,(.0575,-.0178,0),b=.0004);t=tag(e,(-.026,0,0),col);e['tag']=t.name;e.scale=(s,)*3;return e
def padlock(par,loc,col,rz=0,s=1.):
    "solid brass lock, 6 cm wide. returns (lock, shackle)"
    e=empty('lock',par,loc,rz);m=MT('brass');w,h,d=.058,.052,.022;pts=[];o=box('body',w,d,h,m,e,(0,0,-h/2),b=.006);o.modifiers['b'].segments=4
    for i in(-1,1):box('band',w*1.015,d*1.04,.003,MT('brassold'),e,(0,0,-h/2+i*h*.33),b=.001)
    lathe('esc',[(.0115,0),(.0115,.0016),(.0095,.0026),(.0088,.0016),(.004,.0016)],MT('brassold'),e,(0,-d/2,-h*.52),(PI/2,0,0),28);dk=mat('hole',(.004,.003,.002),.9);box('kh',.0042,.002,.012,dk,e,(0,-d/2-.0014,-h*.56),b=.0005);lathe('kh2',[(.0034,0),(.0034,.001)],dk,e,(0,-d/2-.0014,-h*.44),(PI/2,0,0),16)
    sh=empty('sh',e);r=.0185;tube('shk',[(-r,0,-.012),(-r,0,.014)]+[(-r*math.cos(PI*i/14),0,.014+r*math.sin(PI*i/14)) for i in range(1,14)]+[(r,0,.014),(r,0,-.012)],.0042,MT('steel'),sh,12)
    tg=tag(e,(-w/2+.004,-d/2+.004,-h+.004),col,.055);e.scale=(s,)*3;return e,sh
def chain(par,pts,link_=.036,r=.0038,m=None):
    "real links along a path"
    P=[V(p) for p in pts];L=[0]
    for a,b in zip(P,P[1:]):L.append(L[-1]+(b-a).length)
    n=max(2,int(L[-1]/(link_*.74)));base=None
    for i in range(n):
        s=(i+.5)/n*L[-1];k=max(j for j in range(len(L)-1) if L[j]<=s);u=(s-L[k])/max(L[k+1]-L[k],1e-6);p=P[k].lerp(P[k+1],u);d=(P[k+1]-P[k]).normalized()
        if base is None:
            a=link_*.5;w=link_*.31;pp=[(a-w+w*math.cos(t),w*math.sin(t),0) for t in np.linspace(-PI/2,PI/2,9)]+[(-(a-w)+w*math.cos(t),w*math.sin(t),0) for t in np.linspace(PI/2,1.5*PI,9)];o=tube('lk',pp,r,m or MT('steel'),par,10,True);base=o.data
        else:o=link(bpy.data.objects.new('lk',base),par)
        o.location=p;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('X','Z')@Q((1,0,0),(PI/2 if i%2 else 0)+.12)
_lib={}
def scan(i,names=None,par=None,loc=(0,0,0),rz=0,s=1.,lod=None):
    "a Poly Haven scan. names: which objects (prefix match), default every mesh"
    if i not in _lib:
        with bpy.data.libraries.load(f'{A}/ph/{i}/{i}.blend') as(a,b):b.objects=a.objects
        _lib[i]=[o for o in b.objects if o and o.type=='MESH' and not o.name.startswith('Sphere_stash')];mt=[mm for o in _lib[i] for mm in o.data.materials if mm]
        for im in bpy.data.images:
            if im.filepath.startswith('//') and im.users:
                f=f'{A}/ph/{i}/'+im.filepath[2:].replace('\\','/')
                if os.path.exists(f):im.filepath=f
    src=[o for o in _lib[i] if names is None or any(o.name.startswith(n) for n in names)];e=empty(i,par,loc,rz);e.scale=(s,)*3
    for o in src:
        c=o.copy();c.parent=None;link(c,e);c.matrix_parent_inverse=M();c.matrix_basis=o.matrix_basis.copy()
    return e
def data(i,name):
    if i not in _lib:bpy.data.objects.remove(scan(i,['@none']))
    return next(o for o in _lib[i] if o.name.startswith(name))
def scatter(n,pts,child,par=None):
    "instance child on tiny triangles: pts = [(x,y,z,yaw,scale,tilt)]"
    vs=[];fs=[]
    for x,y,z,a,s,t in pts:
        q=Euler((t*math.cos(a*3),t*math.sin(a*3),a)).to_quaternion();k=s*.62;i=len(vs)
        for d in((0,k*1.2,0),(-k*1.0392,-k*.6,0),(k*1.0392,-k*.6,0)):vs.append(V((x,y,z))+q@V(d))
        fs.append((i,i+1,i+2))
    o=mesh(n,vs,fs,None,par,smooth=False);o.instance_type='FACES';o.use_instance_faces_scale=True;o.instance_faces_scale=1.179;o.show_instancer_for_render=False;o.show_instancer_for_viewport=False;child.parent=o;child.location=(0,0,0);return o
def clearglass():
    "thin clear glass: reflects at the edges, never goes black"
    m=bpy.data.materials.new('jarglass');m.use_nodes=True;nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;t=N('ShaderNodeBsdfTransparent');t.inputs[0].default_value=(.93,.97,.95,1);g=N('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.02;lw=N('ShaderNodeLayerWeight');pw_=N('ShaderNodeMath');pw_.operation='POWER';L(lw.outputs['Facing'],pw_.inputs[0]);pw_.inputs[1].default_value=3.5;ma=N('ShaderNodeMath');ma.operation='MULTIPLY_ADD';L(pw_.outputs[0],ma.inputs[0]);ma.inputs[1].default_value=.42;ma.inputs[2].default_value=.035;mx=N('ShaderNodeMixShader');L(ma.outputs[0],mx.inputs[0]);L(t.outputs[0],mx.inputs[1]);L(g.outputs[0],mx.inputs[2]);L(mx.outputs[0],nt.nodes['Material Output'].inputs[0]);return m
def sheet(n,im,w,h,par=None,loc=(0,0,0),rot=(0,0,0),curl=.006,seed=1,thick=.0006,rough=.85):
    "a sheet of paper lying on a table: x right, y up the page"
    nx,ny=18,24;rg=np.random.default_rng(seed);a,b,c=rg.uniform(0,6,3);vs=[];uv=[];fs=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u,v=i/nx,j/ny;e=max(abs(u-.5),abs(v-.5))*2;vs.append(((u-.5)*w,(v-.5)*h,curl*(e**4*(1+.6*math.sin(a+u*3+v*2)))+.0012*math.sin(b+u*5)*math.sin(c+v*4)+.001));uv.append((u,v))
    fs=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    m=mat(n,rough=rough,spec=.15,tex=im) if isinstance(im,str) else im;o=mesh(n,vs,fs,m,par,loc,rot,uv=uv);s=o.modifiers.new('t','SOLIDIFY');s.thickness=thick;return o
def grain_mesh(col=(.52,.32,.10)):
    k=f'grain{col}'
    if k in bpy.data.objects:return bpy.data.objects[k]
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=7,v_segments=5,radius=1)
    for v in bm.verts:v.co=V((v.co.x*.0045,v.co.y*.0016,v.co.z*.0013))
    me=bpy.data.meshes.new(k);bm.to_mesh(me);[setattr(p,'use_smooth',True) for p in me.polygons];m=mat(k,col,.55,spec=.35);nt=m.node_tree;r=nt.nodes.new('ShaderNodeObjectInfo');h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*col,1);mp=nt.nodes.new('ShaderNodeMapRange');mp.inputs[3].default_value=.6;mp.inputs[4].default_value=1.35;nt.links.new(r.outputs['Random'],mp.inputs[0]);nt.links.new(mp.outputs[0],h.inputs['Value']);nt.links.new(h.outputs[0],nt.nodes['Principled BSDF'].inputs[0]);me.materials.append(m);return link(bpy.data.objects.new(k,me))
def grains(n,pts,par=None,col=(.52,.32,.10),scale=1.):
    g=grain_mesh(col);c=link(bpy.data.objects.new('g',g.data));rg=np.random.default_rng(5);g.hide_render=True
    return scatter(n,[(*p,rg.random()*6.3,scale*rg.uniform(.85,1.2),rg.uniform(0,.7)) for p in pts],c,par)
def heap(n,R,h,par,loc=(0,0,0),cnt=9000,col=(.52,.32,.10),spill=500):
    e=empty(n,par,loc);f=lambda r:h*(max(0,1-r/R)**.92)*(1-.12*math.exp(-(r/R/.12)**2))
    lathe('core',[(max(r,.001),f(r)-.003) for r in np.linspace(R,0,24)],mat('core',(.30,.17,.05),.9),e,seg=48);rg=np.random.default_rng(2);P=[]
    for i in range(cnt):
        r=R*rg.random()**.5*1.03;a=rg.random()*6.283;P.append((r*math.cos(a),r*math.sin(a),f(r)+rg.uniform(-.001,.003)))
    for i in range(spill):
        r=R*(1+abs(rg.normal(0,.16)));a=rg.random()*6.283;P.append((r*math.cos(a),r*math.sin(a),.002))
    grains('hg',P,e,col);return e
def mana(par,loc,s=1.):
    "the mana: Odisha's measure for land and for grain. brass, 22 cm"
    R,h=.095,.135;e=empty('mana',par,loc);t=.004;p=[(R*.93,0),(R*.95,.004),(R,.02),(R,.045),(R*1.03,.048),(R*1.03,.054),(R,.057),(R,.098),(R*1.03,.101),(R*1.03,.107),(R,.110),(R*1.0,h-.008),(R*1.06,h-.004),(R*1.06,h),(R-t,h),(R-t,.012),(.001,.010)]
    o=lathe('m',p,MT('brass'),e,seg=64);e.scale=(s,)*3;return e
def frond(m):
    rg=np.random.default_rng(1);vs=[];fs=[];L=2.7;n=54
    def P(u):return V((L*u*(1-.18*u*u),0,.75*u-1.55*u*u*u*.95))
    for i in range(n):
        u=.14+.86*i/(n-1);p=P(u);T_=(P(min(1,u+.01))-P(u-.01)).normalized();l=.62*math.sin(PI*(.12+.86*u))**.7*rg.uniform(.9,1.05);w=.021
        for s in(-1,1):
            d=(V((T_.x*.55,s*.80,T_.z*.55-.10-.35*rg.random()*.5))).normalized();sd=d.cross(V((0,0,1))).normalized();k=len(vs);g=V((0,0,-1))
            for q,(a,b,c) in enumerate(((0,.4,0),(.35,1,.02),(.7,.75,.09),(1,.05,.22))):
                c0=p+d*l*a+g*l*c*1.1;vs+=[c0-sd*w*b,c0+sd*w*b]
            fs+=[(k+2*q,k+2*q+1,k+2*q+3,k+2*q+2) for q in range(3)]
    k=len(vs);R=14
    for i in range(R):
        p=P(i/(R-1));w=.022*(1-i/R)+.004;vs+=[p+V((0,-w,0)),p+V((0,w,0)),p+V((0,0,w*.9))]
    for i in range(R-1):
        a=k+i*3
        for j in range(3):fs.append((a+j,a+(j+1)%3,a+3+(j+1)%3,a+3+j))
    me=bpy.data.meshes.new('frond');me.from_pydata([v[:] for v in vs],[],fs);me.materials.append(m);return me
_p={}
def leafmat(n,c,tr=.35):
    m=mat(n,c,.45,spec=.35);nt=m.node_tree;p=nt.nodes['Principled BSDF'];o=nt.nodes['Material Output'];t=nt.nodes.new('ShaderNodeBsdfTranslucent');t.inputs[0].default_value=(c[0]*1.9,c[1]*1.7,c[2]*.7,1);x=nt.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=tr;nt.links.new(p.outputs[0],x.inputs[1]);nt.links.new(t.outputs[0],x.inputs[2]);nt.links.new(x.outputs[0],o.inputs[0]);r=nt.nodes.new('ShaderNodeObjectInfo');h=nt.nodes.new('ShaderNodeHueSaturation');h.inputs['Color'].default_value=(*c,1);mp=nt.nodes.new('ShaderNodeMapRange');mp.inputs[3].default_value=.65;mp.inputs[4].default_value=1.3;nt.links.new(r.outputs['Random'],mp.inputs[0]);nt.links.new(mp.outputs[0],h.inputs['Value']);nt.links.new(h.outputs[0],p.inputs[0]);return m
def palm(par,loc,h=6.5,lean=.6,seed=1,s=1.):
    "coconut palm; returns the frond objects so the wind can move them"
    if not _p:_p['f']=frond(leafmat('palmleaf',(.055,.11,.022)));_p['t']=mat('trunk',(.17,.125,.085),.95,bump=('noise',8,.5,.03));_p['n']=mat('coco',(.16,.13,.03),.5)
    rg=np.random.default_rng(seed);e=empty('palm',par,loc,rg.random()*6.28);e.scale=(s,)*3;pts=[(lean*(i/16)**1.7,0,h*i/16) for i in range(17)];tube('trunk',pts,.115,_p['t'],e,16,taper=lambda u:1.45-.75*min(1,u*5)+.0*u if u<.2 else .70-.18*u)
    for i in range(int(h/.16)):
        z=(i+.5)*.16;u=z/h;tube('rg',arc(.118*(1.45-.75*min(1,u*5) if u<.2 else .70-.18*u),0,2*PI,14,lambda x,y:(x,y,0))[:-1],.007,_p['t'],e,4,True,(lean*u**1.7,0,z)) if i%2==0 else None
    top=V(pts[-1]);F=[]
    for i in range(24):
        a=i*2.39996+rg.random()*.3;el=.95-1.55*(i/24)+rg.uniform(-.12,.12);o=link(bpy.data.objects.new('fr',_p['f']),e);o.location=top;o.rotation_euler=(rg.uniform(-.3,.3),-el,a);o.scale=(rg.uniform(.85,1.05),)*3;F.append(o)
    for i in range(7):
        a=i*.9;o=lathe('coc',[(.001,-.10),(.06,-.075),(.082,0),(.06,.07),(.001,.09)],_p['n'],e,(top.x+.17*math.cos(a),.17*math.sin(a),top.z-.14-.05*(i%2)),seg=14)
    return F
