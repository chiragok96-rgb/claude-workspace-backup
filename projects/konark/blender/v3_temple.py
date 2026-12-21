# ———————————————————————————— the temple (v3: real Konark proportions) ————————————————————————————
# Axis east–west. One chariot platform carries the deula (west) and the jagamohana (east); 24 wheels,
# 12 a side, each ~3.4 m, nearly the full height of the 4 m platform wall; a 4–6 m walkway on top
# (where people stand and take pictures); the east stair with the seven horses; and the Natamandira on
# its own carved platform further east.
PX0, PX1, PHW, PH = -40.0, 32.0, 18.0, 4.0
DX, JX = -20.5, 14.0
NX, NHW, NPH = 62.0, 10.5, 4.2
WR = 1.66                         # wheel rim radius → ~3.45 m overall
WZ = 2.05                         # wheel centre height
WXS = [PX0 + 4.4 + i * 5.72 for i in range(12)]
plinth_parts = []
for o in [o for o in bpy.data.objects]:
    pass

def moulded_box(name, x0, y0, x1, y1, prof, coll, parts):
    for z0, z1, o, mt in prof:
        ob = mesh_obj('%s_%.2f' % (name, z0), *boxv(x0 - o, y0 - o, z0, x1 + o, y1 + o, z1), M[mt], coll); bevel(ob, .035); parts.append(ob)

PROF = [(0, .28, .75, 'stone'), (.28, .62, .48, 'frieze'), (.62, .74, .6, 'lite'), (.74, 3.5, 0, 'carve'),
        (3.5, 3.68, .38, 'lite'), (3.68, PH, .62, 'stone')]
def plinth():
    moulded_box('plinth', PX0, -PHW, PX1, PHW, PROF, CT, plinth_parts)
    # between the wheels: projecting pilaster frames holding a carved figure niche (the famous panels)
    for s in (-1, 1):
        for i in range(13):
            x = (WXS[0] - 2.86) + i * 5.72
            y = s * (PHW + .02)
            fr = mesh_obj('niche_%d_%d' % (s, i), *merge([boxv(x - .92, y - .34, .74, x - .66, y + .34, 3.5), boxv(x + .66, y - .34, .74, x + .92, y + .34, 3.5),
                                                          boxv(x - 1.02, y - .42, 3.18, x + 1.02, y + .42, 3.5), boxv(x - 1.02, y - .42, .74, x + 1.02, y + .42, 1.02)]), M['lite'], CT)
            bevel(fr, .03); plinth_parts.append(fr)
    # the west (rear) wall gets niches too
    for j in range(5):
        y = -PHW + 4 + j * 7.0; x = PX0 - .02
        fr = mesh_obj('niche_w_%d' % j, *merge([boxv(x - .34, y - .92, .74, x + .34, y - .66, 3.5), boxv(x - .34, y + .66, .74, x + .34, y + .92, 3.5), boxv(x - .42, y - 1.02, 3.18, x + .42, y + 1.02, 3.5)]), M['lite'], CT); plinth_parts.append(fr)
    # east stair: 9 m wide, eleven risers, carved side walls (ramps) — the horses stand either side of it
    nst = 11; run = .62
    for i in range(nst):
        st = mesh_obj('stair_%d' % i, *boxv(PX1 + .2 + i * run, -4.5, 0, PX1 + .2 + (i + 1) * run + .3, 4.5, PH - (i + .5) * PH / nst), M['stone'], CT); bevel(st, .025); plinth_parts.append(st)
    for s in (-1, 1):
        L_ = nst * run + .4
        sw2 = mesh_obj('stairramp_%d' % s, [(PX1, s * 4.5, 0), (PX1 + L_, s * 4.5, 0), (PX1 + L_, s * 5.4, 0), (PX1, s * 5.4, 0), (PX1, s * 4.5, PH + .5), (PX1 + L_, s * 4.5, 1.0), (PX1 + L_, s * 5.4, 1.0), (PX1, s * 5.4, PH + .5)],
                       [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], M['carve'], CT)
        plinth_parts.append(sw2)
    # a low kerb round the top walkway, so the deck reads as a deck
    for (a, b, c, d) in [(PX0 + .1, -PHW + .1, PX1 - .1, -PHW + .45), (PX0 + .1, PHW - .45, PX1 - .1, PHW - .1), (PX0 + .1, -PHW + .1, PX0 + .45, PHW - .1)]:
        k = mesh_obj('kerb', *boxv(a, b, PH, c, d, PH + .32), M['lite'], CT); bevel(k, .03); plinth_parts.append(k)
