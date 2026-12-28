import bpy,sys,os,math,time
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H)
bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *;import world as W;from actor import *;import actor
out,L=sys.argv[1],sys.argv[2:]
sc=bpy.context.scene;W.world(sc,rz=.62,strength=1.0);mesh('g',[(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[(0,1,2,3)],mat('g',(.2,.1,.05),.9))
c=bpy.data.cameras.new('c');co=link(bpy.data.objects.new('c',c));sc.camera=co;c.lens=50
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=8;cy.use_denoising=True;sc.render.resolution_x,sc.render.resolution_y=480,480;sc.view_settings.view_transform='AgX';sc.render.use_persistent_data=False
for i,q in enumerate(L):                    # who:pose[:zoom]
    n,p,*z=q.split(':');t0=time.time();a=Actor(n);print('ACTOR',n,round(time.time()-t0,1));a.pose(0,p);a.life(5,6);a.smile(0,1.);sc.frame_set(1);k=None
    if p in('key','give','took','unlock','keylow','keyL','keyR'):
        sd='L' if p=='give' else 'R';k=key(None,'red');k.location=a.pinch(sd)
    if z and z[0]=='h':
        sd='L' if p in('give','stop','reachdown') else 'R';t=a.r.matrix_world@a.r.pose.bones['finger2-1.'+sd].head;co.location=t+V((.25,-.75,.2));
    elif z and z[0]=='f':t=a.P(0,-.05,1.58);co.location=t+V((.15,-1.1,.05))
    else:t=a.P(0,-.1,1.12);co.location=t+V((.9,-2.3,.15))
    co.rotation_euler=(t-co.location).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'{out}/{i:02d}.png';bpy.ops.render.render(write_still=True)
    for o in list(a.obs):bpy.data.objects.remove(o)
    if k:
        for o in [k]+list(k.children_recursive):bpy.data.objects.remove(o)
from PIL import Image
n=5;Wd=Image.new('RGB',(n*400,((len(L)+n-1)//n)*400))
for i in range(len(L)):Wd.paste(Image.open(f'{out}/{i:02d}.png').convert('RGB').resize((400,400)),((i%n)*400,(i//n)*400))
Wd.save(out+'.png')
