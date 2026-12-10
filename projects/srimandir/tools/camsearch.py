"""Search for a camera that actually SEES a target, instead of computing one and hoping.

Rebuilt geometry moves; appear() moves it again; pillars, cornices and canopy skirts get in the
way; and sensor_fit AUTO makes hand lens-arithmetic 1.78x too wide on a 1080x1920 frame. So:
try positions, raycast every key point, measure the pixel result, and rank what survives.
  tools/camsearch.py <frame> <prefix> <want_px_wide> <aim_px_y>
"""
import bpy, sys, mathutils, itertools
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
F, PRE, WANT, AIMY = int(a[0]), a[1], float(a[2]), float(a[3])
bpy.ops.wm.open_mainfile(filepath='/home/user/srimandir/srimandir.blend')
sc = bpy.context.scene; cam = sc.camera; sc.frame_set(F)
dg = bpy.context.evaluated_depsgraph_get()
# The camera does not aim with its own rotation: it carries a TRACK_TO constraint on 'cam_target'.
# Setting cam.rotation_euler therefore does nothing and every trial framing was measured with the
# camera still looking at the keyed target. Aim by MOVING cam_target, with both animations gone.
cam.animation_data_clear()
TGT = bpy.data.objects['cam_target']; TGT.animation_data_clear()
RX, RY = sc.render.resolution_x, sc.render.resolution_y

def ctr(n):
    o = bpy.data.objects.get(n)
    if o is None: return None
    oe = o.evaluated_get(dg)
    cs = [oe.matrix_world @ mathutils.Vector(c) for c in oe.bound_box]
    return sum(cs, mathutils.Vector((0, 0, 0))) / 8, cs

KEY = [PRE + s for s in ('_deity_eye-1_2', '_deity_eye1_2', '_deity_mouth', '_deity_tahia', '_deity_head')]
pts = {n: ctr(n) for n in KEY}
head = pts[PRE + '_deity_head']
best = []
for cx in [x * .5 for x in range(448, 520)]:              # 224 .. 260
    for cy in (-9., -7., -5.5, -4., -2.5, 0., 2.5, 4., 5.5, 7., 9.):
        for cz in (4.6, 5.0, 5.4, 5.8, 6.2, 6.6):
            o = mathutils.Vector((cx, cy, cz))
            ok = True
            for n in KEY:
                if pts[n] is None: continue
                d = pts[n][0] - o
                if d.length < 3: ok = False; break
                hit, loc, nn, i, hob, mw = sc.ray_cast(dg, o, d.normalized(), distance=d.length - .05)
                if hit and not hob.name.startswith(PRE + '_deity'): ok = False; break
            if not ok: continue
            best.append((cx, cy, cz))
print('positions with every key point unobstructed:', len(best))
# now pick the lens that makes the head WANT px wide, and score the framing
out = []
for cx, cy, cz in best:
    o = mathutils.Vector((cx, cy, cz)); tgt = head[0]
    cam.location = o
    TGT.location = tgt
    for lens in (50, 60, 70, 85, 100, 120):
        cam.data.lens = lens
        bpy.context.view_layer.update()
        vs = [world_to_camera_view(sc, cam, c) for c in head[1]]
        if any(v.z <= 0 for v in vs): continue
        xs = [v.x * RX for v in vs]; ys = [(1 - v.y) * RY for v in vs]
        w = max(xs) - min(xs)
        tv = [world_to_camera_view(sc, cam, c) for c in pts[PRE + '_deity_tahia'][1]]
        ty = [(1 - v.y) * RY for v in tv]
        if min(ty) < 80: continue                          # the Tahia must be inside the frame
        score = abs(w - WANT) / WANT + abs((min(ys) + max(ys)) / 2 - AIMY) / RY * 2
        out.append((score, cx, cy, cz, lens, w, min(ty), min(ys), max(ys)))
out.sort()
print('%-6s %-7s %-6s %-5s %-5s %-8s %-9s %s' % ('score', 'cam x', 'y', 'z', 'lens', 'head px', 'tahia top', 'head y'))
for s_, cx, cy, cz, l, w, tt, y0, y1 in out[:10]:
    print('%6.3f %7.1f %6.1f %5.1f %5d %8.0f %9.0f  %.0f..%.0f' % (s_, cx, cy, cz, l, w, tt, y0, y1))