plinth()

# ——— the Natamandira: its own high carved platform, pillared hall, pidha roof ———
nata = []
moulded_box('nplinth', NX - NHW, -NHW, NX + NHW, NHW, [(z0 * NPH / PH, z1 * NPH / PH, o, m) for z0, z1, o, m in PROF], CT, nata)
for s in (-1, 1):
    for i in range(5):
        x = NX - NHW + 2.1 + i * 4.2
        fr = mesh_obj('nniche_%d_%d' % (s, i), *merge([boxv(x - .9, s * NHW - .34, .78, x - .64, s * NHW + .34, 3.7), boxv(x + .64, s * NHW - .34, .78, x + .9, s * NHW + .34, 3.7), boxv(x - 1.0, s * NHW - .42, 3.36, x + 1.0, s * NHW + .42, 3.7)]), M['lite'], CT); nata.append(fr)
for side in (-1, 1):   # stairs on the west (towards the horses) and the east
    for i in range(8):
        x0 = NX + side * (NHW + .15 + i * .62)
        st = mesh_obj('nstair_%d_%d' % (side, i), *boxv(min(x0, x0 + side * .92), -3.2, 0, max(x0, x0 + side * .92), 3.2, NPH - (i + .5) * NPH / 8), M['stone'], CT); nata.append(st)
for i in range(5):
    for j in range(5):
        if 0 < i < 4 and 0 < j < 4 and not (i == 2 and j == 2): continue
        x, y = NX - NHW + 1.6 + i * (2 * NHW - 3.2) / 4, -NHW + 1.6 + j * (2 * NHW - 3.2) / 4
        p = mesh_obj('npil_%d_%d' % (i, j), *merge([boxv(x - .55, y - .55, NPH, x + .55, y + .55, NPH + .6), boxv(x - .42, y - .42, NPH + .6, x + .42, y + .42, NPH + 6.4), boxv(x - .6, y - .6, NPH + 6.4, x + .6, y + .6, NPH + 7.0)]), M['carve'], CT)
        bevel(p, .03); nata.append(p)
z = NPH + 7.0; w = NHW + .4
for k, (dw, h, mt) in enumerate([(0, .5, 'stone'), (.5, .45, 'lite')]):
    ob = mesh_obj('nroof_base%d' % k, *boxv(NX - w - dw, -w - dw, z, NX + w + dw, w + dw, z + h), M[mt], CT); bevel(ob, .04); nata.append(ob); z += h
w = NHW * .98
for t, n in enumerate((5, 4)):
    for k in range(n):
        ob = mesh_obj('npidha_%d_%d' % (t, k), [(x + NX, y, zz) for x, y, zz in prism(TP.plan(w, .3), z, z + .8)[0]], prism(TP.plan(w, .3), z, z + .8)[1], M['stone'], CT); bevel(ob, .05); nata.append(ob)
        ob = mesh_obj('npidhak_%d_%d' % (t, k), [(x + NX, y, zz) for x, y, zz in prism(TP.plan(w * .92, .3), z + .8, z + 1.05)[0]], prism(TP.plan(w * .92, .3), z + .8, z + 1.05)[1], M['dark'], CT); nata.append(ob)
        z += 1.05; w -= NHW * .075
    if t == 0:
        ob = mesh_obj('nkanthi', [(x + NX, y, zz) for x, y, zz in prism(TP.plan(w * .8, .3), z, z + 1.3)[0]], prism(TP.plan(w * .8, .3), z, z + 1.3)[1], M['carve'], CT); nata.append(ob); z += 1.3; w *= .92
