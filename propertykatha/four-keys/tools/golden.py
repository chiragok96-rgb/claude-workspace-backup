# python3 tools/golden.py   run after film.py (and pourfix.py): evening falls while the camera comes down for the last scene; shutters on the hut's back wall
import bpy,sys,os,math
from mathutils import Vector as V
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H);from kit import *
bpy.ops.wm.open_mainfile(filepath=H+'/assets/film.blend');sc=bpy.context.scene;fr_=lambda t:t*24+1
RZ=float(os.environ.get('RZ','-2.30'));E1=float(os.environ.get('SE','11'));EX=float(os.environ.get('EX','.25'));T0,T1=52.45,53.75
nt=sc.world.node_tree;N=nt.nodes.new;L=nt.links.new;e0=[n for n in nt.nodes if n.type=='TEX_ENVIRONMENT'][0];bg=[n for n in nt.nodes if n.type=='BACKGROUND'][0]
im=bpy.data.images.load(H+'/assets/hdr/qwantani_sunset_puresky.hdr');im.pack();e=N('ShaderNodeTexEnvironment');e.image=im;m=N('ShaderNodeMapping');tc=N('ShaderNodeTexCoord');L(tc.outputs['Generated'],m.inputs[0]);L(m.outputs[0],e.inputs[0]);m.inputs['Rotation'].default_value=(0,0,RZ)
wm=N('ShaderNodeMix');wm.data_type='RGBA';wm.blend_type='MULTIPLY';wm.inputs[0].default_value=1;L(e.outputs[0],wm.inputs[6]);wm.inputs[7].default_value=(1.10,.93,.74,1)
lp=N('ShaderNodeLightPath');ca=N('ShaderNodeMix');ca.data_type='RGBA';ca.blend_type='MULTIPLY';L(lp.outputs['Is Camera Ray'],ca.inputs[0]);L(wm.outputs[2],ca.inputs[6]);ca.inputs[7].default_value=(.50,.325,.19,1)   # the sky as the camera sees it: deeper, golden
mx=N('ShaderNodeMix');mx.data_type='RGBA';L(e0.outputs[0],mx.inputs[6]);L(ca.outputs[2],mx.inputs[7]);L(mx.outputs[2],bg.inputs[0])
for t,v in((T0,0.),(T1,1.)):mx.inputs[0].default_value=v;mx.inputs[0].keyframe_insert('default_value',frame=fr_(t))
az=-math.radians(35.9)-RZ;el=math.radians(8.5);d=V((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)));l=bpy.data.lights.new('evening','SUN');l.color=(1,.60,.27);l.angle=.012;o=bpy.data.objects.new('evening',l);sc.collection.objects.link(o);o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y')
for t,v in((T0,0.),(T1,E1)):l.energy=v;l.keyframe_insert('energy',frame=fr_(t))
vs=sc.view_settings;ac=sc.animation_data.action
for f in [f for y in ac.layers for s_ in y.strips for cb in s_.channelbags for f in cb.fcurves]:
    if 'exposure' in f.data_path:
        for k in f.keyframe_points:
            if k.co[0]>fr_(53.9):k.co[1]=EX;k.handle_left[1]=k.handle_right[1]=EX
        f.update()
# the office hut seen from behind: two shuttered windows
of=[x for x in bpy.data.objects if x.name.startswith('floor') and x.parent and abs(x.matrix_world.translation.y)>5]
ro=[x.parent for x in of];ro=max(ro,key=lambda p:p.matrix_world.translation.y)
W_=MT('wood') if 'MT' in globals() else None;dk=mat('shutter',(.10,.055,.028),.7,bump=('noise',40,.5,.004))
yb=.35+1.9+.08
for x in(-.85,.85):
    box('wf',.86,.05,1.16,W_,ro,(x,yb+.02,1.55),b=.01)
    for s in(-1,1):
        box('ws',.36,.04,1.02,dk,ro,(x+s*.19,yb+.045,1.55),b=.008)
        for q in range(7):box('wl',.29,.022,.05,W_,ro,(x+s*.19,yb+.07,1.14+q*.135),b=.004)
    box('sill',1.0,.14,.05,MT('stone'),ro,(x,yb+.06,.95),b=.008)
out=H+'/assets/film.blend';bpy.ops.wm.save_as_mainfile(filepath=out,compress=False);print('GOLDEN',ro.name,ro.matrix_world.translation[:],flush=True)
