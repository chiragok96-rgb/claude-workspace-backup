import bpy,sys,os,math,time
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,H)
bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *;import world as W
sc=bpy.context.scene;t0=time.time();rz=float(sys.argv[2]) if len(sys.argv)>2 else 0
W.world(sc,rz=rz);W.ground();W.water();W.field();W.fence();g=empty('gate',None,W.pol(W.R0,0),0);gg=empty('gg',g,(0,1.45,0));scan('large_iron_gate',par=gg);W.pillars(gg)
o=empty('of',None,W.pol(W.R0,W.STEP*4),W.STEP*4);W.veranda(o,'lime','board1');o=empty('lw',None,W.pol(W.R0,W.STEP*6),W.STEP*6);W.veranda(o,'ochre','board2')
W.trees();W.under();W.rocks();print('BUILD',time.time()-t0)
c=bpy.data.cameras.new('c');co=link(bpy.data.objects.new('c',c));sc.camera=co;c.lens=35;c.sensor_fit='VERTICAL';c.sensor_height=36;c.clip_end=2000
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=int(sys.argv[3]) if len(sys.argv)>3 else 12;cy.use_denoising=True;cy.max_bounces=5;cy.transparent_max_bounces=12;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.05;sc.render.resolution_x,sc.render.resolution_y=540,960;sc.view_settings.view_transform='AgX';sc.render.use_persistent_data=True
V_=[((0,-15.6,1.7),(0,-8,1.95)),((0,15.4,1.6),(0,9,1.9)),((14,-44,40),(0,0,-1))]
for i,(a,b) in enumerate(V_):
    co.location=a;co.rotation_euler=(V(b)-V(a)).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'{sys.argv[1]}_{i}.png';t=time.time();bpy.ops.render.render(write_still=True);print('TIME',i,time.time()-t,flush=True)