gh = lathe([(w * 1.0, 0), (w * .9, .7), (w * .7, 1.6), (w * .45, 2.2), (w * .3, 2.5)], 48, TP.rib_amalaka(24, .05))
nata.append(mesh_obj('nghanta', [(x + NX, y, zz + z) for x, y, zz in gh[0]], gh[1], M['stone'], CT, smooth=True))
am = lathe([(w * .25, 0), (w * .42, .35), (w * .46, .7), (w * .4, 1.0), (w * .2, 1.2)], 48, TP.rib_amalaka(24, .1))
nata.append(mesh_obj('namalaka', [(x + NX, y, zz + z + 2.5) for x, y, zz in am[0]], am[1], M['stone'], CT, smooth=True))
ka = lathe([(.12, 0), (.4, .2), (.55, .5), (.48, .75), (.24, .9), (.32, 1.0), (.04, 1.3)], 24)
nata.append(mesh_obj('nkalasha', [(x + NX, y, zz + z + 3.7) for x, y, zz in ka[0]], ka[1], M['lite'], CT, smooth=True))
for o in nata: o.name = 'nata_' + o.name

# ——— stone figures (real base-mesh bodies, baked in stone): niche panels, the jagamohana's musicians ———
sys.path.insert(0, '/home/user/srimandir')
import people as PP, people2 as P2
PP.people_mats(M); P2.skin_mat(M)
STONE_M = {'skin': M['lite'], 'skin2': M['lite'], 'garment': M['lite'], 'hair': M['lite']}
STAT = P2.figure_collection(STONE_M, 'statue_src', 'stand', kinds=('sari', 'dhoti', 'sari', 'kurta', 'sari'))
STAT_MESHES = [o.data for o in STAT.objects]
for me in STAT_MESHES:
    me.materials.clear(); me.materials.append(M['lite'])
    for p in me.polygons: p.material_index = 0
figs = []
def place_fig(name, x, y, z, h, rotz, k=0):
    ob = bpy.data.objects.new(name, STAT_MESHES[k % len(STAT_MESHES)]); ob.location = (x, y, z); s = h / 1.7; ob.scale = (s, s, s); ob.rotation_euler = (0, 0, rotz)
    CT.objects.link(ob); figs.append(ob); return ob
for s in (-1, 1):
    for i in range(13):
        place_fig('nfig_%d_%d' % (s, i), (WXS[0] - 2.86) + i * 5.72, s * (PHW - .12), 1.04, 2.0, math.pi / 2 if s > 0 else -math.pi / 2, i)
    for i in range(5):
        place_fig('nnfig_%d_%d' % (s, i), NX - NHW + 2.1 + i * 4.2, s * (NHW - .12), 1.08, 2.1, math.pi / 2 if s > 0 else -math.pi / 2, i + 2)

# ——— wheels: 24, twelve a side; the sundial detail is on every one (linked duplicates) ———
def ring(profile, seg):
    rings = [[(r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z) for i in range(seg)] for r, z in profile]
    return loft(rings, False, False)
def spoke_quad(a, w0, w1, L0, L1, z0, z1):
    ca, sa = math.cos(a), math.sin(a)
    quad = [(L0, -w0), (L1, -w1), (L1, w1), (L0, w0)]
    return prism([(x * ca - y * sa, x * sa + y * ca) for x, y in quad], z0, z1)
