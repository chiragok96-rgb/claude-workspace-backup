# python3 tools/camtest.py <shots.json> <outdir> [scale] [samples]   try camera angles on the baked film: [name,t,place,[cam],[look],[focus],fstop,lens]
import bpy,sys,os,json,math;H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H)
J=json.load(open(sys.argv[1]));O=sys.argv[2];k=float((sys.argv+[0]*5)[3] or .35);s=int((sys.argv+[0]*5)[4] or 6);os.makedirs(O,exist_ok=True)
from mathutils import Vector as V
import grainfx as G,pickle,numpy as np
bpy.ops.wm.open_mainfile(filepath=H+'/assets/film.blend');sc=bpy.context.scene;L=json.load(open(H+'/assets/streams.json'))
for q in pickle.load(open(H+'/assets/streams.pkl','rb')):
    q['o']=bpy.data.objects[q['name']]
    if q['name'] in L:ks,b0=L[q['name']];q['z1']=lambda t,ks=ks,b0=b0:L['JZ']+.012+L['F']*(b0+float(np.interp(t,[x for x,_ in ks],[y for _,y in ks])))
    G.ST.append(q)
sc.render.engine='CYCLES';c=sc.cycles;c.samples=s;c.use_denoising=True;c.max_bounces=4;c.use_fast_gi=True;c.fast_gi_method='REPLACE';sc.render.use_persistent_data=True;sc.render.resolution_x=int(540*k)*2;sc.render.resolution_y=int(960*k)*2;sc.render.use_motion_blur=False;sc.render.image_settings.file_format='PNG'
cam=sc.camera;cam.animation_data_clear();cam.data.animation_data_clear();cam.rotation_mode='QUATERNION';P=dict(gate=0,book=1,heap=2,lamps=3,office=4,jars=5,lawyer=6)
def w(n,p):a=P[n]*math.pi/4;R=9.2;return V((R*math.sin(a),-R*math.cos(a),0))+V((p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a),p[2]))
for n,t,pl,a,b,f,fs,le in J:
    G.update(t);sc.frame_set(int(t*24)+1);a,b,f=(w(pl,x) for x in(a,b,f));cam.location=a;cam.rotation_quaternion=(b-a).to_track_quat('-Z','Y');cam.data.lens=le;d=(b-a).normalized();cam.data.dof.focus_distance=(f-a).dot(d);cam.data.dof.aperture_fstop=fs
    sc.render.filepath=f'{O}/{n}.png';bpy.ops.render.render(write_still=True);print('SHOT',n,flush=True)
print('DONE',flush=True)
