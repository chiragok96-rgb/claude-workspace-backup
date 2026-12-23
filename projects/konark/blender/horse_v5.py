import bpy
bpy.ops.wm.open_mainfile(filepath='/home/user/konark/konark_v4.blend')
R={}
for t in 'AB':
    with bpy.data.libraries.load(f'/home/user/konark/horse/horse{t}.blend') as (a,b):b.meshes=[m for m in a.meshes if m in('horse_body','horse_dress')] or a.meshes
    R[t]=b.meshes;print('OUT',t,[m.name for m in b.meshes])
st=[o for o in bpy.data.objects if o.name=='horse_0'][0].data.materials[0]
dk=bpy.data.materials['khondalite_lite']
for i in range(7):
    o=bpy.data.objects[f'horse_{i}'];t='AB'[i%2]
    for m in R[t]:
        m.materials.clear();m.materials.append(dk if 'dress' in m.name else st);m.shade_smooth()
    o.data=[m for m in R[t] if 'body' in m.name][0];o.scale=(1.14,)*3;o.location.z=.77
    d=bpy.data.objects.new(f'horse_dress_{i}',[m for m in R[t] if 'dress' in m.name][0]);o.users_collection[0].objects.link(d);d.matrix_world=o.matrix_basis.copy()
    d.location=o.location;d.rotation_euler=o.rotation_euler;d.scale=o.scale
bpy.ops.wm.save_as_mainfile(filepath='/home/user/konark/konark_v5.blend')
