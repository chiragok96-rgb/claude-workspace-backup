# python3 render.py <outdir> [--k scale] [--s samples] [--t 0 1.5 ...] | [--from a --to b (frames)] [--step n]     resumes: finished frames are skipped
import bpy,sys,os,json,pickle,time,argparse,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import grainfx as G,fixes
p=argparse.ArgumentParser();p.add_argument('out');p.add_argument('--k',type=float,default=.75);p.add_argument('--s',type=int,default=8);p.add_argument('--t',type=float,nargs='*');p.add_argument('--from',dest='a',type=int,default=0);p.add_argument('--to',dest='b',type=int,default=10**6);p.add_argument('--step',type=int,default=1);p.add_argument('--nomb',action='store_true');a=p.parse_args();os.makedirs(a.out,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=H+'/assets/film.blend');sc=bpy.context.scene;J=json.load(open(H+'/assets/streams.json'));fixes.apply(J,[int(t*24) for t in a.t] if a.t else [min(a.b,sc.frame_end)-1])
for s in pickle.load(open(H+'/assets/streams.pkl','rb')):
    s['o']=bpy.data.objects[s['name']]
    if s['name'] in J:ks,b0=J[s['name']];s['z1']=lambda t,ks=ks,b0=b0:J['JZ']+.012+J['F']*(b0+float(np.interp(t,[x for x,_ in ks],[y for _,y in ks])))
    G.ST.append(s)
sc.render.engine='CYCLES';cy=sc.cycles;cy.samples=a.s;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.max_bounces=4;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transmission_bounces=2;cy.transparent_max_bounces=8;cy.use_fast_gi=True;cy.fast_gi_method='REPLACE';cy.ao_bounces=1;cy.ao_bounces_render=1;cy.use_adaptive_sampling=False;cy.caustics_reflective=False;cy.caustics_refractive=False;cy.sample_clamp_indirect=4;cy.seed=7
sc.render.use_persistent_data=True;sc.render.resolution_x=int(1080*a.k/2)*2;sc.render.resolution_y=int(1920*a.k/2)*2;sc.render.resolution_percentage=100;sc.render.use_motion_blur=not a.nomb;sc.render.motion_blur_shutter=.42;sc.render.image_settings.file_format='PNG';sc.render.image_settings.compression=30
NF=sc.frame_end;F=[int(round(t*24)) for t in a.t] if a.t else list(range(a.a,min(a.b,NF),a.step));T=time.time();n=0
for f in F:
    o=f'{a.out}/f_{f:05d}.png'
    if os.path.exists(o) and not a.t:continue
    G.update(f/24);sc.frame_set(f+1);sc.render.filepath=a.out+f'/_{f:05d}.png';bpy.ops.render.render(write_still=True);os.replace(a.out+f'/_{f:05d}.png',o);n+=1;print('FRAME',f,round((time.time()-T)/n,1),'s each',flush=True)
print('DONE',n,flush=True)
