# The island: one undivided paddy field in the middle, a laterite path round it, seven places on the path, water all round.
import bpy,math,numpy as np,os
from mathutils import Vector as V
from kit import *
R0=9.2;STEP=PI/4;PL=dict(gate=0,book=1,heap=2,lamps=3,office=4,jars=5,lawyer=6)
def pol(r,a,z=0):return V((r*math.sin(a),-r*math.cos(a),z))
_rg=np.random.default_rng(11);_ph=_rg.uniform(0,6.28,(14,2));_fr=_rg.uniform(.25,2.2,(14,2))*np.where(_rg.random((14,2))<.5,-1,1)
def nz(x,y):return sum(np.sin(x*_fr[i,0]+y*_fr[i,1]+_ph[i,0])/(1+abs(_fr[i]).sum()) for i in range(14))/3
def shore(a):return 17.2+.9*np.sin(a*3+1)+.5*np.sin(a*7+2)+.25*np.sin(a*13)
def hgt(x,y):
    r=np.hypot(x,y);a=np.arctan2(x,-y);s=shore(a);u=np.clip((r-(s-3.2))/3.2,0,3);h=.10*nz(x*1.1,y*1.1)*np.clip((r-10.8)/2,0,1)-.62*u*u*(3-2*np.clip(u,0,1))*.55
    b=np.exp(-((r-7.45)/.26)**2)*.17;f=np.where(r<7.3,-.10,0);return h+b*(np.abs(np.angle(np.exp(1j*a)))>.17)+f*np.clip((7.3-r)/.2,0,1)+.012*nz(x*5,y*5)
def world(sc,hdr='qwantani_late_afternoon_puresky',rz=0,strength=1.):
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;N=nt.nodes.new;L=nt.links.new;e=N('ShaderNodeTexEnvironment');e.image=image(f'{A}/hdr/{hdr}.hdr');m=N('ShaderNodeMapping');tc=N('ShaderNodeTexCoord');L(tc.outputs['Generated'],m.inputs[0]);L(m.outputs[0],e.inputs[0]);m.inputs['Rotation'].default_value=(0,0,rz);b=nt.nodes['Background'];L(e.outputs[0],b.inputs[0]);b.inputs[1].default_value=strength;return b,m
def ground():
    nr,na=170,360;rs=np.concatenate([np.linspace(.01,7.0,22),np.linspace(7.05,7.9,26),np.linspace(8,18.5,100),np.linspace(18.8,24,22)]);vs=[];uv=[];col=[]
    for r in rs:
        for k in range(na):a=2*PI*k/na;x,y=r*math.sin(a),-r*math.cos(a);vs.append((x,y))
    P=np.array(vs);z=hgt(P[:,0],P[:,1]);vs=[(x,y,h) for (x,y),h in zip(vs,z)];n=len(rs);fs=[(j*na+k,(j+1)*na+k,(j+1)*na+(k+1)%na,j*na+(k+1)%na) for j in range(n-1) for k in range(na)]
    m=bpy.data.materials.new('ground');m.use_nodes=True;nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;p=nt.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord')
    def tx(t,k,s,d):
        mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(s,)*3;L(tc.outputs['Object'],mp.inputs[0]);i=N('ShaderNodeTexImage');i.image=image(f'{A}/tex/{t}_{k}.jpg',d);i.projection='FLAT';L(mp.outputs[0],i.inputs[0]);return i.outputs[0]
    def tinted(c,t):x=N('ShaderNodeVectorMath');x.operation='MULTIPLY';L(c,x.inputs[0]);x.inputs[1].default_value=t;return x.outputs[0]
    A1=N('ShaderNodeVertexColor');A1.layer_name='mix';sp=N('ShaderNodeSeparateColor');L(A1.outputs[0],sp.inputs[0])
    c=tinted(tx('sparse_grass' if os.path.exists(f'{A}/tex/sparse_grass_diff.jpg') else 'aerial_grass_rock','diff',.45,False),(.75,.80,.50));cols=[c,tinted(tx('red_laterite_soil_stones','diff',.42,False),(1.05,.62,.42)),tinted(tx('brown_mud_03','diff',.4,False),(.75,.62,.48)),tinted(tx('red_mud_stones' if os.path.exists(f'{A}/tex/red_mud_stones_diff.jpg') else 'brown_mud_03','diff',.3,False),(.95,.72,.52))]
    nr_=[tx('forrest_ground_01','nor',.45,True),tx('red_laterite_soil_stones','nor',.42,True),tx('brown_mud_03','nor',.4,True)]
    def mx(a,b,f):x=N('ShaderNodeMix');x.data_type='RGBA';L(f,x.inputs[0]);L(a,x.inputs[6]);L(b,x.inputs[7]);return x.outputs[2]
    c=cols[0];
    for i,k in enumerate(('Red','Green','Blue')):c=mx(c,cols[i+1],sp.outputs[k])
    L(c,p.inputs['Base Color']);q=mx(nr_[0],nr_[1],sp.outputs['Red']);q=mx(q,nr_[2],sp.outputs['Green']);nm=N('ShaderNodeNormalMap');L(q,nm.inputs[1]);nm.inputs[0].default_value=1.2;L(nm.outputs[0],p.inputs['Normal']);p.inputs['Roughness'].default_value=.92;p.inputs['Specular IOR Level'].default_value=.2
    o=mesh('ground',vs,fs,m);ca=o.data.color_attributes.new('mix','FLOAT_COLOR','POINT');r=np.hypot(P[:,0],P[:,1]);an=np.arctan2(P[:,0],-P[:,1]);j=.35*nz(P[:,0]*3,P[:,1]*3)+.15*nz(P[:,0]*9,P[:,1]*9);sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
    path=sm(7.75,8.1,r+j*.5)*(1-sm(11.0,12.2,r+j*1.6));ga=np.abs(np.angle(np.exp(1j*an)))
    path=np.maximum(path,(1-sm(1.25,1.7,np.abs(P[:,0])+j*.4))*(P[:,1]<-6.6)*(P[:,1]>-15.5));mud=1-sm(7.2,7.5,r);sand=sm(-.6,.6,r-(shore(an)-1.1)+j*1.2);d=np.ones((len(r),4),np.float32);d[:,0]=path;d[:,1]=mud;d[:,2]=sand;ca.data.foreach_set('color',d.ravel());return o
