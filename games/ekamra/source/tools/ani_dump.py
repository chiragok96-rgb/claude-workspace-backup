import bpy,sys
for a in sys.argv[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f'/home/user/microsoft/microsoft-rocketbox/Assets/Animals/{a}/Export/{a}.fbx')
    for o in bpy.data.objects: print(a,o.type,o.name,[round(v,3) for v in o.dimensions], len(o.data.polygons) if o.type=='MESH' else '')
    ar=[o for o in bpy.data.objects if o.type=='ARMATURE']
    for r in ar:
        for b in r.data.bones: h=r.matrix_world@b.head_local; print('  ',b.name,'<',b.parent.name if b.parent else '-',[round(v,2) for v in h])
    print('actions',[ (x.name,x.frame_range[:]) for x in bpy.data.actions][:4])