def wheel_mesh():
    """Konark wheel, built in the XY plane (axle = z), face towards +z. ~3.45 m. Hub ≈ 20 % of the diameter,
    8 broad spokes with a medallion at mid-length, 8 slender spokes with one bead, a carved rim band with a
    beaded outer edge and a scalloped inner edge, and a projecting axle cap with its pin."""
    P = []; R0 = WR
    # rim: outer tyre band (raised), carved middle band (recessed), inner lip
    P.append(ring([(R0 - .02, -.26), (R0 + .06, -.26), (R0 + .1, -.18), (R0 + .1, .2), (R0 + .06, .26), (R0 - .02, .26)], 128))
    P.append(ring([(R0 - .02, .26), (R0 - .02, .19), (R0 - .3, .19), (R0 - .3, .26), (R0 - .36, .26), (R0 - .36, -.24), (R0 - .02, -.24)], 128))
    for i in range(64):                                   # beads on the outer edge
        a = i / 64 * 2 * math.pi; P.append(lathe([(0, -.045), (.045, -.025), (.045, .025), (0, .045)], 8, x0=(R0 + .04) * math.cos(a), y0=(R0 + .04) * math.sin(a), z0=.24))
    for i in range(40):                                   # leaf/scroll lozenges in the carved band
        a = (i + .5) / 40 * 2 * math.pi; r = R0 - .16
        P.append(lathe([(0, 0), (.07, .02), (.06, .06), (0, .075)], 10, lambda th, z: 1 + .5 * abs(math.cos(th)), x0=r * math.cos(a), y0=r * math.sin(a), z0=.18))
    for i in range(32):                                   # scallops on the inner edge
        a = i / 32 * 2 * math.pi; r = R0 - .36
        P.append(lathe([(0, -.1), (.075, -.08), (.075, .14), (0, .18)], 10, x0=r * math.cos(a), y0=r * math.sin(a)))
    # hub: lotus boss, radius .36 (≈ 21 % of the diameter)
    P.append(lathe([(.0, -.3), (.3, -.3), (.36, -.2), (.36, .14), (.31, .24), (.2, .3), (0, .32)], 64, lambda th, z: 1 + .07 * abs(math.cos(8 * th))))
    for i in range(16):                                   # lotus petals round the boss
        a = i / 16 * 2 * math.pi
        P.append(lathe([(0, 0), (.06, .02), (.05, .06), (0, .07)], 8, lambda th, z: 1 + .9 * abs(math.cos(th)), x0=.31 * math.cos(a), y0=.31 * math.sin(a), z0=.2))
    # axle: projecting drum, cap, pin
    P.append(lathe([(.17, .3), (.17, .62), (.23, .66), (.23, .78), (.16, .84), (0, .86)], 32))
    pin = boxv(-.035, -.27, .67, .035, .27, .74); P.append(pin)
    for i in range(16):
        a = i / 16 * 2 * math.pi; ca, sa = math.cos(a), math.sin(a)
        if i % 2 == 0:
            P.append(spoke_quad(a, .11, .16, .3, R0 - .32, -.17, .17))
            r = .98; mx, my = r * ca, r * sa                # medallion at mid-length, carved rings + boss
            P.append(lathe([(0, .17), (.27, .17), (.3, .2), (.3, .24), (.26, .26), (.2, .25), (.16, .29), (.08, .31), (0, .32)], 40, lambda th, z: 1 + .05 * math.cos(10 * th), x0=mx, y0=my))
            for k in range(10):
                b = k / 10 * 2 * math.pi; P.append(lathe([(0, 0), (.03, .015), (.03, .03), (0, .04)], 6, x0=mx + .23 * math.cos(b), y0=my + .23 * math.sin(b), z0=.25))
        else:
            V, Fc = lathe([(.042, 0), (.042, 1)], 10)
            Vr = []
            for x, y, z in V:
                r = .3 + z * (R0 - .32 - .3); Vr.append((r * ca - x * sa, r * sa + x * ca, y))
            P.append((Vr, Fc))
            P.append(lathe([(0, -.075), (.08, -.035), (.08, .035), (0, .075)], 12, x0=.98 * ca, y0=.98 * sa))
    V, Fc = merge(P)
    V = [(x, z, y) for x, y, z in V]                       # stand it up: axle → +y (face looks along +y)
    me = bpy.data.meshes.new('wheel'); me.from_pydata(V, [], Fc); me.validate(); me.update()
    for p in me.polygons: p.use_smooth = False
    return me
