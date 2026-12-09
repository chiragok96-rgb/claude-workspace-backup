# The opening beat, built 2026-12-05 because the first scene showed none of what the voice says.
#
#   ଯଦି ଆପଣ ପୁରୀ ସମୁଦ୍ରକୂଳରେ ମହାପ୍ରଭୁଙ୍କ ପାଇଁ ଘର ତୋଳିବେ,   (0.05 – 3.41 s of picture)
#   ପ୍ରଥମ ବାତ୍ୟା ହିଁ ସବୁ ଭସାଇ ନେବ।                          (3.79 – 5.51 s)
#
# So: a house is actually built on the sand, course by course, and the first cyclone actually takes
# it. Everything here is cheap geometry and keyframes — no particles, no volumes, no fluid sim, so a
# render worker chews through it at the same rate as the rest of the film. The rain, the lightning
# flash and the spray are 2D, drawn in finish.py over the frame.
import bpy, math, random
from geo import *

# Owner 2026-12-09: the shoreline moved out to 1.25 km (world.SHORE_Y), so the house moves with it.
# It still sits the same 54 m up the beach from the water, seaward of the dune, so the surge reaches
# it exactly as before and every wave keyframe below is written as an offset from HY.
# It stands on the seaward slope of the dune, 50 m up from the water: dry sand in the opening, and
# still low enough that the surge takes it. GZ is read from the terrain itself rather than written
# by hand - with the shore moved, a hand-written -0.70 put the whole house under water.
HX, HY = 16.0, -1170.0
import world as _WD
GZ = _WD.ground_h(HX, HY)

# timings, in picture seconds
T_PLINTH = 0.45
T_POST = 0.70
T_C0, T_DC = 0.95, 0.265     # first wall course, then one every T_DC
NC = 6                       # six courses
T_ROOF = 2.52
T_DRESS = 2.92               # pot, fence, the lamp in the door
T_DARK = 3.60                # the light goes
T_WAVE0, T_WAVE1 = 3.95, 5.70
T_HIT = 5.10                 # the water reaches the walls
T_GONE = 6.00                # bare wet sand


def mats(M):
    M['mudwall'] = mat_stone('mudwall', (.330, .232, .160), var=.17, rough=.92, scale=2.4, bump=.60, dirt=.50)
    M['thatch'] = mat_stone('thatch', (.300, .210, .098), var=.24, rough=.95, scale=11.0, bump=.85, dirt=.35)
    M['postwood'] = mat_stone('postwood', (.150, .098, .058), var=.15, rough=.88, scale=7.0, bump=.55, dirt=.40)
    M['surge'] = mat_stone('surge', (.072, .094, .092), var=.06, rough=.26, scale=4.5, bump=.34, dirt=0)
    M['foam'] = mat_stone('foam', (.620, .655, .650), var=.10, rough=.62, scale=5.5, bump=.45, dirt=0)
    M['stormlid'] = mat_basic('stormlid', (.055, .058, .068), 1.0)
    M['lamp'] = mat_emit('hutlamp', (1.0, .62, .22), 14.0)


# ———————————————————————— the house ————————————————————————
def _blocks(x0, y0, x1, y1, z0, z1, along_x, n, gap=.022, seed=0):
    """one course of a wall as separate blocks with real mortar gaps, so the courses read as masonry.
    Block lengths and heights are jittered a little, or six identical courses look like brickwork
    out of a kit rather than mud block laid by hand."""
    out = []
    r = random.Random(seed)
    cuts = [0.0] + sorted(r.uniform(.04, .96) for _ in range(n - 1)) + [1.0]
    # pull the cuts back toward even spacing so no block ends up a sliver
    cuts = [(.72 * c + .28 * k / n) for k, c in enumerate(cuts)]
    cuts[0], cuts[-1] = 0.0, 1.0
    for k in range(n):
        dz = r.uniform(-.012, .012)
        if along_x:
            a = x0 + (x1 - x0) * cuts[k] + gap; b = x0 + (x1 - x0) * cuts[k + 1] - gap
            out.append(boxv(a, y0, z0, b, y1, z1 + dz))
        else:
            a = y0 + (y1 - y0) * cuts[k] + gap; b = y0 + (y1 - y0) * cuts[k + 1] - gap
            out.append(boxv(x0, a, z0, x1, b, z1 + dz))
    return out


