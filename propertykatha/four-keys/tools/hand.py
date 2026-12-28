import bpy,sys
from mathutils import Vector as V
bpy.ops.wm.open_mainfile(filepath='assets/film.blend');sc=bpy.context.scene;r=bpy.data.objects['buyer_rig'];k=[o for o in bpy.data.objects if o.name.startswith('key') and o.animation_data]
print([o.name for o in k][:6])
for t in(3.4,5.0,5.8,6.4,6.7,7.6,8.1):
    sc.frame_set(int(t*24)+1);p=r.pose.bones;w=lambda b:tuple(round(x,2) for x in r.matrix_world@p[b].head);print('H',t,'root',tuple(round(x,2) for x in r.location),round(r.rotation_euler.z,2),'shoulder',w('upperarm01.R'),'wrist',w('wrist.R'),'tip',w('finger2-3.R'))