WHEEL = wheel_mesh(); WHEEL.materials.append(M['lite'])
wheels = []
for k, s in enumerate((-1, 1)):
    for i in range(12):
        ob = bpy.data.objects.new('wheel_%s%02d' % ('S' if s < 0 else 'N', i), WHEEL); CT.objects.link(ob)
        ob.location = (WXS[i], s * (PHW + .5), WZ); ob.rotation_euler = (0, 0, math.pi if s < 0 else 0)
        bv = ob.modifiers.new('bevel', 'BEVEL'); bv.width = .012; bv.segments = 1
        wheels.append(ob)
HERO = [w for w in wheels if w.name == 'wheel_S09'][0]

# ——— horses: seven harnessed chariot horses striding east, either side of the stair ———
from mathutils import Euler
def metaball_mesh(name, elems, res=.05, thr=.6):
    mb = bpy.data.metaballs.new(name); mb.resolution = res; mb.render_resolution = res; mb.threshold = thr
    for kind, co, r, sz, rot in elems:
        e = mb.elements.new(type=kind); e.co = co; e.radius = r
        if kind in ('CAPSULE', 'ELLIPSOID'): e.size_x, e.size_y, e.size_z = sz
        if rot: e.rotation = Euler(rot).to_quaternion()
    ob = bpy.data.objects.new(name + '_mb', mb); bpy.context.scene.collection.objects.link(ob)
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg)); me.name = name
    bpy.data.objects.remove(ob); bpy.data.metaballs.remove(mb)
    for p in me.polygons: p.use_smooth = True
    return me
def leg(E, hip, knee, fet, hoof, r):
    """a horse leg as three tapering capsules between joints (x fwd, z up)"""
    def cap(a, b, ra):
        mx, mz = (a[0] + b[0]) / 2, (a[2] + b[2]) / 2; L_ = math.hypot(b[0] - a[0], b[2] - a[2])
        ang = math.atan2(b[2] - a[2], b[0] - a[0])
        E.append(('CAPSULE', (mx, a[1], mz), ra, (L_ / 2, 1, 1), (0, -ang, 0)))
    cap(hip, knee, r); cap(knee, fet, r * .55); cap(fet, hoof, r * .5)
    E.append(('BALL', knee, r * .72, None, None)); E.append(('ELLIPSOID', (hoof[0] + .03, hoof[1], hoof[2] + .02), r * .62, (1.1, 1, .8), None))