def house(M, C):
    """plinth, four posts, five courses of mud block, a thatched hip roof, and the small dressing"""
    out = []
    # 9:16 is unforgiving: a wide low hut reads as a crate. This one is 3.5 m across and 4.1 m to the
    # ridge, so it stands up in a vertical frame.
    W, D = 1.75, 1.50        # half-width, half-depth
    TH = .26                 # wall thickness
    PH = .32                 # plinth height
    CH = .33                 # course height
    DW = .42                 # half-width of the doorway, in the north wall

    def ob_(name, parts, mat, t, smooth=False, bev=.022):
        V, Fc = merge(parts) if len(parts) > 1 else parts[0]
        o = mesh_obj(name, [(x + HX, y + HY, z + GZ) for x, y, z in V], Fc, mat, C, smooth)
        if bev: bevel(o, bev, 1)
        out.append((o, t)); return o

    # the plinth: they raise the floor a little, which is exactly what will not be enough
    ob_('hut_plinth', [boxv(-W - .20, -D - .20, 0, W + .20, D + .20, PH)], M['mudwall'], T_PLINTH, bev=.04)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        pv, pf = lathe([(.095, 0), (.085, 1.98), (.105, 2.12), (.082, 2.22)], 10)
        ob_(f'hut_post{i}', [([(x + sx * (W - .13), y + sy * (D - .13), z + PH) for x, y, z in pv], pf)],
            M['postwood'], T_POST + i * .055, True, bev=0)

    # Six courses. Each course is one object so the stack reads cleanly, but it is made of separate
    # blocks with gaps, so you see the bond rather than a smooth extruded box. Each course gets its
    # own seeds, so the joints break between courses the way a real bond does.
    for k in range(NC):
        z0 = PH + k * CH; z1 = z0 + CH - .018
        parts = []
        parts += _blocks(-W, -D, W, -D + TH, z0, z1, True, 6, seed=k * 11 + 1)      # south, facing the sea
        parts += _blocks(-W, D - TH, -DW, D, z0, z1, True, 2, seed=k * 11 + 2)      # north, left of the door
        parts += _blocks(DW, D - TH, W, D, z0, z1, True, 2, seed=k * 11 + 3)        # north, right of the door
        parts += _blocks(W - TH, -D + TH, W, D - TH, z0, z1, False, 4, seed=k * 11 + 4)   # east
        parts += _blocks(-W, -D + TH, -W + TH, D - TH, z0, z1, False, 4, seed=k * 11 + 5)  # west
        if k == NC - 1:                                                             # a lintel over the door
            parts.append(boxv(-DW - .12, D - TH, z0, DW + .12, D, z1))
        ob_(f'hut_course{k}', parts, M['mudwall'], T_C0 + k * T_DC)
    # The thatch. First attempt was three separate plates stacked with air between them, which came
    # out looking like a pagoda parasol hovering over the walls. It is now one solid hipped mass
    # lofted from eave to ridge, sitting ON the wall head, with two thin bands laid on the slope for
    # the courses of straw and a ridge bundle over the top.
    eh = PH + NC * CH
    def ring(hw, hd, z, shrink=1.0):
        return [(-hw * shrink, -hd * shrink, z), (hw * shrink, -hd * shrink, z),
                (hw * shrink, hd * shrink, z), (-hw * shrink, hd * shrink, z)]
    OV = .42                                     # the eaves throw water clear of the mud walls
    ax, ay = W + OV, D + OV
    rings = [ring(ax, ay, eh - .10), ring(ax, ay, eh + .06),
             ring(ax * .62, ay * .62, eh + .78), ring(ax * .30, ay * .30, eh + 1.30),
             ring(.10, .085, eh + 1.56)]
    V, Fc = loft(rings, cap_bottom=False, cap_top=True)
    ob_('hut_thatch0', [(V, Fc)], M['thatch'], T_ROOF, True, bev=.02)
    for L, (u, th) in enumerate(((.26, .055), (.56, .045)), start=1):   # courses of straw on the slope
        hw = ax * (1 - u) + ax * .30 * u; hd = ay * (1 - u) + ay * .30 * u
        z = eh + .06 + (1.30 - .06) * u
        V, Fc = loft([ring(hw * 1.035, hd * 1.035, z), ring(hw * 1.035, hd * 1.035, z + th),
                      ring(hw * .99, hd * .99, z + th + .05)], cap_bottom=False, cap_top=False)
        ob_(f'hut_thatch{L}', [(V, Fc)], M['thatch'], T_ROOF + L * .10, True, bev=.012)
    rv, rf = lathe([(.0, 0), (.13, .05), (.15, .17), (.09, .25)], 10)   # the ridge bundle
    ob_('hut_thatch3', [([(x, y, z + eh + 1.50) for x, y, z in rv], rf)], M['thatch'], T_ROOF + .30, True, bev=0)
    # the dressing: a water pot at the door, a stick fence, and a lamp burning inside
    pv, pf = lathe([(0, 0), (.17, .04), (.26, .17), (.24, .33), (.15, .44), (.17, .50), (.13, .53)], 14)
    ob_('hut_pot', [([(x + .78, y + D + .50, z) for x, y, z in pv], pf)], M['mudwall'], T_DRESS, True, bev=0)
    for i in range(7):
        xx = -W - .4 + i * .46
        sv, sf = lathe([(.033, 0), (.028, .58 + .06 * math.sin(i * 1.7))], 6)
        ob_(f'hut_fence{i}', [([(x + xx, y + D + 1.00, z) for x, y, z in sv], sf)], M['postwood'], T_DRESS + i * .02, True, bev=0)
    lv, lf = lathe([(0, 0), (.07, .02), (.055, .09)], 8)
    lamp = ob_('hut_lamp', [([(x, y + D - .48, z + PH + .05) for x, y, z in lv], lf)], M['lamp'], T_DRESS + .2, True, bev=0)
    return out


