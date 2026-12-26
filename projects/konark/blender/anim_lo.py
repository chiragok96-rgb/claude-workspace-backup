# anim_lo.py <out_dir> <pct> <spp> <step> <which> <of>   low-res animatic frames, resumable
import sys, os; _A=sys.argv[1:]; sys.argv=['film']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film import *
os.makedirs(_A[0], exist_ok=True); sc.render.resolution_percentage=int(_A[1]); sc.cycles.samples=int(_A[2]); sc.render.threads_mode='FIXED'; sc.render.threads=2; sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=92
_L=list(range(0, NF, int(_A[3]))); _n=len(_L); _k,_m=int(_A[4]),int(_A[5]); _L=_L[_n*_k//_m:_n*(_k+1)//_m]
for _f in _L:
    _p='%s/f_%05d.jpg'%(_A[0],_f)
    if os.path.exists(_p): continue
    state(_f/24); sc.render.filepath=_p; bpy.ops.render.render(write_still=True); print('AN',_f,flush=True)
print('ANIM DONE',flush=True)
