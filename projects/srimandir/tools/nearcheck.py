"""Does the camera pass through anything? Evaluates ONLY f-curves (no scene eval - a frame_set
loop over 2026 frames takes >30 min). For each frame, the camera's distance to a set of
declared solid volumes: the boita (hull + rig), each rath, and the two door crowd bands."""
import bpy, sys, os, math
sys.path.insert(0, '/home/user/srimandir')
bpy.ops.wm.open_mainfile(filepath='/home/user/srimandir/srimandir.blend')
FPS, K = 24, 1.083886
cam = bpy.context.scene.camera
ad = cam.animation_data; act = ad.action
try:    fcs = list(act.layers[0].strips[0].channelbag(ad.action_slot).fcurves)
except Exception: fcs = list(act.fcurves)
loc = {fc.array_index: fc for fc in fcs if fc.data_path == 'location'}

def boita_at(f):
    """the boita is animated: read her own location f-curves the same way"""
    ob = bpy.data.objects.get('ship')
    if ob is None or ob.animation_data is None or ob.animation_data.action is None:
        return (ob.location.x, ob.location.y, ob.location.z) if ob else None
    a2 = ob.animation_data.action
    try:    f2 = list(a2.layers[0].strips[0].channelbag(ob.animation_data.action_slot).fcurves)
    except Exception: f2 = list(a2.fcurves)
    l2 = {fc.array_index: fc for fc in f2 if fc.data_path == 'location'}
    if not l2: return (ob.location.x, ob.location.y, ob.location.z)
    return tuple(l2[i].evaluate(f) if i in l2 else ob.location[i] for i in range(3))

# name, half-extent (x,y,z) of a box around the solid, centre callable
BOXES = [('boita', (19.0, 7.5, 16.0), boita_at)]
# Read the raths' REAL positions out of the blend. The RATHS table says 222/262/300 but build.py
# places them at 215/300/385, and trusting the table checked three boxes that were not there.
for nm in ('nandighosa', 'darpadalana', 'taladhwaja'):
    _o = bpy.data.objects.get(nm)
    if _o is None: continue
    BOXES.append((nm, (5.6, 5.6, 6.2), (lambda X: (lambda f: (X, 0.0, 10.1)))(_o.location.x)))
BOXES.append(('door_crowd', (5.6, 7.0, 1.3), lambda f: (12.2, 0.0, 3.85)))

bad = {}
for F in range(2026):
    f = F + 1
    p = tuple(loc[i].evaluate(f) if i in loc else cam.location[i] for i in range(3))
    for nm, (hx, hy, hz), ctr in BOXES:
        c = ctr(f)
        if c is None: continue
        dx, dy, dz = abs(p[0]-c[0])-hx, abs(p[1]-c[1])-hy, abs(p[2]-c[2])-hz
        if dx < 0 and dy < 0 and dz < 0:
            bad.setdefault(nm, []).append((F, round(F/FPS*K, 2)))
print('frames  picture-s   what the camera is inside')
tot = 0
for nm, fr in bad.items():
    tot += len(fr)
    print(f'  {len(fr):4d}  {fr[0][1]:7.2f}..{fr[-1][1]:.2f}  {nm}')
print(f'FRAMES WITH THE CAMERA INSIDE A SOLID: {tot} of 2026')
