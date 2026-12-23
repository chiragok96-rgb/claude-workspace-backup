import sys;sys.path.insert(0,'/home/user/konark/horse')
import bpy,bmesh,math,numpy as np
from view import *
from mathutils.bvhtree import BVHTree
SWAP=-1 if 'B' in sys.argv else 1; TAG='B' if SWAP<0 else 'A'
bpy.ops.wm.open_mainfile(filepath='/home/user/konark/horse/src.blend')
sc=bpy.context.scene;h=[o for o in bpy.data.objects if o.type=='MESH'][0]
b=bmesh.new();b.from_mesh(h.data);bmesh.ops.remove_doubles(b,verts=b.verts,dist=.0015)
def kill(c):
    x,y,z=c
    return z>2.62+.25*x or z<1.06 or (x>1.12 and z<1.47) or (x<-.47 and z<2.52)
bmesh.ops.delete(b,geom=[v for v in b.verts if kill(v.co)],context='VERTS')
b.verts.ensure_lookup_table()
# drop loose crumbs
seen=set();best=[]
for v in b.verts:
    if v in seen:continue
    st=[v];seen.add(v);m=[]
    while st:
        a=st.pop();m.append(a)
        for e in a.link_edges:
            q=e.other_vert(a)
            if q not in seen:seen.add(q);st.append(q)
    if len(m)>len(best):best=m
bs=set(best);bmesh.ops.delete(b,geom=[v for v in b.verts if v not in bs],context='VERTS')
bmesh.ops.holes_fill(b,edges=[e for e in b.edges if e.is_boundary],sides=0)
bmesh.ops.triangulate(b,faces=b.faces);b.verts.ensure_lookup_table()
P=np.array([v.co for v in b.verts])
# ---- crop the flame mane / forelock back to the crest line
L=np.array([(.22,2.28),(.12,2.55),(.05,2.80),(-.06,3.02),(-.24,3.17),(-.42,3.20),(-.62,3.13),(-.76,3.02),(-.93,2.84)])
for i in np.where(P[:,2]>2.3)[0]:
    p=P[i,[0,2]];bd=1e9
    for a,c in zip(L[:-1],L[1:]):
        t=np.clip(np.dot(p-a,c-a)/np.dot(c-a,c-a),0,1);q=a+t*(c-a);d=np.linalg.norm(p-q)
        if d<bd:
            bd=d;n=np.array([(c-a)[1],-(c-a)[0]]);s=np.dot(p-q,n)/np.linalg.norm(n);bq=q
    if s>0:
        P[i,[0,2]]=bq+(p-bq)*.1
        P[i,1]=P[i,1]*1.0
# ---- straighten neck and head on the centre plane
z=P[:,2];nk=z>2.45
yc=lambda q:float(np.median(q)) if len(q)>5 else 0
zs=np.linspace(2.45,3.25,9);cy=[yc(P[(abs(z-a)<.09)&(P[:,0]>-.45),1]) for a in zs];print('OUT cy',np.round(cy,2))
cy0=yc(P[(z>2.2)&(z<2.45),1])
hd=P[:,0]<-.42
A=np.polyfit(P[hd&nk,0],P[hd&nk,1],1);print('OUT headfit',A)
c=np.interp(z,zs,cy);lin=np.polyval(A,P[:,0]);w=np.clip((-.30-P[:,0])/.2,0,1)
sh=np.where(nk,(1-w)*c+w*lin,0);P[:,1]-=sh*np.clip((z-2.35)/.2,0,1)
out=(z>2.4)
P[out,1]=np.sign(P[out,1])*np.minimum(abs(P[out,1]),.30)
P[:,1]-=yc(P[(z<2.3),1])
# crest zone: flatten leftover flames toward the centre plane, recentre slices by their bounds
za=np.arange(2.45,3.15,.05);md=[]
for a in za:
    k=(abs(P[:,2]-a)<.05)&(P[:,0]>-.33);md.append(sum(np.percentile(P[k,1],[8,92]))/2 if k.sum()>6 else 0)
