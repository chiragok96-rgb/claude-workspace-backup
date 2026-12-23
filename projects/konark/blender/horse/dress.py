# Konark dress: runs inside make.py; all pieces are real geometry
T=BVHTree.FromObject(h,bpy.context.evaluated_depsgraph_get())
db=bmesh.new()
def contour(c,n,k=56,off=.0,far=1.2):
    c=Vector(c);n=Vector(n).normalized();u=Vector((0,1,0));v=n.cross(u).normalized();o=[]
    for i in range(k):
        a=2*math.pi*i/k;d=u*math.cos(a)+v*math.sin(a)
        r=T.ray_cast(c+d*far,-d,far)
        p=r[0] if r[0] else c+d*.2
        o.append((p+d*off,d))
    q=[x[0] for x in o]
    for _ in range(2):q=[(q[i-1]+q[i]*2+q[(i+1)%k])/4 for i in range(k)]
    return [(a,x[1]) for a,x in zip(q,o)],n
def band(c,n,w,t,k=56,far=1.2):
    r,n=contour(c,n,k,0,far);w/=2;S=[]
    for p,d in r:S.append([db.verts.new(p+x) for x in(-d*.04-n*w,d*t-n*w*.9,d*t+n*w*.9,-d*.04+n*w)])
    for i in range(k):
        a,q=S[i],S[(i+1)%k]
        for j in range(4):db.faces.new((a[j],q[j],q[(j+1)%4],a[(j+1)%4]))
from mathutils import Matrix
def ball(p,r,sc3=(1,1,1),m=None):
    M_=Matrix.Translation(p)@(m or Matrix())@Matrix.Diagonal((*[r*x for x in sc3],1));bmesh.ops.create_uvsphere(db,u_segments=10,v_segments=7,radius=1,matrix=M_)
def beads(c,n,num,r,off=.0,far=1.2,sel=lambda p:True):
    q,n=contour(c,n,num,off,far)
    for p,d in q:
        if sel(p):ball(p,r)
# neck collars, axis read from the pose
N=[((-.62,0,1.86),(-.62,0,.78)),((-.72,0,2.02),(-.62,0,.78))]
band(*N[0],.085,.035);beads(*N[0],34,.034,.045)
beads(*N[1],30,.028,.01)
# bell row under the big collar
q,n=contour(N[0][0],N[0][1],34,.03)
for p,d in q[::2]:
    if d.z<.35:ball(p-n*.105,.042,(1,1,1.25))
# girth, breast strap line, saddle cloth
band((-.12,0,1.55),(1,0,.05),.10,.03);beads((-.12,0,1.55),(1,0,.05),46,.026,.035)
def cloth(x0,x1,zlow,t):
    nx,na=16,33;G=[]
    for i in range(nx+1):
        x=x0+(x1-x0)*i/nx;row=[]
        for j in range(na):
            a=math.pi*(-.60+1.20*j/(na-1));d=Vector((0,math.sin(a),math.cos(a)));c=Vector((x,0,1.55))
            r=T.ray_cast(c+d*1.2,-d,1.2);p=(r[0] or c+d*.3)+d*t;row.append(p)
        G.append(row)
    V=[[db.verts.new(p) for p in r] for r in G]
    I=[[db.verts.new(p-(p-Vector((p.x,0,1.55))).normalized()*(t+.03)) for p in r] for r in G]
    for i in range(nx):
        for j in range(na-1):
            db.faces.new((V[i][j],V[i][j+1],V[i+1][j+1],V[i+1][j]));db.faces.new((I[i][j],I[i+1][j],I[i+1][j+1],I[i][j+1]))
    for i in range(nx):
        for j in(0,na-1):db.faces.new((V[i][j],V[i+1][j],I[i+1][j],I[i][j]))
    for j in range(na-1):
        for i in(0,nx):db.faces.new((V[i][j],I[i][j],I[i][j+1],V[i][j+1]))
    for i in range(nx+1):
        for j in(0,na-1):ball(G[i][j],.030)
    for j in range(0,na):
        for i in(0,nx):ball(G[i][j],.024)
    for j in(6,na-7):
        for i in(4,8,12):
            p=G[i][j];ball(p,.045)
            for a in range(8):
                e=Vector((math.cos(a*math.pi/4),0,math.sin(a*math.pi/4)))*.085
                rr=T.ray_cast(p+e+Vector((0,math.copysign(.5,p.y),0)),Vector((0,-math.copysign(1,p.y),0)),1.)
                if rr[0]:ball(rr[0]+Vector((0,math.copysign(t,p.y),0)),.030)