def horse_mesh():
    D = math.radians; E = []
    E += [('ELLIPSOID', (0, 0, 1.55), .5, (1.55, .78, .82), None),             # barrel
          ('ELLIPSOID', (.72, 0, 1.6), .52, (.8, .86, 1.0), None),              # chest / shoulder
          ('ELLIPSOID', (-.74, 0, 1.62), .55, (.95, .86, .92), None),           # quarters
          ('ELLIPSOID', (-.95, 0, 1.92), .35, (.9, .8, .7), None),              # croup
          ('CAPSULE', (1.08, 0, 2.22), .3, (.46, 1, 1), (0, D(-62), 0)),        # neck (arched, strong)
          ('ELLIPSOID', (1.0, 0, 2.5), .2, (1.2, .5, .7), (0, D(-55), 0)),      # crest
          ('CAPSULE', (1.46, 0, 2.5), .17, (.3, 1, 1), (0, D(58), 0)),          # head, nose tucked down
          ('ELLIPSOID', (1.62, 0, 2.2), .15, (1.0, .9, .9), None),              # muzzle
          ('BALL', (1.33, .09, 2.88), .07, None, None), ('BALL', (1.33, -.09, 2.88), .07, None, None),
          ('CAPSULE', (-1.4, 0, 1.4), .12, (.55, 1, 1), (0, D(75), 0))]         # tail, falling
    leg(E, (.8, .24, 1.3), (1.12, .24, .78), (1.32, .24, .62), (1.34, .24, .42), .17)      # raised foreleg (striding)
    leg(E, (.76, -.24, 1.3), (.8, -.24, .68), (.84, -.24, .26), (.86, -.24, .06), .17)     # planted foreleg
    leg(E, (-.85, .25, 1.35), (-.68, .25, .82), (-.92, .25, .32), (-.92, .25, .06), .2)    # hind legs
    leg(E, (-.85, -.25, 1.35), (-1.05, -.25, .8), (-1.15, -.25, .3), (-1.12, -.25, .06), .2)
    me = metaball_mesh('horse', E, .03)
    # harness and ornament: breast collar, girth, bridle, neck garland as torus straps (Konark horses are dressed)
    def torus(R_, r_, cx, cz, rot, n=40, m=8):
        V, Fc = [], []
        for i in range(n):
            u = i / n * 2 * math.pi
            for j in range(m):
                v = j / m * 2 * math.pi; x = (R_ + r_ * math.cos(v)) * math.cos(u); y = (R_ + r_ * math.cos(v)) * math.sin(u); zz = r_ * math.sin(v)
                p = Matrix.Rotation(rot, 3, 'Y') @ Vector((zz, y, x)); V.append((p.x + cx, p.y, p.z + cz))
        for i in range(n):
            for j in range(m): Fc.append((i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m))
        return V, Fc
    parts = [torus(.5, .06, .05, 1.55, D(90)), torus(.47, .075, .95, 1.95, D(140)), torus(.24, .04, 1.52, 2.42, D(150)), torus(.36, .07, 1.15, 2.2, D(120)), torus(.42, .05, -.55, 1.6, D(90))]
    V0 = [v.co[:] for v in me.vertices]; F0 = [tuple(p.vertices) for p in me.polygons]
    Vh, Fh = merge(parts)
    me2 = bpy.data.meshes.new('horse_full'); me2.from_pydata(V0 + Vh, [], F0 + [tuple(i + len(V0) for i in f) for f in Fh]); me2.update()
    for p in me2.polygons: p.use_smooth = True
    bpy.data.meshes.remove(me)
    return me2
HORSE = horse_mesh(); HORSE.materials.append(M['stone'])
horses = []
HPOS = [(PX1 + 4.5, -7.2), (PX1 + 8.8, -8.3), (PX1 + 4.5, -11.0), (PX1 + 4.5, 7.2), (PX1 + 8.8, 8.3), (PX1 + 4.5, 11.0), (PX1 + 8.8, 12.1)]
for i, (x, y) in enumerate(HPOS):
    base = mesh_obj('horsebase_%d' % i, *merge([boxv(x - 1.9, y - .85, 0, x + 2.1, y + .85, .55), boxv(x - 1.75, y - .7, .55, x + 1.95, y + .7, .75)]), M['carve'], CT); bevel(base, .04)
    ob = bpy.data.objects.new('horse_%d' % i, HORSE); CT.objects.link(ob); ob.location = (x, y, .75); ob.scale = (1.25,) * 3; ob.rotation_euler = (0, 0, math.radians(R.uniform(-4, 4)))
    horses.append((ob, base))

# ——— the rekha deula (sanctum tower, ~70 m as built) ———
TP.H_BADA, TP.H_GANDI = 15.0, 52.0
dparts, dtop, dwt = TP.vimana(M, CT, cx=DX, cy=0, w0=11.4, z0=PH, t0=0, t_bada=1, t_top=2, blocks=False)
deula = [o for o, t in dparts]
for o in deula:
    if o.data.materials and o.data.materials[0] == M['stone']:
        bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; zmid = sum(v.z for v in bb) / 8
        if zmid < PH + 14 and R.random() < .6: o.data.materials[0] = M['carve']

# ——— the jagamohana: Konark's own silhouette — three pidha tiers split by two deep terraces with musicians ———
jaga = []
def jcourse(nm, w, k, za, zb, mt, bev=.05):
    V, Fc = prism(TP.plan(w, k), za, zb); ob = mesh_obj('jaga_' + nm, [(x + JX, y, z) for x, y, z in V], Fc, M[mt], CT); bevel(ob, bev, 2); jaga.append(ob); return ob
