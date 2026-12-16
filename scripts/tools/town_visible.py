"""How much of the town is actually inside the camera frustum, frame by frame?
Run: /home/user/bpyenv/bin/python scripts/tools/town_visible.py <blend> [step] [min_verts]
The town is four merged meshes covering a 1.4 km quarter, so a bounding-box test says 'in frame'
whenever one far corner is; this samples real vertices instead and reports the count, which is
what decides whether switching the town on at a given picture second can be seen."""
import bpy, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
step = int(sys.argv[2]) if len(sys.argv) > 2 else 2
MIN = int(sys.argv[3]) if len(sys.argv) > 3 else 1
sc = bpy.context.scene; cam = sc.camera
P = []
for o in bpy.data.objects:
    if not o.name.startswith('town_') or o.type != 'MESH': continue
    mw = o.matrix_world
    vs = o.data.vertices
    P += [mw @ vs[i].co for i in range(0, len(vs), 7)]
print('town sample points:', len(P))
hits = {}
for f in range(sc.frame_start, sc.frame_end + 1, step):
    sc.frame_set(f)
    n = 0
    for p in P:
        q = world_to_camera_view(sc, cam, p)
        if 0.0 <= q.x <= 1.0 and 0.0 <= q.y <= 1.0 and q.z > 0.1: n += 1
    if n >= MIN: hits[f] = n
if not hits: print('NO town vertex in frame at any sampled frame'); raise SystemExit
fs = sorted(hits); runs = []; s = fs[0]; p = fs[0]
for f in fs[1:]:
    if f - p > step: runs.append((s, p)); s = f
    p = f
runs.append((s, p))
print('frames   picture s      peak verts in frame')
for a, b in runs:
    pk = max(hits[f] for f in fs if a <= f <= b)
    print('%5d-%-5d  %6.2f-%-6.2f  %6d' % (a, b, a / 24.0, b / 24.0, pk))