def water():
    m=mat('water',(.020,.038,.034),.055,spec=.5);nt=m.node_tree;N=nt.nodes.new;L=nt.links.new;p=nt.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1.7,1);L(tc.outputs['Object'],mp.inputs[0]);w=N('ShaderNodeTexNoise');w.noise_dimensions='4D';w.inputs['Scale'].default_value=.9;w.inputs['Detail'].default_value=5;w.inputs['Roughness'].default_value=.55;L(mp.outputs[0],w.inputs[0]);b=N('ShaderNodeBump');b.inputs['Strength'].default_value=.22;b.inputs['Distance'].default_value=.12;L(w.outputs[0],b.inputs['Height']);L(b.outputs[0],p.inputs['Normal'])
    o=mesh('water',[(-900,-900,-.46),(900,-900,-.46),(900,900,-.46),(-900,900,-.46)],[(0,1,2,3)],m,smooth=False);return w
def rice(seed):
    "one clump of ripening paddy, real blades and drooping heads"
    rg=np.random.default_rng(seed);vs=[];fs=[];mi=[]
    def blade(b,a,l,w,dr,m_,n=5):
        d=V((math.cos(a),math.sin(a),0));sd=V((-d.y,d.x,0));k=len(vs)
        for i in range(n):
            u=i/(n-1);p=b+d*(l*dr*u**2.1)+V((0,0,l*(u-.42*dr*u**2.6)));ww=w*(1-u**2.2)+.0004;vs.extend([p-sd*ww,p+sd*ww])
        for i in range(n-1):fs.append((k+2*i,k+2*i+1,k+2*i+3,k+2*i+2));mi.append(m_)
        return p
    for i in range(34):
        a=rg.random()*6.28;b=V((rg.normal(0,.035),rg.normal(0,.035),0));blade(b,a,rg.uniform(.55,.88),.0042,rg.uniform(.15,.75),0)
    for i in range(9):
        a=rg.random()*6.28;b=V((rg.normal(0,.03),rg.normal(0,.03),0));l=rg.uniform(.74,.95);tip=blade(b,a,l,.0016,.22,0,4);d=V((math.cos(a),math.sin(a),0))
        for q in range(16):                               # the grain head
            u=q/15;p=tip+d*(.13*u)+V((0,0,.05*u-.16*u*u));o=V(rg.normal(0,.006,3));k=len(vs);s=.0062;e=(d*.8+V((0,0,-1))).normalized()*s;w=V((-d.y,d.x,0))*.0026;vs.extend([p+o-e,p+o+w,p+o+e,p+o-w]);fs.append((k,k+1,k+2,k+3));mi.append(1)
    o=mesh(f'rice{seed}',vs,fs,None);o.data.materials.append(_rm[0]);o.data.materials.append(_rm[1])
    for f,i in zip(o.data.polygons,mi):f.material_index=i
    sk=o.shape_key_add(name='b');k1=o.shape_key_add(name='w1');k2=o.shape_key_add(name='w2')
    for i,v in enumerate(o.data.vertices):
        h=max(0,v.co.z);k1.data[i].co=v.co+V((.11*h*h,.02*h*h,-.02*h*h));k2.data[i].co=v.co+V((.02*h*h,.10*h*h,-.015*h*h))
    return o
