# still.py <out_dir> <pct> <spp> <t...>   quick frames; prints times
import sys, time, os; _t0=time.time(); _A=sys.argv[1:]; sys.argv=['film']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film import *
print('SETUP %.1fs objects %d' % (time.time()-_t0, len(O)), flush=True); os.makedirs(_A[0], exist_ok=True); sc.render.resolution_percentage=int(_A[1]); sc.cycles.samples=int(_A[2]); sc.render.image_settings.file_format='JPEG'; sc.render.image_settings.quality=90
for _s in _A[3:]:
    _t=float(_s); _a=time.time(); state(_t); _b=time.time(); sc.render.filepath='%s/t%06.2f.jpg'%(_A[0],_t); bpy.ops.render.render(write_still=True); print('T %.2f state %.1fs render %.1fs'%(_t,_b-_a,time.time()-_b), flush=True)
