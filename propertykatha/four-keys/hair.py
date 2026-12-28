# Real strand hair, grown on the scalp and combed, one curve per lock. Replaces the modelled hair caps.
import bpy,numpy as np,math
from mathutils import Vector as V,noise
from mathutils.bvhtree import BVHTree
ST={ # n strands, length, parting x, lift, colour, style
 'seller':(17000,.050,.030,.50,(.010,.007,.005),'side'),'elder':(15000,.030,.028,.35,(.58,.56,.53),'back'),'brother':(17000,.046,-.02,.62,(.011,.007,.005),'fringe'),
 'buyer':(17000,.040,.034,.42,(.009,.006,.005),'side'),'clerk':(14000,.036,-.032,.35,(.40,.385,.365),'side'),'lawyer':(17000,.046,-.034,.40,(.010,.007,.006),'back'),'sister':(24000,.16,.0,.02,(.008,.0055,.0045),'bun')}
def mat_(c,n):
    m=bpy.data.materials.new('hair_'+n);m.use_nodes=True;nt=m.node_tree;p=nt.nodes['Principled BSDF'];i=nt.nodes.new('ShaderNodeHairInfo');r=nt.nodes.new('ShaderNodeMix');r.data_type='RGBA';nt.links.new(i.outputs['Random'],r.inputs[0]);r.inputs[6].default_value=(*[x*.65 for x in c],1);r.inputs[7].default_value=(*[min(1,x*1.7) for x in c],1);nt.links.new(r.outputs[2],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.55;p.inputs['Specular IOR Level'].default_value=.20;return m
def grow(a):
    n=a.n;N,Ln,part,lift,col,sty=ST[n];cap=[o for o in a.obs if o.type=='MESH' and any(k in o.name for k in('short0','hair_bun'))]
    if not cap:print('NO CAP',n);return
    cap=cap[0];bd=a.body;mw=bd.matrix_world;dg=bpy.context.evaluated_depsgraph_get();sh=bd.data.shape_keys
    co=np.array([mw@v.co for v in bd.data.vertices]);cc=[cap.matrix_world@v.co for v in cap.data.vertices];cb=BVHTree.FromPolygons(cc,[tuple(p.vertices) for p in cap.data.polygons]);ca=np.array(cc);hd=a.r.matrix_world@a.r.data.bones['head'].head_local;top=co[:,2].max();fs=[]
    for p in bd.data.polygons:
        c=co[list(p.vertices)].mean(0)
        if c[2]>hd.z+.01:fs.append(tuple(p.vertices))
    skull=BVHTree.FromPolygons([V(c) for c in co],fs);tri=[];ctr=V((0,(co[[i for f in fs for i in f]][:,1].min()+co[[i for f in fs for i in f]][:,1].max())/2+.012,top-.095))
    for f in fs:
        for k in range(1,len(f)-1):tri.append((f[0],f[k],f[k+1]))
    P=co[np.array(tri)];nr=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);ar=np.linalg.norm(nr,axis=1);ce=P.mean(1)
    ok=[]
    for c,q,w in zip(ce,nr,ar):
        nn=V(q/(w+1e-12));h=cb.ray_cast(V(c)+nn*.0005,nn,.045);ok.append((h[0] is not None and c[2]>hd.z+.035) or (c[1]>ctr.y+.030+.25*max(0,hd.z+.03-c[2]) and hd.z-(.012 if sty!='bun' else .004)<c[2]<top-.07))
    ok=np.array(ok);tp=P[ok];tn=nr[ok]/ar[ok][:,None];w=ar[ok]/ar[ok].sum();rg=np.random.default_rng(5);id_=rg.choice(len(w),N,p=w);u=rg.random((N,2));f=u.sum(1)>1;u[f]=1-u[f];R=tp[id_,0]+u[:,:1]*(tp[id_,1]-tp[id_,0])+u[:,1:]*(tp[id_,2]-tp[id_,0])
    import collections                                       # hairline: thin out and shorten towards the edge
    ec=collections.Counter(tuple(sorted(e)) for t in np.array(tri)[ok] for e in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])));ed=np.array([(co[i]+co[j])/2 for (i,j),k in ec.items() if k==1]);K=7;out=np.zeros((N,K,3));L=np.zeros(N);bn=None
    if sty=='bun':
        far=ca[(ca[:,1]>np.percentile(ca[:,1],72))];bn=V(far.mean(0));br=float(np.percentile(np.linalg.norm(far-far.mean(0),axis=1),80))
    for i in range(N):
        p=V(R[i]);nn=V(tn[id_[i]]);d=np.linalg.norm(ed-R[i],axis=1).min();e=min(1,d/(.034 if p.y>ctr.y+.02 and p.z<hd.z+.06 else .016));nz=noise.noise(p*55);nz2=noise.noise(p*55+V((9,3,1)))
        if rg.random()>(.45+1.2*e if sty=='bun' else .22+1.05*e):L[i]=-1;continue
        q=p-ctr;topn=max(0,min(1,(q.z-.030)/.045));fr=max(0,min(1,(-q.y-.02)/.06))
        if sty=='bun':
            ax=bn-p;l=ax.length;g=[];sd=-1 if p.x<part else 1
            for k in range(K):
                t=k/(K-1);x=p.lerp(bn+V((rg.normal(0,.010),0,rg.normal(0,.010))),t);h=skull.find_nearest(x);x=h[0]+h[1]*(.0010+(.0080-.004*math.exp(-((p.x-part)/.010)**2)*fr)*math.sin(math.pi*min(1,t*1.15+.03))**.6*(.55+.45*rg.random())) if t<.93 else x;g.append(x)
            out[i]=g;L[i]=1;continue
        sidec=V((-.95 if p.x<part else .75,.35,.10)) if sty=='side' else V((-.55 if p.x<part else .55,.95,.10)) if sty=='back' else V((-.55 if p.x>part else .35,-.65 if fr>.2 else .4,.10))
        low=V((0,.42,-1.));pd=abs(p.x-part)+.35*abs(p.y-ctr.y)*0;ov=max(0,1-pd/.010);c=sidec*topn+low*(1-topn);lay=math.exp(-pd/.012)*topn;c=(c-nn*c.dot(nn));c.normalize();ln=Ln*(.28+.72*topn**.7)*(.45+.55*e)*(.8+.35*rg.random());lf=lift*(topn*.8+.10)*(1+.5*fr);lf*=1-.75*lay;p=p-c*(.007*lay*rg.random());dr=(nn*lf+c*(1-lf*.5)+V((nz,nz2,0))*.38+V(rg.normal(0,.09,3)));dr.normalize();x=p.copy()-nn*.001;out[i,0]=x
        for k in range(1,K):
            x=x+dr*ln/(K-1);h=skull.find_nearest(x)
            if h[0] is not None:
                g=(x-h[0]).dot(h[1]);mn=.0015+.004*topn*(k/K)
                if g<mn:x=h[0]+h[1]*mn
                nn2=h[1];t_=c-nn2*c.dot(nn2);dr=(dr*.72+t_*.34-nn2*.06*k/K+V((nz2,nz,0))*.05);dr.normalize()
            out[i,k]=x
        L[i]=1
    out=out[L>0];rad=.00030 if sty!='bun' else .00034
    if sty=='bun':                                         # the knot itself: strands wound round
        m=3600;B=np.zeros((m,K,3));th=rg.uniform(0,2*math.pi,m);ph=np.arcsin(rg.uniform(-1,1,m));rr=br*.92*rg.uniform(.93,1.0,m)
        for k in range(K):
            t=th+k*.20;z=ph+.22*np.sin(t*1+ph*2);B[:,k,0]=bn.x+rr*np.cos(z)*np.cos(t);B[:,k,2]=bn.z+rr*np.cos(z)*np.sin(t);B[:,k,1]=bn.y+rr*.80*np.sin(z)
        out=np.concatenate([out,B])
    cu=bpy.data.hair_curves.new('strands_'+n);cu.add_curves([K]*len(out));cu.position_data.foreach_set('vector',out.astype(np.float32).ravel());ra=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');tap=np.tile(np.array([1,1,1,.95,.85,.6,.2]),len(out))*rad;ra.data.foreach_set('value',tap.astype(np.float32));cu.materials.append(mat_(col,n));o=bpy.data.objects.new(n+'_strands',cu);bpy.context.scene.collection.objects.link(o)
    b=a.r.data.bones['head'];o.parent=a.r;o.parent_type='BONE';o.parent_bone='head';bpy.context.view_layer.update();pb=a.r.pose.bones['head'];o.matrix_parent_inverse=(a.r.matrix_world@pb.matrix@__import__('mathutils').Matrix.Translation((0,b.length,0))).inverted();o.matrix_world=__import__('mathutils').Matrix()
    a.obs.append(o)
    if sty=='bun':                                       # a dark core so nothing shows through
        import bmesh;bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=16,radius=br*.86);me=bpy.data.meshes.new('core');bm.to_mesh(me);k=bpy.data.objects.new(n+'_core',me);me.materials.append(o.data.materials[0]);bpy.context.scene.collection.objects.link(k);k.parent=a.r;k.parent_type='BONE';k.parent_bone='head';k.matrix_parent_inverse=o.matrix_parent_inverse;k.matrix_basis=__import__('mathutils').Matrix.LocRotScale(bn,None,(1,.8,1));a.obs.append(k)
    # the scalp under the hair takes the hair's colour, so no bare skin shows between strands
    sm=bpy.data.materials.new('scalp_'+n);sm.use_nodes=True;sp=sm.node_tree.nodes['Principled BSDF'];g=col[0]>.1;sp.inputs['Base Color'].default_value=(*( (.30,.25,.21) if g else (.012,.008,.006)),1);sp.inputs['Roughness'].default_value=.95;sp.inputs['Specular IOR Level'].default_value=.05;bd.data=bd.data.copy();bd.data.materials.append(sm);si=len(bd.data.materials)-1;tset=set();oi=0;q=0
    for p in bd.data.polygons:
        c=V(co[list(p.vertices)].mean(0));nn=p.normal
        if c.z<hd.z+.035:continue
        h=cb.ray_cast(c+nn*.0005,nn,.045)
        if (h[0] is not None or (c.y>ctr.y+.035 and c.z>hd.z+.012)) and np.linalg.norm(ed-np.array(c),axis=1).min()>(.0075 if sty=='bun' else .010):p.material_index=si;q+=1
    print('SCALP',n,q)
    a.obs.remove(cap);bpy.data.objects.remove(cap)
