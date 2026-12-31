import bpy,sys,time
t=time.time(); p=sys.argv[1]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.fbx_import(filepath=p)
for o in bpy.data.objects: print(o.name,o.type,o.matrix_world.to_scale()[:], o.rotation_euler[:] if o.type=='ARMATURE' else '', len(o.data.bones) if o.type=='ARMATURE' else '')
for a in bpy.data.actions: print(a.name,a.frame_range[:],bpy.context.scene.render.fps)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE']
if arm:
    A=arm[0]
    for n in ('Bip01 Pelvis','Bip01 Spine','Bip01 Spine1','Bip01 L Thigh','Bip01 L UpperArm','Bip01 L Clavicle','Bip01 Head'):
        b=A.data.bones.get(n); 
        if b: m=A.matrix_world@b.matrix_local; print(n,b.parent.name if b.parent else None,[round(v,3) for v in m.translation],[round(v,3) for v in m.to_quaternion()])
print('t',time.time()-t)
