# python3 tools/handtest.py <variants.json> <outdir>   try pen grips on the lawyer's right hand: [name,fwd,palm,curl,thumb,thumb side turn]
import bpy,sys,os,json,math;H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H)
import body as B;from mathutils import Vector as V,Quaternion as Q
J=json.load(open(sys.argv[1]));O=sys.argv[2];os.makedirs(O,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=H+'/assets/film.blend');sc=bpy.context.scene;sc.frame_set(int(45.3*24)+1)
sc.render.engine='CYCLES';c=sc.cycles;c.samples=8;c.use_denoising=True;c.use_fast_gi=True;c.fast_gi_method='REPLACE';sc.render.use_persistent_data=True;sc.render.resolution_x=sc.render.resolution_y=420;sc.render.use_motion_blur=False;sc.render.image_settings.file_format='PNG'
pen=bpy.data.objects['pen'];p0=pen.location.copy()
R=min((o for o in bpy.data.objects if o.type=='ARMATURE' and 'finger1-3.R' in o.pose.bones),key=lambda o:(o.matrix_world@o.pose.bones['finger2-3.R'].tail-p0).length);b=R.pose.bones
cam=sc.camera;cam.animation_data_clear();cam.data.animation_data_clear();cam.rotation_mode='QUATERNION';print('RIG',R.name)
pose={x.name:x.matrix_basis.copy() for x in b};R.animation_data_clear();pen.animation_data_clear()
a=6*math.pi/4;ax=lambda v:V((v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a),v[2]))
rest=[x.name for x in b if x.name.startswith('finger') and x.name.endswith('.R')]
for n,fw,pa,cu,th,*ex in J:
    for k,m in pose.items():b[k].matrix_basis=m
    for k in rest+['wrist.R']:b[k].matrix_basis.identity()
    bpy.context.view_layer.update();B.hand(R,'R',V(fw),V(pa));B.curl(R,'R',cu,th)
    for bn,axv,d in(ex[0] if ex else []):B.turn(R,bn,Q(V(axv),math.radians(d)));bpy.context.view_layer.update()
    c0,d0=B.tripod(R,'R');w=R.matrix_world;p=w@c0;d=(w.to_3x3()@d0).normalized();g=(w@b['finger1-3.R'].tail-w@b['finger2-3.R'].tail).length;print(n,'gap mm',round(g*1000),'dir z',round(d.z,2),flush=True)
    pen.rotation_mode='QUATERNION';pen.location=p-d*.034;pen.rotation_quaternion=d.to_track_quat('Z','Y')
    cam.location=p+ax((.05,-.42,.40));cam.rotation_quaternion=(p+ax((0,.05,0))-cam.location).to_track_quat('-Z','Y');cam.data.lens=50;cam.data.sensor_height=36;cam.data.dof.use_dof=False
    sc.render.filepath=f'{O}/{n}.png';bpy.ops.render.render(write_still=True)
print('DONE',flush=True)
