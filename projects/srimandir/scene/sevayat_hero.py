# The sevayat who climbs the gandi and changes the flag — the real MPFB2 character built by the
# zack-3d-short skill run (tilak, janeu, kanthi, white dhoti with the red border, gamuchha),
# appended from sevayat_hero.blend instead of being modelled again here.
#
# Owner's note 2026-12-05: "The last sevayat that climbs up to the temple to change its flag is
# still the previous one." It isn't any more.
#
# He is posed with aim() — world-direction aiming — not with per-bone euler guesses, because this
# is the MakeHuman rig (163 bones, upperarm01.L …), not the srimandir rig that hero.py drives.
import bpy, math, os
from mathutils import Vector, Matrix

R = math.radians
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sevayat_hero.blend')
KEEP = {'Sevayat_rig', 'Sevayat_body', 'Sevayat_dhoti', 'Sevayat_gamuchha', 'Sevayat_waistroll',
        'Sevayat_janeu', 'Sevayat_kanthi', 'Sevayat_tilak', 'Sevayat_tilak_centre',
        'Human.eyebrow007', 'Human.eyelashes01', 'Human.high-poly', 'Human.short01',
        'Human.teeth_base', 'Human.tongue01'}


def _append(coll):
    with bpy.data.libraries.load(SRC) as (src, dst):
        dst.objects = [n for n in src.objects if n in KEEP]
    objs = [o for o in dst.objects if o is not None]
    for o in objs:
        if o.name not in coll.objects: coll.objects.link(o)
    arm = next(o for o in objs if o.type == 'ARMATURE')
    return arm, [o for o in objs if o is not arm]


def _aim(arm, pb, d):
    """point a bone (head->tail) along direction d, in the armature's own frame"""
    bpy.context.view_layer.update()
    M = arm.matrix_world @ pb.matrix
    q = (M.to_3x3() @ Vector((0, 1, 0))).normalized().rotation_difference(Vector(d).normalized())
    h = M.translation.copy()
    pb.matrix = arm.matrix_world.inverted() @ Matrix.Translation(h) @ q.to_matrix().to_4x4() @ Matrix.Translation(-h) @ M


# He faces -Y, so the stone he is climbing is at -Y and "into the wall" is -Y.
# reach  = the arm going up for the next hold; pull = the arm taking his weight at the chest.
REACH_U, REACH_F = (.26, -.30, .92), (.12, -.34, .93)      # upper arm, forearm
PULL_U,  PULL_F  = (.34, -.26, -.32), (-.10, -.52, .62)
DRIVE_T, DRIVE_S = (.20, -.62, .42), (.06, -.10, -.99)     # driving thigh (knee up), shin
TRAIL_T, TRAIL_S = (.14, -.16, -.95), (.05, .10, -.99)
# at the kalasha: both arms up at the flagstaff, feet braced
TOP_U, TOP_F = (.22, -.20, .95), (.10, -.26, .96)
TOP_T, TOP_S = (.18, -.34, -.90), (.06, .12, -.99)

CHAIN = {'u': 'upperarm01.%s', 'f': 'lowerarm01.%s', 't': 'upperleg01.%s', 's': 'lowerleg01.%s'}


def climber(M, coll, path, t0, t1, t_top, hide=None, fps=None):
    """drop-in for people.climber / hero.climber, with the skill-built sevayat"""
    fps = fps or bpy.context.scene.render.fps
    F = lambda t: int(round(fps * t))
    ao, obs = _append(coll)
    ao.rotation_mode = 'XYZ'

    # --- the path: object-level keys, independent of the pose ---
    for t, x, y, z, rotz in path:
        ao.location = (x, y, z)
        # he leans into the stone on the way up and stands square once he is on the kalasha
        ao.rotation_euler = (R(-9) if t < t_top else 0, 0, rotz + math.pi)
        ao.keyframe_insert('location', frame=F(t))
        ao.keyframe_insert('rotation_euler', frame=F(t))

    # --- the pose: computed with the object square, so aim() directions stay readable ---
    loc, rot = ao.location.copy(), tuple(ao.rotation_euler)
    ao.location = (0, 0, 0); ao.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()
    P = ao.pose.bones

    def put(fr, pairs):
        for bn, d in pairs:
            pb = P.get(bn)
            if pb is None: continue
            pb.rotation_mode = 'QUATERNION'
            _aim(ao, pb, d)
            pb.keyframe_insert('rotation_quaternion', frame=fr)

    def mirror(d, S):
        return (d[0] if S == 'L' else -d[0], d[1], d[2])

    t, kk = t0, 0
    while t <= t1 + .5:
        fr = F(t); pairs = []
        if t >= t_top:
            for S in 'LR':
                pairs += [(CHAIN['u'] % S, mirror(TOP_U, S)), (CHAIN['f'] % S, mirror(TOP_F, S)),
                          (CHAIN['t'] % S, mirror(TOP_T, S)), (CHAIN['s'] % S, mirror(TOP_S, S))]
        else:
            ph = kk % 2
            for S, up in (('L', ph), ('R', 1 - ph)):
                u, f = (REACH_U, REACH_F) if up else (PULL_U, PULL_F)
                pairs += [(CHAIN['u'] % S, mirror(u, S)), (CHAIN['f'] % S, mirror(f, S))]
            for S, up in (('L', 1 - ph), ('R', ph)):
                th, sh = (DRIVE_T, DRIVE_S) if up else (TRAIL_T, TRAIL_S)
                pairs += [(CHAIN['t'] % S, mirror(th, S)), (CHAIN['s'] % S, mirror(sh, S))]
        put(fr, pairs)
        # head up toward the next hold, not at his feet
        hb = P.get('head')
        if hb is not None:
            hb.rotation_mode = 'QUATERNION'
            _aim(ao, hb, (0, -.42, .91) if t < t_top else (0, -.22, .98))
            hb.keyframe_insert('rotation_quaternion', frame=fr)
        t += .45; kk += 1

    ao.location = loc; ao.rotation_euler = rot
    bpy.context.view_layer.update()
    for o in [ao] + obs:
        if hide: hide(o, t0 - .1)
    return ao