# ———————————————————————— the cyclone ————————————————————————
def storm_lid(M, C):
    """a dark overcast sheet high above the beach: the cheapest honest way to kill the sky.
    Slides in from the south and fades up, so the sun does not simply dim for no reason."""
    V, Fc = boxv(-2600, -2600, 0, 2600, 2600, 6)
    ob = mesh_obj('storm_lid', V, Fc, M['stormlid'], C)
    ob.location = (0, -2300, 420)
    ob.keyframe_insert('location', frame=F(T_DARK - .55))
    ob.location = (0, -40, 420); ob.keyframe_insert('location', frame=F(T_DARK + 1.1))
    ob.location = (0, 900, 420); ob.keyframe_insert('location', frame=F(T_GONE + .9))
    hide(ob, T_DARK - .55, T_GONE + 1.0)
    return ob


def surge(M, C):
    """one mesh: a breaking wave swept along x with noise, two material slots (water, foam).
    It runs up the beach, takes the house, and drags back out."""
    # A storm surge, not a beach wave: the crest stands about nine metres, because at the thirty-odd
    # metres it has to sit behind the house to be in the same frame, anything smaller reads as a
    # ripple. First version was 2.7 m and came out as a flat grey slab.
    prof = [(-50, -3.60), (-34, -2.60), (-22, -1.20), (-13, .60), (-8.0, 2.40), (-4.5, 4.40),
            (-2.0, 6.00), (0, 7.00), (1.4, 6.80), (3.0, 5.20), (4.8, 3.20), (6.8, 1.60),
            (9.5, .50), (13.5, .05), (20, -.60), (30, -1.20), (42, -1.80)]
    CREST = (6, 7, 8, 9)      # only the breaking lip is foam; any wider and the surge reads as a snow hill
    nx, x0, x1 = 118, -120.0, 150.0
    rnd = random.Random(21)
    # A surge is a WALL, not a mountain range. Too much height variation along x and the silhouette
    # turns into peaks and valleys and the eye reads hills; this keeps the crest continuous to within
    # about a sixth of its height and lets the foam lip carry the irregularity instead.
    amp = [1.0 + .085 * math.sin(i * .21) + .055 * math.sin(i * .67 + 1.1) + .04 * math.sin(i * 1.43 + .3)
           + rnd.uniform(-.035, .035) for i in range(nx + 1)]
    yof = [1.3 * math.sin(i * .13 + .4) + .7 * math.sin(i * .41) + .4 * math.sin(i * 1.07 + 2.0)
           + rnd.uniform(-.25, .25) for i in range(nx + 1)]
    V, Fc, crest_faces = [], [], []
    np_ = len(prof)
    for i in range(nx + 1):
        x = x0 + (x1 - x0) * i / nx
        for j, (y, z) in enumerate(prof):
            zz = z * (amp[i] if z > 0 else 1.0)
            if j >= 12:   # the long leading shelf: chop it up, or the water in front reads as a mirror
                zz += .34 * math.sin(x * .21 + j * 1.7) + .19 * math.sin(x * .63 + j * .9) + rnd.uniform(-.07, .07)
            V.append((x, y + yof[i] * (1 if j < 10 else .35), zz))
    for i in range(nx):
        for j in range(np_ - 1):
            a = i * np_ + j
            Fc.append((a, a + 1, a + np_ + 1, a + np_))
            if j in CREST: crest_faces.append(len(Fc) - 1)
    ob = mesh_obj('surge', V, Fc, M['surge'], C, smooth=True)
    ob.data.materials.append(M['foam'])
    for fi in crest_faces: ob.data.polygons[fi].material_index = 1
    # up the beach, then back out, dragging everything with it
    # up the beach at about 47 m/s, over the house, then dragged back out to sea. It is stopped at
    # y = -180 so it never reaches the camera, which sits north of the house watching it come.
    # The crest is held out at y = -195, about 20 m seaward of the house and 30 m from the camera:
    # close enough to tower behind the house, far enough that it is a wall of water in frame rather
    # than a faceted grey mountain filling it. The house is drowned by the long leading shelf.
    ob.location = (0, HY - 82, 0); ob.keyframe_insert('location', frame=F(T_WAVE0))
    ob.location = (0, HY - 20, 0); ob.keyframe_insert('location', frame=F(5.35))
    ob.location = (0, HY - 17, 0); ob.keyframe_insert('location', frame=F(T_WAVE1))
    ob.location = (0, HY - 76, 0); ob.keyframe_insert('location', frame=F(T_GONE + .80))
    hide(ob, T_WAVE0, T_GONE + .85)
    # the sea itself rises through the surge, so the low beach actually goes under
    sea = bpy.data.objects.get('sea')
    if sea is not None:
        z0 = sea.location.z
        sea.keyframe_insert('location', frame=F(T_WAVE0 - .3))
        sea.location.z = z0 + 1.15; sea.keyframe_insert('location', frame=F(T_HIT + .2))
        sea.location.z = z0; sea.keyframe_insert('location', frame=F(T_GONE + 1.4))
    return ob