_rm=[]
def field():
    _rm[:]=[leafmat('riceleaf',(.105,.125,.022),.45),leafmat('ricehead',(.36,.235,.055),.25)];rg=np.random.default_rng(1);groups=[[] for _ in range(6)];s=.215
    for i in range(-36,37):
        for j in range(-36,37):
            x=i*s+rg.normal(0,.03);y=j*s+(s/2 if i%2 else 0)+rg.normal(0,.03);r=math.hypot(x,y)
            if r<7.12:groups[int(rg.integers(6))].append((x,y,-.11,rg.random()*6.28,rg.uniform(.82,1.12),0))
    ch=[]
    for k,g in enumerate(groups):c=rice(k);scatter(f'field{k}',g,c);ch.append(c)
    return ch
def fence():
    rg=np.random.default_rng(4);m=ph('dark_wood','post',1.6,tint=(1.5,1.35,1.15));P=[]
    for k in range(34):
        a=2*PI*(k+.5)/34
        if abs(math.atan2(math.sin(a),math.cos(a)))<.24 or k==21:continue
        p=pol(7.72,a);h=1.05+rg.uniform(-.05,.06);o=tube('post',[(0,0,-.2),(rg.normal(0,.012),0,h*.5),(rg.normal(0,.02),rg.normal(0,.02),h)],.038,m,None,10,loc=p);P.append((a,h))
    for z in(.42,.86):
        for (a,h),(b,g) in zip(P,P[1:]):
            q=[pol(7.70+.0,a+(b-a)*u,z-.05*math.sin(PI*u)+rg.normal(0,.004)) for u in np.linspace(-.03,1.03,7)];tube('rail',q,.0085,MT('mat'),None,6)
def pillars(g):
    m=ph('cliff_side','lat',.9,tint=(1.05,.55,.38))
    for s in(-1,1):
        box('pl',.42,.42,2.5,MT('lime'),g,(s*1.72,0,1.25),b=.012);box('band',.432,.432,.5,MT('redband'),g,(s*1.72,0,.26),b=.012);box('cap',.54,.54,.09,MT('lime'),g,(s*1.72,0,2.54),b=.015);lathe('top',[(.15,0),(.17,.03),(.10,.07),(.15,.13),(.17,.20),(.12,.28),(.04,.33),(.03,.39),(.002,.43)],MT('lime'),g,(s*1.72,0,2.58),seg=32)
        for k in(1,2,3):
            a=s*(1.72+.40*k+.0);
