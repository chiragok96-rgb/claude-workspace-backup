# Posing helpers: every pose is given in the person's own space (they face -Y, z up, metres), never as raw joint angles, so hands and feet go where a real one would.
import bpy,math
from mathutils import Vector as V,Matrix as M,Quaternion as Q
def upd():bpy.context.view_layer.update()
def turn(r,b,q,at=None):
    "rotate a pose bone by a world-ish (armature space) quaternion about its head"
    p=r.pose.bones[b];h=p.matrix.translation.copy() if at is None else at;p.matrix=M.Translation(h)@q.to_matrix().to_4x4()@M.Translation(-h)@p.matrix;upd()
def seg(r,a,b):return (r.pose.bones[b].head-r.pose.bones[a].head)
def aim(r,a,b,d,w=1):
    "swing bone a so that joint b lies in direction d from it"
    q=seg(r,a,b).rotation_difference(V(d));turn(r,a,Q().slerp(q,w))
def ik(r,s,target,pole,chain=('upperarm01','lowerarm01','wrist')):
    A,B,C=[c+'.'+s for c in chain];pa=r.pose.bones[A].head.copy();l1=seg(r,A,B).length;l2=seg(r,B,C).length;t=V(target)-pa;d=min(t.length,(l1+l2)*.985);t.normalize()
    ca=max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)));p=V(pole);p=(p-p.dot(t)*t).normalized();el=pa+t*(l1*ca)+p*(l1*math.sqrt(1-ca*ca));aim(r,A,B,el-pa);aim(r,B,C,pa+t*d-r.pose.bones[B].head)
def hand(r,s,fwd,palm):
    "point the hand along fwd with the palm facing palm"
    w='wrist.'+s;p=r.pose.bones;f0=(p['finger3-1.'+s].head-p[w].head).normalized();a=(p['finger2-1.'+s].head-p['finger5-1.'+s].head).normalized();n0=f0.cross(a)*(1 if s=='L' else -1);n0=n0.normalized();s0=f0.cross(n0)
    f=V(fwd).normalized();n=V(palm);n=(n-n.dot(f)*f).normalized();S=f.cross(n);A=M((f0,n0,s0)).transposed();B=M((f,n,S)).transposed();full=(B@A.inverted()).to_quaternion()
    # a real forearm takes about half of the twist
    lo='lowerarm02.'+s;ax=seg(r,'lowerarm01.'+s,w).normalized();tw=2*math.atan2(V((full.x,full.y,full.z)).dot(ax),full.w);tw=(tw+math.pi)%(2*math.pi)-math.pi
    turn(r,'lowerarm01.'+s,Q(ax,tw*.3));turn(r,lo,Q(ax,tw*.35))
    f0=(p['finger3-1.'+s].head-p[w].head).normalized();a=(p['finger2-1.'+s].head-p['finger5-1.'+s].head).normalized();n0=(f0.cross(a)*(1 if s=='L' else -1)).normalized();A=M((f0,n0,f0.cross(n0))).transposed();turn(r,w,(B@A.inverted()).to_quaternion())
def curl(r,s,amt,thumb=None,spread=0):
    "amt = curl in degrees for index, middle, ring, little (each joint); fingers bend towards the palm"
    p=r.pose.bones;w='wrist.'+s;amt=[amt]*4 if not hasattr(amt,'__len__') else amt
    for i,a in enumerate(amt):
        k=i+2;f=(p[f'finger{k}-2.{s}'].head-p[f'finger{k}-1.{s}'].head).normalized();sd=(p['finger2-1.'+s].head-p['finger5-1.'+s].head).normalized();ax=(sd-sd.dot(f)*f).normalized()*(-1 if s=='L' else 1)
        for j,m in((1,1.),(2,1.15),(3,.75)):
            turn(r,f'finger{k}-{j}.{s}',Q(ax,math.radians(a*m)))
    if thumb:
        f=(p['finger3-1.'+s].head-p[w].head).normalized();sd=(p['finger2-1.'+s].head-p['finger5-1.'+s].head).normalized();n=(f.cross(sd)*(1 if s=='L' else -1)).normalized()
        turn(r,'finger1-1.'+s,Q(f*(-1 if s=='L' else 1),math.radians(thumb[0])))
        t=(p['finger1-3.'+s].head-p['finger1-2.'+s].head).normalized();ax=t.cross(n);ax=ax.normalized()
        for j in(2,3):turn(r,f'finger1-{j}.{s}',Q(ax,math.radians(thumb[1])))
def reset(r):
    for b in r.pose.bones:b.rotation_mode='QUATERNION';b.matrix_basis=M()
    upd()
