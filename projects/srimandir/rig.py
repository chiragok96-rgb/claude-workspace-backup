# Build an armature from the MakeHuman joint markers and pose the base mesh with it.
import bpy, math
from mathutils import Vector

# (bone, head joint, tail joint, parent bone or None)
CHAIN = [
    ('pelvis',     'pelvis',     'spine-4',   None),
    ('spine_low',  'spine-4',    'spine-3',   'pelvis'),
    ('spine_mid',  'spine-3',    'spine-2',   'spine_low'),
    ('spine_up',   'spine-2',    'spine-1',   'spine_mid'),
    ('chest',      'spine-1',    'neck',      'spine_up'),
    ('neck',       'neck',       'head',      'chest'),
    ('head',       'head',       'head-2',    'neck'),
]
for S, s in (('L', 'l'), ('R', 'r')):
    CHAIN += [
        (f'clav_{S}',  f'{s}-clavicle',  f'{s}-shoulder', 'chest'),
        (f'arm_{S}',   f'{s}-shoulder',  f'{s}-elbow',    f'clav_{S}'),
        (f'fore_{S}',  f'{s}-elbow',     f'{s}-hand',     f'arm_{S}'),
        (f'hand_{S}',  f'{s}-hand',      f'{s}-hand-3',   f'fore_{S}'),
        (f'thigh_{S}', f'{s}-upper-leg', f'{s}-knee',     'pelvis'),
        (f'shin_{S}',  f'{s}-knee',      f'{s}-ankle',    f'thigh_{S}'),
        (f'foot_{S}',  f'{s}-ankle',     f'{s}-foot-1',   f'shin_{S}'),
    ]


def build(coll, J, mesh_obs, name='rig'):
    """armature at the joint positions, with every mesh in mesh_obs bound by automatic weights"""
    arm = bpy.data.armatures.new(name)
    ao = bpy.data.objects.new(name, arm)
    coll.objects.link(ao)
    bpy.context.view_layer.objects.active = ao
    bpy.ops.object.mode_set(mode='EDIT')
    made = {}
    for bn, hj, tj, par in CHAIN:
        if hj not in J or tj not in J:
            continue
        h, t = Vector(J[hj]), Vector(J[tj])
        if (t - h).length < 1e-4:
            t = h + Vector((0, 0, .01))
        b = arm.edit_bones.new(bn)
        b.head, b.tail = h, t
        made[bn] = b
    for bn, hj, tj, par in CHAIN:
        if bn in made and par in made:
            made[bn].parent = made[par]
            made[bn].use_connect = (made[par].tail - made[bn].head).length < 1e-3
    bpy.ops.object.mode_set(mode='OBJECT')

    for ob in mesh_obs:
        bpy.ops.object.select_all(action='DESELECT')
        ob.select_set(True)
        ao.select_set(True)
        bpy.context.view_layer.objects.active = ao
        bpy.ops.object.parent_set(type='ARMATURE_AUTO')
    bpy.ops.object.select_all(action='DESELECT')
    return ao


def rot(ao, bone, x=0.0, y=0.0, z=0.0):
    """rotate a pose bone, degrees, in its own local space"""
    pb = ao.pose.bones.get(bone)
    if not pb:
        return
    pb.rotation_mode = 'XYZ'
    pb.rotation_euler = (math.radians(x), math.radians(y), math.radians(z))


# A labourer dragging a stone sledge: weight forward over a bent front leg, the back leg driving,
# the spine pitched hard, both arms out along the rope, head up and looking ahead.
HAUL = [
    # deep squat: hips dropped almost to a sitting height, both knees hard bent,
    # torso pitched over the thighs, both arms straight out at chest height on the rope
    ('pelvis',     30, 0, 0),
    ('spine_low',  10, 0, 0), ('spine_mid', 8, 0, 0), ('spine_up', 6, 0, 0), ('chest', 4, 0, 0),
    ('neck',      -34, 0, 0), ('head',     -18, 0, 0),
    ('thigh_L',   -86, 0,  18), ('shin_L',  98, 0, 0), ('foot_L', -34, 0, 0),
    ('thigh_R',   -70, 0, -22), ('shin_R',  92, 0, 0), ('foot_R', -38, 0, 0),
    ('clav_L',      0, 0, -10), ('arm_L', -96, 0, 16), ('fore_L', -6, 0, 0),
    ('clav_R',      0, 0,  10), ('arm_R', -92, 0, -16), ('fore_R', -8, 0, 0),
]

STAND = [('thigh_L', 3, 0, 0), ('thigh_R', -3, 0, 0), ('arm_L', -6, 0, 4), ('arm_R', -6, 0, -4)]

CARRY = [
    ('pelvis', -4, 0, 0), ('spine_low', -4, 0, 0), ('spine_mid', -3, 0, 0),
    ('neck', 8, 0, 0), ('head', 4, 0, 0),
    ('clav_L', 0, 0, -14), ('arm_L', -96, 0, 16), ('fore_L', -74, 0, 0),
    ('clav_R', 0, 0, 14), ('arm_R', -96, 0, -16), ('fore_R', -74, 0, 0),
    ('thigh_L', 10, 0, 0), ('shin_L', -14, 0, 0), ('thigh_R', -8, 0, 0), ('shin_R', 10, 0, 0),
]

POSES = {'haul': HAUL, 'stand': STAND, 'carry': CARRY}


def pose(ao, which='haul'):
    for bn, x, y, z in POSES.get(which, STAND):
        rot(ao, bn, x, y, z)
    bpy.context.view_layer.update()


def ground(ao, obs):
    """after posing, drop the rig so the lowest posed vertex sits on z=0"""
    dg = bpy.context.evaluated_depsgraph_get()
    lo = None
    for ob in obs:
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        for v in me.vertices:
            z = (ob.matrix_world @ v.co).z
            lo = z if lo is None or z < lo else lo
        ev.to_mesh_clear()
    if lo is not None:
        ao.location.z -= lo
        for ob in obs:
            if ob.parent is not ao:
                ob.location.z -= lo
    bpy.context.view_layer.update()
    return lo
