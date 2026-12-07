# Load the MakeHuman CC0 base mesh (19k verts, real anatomy, real face, real hands).
# Keeps only the 'body' group; the helper-* groups are clothing proxies and the joint-* groups are
# small marker cubes, which we keep separately because their centroids give us a skeleton to pose with.
import bpy, math, os

OBJ = '/home/user/srimandir/basemesh/base.obj'


def read_obj(path=OBJ):
    verts = []
    uvs = []
    groups = {}          # name -> list of (vertex indices, uv indices)
    cur = None
    for line in open(path, 'r', errors='ignore'):
        if line.startswith('v '):
            p = line.split()
            verts.append((float(p[1]), float(p[2]), float(p[3])))
        elif line.startswith('vt '):
            p = line.split()
            uvs.append((float(p[1]), float(p[2])))
        elif line.startswith('g '):
            cur = line[2:].strip()
            groups.setdefault(cur, [])
        elif line.startswith('f '):
            idx = []; uvi = []
            for tok in line.split()[1:]:
                parts = tok.split('/')
                i = parts[0]
                if i:
                    i = int(i)
                    idx.append(i - 1 if i > 0 else len(verts) + i)
                if len(parts) > 1 and parts[1]:
                    j = int(parts[1])
                    uvi.append(j - 1 if j > 0 else len(uvs) + j)
            if len(idx) >= 3:
                groups.setdefault(cur or 'default', []).append((idx, uvi))
    return verts, uvs, groups


def joints(verts, groups):
    """centroid of each joint-* marker cube, in the source mesh's own coordinates"""
    out = {}
    for g, faces in groups.items():
        if not g.startswith('joint-'):
            continue
        vi = {i for f, _u in faces for i in f}
        if not vi:
            continue
        out[g[6:]] = tuple(sum(verts[i][k] for i in vi) / len(vi) for k in range(3))
    return out


def build(coll, mat=None, height=1.70, name='body'):
    """body mesh only, rotated Y-up -> Z-up, scaled to `height`, feet on the floor, centred on origin.
    Returns (object, joints-dict in final world coordinates)."""
    verts, uvs, groups = read_obj()
    body = groups.get('body') or []
    if not body:
        raise RuntimeError('no body group in base.obj')

    J = joints(verts, groups)
    # source is Y-up; Blender is Z-up
    conv = lambda p: (p[0], -p[2], p[1])
    cv = [conv(v) for v in verts]
    used = sorted({i for f, _u in body for i in f})
    remap = {o: n for n, o in enumerate(used)}
    sub = [cv[i] for i in used]

    zs = [p[2] for p in sub]
    xs = [p[0] for p in sub]
    ys = [p[1] for p in sub]
    s = height / (max(zs) - min(zs))
    cx = (max(xs) + min(xs)) / 2
    cy = (max(ys) + min(ys)) / 2
    z0 = min(zs)
    xf = lambda p: ((p[0] - cx) * s, (p[1] - cy) * s, (p[2] - z0) * s)

    V = [xf(p) for p in sub]
    F = [tuple(remap[i] for i in f) for f, _u in body]

    me = bpy.data.meshes.new(name)
    me.from_pydata(V, [], F)
    me.validate(verbose=False)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    # carry the OBJ's UVs across so a real skin texture can be mapped
    if uvs:
        lay = me.uv_layers.new(name='UVMap')
        li = 0
        for poly, (_f, uvi) in zip(me.polygons, body):
            for k in range(len(poly.vertices)):
                u = uvs[uvi[k]] if k < len(uvi) and uvi[k] < len(uvs) else (0.0, 0.0)
                lay.data[poly.loop_start + k].uv = u
    if mat:
        ob.data.materials.append(mat)
    for p in me.polygons:
        p.use_smooth = True
    return ob, {k: xf(conv(v)) for k, v in J.items()}