JW = 12.2
z = PH
for i, (f, h, mt) in enumerate([(1.12, .5, 'stone'), (1.08, .55, 'frieze'), (1.1, .45, 'lite'), (1.06, .5, 'carve')]):
    jcourse('pitha%d' % i, JW * f, 1, z, z + h, mt); z += h
JB0 = z
mould = [(1.05, .6, 'lite'), (1.0, .9, 'carve'), (1.04, .35, 'lite'), (.99, 1.5, 'carve'), (1.03, .35, 'lite'), (1.0, 2.6, 'carve'), (1.02, .4, 'lite'), (1.0, 2.0, 'carve'), (1.05, .45, 'lite'), (1.08, .5, 'stone')]
for i, (f, h, mt) in enumerate(mould):
    jcourse('bada%d' % i, JW * f, 1, z, z + h, mt, .04); z += h
JBADA_TOP = z
# doorways on the four faces (dark recesses with a carved frame) — the east one is the main door
for a in range(4):
    ca, sa = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2); r = JW * 1.0 + .7
    V, Fc = boxv(-.6, -2.0, JB0 + .3, .6, 2.0, JB0 + 6.8); V = [(x * ca - y * sa + JX + r * ca, x * sa + y * ca + r * sa, zz) for x, y, zz in V]
    jaga.append(mesh_obj('jaga_doorframe%d' % a, V, Fc, M['carve'], CT))
    V, Fc = boxv(-.75, -1.45, JB0 + .35, .7, 1.45, JB0 + 6.0); V = [(x * ca - y * sa + JX + r * ca, x * sa + y * ca + r * sa, zz) for x, y, zz in V]
    jaga.append(mesh_obj('jaga_door%d' % a, V, Fc, M['moonboy'], CT))
w = JW * 1.13; tiers = (6, 5, 4); terr = []
for t, n in enumerate(tiers):
    for k in range(n):
        jcourse('pidha%d_%d' % (t, k), w, .45, z, z + .78, 'stone', .07)
        jcourse('pidhak%d_%d' % (t, k), w * .93, .45, z + .78, z + 1.1, 'dark', .03)
        z += 1.1; w -= JW * .052
    if t < 2:
        ledge_w = w; jcourse('kanthi%d' % t, w * .74, .45, z, z + 2.5, 'carve', .04)
        terr.append((z, w, w * .74)); z += 2.5; w = w * .86
JPIDHA_TOP = z
wt = w * 1.05
gh = lathe([(wt * 1.0, 0), (wt * .96, .7), (wt * .82, 1.9), (wt * .58, 2.8), (wt * .36, 3.2)], 64, TP.rib_amalaka(32, .05))
jaga.append(mesh_obj('jaga_ghanta', [(x + JX, y, zz + z) for x, y, zz in gh[0]], gh[1], M['stone'], CT, smooth=True))
am = lathe([(wt * .28, 0), (wt * .5, .45), (wt * .56, .9), (wt * .5, 1.35), (wt * .26, 1.65)], 64, TP.rib_amalaka(28, .12))
jaga.append(mesh_obj('jaga_amalaka', [(x + JX, y, zz + z + 3.2) for x, y, zz in am[0]], am[1], M['stone'], CT, smooth=True))
ka = lathe([(.18, 0), (.6, .3), (.8, .7), (.7, 1.05), (.35, 1.3), (.46, 1.45), (.06, 1.9)], 32)
jaga.append(mesh_obj('jaga_kalasha', [(x + JX, y, zz + z + 4.85) for x, y, zz in ka[0]], ka[1], M['lite'], CT, smooth=True))
jtop = z + 6.75
# the musicians on the two terraces (drummers, cymbal and flute players in Konark; here stone base-mesh figures)
for ti, (zt, wo, wi) in enumerate(terr):
    rr = (wo + wi) / 2 + .1; n = 5 if ti == 0 else 3; h = 2.9 if ti == 0 else 2.5
    for side in range(4):
        a = side * math.pi / 2
        for j in range(n):
            u = (j - (n - 1) / 2) * wi * (.42 if ti == 0 else .5)
            x = JX + math.cos(a) * rr - math.sin(a) * u; y = math.cos(a) * u + math.sin(a) * rr
            place_fig('tfig_%d_%d_%d' % (ti, side, j), x, y, zt, h, a + math.pi / 2, j + side)