def destroy(objs):
    """the wind lifts the thatch, then the water carries the rest inland and it is gone.
    objs: the (object, build-time) list house() returned."""
    rnd = random.Random(7)
    for ob, _t in objs:
        n = ob.name
        if n.startswith('hut_thatch'):
            # the roof goes first, as roofs do — but only just before the water lands, and not so far
            # north that it leaves frame past the camera, which is standing north of the house
            t0, t1 = T_HIT - .18, T_HIT + .95
            dz, dy, spin = rnd.uniform(3.4, 5.6), rnd.uniform(5.5, 9.5), rnd.uniform(1.6, 3.2)
        elif n.startswith('hut_course'):
            k = int(n[-1])
            t0 = T_HIT + .04 * (NC - k); t1 = t0 + rnd.uniform(.55, .85)
            dz, dy, spin = rnd.uniform(.8, 2.4), rnd.uniform(5, 11), rnd.uniform(.7, 1.9)
        elif n.startswith(('hut_post', 'hut_fence')):
            t0 = T_HIT + rnd.uniform(.05, .35); t1 = t0 + rnd.uniform(.4, .7)
            dz, dy, spin = rnd.uniform(.3, 1.2), rnd.uniform(4, 9), rnd.uniform(1.2, 2.6)
        elif n in ('hut_pot', 'hut_lamp'):
            t0 = T_HIT - .15 if n == 'hut_pot' else T_DARK + .5
            t1 = t0 + .8
            dz, dy, spin = (.6, 7, 2.2) if n == 'hut_pot' else (0, 0, 0)
        elif n == 'hut_plinth':
            t0, t1 = T_HIT + .5, T_HIT + 1.25      # the plinth does not fly; it is simply buried
            dz, dy, spin = -.75, 1.2, .15
        else:
            continue
        if n == 'hut_lamp':                        # the lamp is just blown out
            ob.keyframe_insert('hide_render', frame=F(t0) - 1)
            ob.hide_render = True; ob.keyframe_insert('hide_render', frame=F(t0))
            continue
        loc = ob.location.copy(); rot = ob.rotation_euler.copy()
        ob.keyframe_insert('location', frame=F(t0)); ob.keyframe_insert('rotation_euler', frame=F(t0))
        ob.location = (loc.x + rnd.uniform(-3.5, 3.5), loc.y + dy, loc.z + dz)
        ob.rotation_euler = (rot.x + rnd.uniform(-spin, spin), rot.y + rnd.uniform(-spin, spin), rot.z + rnd.uniform(-spin, spin))
        ob.keyframe_insert('location', frame=F(t1)); ob.keyframe_insert('rotation_euler', frame=F(t1))
        ob.hide_render = False; ob.keyframe_insert('hide_render', frame=F(t1) - 1)
        ob.hide_render = True; ob.keyframe_insert('hide_render', frame=F(t1))
        ob.location = loc; ob.rotation_euler = rot   # leave the rest pose where BUILD expects it


def build(M, C):
    """everything for the opening beat. Returns the (object, time) list for the BUILD loop."""
    mats(M)
    objs = house(M, C)
    # storm_lid() is deliberately NOT called: a 5 km opaque slab at 420 m killed the frame stone dead
    # and showed its own straight edge across the sky as a seam. The cyclone's darkness is done with
    # the sun, the sky strength and the grade instead, which is cheaper and does not draw an edge.
    surge(M, C)
    return objs
