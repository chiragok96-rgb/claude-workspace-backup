# Audit the camera WITHOUT evaluating the scene: read its own f-curves and compare every frame
# against the terrain. Catches the bezier overshoots that put the camera underground (2026-12-09)
# in seconds, where a frame_set loop over 2026 frames takes half an hour.
#   cd /home/user/srimandir && /home/user/bpyenv/bin/python ../path/to/camcheck.py
import bpy, sys, os, math
bpy.ops.wm.open_mainfile(filepath='srimandir.blend')
sc = bpy.context.scene; cam = sc.camera
sys.path.insert(0, os.getcwd()); import world as WD
ad = cam.animation_data; act = ad.action
try:    fcs = list(act.layers[0].strips[0].channelbag(ad.action_slot).fcurves)
except Exception: fcs = list(act.fcurves)
loc = {fc.array_index: fc for fc in fcs if fc.data_path == 'location'}
prev = None; bad = []
for f in range(sc.frame_start, sc.frame_end + 1):
    p = (loc[0].evaluate(f), loc[1].evaluate(f), loc[2].evaluate(f))
    c = p[2] - WD.ground_h(p[0], p[1]); v = math.dist(p, prev) * sc.render.fps if prev else 0.
    prev = p
    if c < 1.0: bad.append((f, f / sc.render.fps, p, c, v))
print('%-6s %-7s %-26s %-9s %s' % ('frame', 't(pic)', 'camera', 'clear', 'm/s'))
for f, t, p, c, v in bad: print('%-6d %-7.2f (%7.0f,%8.0f,%7.1f) %-9.2f %.0f' % (f, t, p[0], p[1], p[2], c, v))
print('FRAMES WITH THE CAMERA IN OR UNDER THE GROUND:', len(bad), 'of', sc.frame_end - sc.frame_start + 1)