def veranda(g,wall,board,w=3.3,d=1.9,h=2.75):
    "a small tiled-roof building, front open"
    y0=.35;box('floor',w+.5,d+1.3,.16,MT('stone'),g,(0,y0+d/2-.35,.0),b=.015);box('back',w,.16,h,MT(wall),g,(0,y0+d,h/2+.05),b=.01);box('bandb',w+.01,.17,.62,MT('redband'),g,(0,y0+d-.003,.39),b=.008)
    for s in(-1,1):
        box('side',.14,d*.62,h,MT(wall),g,(s*(w/2-.07),y0+d*.69,h/2+.05),b=.01);box('sb',.15,d*.625,.62,MT('redband'),g,(s*(w/2-.07),y0+d*.69,.39),b=.008);tube('pst',[(0,0,.08),(0,0,h-.18)],.06,MT('wood'),g,16,loc=(s*(w/2-.1),y0-.12,0));lathe('pb',[(.11,0),(.115,.05),(.08,.1),(.062,.14)],MT('stone'),g,(s*(w/2-.1),y0-.12,.08),seg=24)
    box('beam',w+.3,.12,.14,MT('wood'),g,(0,y0-.12,h-.13),b=.008);yb=y0+d+.35;yf=y0-.75;zb=h+.95;zf=h-.10;L_=math.hypot(yb-yf,zb-zf);an=math.atan2(zb-zf,yb-yf);rf=empty('roof',g,(0,yf,zf));rf.rotation_euler.x=an;box('under',w+.7,L_,.05,MT('wood'),rf,(0,L_/2,-.045),b=0)
    tm=mat('tile',(.33,.095,.045),.85,bump=('noise',14,.5,.02));nt=tm.node_tree;ob=nt.nodes.new('ShaderNodeObjectInfo');hs=nt.nodes.new('ShaderNodeHueSaturation');hs.inputs['Color'].default_value=(.33,.095,.045,1);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.5;mr.inputs[4].default_value=1.35;nt.links.new(ob.outputs['Random'],mr.inputs[0]);nt.links.new(mr.outputs[0],hs.inputs['Value']);nt.links.new(hs.outputs[0],nt.nodes['Principled BSDF'].inputs[0]);base=None;rg=np.random.default_rng(3);nx=int((w+.7)/.155);ny=int(L_/.24)
    for j in range(ny+1):
        for i in range(nx+1):
            if base is None:
                n=9;vs=[];fs=[]
                for z,(r0) in((0,.082),(.30,.070)):
                    for k in range(n):t=PI*k/(n-1);vs+=[(r0*math.cos(t),z,r0*math.sin(t)*.62),((r0-.013)*math.cos(t),z,(r0-.013)*math.sin(t)*.62)]
                for k in range(n-1):a=2*k;b=2*n+2*k;fs+=[(a,a+2,b+2,b),(a+1,b+1,b+3,a+3),(a,a+1,a+3,a+2)]
                o=mesh('tl',vs,fs,tm,rf);base=o.data
            else:o=link(bpy.data.objects.new('tl',base),rf)
            o.location=(-(w+.7)/2+i*.155,j*.24-.03,.0+rg.uniform(0,.008));o.rotation_euler=(-.05+rg.normal(0,.01),0,rg.normal(0,.02))
    bd=box('bd',1.7,.05,.36,MT('wood'),g,(0,y0-.21,h-.36),b=.006);sheet('bs',f'{A}/made/{board}.png',1.62,.30,g,(0,y0-.24,h-.36),(PI/2,0,0),curl=0,rough=.6)
