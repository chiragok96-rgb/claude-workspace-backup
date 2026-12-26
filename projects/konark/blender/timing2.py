import sys, os, time; sys.argv=['film']; sys.path.insert(0,'/home/user/konark')
from film import *
import numpy as np; from PIL import Image
sc.render.image_settings.file_format='PNG'; sc.render.resolution_percentage=100; C_=sc.cycles
def go(n,spp,thr,mn,mb,db):
    C_.samples=spp; C_.adaptive_threshold=thr; C_.adaptive_min_samples=mn; C_.max_bounces=mb; C_.diffuse_bounces=db; sc.render.filepath='/tmp/s/%s.png'%n; a=time.time(); bpy.ops.render.render(write_still=True); return time.time()-a
def im(n): return np.asarray(Image.open('/tmp/s/%s.png'%n).convert('RGB')).astype(float)
for t in (44.0,61.5):
    state(t); r=go('ref',40,.005,0,12,4); print('t',t,'ref 40spp %.0fs'%r,flush=True); R_=im('ref')
    for lab,a in (('12/base',(12,.01,0,12,4)),('12 thr.05 min4 b6',(12,.05,4,6,3)),('12 thr.1 min4 b5/2',(12,.1,4,5,2)),('8 thr.05 min3 b5/2',(8,.05,3,5,2))):
        s=go('x%d'%t+lab[:2].strip('/')+lab[-1],*a); d=im('x%d'%t+lab[:2].strip('/')+lab[-1])-R_; print('  %-22s %.0fs  rms vs ref %.2f  mean shift %.2f'%(lab,s,np.sqrt((d**2).mean()),d.mean()),flush=True)