print('jagamohana bada top %.1f, pidha top %.1f, crown top %.1f' % (JBADA_TOP, JPIDHA_TOP, jtop))

# crown of the deula as one group (the Dadhinauti beat lowers it)
crown = [o for o in deula if any(k in o.name for k in ('beki', 'amalaka', 'kalasha', 'khapuri', 'ghanta'))]
def _zr(o):
    zs = [(o.matrix_world @ Vector(c)).z for c in o.bound_box]; return min(zs), max(zs)
bpy.context.view_layer.update()
lift = bpy.data.objects.get('v_mast_lift'); kids = [o for o in bpy.data.objects if o.parent == lift] if lift else []
for o in kids:
    mw = o.matrix_world.copy(); o.parent = None; o.matrix_world = mw
    if o.animation_data: o.animation_data_clear()
if lift and lift.animation_data: lift.animation_data_clear()
bpy.context.view_layer.update()
crown = list(set(crown + [o for o in kids if o.type == 'MESH']))
gtop = max(_zr(o)[1] for o in deula if o not in crown); cb = min(_zr(o)[0] for o in crown)
for o in crown: o.location.z += gtop - cb - .05
bpy.context.view_layer.update()
print('deula gandi top %.1f, crown top %.1f' % (gtop, max(_zr(o)[1] for o in crown)))

# ——— living people (real base-mesh crowd, cotton dhotis/saris) for scale: instanced via geometry nodes ———
CP = coll('people')
FIG_STAND = P2.figure_collection(M, 'figs_stand', 'stand')
FIG_HAUL = P2.figure_collection(M, 'figs_haul', 'pull')
FIG_CARRY = P2.figure_collection(M, 'figs_carry', 'bhoga')
def scatter_pts(rect, n, seed, z, minsep=1.1, avoid=None):
    rnd = random.Random(seed); x0, y0, x1, y1 = rect; pts = []
    for _ in range(n * 6):
        if len(pts) >= n: break
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if avoid and avoid(x, y): continue
        if all((x - a) ** 2 + (y - b) ** 2 > minsep ** 2 for a, b, _ in pts): pts.append((x, y, z(x, y) if callable(z) else z))
    return pts
def on_jaga(x, y): return abs(x - JX) < JW * 1.16 and abs(y) < JW * 1.16
def on_deula(x, y): return abs(x - DX) < 13.2 and abs(y) < 13.2
# visitors on the platform walkway (south side + east deck) — the "people go up and take pictures" deck
deck = scatter_pts((PX0 + 1, -PHW + .8, PX1 - .8, PHW - .8), 46, 11, PH, 1.6, lambda x, y: on_jaga(x, y) or on_deula(x, y))
PP.crowd('crowd_deck', deck, FIG_STAND, CP, bob=0)
# people at the foot of the wheels (south side), and on the ground in front of the stair
foot = scatter_pts((PX0 + 2, -PHW - 6.5, PX1 + 2, -PHW - 1.6), 26, 12, lambda x, y: max(0, ground(x, y)) - .02, 2.4)
PP.crowd('crowd_foot', foot, FIG_STAND, CP, bob=0)
front = scatter_pts((PX1 + 13, -14, NX - NHW - 2, 14), 30, 13, lambda x, y: max(0, ground(x, y)) - .02, 1.8)
PP.crowd('crowd_front', front, FIG_STAND, CP, bob=0)
