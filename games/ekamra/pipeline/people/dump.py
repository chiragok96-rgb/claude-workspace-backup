"""Rocketbox (MIT) avatars and motion clips -> npz on a 24-bone skeleton. usage: python dump.py av|an <rocketbox Assets> <outDir> names…"""
import bpy,sys,os,glob,numpy as np
from mathutils import Matrix,Quaternion
B=['Pelvis','Spine','Spine1','Spine2','Neck','Head','L Clavicle','L UpperArm','L Forearm','L Hand','R Clavicle','R UpperArm','R Forearm','R Hand','L Thigh','L Calf','L Foot','L Toe0','R Thigh','R Calf','R Foot','R Toe0','L Finger2','R Finger2']; IX={'Bip01 '+b:i for i,b in enumerate(B)}
mode,A,O=sys.argv[1:4]; os.makedirs(O,exist_ok=True); C=Matrix(((1,0,0),(0,0,1),(0,-1,0))).to_quaternion(); Cm=np.array(C.to_matrix())
def red(n,par):
    while n is not None and n not in IX: 
        if 'Finger' in n: return IX['Bip01 L Finger2' if ' L ' in n else 'Bip01 R Finger2'] if 'Finger0' not in n else IX['Bip01 L Hand' if ' L ' in n else 'Bip01 R Hand']
        n=par.get(n)
    return IX[n] if n else 0
def load(p):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.fbx_import(filepath=p); return [o for o in bpy.data.objects if o.type=='ARMATURE'][0]
def qp(m): m=m.normalized(); q=C@m.to_quaternion(); t=Cm@np.array(m.translation); return [q.x,q.y,q.z,q.w],t
for n in sys.argv[4:]:
    if mode=='av':
        p=glob.glob(f'{A}/Avatars/*/{n}/Export/{n}.fbx')[0]; arm=load(p); par={b.name:(b.parent.name if b.parent else None) for b in arm.data.bones}; M=arm.matrix_world; R=[qp(Matrix(M@arm.data.bones['Bip01 '+b].matrix_local)) for b in B]; pi=[]
        for b in B:
            q=par.get('Bip01 '+b); 
            while q is not None and q not in IX: q=par.get(q)
            pi.append(IX[q] if q else -1)
        out=dict(bq=np.array([r[0] for r in R],'f4'),bp=np.array([r[1] for r in R],'f4'),par=np.array(pi)); eye={}
        for k,o in enumerate(sorted([o for o in bpy.data.objects if o.type=='MESH' and '80' in o.name or o.type=='MESH' and 'hipoly' in o.name],key=lambda o:o.name)[:1]):
            me=o.data; me.calc_loop_triangles(); nv=len(me.vertices); P=np.empty(nv*3,'f4'); me.vertices.foreach_get('co',P); P=P.reshape(-1,3); mw=np.array(o.matrix_world); P=P@mw[:3,:3].T+mw[:3,3]; P=P@Cm.T; nt=len(me.loop_triangles); T=np.empty(nt*3,'i4'); me.loop_triangles.foreach_get('vertices',T); Lp=np.empty(nt*3,'i4'); me.loop_triangles.foreach_get('loops',Lp); mi=np.empty(nt,'i4'); me.loop_triangles.foreach_get('material_index',mi); uv=np.empty(len(me.loops)*2,'f4'); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)[Lp]; nr=np.empty(len(me.loops)*3,'f4'); me.corner_normals.foreach_get('vector',nr); nr=nr.reshape(-1,3)[Lp]@np.linalg.inv(mw[:3,:3])@Cm.T; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
            gn=[g.name for g in o.vertex_groups]; gi=[red(g,par) for g in gn]; W=np.zeros((nv,24),'f4'); E=np.zeros(nv,'f4')
            for v in me.vertices:
                for g in v.groups: W[v.index,gi[g.group]]+=g.weight; E[v.index]+=g.weight*('Eye' in gn[g.group] and 'Eyebrow' not in gn[g.group] and 'Blink' not in gn[g.group])
            W/=W.sum(1,keepdims=True)+1e-9; out|=dict(P=P[T],N=nr,UV=uv,W=W[T],M=mi,E=E[T],V=T,mats=np.array([m.name for m in me.materials]))
        np.savez_compressed(f'{O}/{n}.npz',**out); print(n,o.name,nt,[m.name for m in me.materials],'h',round(float(P[:,1].max()),3),'eyes',int((E>.5).sum()))
    else:
        d,f=n.split('/'); p=f'{A}/Animations/all_animations_max_motextr_{d}/{f}.max.fbx'; arm=load(p); a=bpy.data.actions[0]; s,e=a.frame_range; sc=bpy.context.scene; F=range(int(s),int(e)+1); Q=np.empty((len(F),24,4),'f4'); T=np.empty((len(F),3),'f4'); pb=[arm.pose.bones['Bip01 '+b] for b in B]; H=bpy.data.objects.get('MotionExtractionHelper'); X=np.zeros((len(F),3),'f4')
        for i,t in enumerate(F):
            sc.frame_set(t); M=arm.matrix_world
            for j,b in enumerate(pb):
                q,tr=qp(M@b.matrix); Q[i,j]=q
                if j==0: T[i]=tr
            if H: X[i]=Cm@np.array(H.matrix_world.translation)
        np.savez_compressed(f'{O}/{f}.npz',Q=Q,T=T,X=X); print(f,len(F),'pel',T[0].round(2),T[-1].round(2),'help',X[0].round(2),X[-1].round(2))