def trees():
    "ring of shade trees and coconut palms between the places, a thick grove far across the water"
    F=[];T=[('island_tree_01','island_tree_01_LOD1'),('island_tree_02','island_tree_02_LOD1'),('island_tree_03','island_tree_03_LOD1')]
    spots=[(13.2,.52,0,1.15),(13.6,2.46,1,1.1),(13.8,3.55,2,1.1),(13.2,5.35,0,1.2),(13.9,5.85,1,1.25),(14.4,1.15,2,.8)]
    for r,a,k,s in spots:
        i,n=T[k];d=data(i,n);o=link(bpy.data.objects.new('tree',d.data));p=pol(r,a);o.location=(p.x,p.y,float(hgt(p.x,p.y))-.05);o.rotation_euler.z=a*5;o.scale=(s,)*3
    for r,a,h,l,s in((12.6,.36,7.2,1.1,1),(13.9,.25,6.0,-.7,2),(12.8,1.98,6.8,.9,3),(13.8,2.10,5.6,-.8,4),(13.0,2.80,7.4,1.0,5),(13.4,4.30,6.6,.9,6),(14.3,4.42,7.6,-.9,7),(13.2,5.10,6.2,.8,8),(13.4,5.62,7.4,1.2,9),(14.2,6.02,6.4,.9,10),(14.0,.78,6.6,-.9,11)):
        p=pol(r,a);F+=palm(None,(p.x,p.y,float(hgt(p.x,p.y))),h,l,s)
    # the far bank
    rg=np.random.default_rng(8);far=[]
    N=120;vs=[];fs=[]
    for k in range(N):
        a=2*PI*k/N
        for r,z in((95,-.6),(101,.8+.5*math.sin(a*9)),(130,4+2.5*math.sin(a*5+1)),(210,11+9*math.sin(a*4+2)*math.sin(a*2.3)+4*math.sin(a*11)),(300,-2)):vs.append((r*math.sin(a),-r*math.cos(a),z))
    fs=[(k*5+j,k*5+j+1,((k+1)%N)*5+j+1,((k+1)%N)*5+j) for k in range(N) for j in range(4)];mesh('bank',vs,fs,mat('bank',(.045,.070,.026),.95,bump=('noise',.6,1,.8)))
    for k in range(3):
        i,n=T[k];d=data(i,n);c=link(bpy.data.objects.new('ft',d.data));P=[]
        for q in range(150):r=rg.uniform(97,150);a=rg.random()*6.283;s=rg.uniform(1.4,2.8);P.append((r*math.sin(a),-r*math.cos(a),rg.uniform(.2,1)+max(0,r-101)*.09,rg.random()*6.28,s,0))
        scatter(f'far{k}',P,c)
    return F
def under():
    "real scanned grass, weeds, shrubs and flowers"
    rg=np.random.default_rng(6);G=[('grass_medium_01',['grass_medium_01_large','grass_medium_01_mid'],700),('grass_medium_02',['grass_medium_02_d_geo','grass_medium_02_e_geo','grass_medium_02_a_geo','grass_medium_02_b_geo','grass_medium_02_c_geo'],620),('shrub_04',['shrub_04_a','shrub_04_b','shrub_04_c','shrub_04_d'],110),('periwinkle_plant',['periwinkle_plant_0'],160),('weed_plant_02',['weed_plant_02_'],200)]
    for i,pf,cnt in G:
        e=scan(i,['@']);bpy.data.objects.remove(e);src=[o for o in _lib_()[i] if any(o.name.startswith(p) for p in pf) and ('LOD' not in o.name or 'LOD1' in o.name) and len(o.data.polygons)>15 and 'geometry_nod' not in o.name][:7]
        for q,o in enumerate(src):
            me=o.data.copy();cx=np.mean([v.co[:] for v in me.vertices],0) if False else None
            c=link(bpy.data.objects.new('gr',me));P=[]
            for _ in range(int(cnt*1.0/len(src)*1.6)):
                for _t in range(9):
                    r=rg.uniform(7.4,16.4);a=rg.random()*6.283;x,y=r*math.sin(a),-r*math.cos(a);da=abs((a/STEP+.5)%1-.5)*STEP*r;j=.35*nz(x*3,y*3)
                    onpath=(7.8<r<11.7+j*1.5);gw=abs(x)<1.7 and y<-6
                    if (onpath and rg.random()<.965) or gw or (r>13.2 and da<1.4 and a<5.2 and rg.random()<.75):continue
                    P.append((x,y,float(hgt(x,y))-.01,rg.random()*6.28,rg.uniform(.7,1.35)*(1.25 if i=='shrub_04' else 1),rg.uniform(0,.15)));break
            scatter(f'{i}{q}',P,c)
def _lib_():
    import kit;return kit._lib
def rocks():
    rg=np.random.default_rng(9)
    for k,(r,a,s) in enumerate([(16.4,.75,1.),(16.6,2.2,1.1),(16.8,3.9,1.2),(16.3,5.0,1.),(15.9,5.5,.8),(16.6,1.6,.9),(17.0,2.95,1.),(12.2,.66,.6)]):
        d=data('namaqualand_boulder_02' if k%2 else 'namaqualand_boulder_05','namaqualand_boulder_02_LOD2' if k%2 else 'namaqualand_boulder_05_LOD1');o=link(bpy.data.objects.new('rock',d.data));p=pol(r,a);o.location=(p.x,p.y,float(hgt(p.x,p.y))-.12);o.rotation_euler.z=k*1.7;o.scale=(s,)*3
