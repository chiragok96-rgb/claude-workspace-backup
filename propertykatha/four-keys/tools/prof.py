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

co.location=(0,-15.6,1.7);co.rotation_euler=(V((0,-8,1.95))-co.location).to_track_quat('-Z','Y').to_euler();sc.render.resolution_x,sc.render.resolution_y=810,1440
def go(n):
    co.location.x+=.01;t=time.time();sc.render.filepath=f'{sys.argv[1]}_{n}.png';bpy.ops.render.render(write_still=True);print('TIME',n,round(time.time()-t,1),flush=True)
cy.samples=1;go('warm');go('s1');cy.samples=8;go('s8');cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transparent_max_bounces=6;cy.transmission_bounces=2;go('s8b');cy.use_fast_gi=True;cy.fast_gi_method='REPLACE';cy.ao_bounces=1;cy.ao_bounces_render=1;go('s8gi');cy.samples=12;go('s12gi');cy.use_light_tree=False;go('nolt');cy.adaptive_threshold=.15;cy.adaptive_min_samples=4;go('ad')