cloth(.0,.56,1.3,.022)
# crest line from the mesh itself, plaited mane as overlapping locks
crest=[]
for i in range(20):
    a=math.radians(78-i*5.0);c=Vector((-.70,0,2.0));d=Vector((math.sin(a),0,math.cos(a)))
    r=T.ray_cast(c+d*1.5,-d,1.5)
    if r[0]:crest.append(r[0])
print('OUT crest',[(round(p.x,2),round(p.z,2)) for p in crest][::3])
for i,p in enumerate(crest[:-1]):
    t=(crest[i+1]-p).normalized();ang=math.atan2(t.z,t.x);m=Matrix.Rotation(-ang,4,'Y')
    ball(p+Vector((0,0,.0)),.075,(1.0,.75,.85),m)
    for s in(-1,1):ball(p+Vector((0,s*.075,-.05)),.06,(.62,.5,1.5),m)
# tail: thick bound rope falling from the dock
tail=[(.86,0,1.74),(1.04,0,1.80),(1.17,0,1.66),(1.20,0,1.35),(1.17,0,1.02),(1.19,0,.70)]
tube(tail,[.07,.09,.095,.105,.115,.05],b=db,seg=14,sub=6)
for x,z,r in[(1.195,1.50,.125),(1.193,1.20,.135)]:
    for a in range(12):ball(Vector((x+math.cos(a*math.pi/6)*r*.85,math.sin(a*math.pi/6)*r*.85,z)),.034)
# bridle: noseband, cheek band, and the strap between them
ax=Vector((.50,0,.80)).normalized();hx=Vector((-1.235,0,2.08))
band(hx,ax,.05,.018,40,.30)
for s in(-1,1):
    for k in range(1,12):
        c=hx+(Vector((-.93,0,2.44))-hx)*(k/12);r=T.ray_cast(c+Vector((0,s*.6,0)),Vector((0,-s,0)),.6)
        if r[0]:ball(r[0]+Vector((0,s*.006,0)),.019)
    e=Vector((-1.135,s*.142,2.395));ball(e,.040,(1.15,.55,.9));ball(e+Vector((0,s*.011,0)),.013)
    # rosette on the cheek
    r=T.ray_cast(Vector((-1.0,s*.8,2.28)),Vector((0,-s,0)),.8)
    if r[0]:
        ball(r[0],.032)
        for a in range(8):ball(r[0]+Vector((math.cos(a*math.pi/4)*.052,-s*.006,math.sin(a*math.pi/4)*.052)),.018)
# brow pendant
for k in range(4):
    c=Vector((-.98,0,2.40))+(hx-Vector((-.98,0,2.40)))*(k/4);dd=Vector((-.80,0,.50)).normalized();r=T.ray_cast(c+dd*.6,-dd,.6)
    if r[0]:ball(r[0],.026)
# ears
poll=Vector((-.97,0,2.60))
for s in(-1,1):tube([poll+Vector((.02,s*.07,-.04)),poll+Vector((-.01,s*.085,.09)),poll+Vector((-.05,s*.08,.20))],[.05,.055,.012],b=db,seg=10,sub=4)
bmesh.ops.recalc_face_normals(db,faces=db.faces)
me=bpy.data.meshes.new('horse_dress');db.to_mesh(me);dr=bpy.data.objects.new('horse_dress',me);sc.collection.objects.link(dr)
