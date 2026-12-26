import sys, os, time; sys.argv=['film']; sys.path.insert(0,'/home/user/konark')
from film import *
import numpy as np
sc.render.image_settings.file_format='PNG'
def go(t,pct,spp,n,**k):
    state(t); sc.render.resolution_percentage=pct; sc.cycles.samples=spp; sc.render.filepath='/tmp/s/%s.png'%n; a=time.time(); bpy.ops.render.render(write_still=True); print('%s t=%.1f %d%% %d spp: %.0fs'%(n,t,pct,spp,time.time()-a),flush=True)
print('bounces',sc.cycles.max_bounces,sc.cycles.diffuse_bounces,sc.cycles.transparent_max_bounces,'adaptive',sc.cycles.use_adaptive_sampling,sc.cycles.adaptive_threshold,'den',sc.cycles.denoiser,sc.cycles.denoising_prefilter,sc.cycles.denoising_quality,'persist',sc.render.use_persistent_data)
go(44.0,100,1,'a1'); go(44.0,100,12,'a12'); go(44.0,100,6,'a6'); go(61.5,100,12,'b12')