pf=np.polyfit(za,md,2);ww=np.clip((P[:,0]+.50)/.28,0,1);ww=ww*ww*(3-2*ww)
P[:,1]-=np.polyval(pf,np.clip(P[:,2],2.45,3.15))*ww*np.clip((P[:,2]-2.35)/.2,0,1)
# ---- level the trunk, then lift the neck
def rot(P,cx,cz,a,w):
    a=a*w;dx,dz=P[:,0]-cx,P[:,2]-cz;Q=P.copy();Q[:,0]=cx+np.cos(a)*dx-np.sin(a)*dz;Q[:,2]=cz+np.sin(a)*dx+np.cos(a)*dz;return Q
nw=np.clip((P[:,2]-.25*P[:,0]-2.25)/.55,0,1);nw=nw*nw*(3-2*nw)
P=rot(P,.0,2.35,math.radians(-20),nw)
P=rot(P,.81,1.38,math.radians(35),np.ones(len(P)));P[:,2]+=.20
P[:,1]*=1.08
nk2=np.clip((P[:,2]-1.95)/.3,0,1)*np.clip((P[:,0]+1.05)/.2,0,1);P[:,1]*=1+.22*nk2
bel=np.exp(-((P[:,0]-.12)/.55)**2)*np.clip((1.62-P[:,2])/.4,0,1);P[:,2]-=.13*bel;P[:,1]*=1+.10*np.exp(-((P[:,0]-.1)/.6)**2)
for v,p in zip(b.verts,P):v.co=p
bmesh.ops.recalc_face_normals(b,faces=b.faces)
print('OUT trunk y',P[:,1].min().round(2),P[:,1].max().round(2),'x',P[:,0].min().round(2),P[:,0].max().round(2),'z',P[:,2].min().round(2),P[:,2].max().round(2))
# ---- limbs: tapered sweeps
def tube(pts,rad,b=b,seg=16,sub=6,flat=1.0):
    pts=[Vector(p) for p in pts];C=[];R=[]
    n=len(pts)
    for i in range(n-1):
        p0,p1,p2,p3=pts[max(i-1,0)],pts[i],pts[i+1],pts[min(i+2,n-1)]
        for k in range(sub):
            t=k/sub;C.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3));s=t*t*(3-2*t);R.append(rad[i]*(1-s)+rad[i+1]*s)
    C.append(pts[-1]);R.append(rad[-1]);rings=[]
    for i,c in enumerate(C):
        d=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized();u=Vector((0,1,0));u=(u-d*u.dot(d)).normalized();v=d.cross(u)
        rings.append([b.verts.new(c+u*math.cos(2*math.pi*j/seg)*R[i]*flat+v*math.sin(2*math.pi*j/seg)*R[i]) for j in range(seg)])
    for r,q in zip(rings,rings[1:]):
        for j in range(seg):b.faces.new((r[j],r[(j+1)%seg],q[(j+1)%seg],q[j]))
    b.faces.new(rings[0][::-1]);b.faces.new(rings[-1])
Y=.25
def leg(pts,rad,y,foot,toe=0):
    ys=[y*.45,y*.92]+[y]*(len(pts)-2);k=[(x,q,z) for (x,z),q in zip(pts,ys)];rad=[rad[0]*.42]+[rad[1]*.98]+rad[2:];tube(k,rad,flat=.92)
    x,z=foot;c,s=math.cos(toe),math.sin(toe)
    f=lambda a,bb:(x+a*c-bb*s,y,z+a*s+bb*c)
    tube([f(-.02,.21),f(-.03,.12),f(-.035,.0)],[.092,.125,.155],sub=4)
def sweep(pts,b=b,seg=28,sub=8):
    A=np.array([[x,z,rv,ru] for (x,z),(rv,ru) in pts],float);n=len(A);C=[]
    for i in range(n-1):
        p0,p1,p2,p3=A[max(i-1,0)],A[i],A[i+1],A[min(i+2,n-1)]
        for k in range(sub):
            t=k/sub;C.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    C.append(A[-1]);rings=[]
    for i,c in enumerate(C):
        d=(C[min(i+1,len(C)-1)]-C[max(i-1,0)])[:2];d/=np.linalg.norm(d);nn=(-d[1],d[0])
        rings.append([b.verts.new((c[0]+nn[0]*math.sin(a)*c[2],math.cos(a)*c[3],c[1]+nn[1]*math.sin(a)*c[2])) for a in [2*math.pi*j/seg for j in range(seg)]])
    for r,q in zip(rings,rings[1:]):
        for j in range(seg):b.faces.new((r[j],r[(j+1)%seg],q[(j+1)%seg],q[j]))
    b.faces.new(rings[0][::-1]);b.faces.new(rings[-1])
