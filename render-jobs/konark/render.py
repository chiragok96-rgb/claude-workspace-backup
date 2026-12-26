# Resumable Konark renderer, same command line as the Srimandir one so the chunk scripts work unchanged:
#   python render.py <ignored> <out_dir> <first> <last> <step> <pct> <spp>
# Every frame is computed from the clock (film.py state(t)); nothing is keyframed. KDRAFT=2 renders film frame 2*f (a 12 fps draft).
import sys, os, time
_A = sys.argv[1:]; sys.argv = ['film']; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film import *
_miss = [i.name for i in D.images if i.source == 'FILE' and not i.packed_file]      # a texture that is not inside the file renders magenta on a worker
if _miss: sys.exit('TEXTURES NOT PACKED: %s' % _miss)
_out, _f0, _f1, _st, _pct, _spp = _A[1], int(_A[2]), int(_A[3]), int(_A[4]), int(_A[5]), int(_A[6]); _K = int(os.environ.get('KDRAFT', '1'))
os.makedirs(_out, exist_ok=True); sc.render.resolution_percentage = _pct; sc.render.image_settings.file_format = 'PNG'
for _f in range(_f0, _f1 + 1, _st):
    _p = os.path.join(_out, 'f_%05d.png' % _f)
    if os.path.exists(_p): continue
    _t = min(_f * _K, NF - 1) / 24; _w = time.time(); state(_t); _s = time.time() - _w
    sc.cycles.samples = round(_spp * 1.4) if 57.6 < _t < 65.62 else _spp      # the forge interior has the least light
    sc.render.filepath = _p + '.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(_p + '.tmp.png', _p)
    print('frame', _f, 'state', round(_s, 1), 'total', round(time.time() - _w, 1), flush=True)
print('ALL DONE', flush=True)