from mathutils import Matrix
def ell(p,r):bmesh.ops.create_uvsphere(b,u_segments=20,v_segments=12,radius=1,matrix=Matrix.Translation(p)@Matrix.Diagonal((*r,1)))
sweep([((-.18,1.52),(.30,.22)),((-.40,1.76),(.41,.27)),((-.60,2.02),(.345,.225)),((-.74,2.26),(.27,.185)),((-.88,2.44),(.20,.15)),((-1.0,2.50),(.13,.125))])
sweep([((-.90,2.53),(.09,.09)),((-1.00,2.42),(.175,.145)),((-1.11,2.28),(.165,.135)),((-1.21,2.12),(.115,.098)),((-1.285,1.99),(.105,.092)),((-1.33,1.91),(.085,.08)),((-1.345,1.875),(.045,.045))])
for q in(-1,1):
    ell((-1.00,q*.075,2.29),(.145,.085,.15));ell((-1.13,q*.105,2.41),(.075,.045,.05));ell((-1.345,q*.055,1.985),(.05,.042,.055))
fr=[.23,.19,.125,.128,.082,.080,.105,.085];hr=[.27,.24,.15,.135,.090,.086,.108,.085]
leg([(-.30,1.52),(-.42,1.28),(-.78,1.16),(-.98,1.12),(-1.0,.95),(-.93,.76),(-.88,.66),(-.93,.58)],fr,Y*SWAP,(-.96,.42),.45)
leg([(-.30,1.52),(-.34,1.22),(-.42,.86),(-.44,.70),(-.41,.50),(-.37,.32),(-.36,.24),(-.42,.15)],fr,-Y*SWAP,(-.45,0))
leg([(.62,1.42),(.48,1.12),(.82,.84),(.98,.70),(1.04,.50),(1.08,.32),(1.09,.24),(1.02,.15)],hr,Y*SWAP,(.98,0))
leg([(.62,1.42),(.36,1.10),(.50,.80),(.58,.66),(.53,.48),(.46,.31),(.44,.24),(.37,.15)],hr,-Y*SWAP,(.33,0))
bmesh.ops.recalc_face_normals(b,faces=b.faces)
b.to_mesh(h.data);h.data.materials.clear()
def ap(o,t,**k):
    m=o.modifiers.new('m',t);[setattr(m,a,v) for a,v in k.items()]
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
ap(h,'REMESH',mode='VOXEL',voxel_size=.022);ap(h,'SMOOTH',factor=.5,iterations=9)
print('OUT body verts',len(h.data.vertices));h.data.name='horse_body';h.name='horse_body'
exec(open('/home/user/konark/horse/dress.py').read()) if 'dress' in sys.argv else None
m=bpy.data.materials.new('stone');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.36,.30,.24,1);m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.9
for o in bpy.data.objects:
    if o.type=='MESH':o.data.materials.clear();o.data.materials.append(m);[setattr(p,'use_smooth',True) for p in o.data.polygons]
bpy.ops.wm.save_as_mainfile(filepath=f'/home/user/konark/horse/horse{TAG}.blend')
sc.cycles.samples=8
if TAG=='A':
    shoot(sc,(-.1,-10,1.35),(-.1,0,1.35),'/home/user/konark/horse/m0.png',ortho=3.6)
    shoot(sc,(-4.6,-5.2,1.9),(-.15,0,1.25),'/home/user/konark/horse/m1.png')
    shoot(sc,(-3.2,-2.6,2.5),(-.95,0,2.1),'/home/user/konark/horse/m2.png')
    from PIL import Image
    s=Image.new('RGB',(2100,700));[s.paste(Image.open(f'/home/user/konark/horse/m{i}.png').convert('RGB'),(i*700,0)) for i in range(3)];s.save('/home/user/konark/horse/m.jpg')
