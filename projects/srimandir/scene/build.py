# Builds the whole film scene → srimandir.blend.  Run: /home/user/bpyenv/bin/python build.py [--static]
import bpy, sys, math, random, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *
import mats as MATS, world as WD, temple as TP, people as PP, rath as RT, kitchen as KT, shore as SH

HERE = os.path.dirname(os.path.abspath(__file__)); STATIC = '--static' in sys.argv
DUR = 84.4
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = FPS; sc.frame_start = 0; sc.frame_end = F(DUR) - 1
sc.unit_settings.system = 'METRIC'
M = MATS.make()
M['dust'] = mat_basic('dust', (.38, .3, .2), 1.0); M['rathpaint'] = mat_basic('rathpaint', (.42, .10, .05), .6); M['rope'] = mat_stone('rope', (.52, .42, .28), var=.1, rough=.95, scale=20, bump=.6, dirt=0); M['flag_white'] = mat_basic('cloth_white', (.88, .86, .8), .8)
for nm, x, nw, Hh, ca, cb in RT.RATHS: M['stripe_' + nm] = RT.stripe_mat('stripe_' + nm, ca, cb)
PP.people_mats(M)
import people2 as P2; P2.skin_mat(M)        # real base-mesh characters replace the tube figures
FIGS = P2.figure_collection(M)
# Owner 2026-12-10: "the Rathayatra in front of deity, why people half naked? Create it in such a
# way so that the Rosaghara crowd, you can create it in a similar way". people.py's 'dhoti' kind
# puts the TORSO in the skin list - it is a bare-chested man by construction - and FIG_PULL was
# four dhotis out of five, right at the bottom of the rath shot. The pullers, the door devotees
# and the spectators are now the same plain clothed figures the Rosaghara crowd is made of, with
# no bare chest among them. (crowd() hard-caps the random instance index at 4, so exactly five.)
CLOTHED = ('kurta', 'kurta', 'sari', 'kurta', 'kurta')
# The door devotees stand FIVE METRES from the lens, so they keep the real base-mesh bodies -
# the plain tube figures are a silhouette and at that range they read as dolls, which is the
# 2026-12-05 complaint. P2's 'kurta' garment runs z .30-.80 of the body, so the chest is
# covered: realistic AND clothed. The pullers, who stand where the Rosaghara crowd stands,
# get the plain figures he asked for by name.
FIG_NAM = P2.figure_collection(M, 'figs_namaste', 'namaste', CLOTHED)
FIG_PULL = PP.figure_collection(M, 'figs_pull', 'pull', CLOTHED)
FIG_WALK = P2.figure_collection(M, 'figs_walk', 'walk'); FIG_BHOGA = P2.figure_collection(M, 'figs_bhoga', 'bhoga', ('dhoti', 'kurta', 'dhoti', 'dhoti', 'kurta'))
CW = coll('world'); CT = coll('temple'); CX = coll('extras')

# ———————— land, sea, sky ————————
WD.terrain(M, CW); WD.sea(M, CW)
SUN_KEYS = [(0, 6, 100), (7, 9, 104), (20, 15, 112), (40, 22, 150), (52, 20, 205), (60, 16, 230), (72, 11, 245), (84.4, 6.5, 255)]   # golden morning → long afternoon shadows → evening glow
sky, sun = WD.sky_and_sun(sc, SUN_KEYS); WD.sky_clouds(sc, sky, dur=DUR)
# ———————— the cyclone's light (picture 3.4 → 7.0 s) ————————
# The storm lid kills the sky's ambient but not an infinite sun lamp, so the sun is dimmed by hand.
# Values are (t, sun energy, sky background strength); outside this window the film is untouched.
_bg = sc.world.node_tree.nodes['Background'].inputs['Strength']
for _t, _e, _b in ((3.35, 2.90, .080), (4.15, 1.75, .055), (4.90, 1.32, .044),
                   (5.90, 1.55, .050), (6.85, 2.55, .070), (7.05, 3.12, .080)):
    sun.data.energy = _e; sun.data.keyframe_insert('energy', frame=F(_t))
    _bg.default_value = _b; _bg.keyframe_insert('default_value', frame=F(_t))
_bg.default_value = .08
WD.palms(M, CW, WD.palm_spots())
# Owner 2026-12-16: "the camera movement from the seashore to that involves buildings and all. But
# you know what? In that time, there were no buildings, no houses, right? ... And at the last scene,
# it is good. The houses are there. It should be like that only. But previously, earlier scenes, it
# should not be there." He is right about the story we are telling: the film opens on empty sand
# with one fisherman's house, the temple is raised, and the town of Puri grows around it afterwards
# - so a full quarter of lime-washed houses standing along Bada Danda before the first stone is laid
# contradicts the line being spoken. The town is now switched on at picture 76.0, deep inside the
# sevayat's climb, where the camera is 15 m off the gandi at 50 mm and the lanes 600 m south cannot
# be in frame; it is present for the closing aerial, which is the one place the owner wants it.
# Checked, not guessed: scripts/tools/town_visible.py samples 76 098 real vertices of the four
# merged town meshes against world_to_camera_view at every frame. The town is heavily in shot at
# picture 5.67-6.33, 9.25-12.92 and 20.83-25.00 (the three beats he named), in shot again for the
# Rath Yatra at 61.42-66.42 and for the closing aerial at 81.58-84.33, and COMPLETELY out of frame
# from picture 53.67 to 61.38 - 186 consecutive frames with not one vertex in view. The quarter is
# switched on in the middle of that gap, at 57.0, which is also the second the Meghanada Pacheri
# starts going up: the city appears as the enclosure that defines it is drawn, it is absent from
# every shot the owner complained about, and the Rath Yatra and the final aerial - the two he
# called perfect - keep their houses. Nothing can pop, because nothing is on screen to pop.
# Owner 2026-12-17, asked whether to keep the houses behind the three chariots or hold the town
# back until the closing aerial, chose the aerial. Measured again on the v12 blend, sampling 32615
# real town vertices against the camera frustum every frame, the quarter is actually IN FRAME only
# at picture 61.42-66.46 (the Rath Yatra, peak 4369 verts) and 81.54-84.38 (the closing aerial,
# peak 12355), with a trace of 63 verts at 67.83-69.25. Between picture 69.29 and 81.50 there are
# 294 consecutive frames with not one town vertex in view, so the switch moves into the middle of
# THAT gap. The Bada Danda is now bare land behind the raths, and the city exists only for the
# final aerial. Nothing can pop, because nothing is on screen when it appears.
TOWN_T = 75.0
for _t in WD.town(M, CW): hide(_t, TOWN_T)
# Owner 2026-12-09: the near boita used to sit at (-52, -290), squarely in the sight line the
# camera flies down on line 4 - a second ship that can plainly see the tower, which contradicts
# the very line being spoken. It is moved far to the east, well off that line, and kept small.
WD.ship(M, CX, 760, WD.SHORE_Y - 520, math.radians(-104)); bpy.data.objects['ship'].scale = (.55, .55, .55)
# The one boita the film actually uses: 600 m off the new shore, so the camera reaches her in a
# short run instead of a 4.1 km drag, and the dune's palm band stands between her and the deula.
_pre = set(bpy.data.objects.keys()); WD.ship(M, CX, -71, WD.SHORE_Y - 600, math.radians(-14))
for _n in sorted(set(bpy.data.objects.keys()) - _pre):
    _o = bpy.data.objects[_n]; _o.name = 'shipfar_' + _n; _o.scale = (1.05, 1.05, 1.05)   # the boita whose deck line 4 looks from, 600 m off the shore   # a smaller boita, beside the temple, never in front of it

# ———————— the opening: a house on the sand, and the cyclone that takes it ————————
SHORE = SH.build(M, CX)

# ———————— the inner terrace (the site): a low stone platform on the sand ————————
# It used to exist from frame 0, which made nonsense of "build on a high stone platform" — and of a
# house washed off bare sand right next to a finished stone terrace. Now it rises out of the sand on
# the line that calls for it (picture 6.2 → 7.3 s).
V, Fc = boxv(-38, -45, -1, 92, 45, TP.TER - .01); terr = mesh_obj('terrace', V, Fc, M['stone'], CT); bevel(terr, .08)
V, Fc = boxv(-38.6, -45.6, -1, 92.6, 45.6, .5); terrb = mesh_obj('terrace_base', V, Fc, M['laterite'], CT)
for _o in (terr, terrb):
    # Owner 2026-12-16: "where is that Uccha Patha Mancha? Where is even that? It did not feel
    # like there is a stage or anything like that." It rose 6.2-7.3 while the camera was still
    # arriving, and by the time the lens settled it was a finished pale block seen from above, which
    # reads as a crate. It now finishes at 7.20, and anim.py puts the lens at z 2.8 at its foot from
    # 7.10 - below the 3 m top edge, so the lift is against the sky and the thing reads as a stage.
    _o.location.z = -5.6; _o.keyframe_insert('location', frame=F(6.5))
    _o.location.z = 0; _o.keyframe_insert('location', frame=F(7.2))
    hide(_o, 6.5)
# paving of the outer compound — laid with the outer wall, not at dawn
V, Fc = boxv(-75, -98, -.3, 128, 98, .02); pav = mesh_obj('outer_paving', V, Fc, M['steps'], CT); hide(pav, 57.0)

BUILD = []    # (object, arrival time)
BUILD += SHORE
v_out, v_top, v_wt = TP.vimana(M, CT, 0, 0, 11.5, TP.TER, 6.28, 7.2, 17.4, t_small=8.0, t_rise0=11.9, t_rise1=17.4)
# Owner 2026-12-09: 'ହେଲେ ଛୋଟ ଦ୍ୱାରରେ ଭକ୍ତଙ୍କ ଭିଡ଼ ଜମିଗଲା' - and there was no door anywhere on the
# deula for them to crowd at. A single small opening on the east face, cut in while the bada is
# still low: two dressed jambs, a lintel, a sill, and a dark recess behind them. It is deliberately
# SMALL against an 11.5 m face - that smallness is the whole reason the Jagamohana gets built.
M['doordark'] = mat_basic('doordark', (.035, .030, .028), 1.0)
_DW, _DH, _DJ = 1.05, 3.30, .46          # half-width of the opening, its height, the jamb width
_DX = 14.30                              # the east face of the bada, MEASURED off the built courses
# Owner 2026-12-10, the real reason the door was never visible: it was built at TP.TER (3.0),
# but the deula stands on a plinth - v_pitha0..4 is a solid platform +-16 m wide rising from
# z 3.00 to z 5.39 - so the opening was buried 2.4 m INSIDE the plinth and only its top 0.9 m
# ever showed. The devotees were sunk in the same stone, which is why only their heads read.
# The door stands on the plinth top, where a door reached by the steps actually is.
# And _DX was 5.72, called 'the east face of the bada' - but the saptaratha pagas carry that
# face out to x 14.26, so the opening was also buried EIGHT AND A HALF METRES inside the wall.
# Both numbers are now measured off the built courses, not assumed.
_DZ = 5.39                               # the top of v_pitha4, the deula's plinth
_dparts = []
# 1.5 m deep, not 0.95: the courses behind the opening have faces at x 13.25-13.46 and a shallower
# recess left one of them lit inside the doorway, reading as a white band across the dark.
# ...and its FRONT face must stand proud of the furthest-east course: v_bada6_6 reaches x 14.262,
# 12 mm in front of a recess ending at 14.25, so that one course stayed lit across the opening.
_dparts.append(('vdoor_recess', boxv(_DX - 1.5, -_DW, _DZ, _DX + .06, _DW, _DZ + _DH), M['doordark']))
for _sg in (1, -1):
    _dparts.append((f'vdoor_jamb{_sg}', boxv(_DX - .18, _sg * _DW, _DZ, _DX + .16, _sg * (_DW + _DJ), _DZ + _DH + .26), M['stone']))
_dparts.append(('vdoor_lintel', boxv(_DX - .22, -(_DW + _DJ), _DZ + _DH, _DX + .20, _DW + _DJ, _DZ + _DH + .34), M['stone']))
_dparts.append(('vdoor_sill',   boxv(_DX - .30, -(_DW + _DJ), _DZ - .16, _DX + .34, _DW + _DJ, _DZ + .02), M['stone']))
# Owner 2026-12-10: "where the fuck is the door?... when some people are there, so door should be
# there, right? And the door should be from the bottom of the temple... it should not be somewhere
# on the middle. And why the fuck is this seat so big?"
# Measured on the built blend: the terrace the crowd stands on tops out at z 3.00; the plinth
# v_pitha0..4 is SOLID from 3.00 to 5.39 and projects east to x 17.01; the door sill is at 5.39 at
# x 14.3. So the opening sat 2.39 m above the crowd AND 2.7 m back behind the plinth edge, with no
# way up to it at all. The "seat" is that plinth, and it was the whole foreground.
# The sill stays at platform level - a deula's door is never cut through its pitha, and at Puri you
# climb the Baisi Pahacha to reach the temple floor - so what gets built is the thing that was
# missing: the flight from the ground to the threshold, which is what makes the door read as a
# door people walk into instead of a hole in a wall.
_SW, _SR, _SG, _SX0 = 2.05, 2.39 / 9, .36, 15.90
_SXF = _SX0 + 9 * _SG                                   # the bottom tread's nose, out on the terrace
for _k in range(9):
    _zt = TP.TER + (_k + 1) * _SR
    _dparts.append((f'vdoor_step{_k}', boxv(_SX0, -_SW, TP.TER - .02, _SXF - _k * _SG, _SW, _zt), M['steps']))
for _sg in (1, -1):                                     # cheek walls, lower six steps only: any
    for _k in range(6):                                 # higher and they cut the sightline to the sill
        _zt = TP.TER + (_k + 1) * _SR + .42
        _y0, _y1 = sorted((_sg * _SW, _sg * (_SW + .40)))
        _dparts.append((f'vdoor_cheek{_sg}_{_k}', boxv(_SX0, _y0, TP.TER - .02, _SXF - _k * _SG, _y1, _zt), M['stone']))
for _i, (_nm, _vf, _mt) in enumerate(_dparts):
    _V, _Fc = _vf
    _ob = mesh_obj(_nm, _V, _Fc, _mt, CT); bevel(_ob, .025)
    BUILD.append((_ob, 8.42 + _i * .07))
BUILD += v_out   # MUST stay on its own line: in v6 this sat after a '#' and the whole tower stood from frame 0
# t0 is 6.28, not 6.15: blocks inside a course are staggered by (j - strips/2)*.055, so the
# EARLIEST block of the first course lands at 6.28-.19 = 6.09 - the very first frame of its own
# line, and clear of the spray veil that ends at 6.02. At 6.15 four blocks landed under white.
# Picture clock (VO/1.083886). L3 'build on the high stone platform' 6.09-8.09: the pitha is already
# there, the bada stacks 6.15-7.2, the short gandi to 7.75, the crown lands 8.0 - a COMPLETE small
# deula before L4 'the small deula cannot be seen from the far sea' (8.48-11.43). L5 'raise the deula'
# (11.85-13.81) starts the insertion at 11.9, and L6 'each course stepped inward, pinned with iron'
# (14.25-17.53) carries it to full height at 17.4, in time to be named at 18.04.
# "otherwise it collapses": a translucent straight-walled extension appears on the narrowing tower, cracks and slides off
M['ghostred'] = bpy.data.materials.new('ghostred'); M['ghostred'].use_nodes = True
_gb = M['ghostred'].node_tree.nodes['Principled BSDF']; _gb.inputs['Base Color'].default_value = (.85, .55, .45, 1); _gb.inputs['Alpha'].default_value = .38; _gb.inputs['Roughness'].default_value = .6
GHOST = []; rg = random.Random(13)
for k in range(6):
    za = TP.TER + 44.6 + k * .55
    for j, (x0, x1) in enumerate(((-11.5, -3.9), (-3.8, 3.8), (3.9, 11.5))):
        V, Fc = boxv(x0, -11.5, za, x1, 11.5, za + .53); ob = mesh_obj(f'ghost{k}_{j}', V, Fc, M['ghostred'], CX); bevel(ob, .04)
        t_in = 12.5 + k * .07; t_fall = 13.0 + k * .04 + j * .05
        ob.location = (0, 0, 1.5); ob.keyframe_insert('location', frame=F(t_in - .25)); ob.location = (0, 0, 0); ob.keyframe_insert('location', frame=F(t_in)); ob.keyframe_insert('location', frame=F(t_fall))
        ob.keyframe_insert('rotation_euler', frame=F(t_fall))
        dx = (j - 1) * rg.uniform(4, 7) + rg.uniform(-1, 1); dy = rg.uniform(-5, 5)
        ob.location = (dx, dy, -14 - k); ob.rotation_euler = (rg.uniform(-.7, .7), rg.uniform(-.9, .9), rg.uniform(-.3, .3)); ob.keyframe_insert('location', frame=F(t_fall + .85)); ob.keyframe_insert('rotation_euler', frame=F(t_fall + .85))
        for fc in fcurves(ob.animation_data.action):
            for kp in fc.keyframe_points:
                if int(round(kp.co[0])) == F(t_fall): kp.interpolation = 'QUAD'; kp.easing = 'EASE_IN'
        hide(ob, 12.2, 14.35); GHOST.append((ob.name, t_fall))
# Owner: "the nilachakra did not even get a single second". It was on the spire from picture
# 14.25 s - fifty-five seconds before the line that names it - so by the time the voice said
# ଅଷ୍ଟଧାତୁର ନୀଳଚକ୍ର there was nothing left to show. It is now set in place on its own line
# (22: 69.51-74.65), after the twenty-two steps, with the camera already holding on it at 74.7.
# Measured: 'ଚୂଡ଼ାରେ' is at picture 72.18, 'ନୀଳଚକ୍ର' at 73.65 and 'ବସାନ୍ତୁ' at 74.23. The wheel used
# to appear at 72.95, a full second before its own name; it is now set on the summit at 73.45,
# so it arrives between the word and the instruction to install it.
ch, st, pole, z_pole = TP.nilachakra(M, CT, 0, 0, v_top); BUILD += [(st, 17.50), (pole, 17.58), (ch, 73.45)]
# ...but the staff and the pole go up WITH the tower, not at 72.6. Measured on f470
# (picture 19.58 s): flag_big and flag_small were in frame and flag_pole, chakra_staff and
# nilachakra were not, so for fifty-seven seconds the dhwaja hung in clear sky attached to
# nothing. That floating cloth is what the owner read as "too much gap". Only the WHEEL waits
# for its own line. The old 15.45 was a VO second copied straight into a picture-second field:
# the vimana does not top out until t_rise1 = 17.4, so the dhwaja used to go up two seconds
# before the khapuri it hangs over existed. Staff 17.50, pole 17.58, flags 17.80/17.95.
BUILD += [(TP.flag(M, CT, 'flag_big', .08, 0, z_pole + 7.2, 7.5, 2.8, 'flagcloth'), 17.80), (TP.flag(M, CT, 'flag_small', .08, 0, z_pole + 4.25, 5.2, 1.7, 'flag2'), 17.95)]
# Measured on the recording: line 10 is 'ତେଣୁ ଆଗରେ ଥାକ ଥାକ ଛାତର ହଲ୍ ଯୋଡ଼ନ୍ତୁ' - ତେଣୁ at picture 28.05,
# ଆଗରେ 28.56, ଥାକ ଥାକ ('tier upon tier') 29.09-29.50, ଛାତର 29.67, ହଲ୍ 29.93, ଯୋଡ଼ନ୍ତୁ 30.16. The hall
# starts on ଆଗରେ, which is 0.35 s after the door crowd has finished parting, and its tiers are still
# stacking while the words 'ଥାକ ଥାକ' are spoken.
j_out, j_top = TP.pidha_deul(M, CT, 'jaga', 27, 0, 10.5, 12, (5, 4, 3), 1.05, TP.TER, 28.45, 30.45); BUILD += j_out
# Owner 2026-12-09: 'ଯୋଡ଼ନ୍ତୁ' is spoken at picture 32.62 and both halls used to start going up a
# full 2.5 s later, so the word landed on finished buildings. They rise together, from the word.
# Owner 2026-12-16: "when it is said ସେଇ ଧାଡ଼ିରେ ଆଉ ଦୁଇଟି ଯୋଡ଼ନ୍ତୁ ନାଟ ମଣ୍ଡପ ଆଉ ଭୋଗ ମଣ୍ଡପ, at
# that time it should have built, these two structures should have been built and shown them
# along with the names." They were rising 32.70-35.40, i.e. during line 12 (the dance line) and
# finished BEFORE line 13 - the line that names them - had begun. Line 13 is VO 37.95-42.35 =
# picture 35.01-39.07, and the two names land at picture 37.14 and 38.16. Each hall now tops
# out as its own name is spoken.
n_out, n_top = TP.natamandapa(M, CT, 51.5, 0, 9.5, 9.0, 11, TP.TER, 35.20, 37.10); BUILD += n_out   # see the LABELS note in finish.py: line 13 names them
b_out, b_top = TP.pidha_deul(M, CT, 'bhoga', 71, 0, 7.6, 8, (4, 3, 2), .95, TP.TER, 36.20, 38.10); BUILD += b_out
# subsidiary shrines on the terrace
rnd = random.Random(4)
SPOTS = [(-26, -30, 2.2, 'rekha'), (-26, 30, 2.2, 'rekha'), (-12, -34, 1.6, 'pidha'), (-12, 34, 1.6, 'pidha'), (8, -34, 2.6, 'rekha'), (8, 34, 2.0, 'rekha'), (40, -36, 1.8, 'pidha'), (40, 36, 1.8, 'pidha'),
         (62, -34, 2.2, 'rekha'), (62, 34, 2.4, 'rekha'), (84, -36, 1.6, 'pidha'), (84, 36, 1.6, 'pidha'), (-30, -14, 1.4, 'pidha'), (-30, 14, 1.4, 'pidha'), (24, -36, 1.5, 'pidha'), (24, 36, 1.5, 'pidha')]
for i, (x, y, s_, k) in enumerate(SPOTS):
    BUILD.append((TP.shrine(M, CT, f'shrine{i}', x, y, s_, TP.TER, k), 30.6 + i * .32))
# Rosaghara (the kitchen) in the outer compound, south-east
ros = []
for k in range(10):
    za = k * .6; segs = [boxv(62, -88, za, 112, -87.2, za + .59), boxv(62, -62.8, za, 82, -62, za + .59), boxv(86, -62.8, za, 112, -62, za + .59), boxv(62, -88, za, 62.8, -62, za + .59), boxv(111.2, -88, za, 112, -62, za + .59)]
    if za >= 3.0: segs.append(boxv(82, -62.8, za, 86, -62, za + .59))     # lintel above the door
    V, Fc = merge(segs); ob = mesh_obj(f'ros_wall{k}', V, Fc, M['laterite'], CT); bevel(ob, .03); ros.append((ob, 42.75 + k * .11))   # course by course, inside line 15 (42.47-45.25)
hole = (82, -82, 87, -77)
roof = [boxv(61.6, -88.4, 6, 112.4, hole[1], 6.5), boxv(61.6, hole[3], 6, 112.4, -61.6, 6.5), boxv(61.6, hole[1], 6, hole[0], hole[3], 6.5), boxv(hole[2], hole[1], 6, 112.4, hole[3], 6.5)]
roof += [boxv(hole[0] - .5, hole[1] - .5, 6.5, hole[2] + .5, hole[1], 8.0), boxv(hole[0] - .5, hole[3], 6.5, hole[2] + .5, hole[3] + .5, 8.0), boxv(hole[0] - .5, hole[1], 6.5, hole[0], hole[3], 8.0), boxv(hole[2], hole[1], 6.5, hole[2] + .5, hole[3], 8.0)]
roof += [boxv(66 + i * 9, -80, 6.5, 69 + i * 9, -77, 7.6) for i in (0, 1, 3, 4)]
V, Fc = merge(roof); ob = mesh_obj('ros_roof', V, Fc, M['laterite'], CT); bevel(ob, .04); ros.append((ob, 44.30))   # the roof goes on last, still inside the line
k_out, fires = KT.build(M, CT); BUILD += k_out
# This floor was built with a bare mesh_obj() and never added to ros or BUILD, so it had no
# appear time and the kitchen's floor lay on the ground from frame 0 - the same dead-object bug
# as the tower. Owner: "ତେଣୁ ୨୪୦ ଚୁଲିର ରୋଷଘର ତୋଳନ୍ତୁ - at that time the ରୋଷଘର should get built."
V, Fc = boxv(62.8, -87.2, -.05, 111.2, -62.8, .05)
ros.append((mesh_obj('ros_floor', V, Fc, M['chulha'], CT), 42.60))
BUILD += ros
# walls: Kurmabedha (inner) and Meghanada pacheri (outer), with their gates
BUILD += TP.wall_ring(M, CT, 'kurma', -38, -45, 92, 45, TP.TER, 5.0, 1.6, 55.25, 57.40, gates=[('E', 0, 6), ('W', 0, 5), ('N', 25, 5), ('S', 25, 5)], mat='laterite')
BUILD += TP.wall_ring(M, CT, 'megha', -75, -98, 128, 98, 0, 6.0, 2.4, 57.0, 59.6, gates=[('E', 0, 8), ('W', 0, 6), ('N', 20, 6), ('S', 20, 6)], mat='laterite', merlons=True)   # Meghanada pacheri: 6.1 m
# Owner: line 22 is ସିଂହଦ୍ୱାର ଆଉ ବାଇଶି ପାହାଚ - the lion gate is placed THERE, not quietly with
# the outer wall eleven seconds earlier. The wall is built with its opening and the gate fills it.
# Measured: 'ସିଂହଦ୍ୱାର' is spoken at picture 69.54-70.55 and 'ଆଉ ବାଇଶି ପାହାଚ ଯୋଡ଼ନ୍ତୁ' at 70.71-71.92.
# The gate rises across its own word and the flight tops out on the last syllable of the next, so
# the camera can hold the finished steps for the two tenths before it tilts up the gandi.
BUILD += TP.gate_tower(M, CT, 'singhadwara', 128, 0, 8, True, 0, 69.45, 70.60, 'sandstone')
for nm, (x, y, ax) in (('gateW', (-75, 0, True)), ('gateN', (20, 98, False)), ('gateS', (20, -98, False))): BUILD += TP.gate_tower(M, CT, nm, x, y, 6, ax, 0, 58.8, 59.9, 'laterite')
BUILD += TP.gate_tower(M, CT, 'innerE', 92, 0, 6, True, TP.TER, 56.4, 57.4, 'laterite')
BUILD += TP.steps22(M, CT, 92 + 3.5, 92 + 3.5 + 13.2, 0, 8, TP.TER, 70.75, 71.85)
M['diya'] = mat_basic('diya', (1, .6, .25), 1.0); _bd = M['diya'].node_tree.nodes['Principled BSDF']; _bd.inputs['Emission Color'].default_value = (1, .62, .28, 1); _bd.inputs['Emission Strength'].default_value = 8
for _i in range(0, 22, 3):
    for _s in (1, -1):
        _x = 95.5 + (_i + .5) * 13.2 / 22; _z = TP.TER - (_i + 1) * TP.TER / 22 + .05
        V, Fc = boxv(_x - .12, _s * 4.25 - .12, _z, _x + .12, _s * 4.25 + .12, _z + .14); _d = mesh_obj(f'diya{_i}_{_s}', V, Fc, M['diya'], CT)
        _ld = bpy.data.lights.new(f'diyaL{_i}_{_s}', 'POINT'); _ld.energy = 140; _ld.color = (1, .7, .4); _ld.shadow_soft_size = .3
        _lo = bpy.data.objects.new(f'diyaL{_i}_{_s}', _ld); CT.objects.link(_lo); _lo.location = (_x, _s * 3.7, _z + .55)

# ———————— people ————————
CP = coll('people')
# Owner 2026-12-09, reversing the 2026-12-06 'no close figures anywhere': the line IS about a crowd,
# so the crowd is back. Kept out at the door, never close to the lens, and they now hold through the
# whole of 'ଛୋଟ ଦ୍ୱାରରେ ଭକ୍ତଙ୍କ ଭିଡ଼ ଜମିଗଲା' (picture 25.0-27.7) and only part afterwards, so the
# Jagamohana rises into ground they have just cleared instead of ground they left before the line.
# Owner 2026-12-10: "where is the small door itself in the temple? Only people are crowded at the
# door, but where the fuck is the door?" The band started at x 15.8 and the door is at x 5.72, so
# they stood TEN METRES back from it - a crowd against a blank wall. They now press right up to
# the jambs (x 7.4, 1.7 m clear of the recess so nobody stands inside the opening).
# The plinth top is only a 1.5 m ledge (x 14.3..15.76), so the crowd stands on the TERRACE below
# it and looks up at the door - which is what a crowd at a raised temple door actually does.
# Owner 2026-12-10: with the lens backed off to x 34 the old band (x 17.2-23.4, 90 figures, a hole
# cut round x 24 for a camera that no longer stands there) left the foreground empty and the door
# only loosely attended, when the line is that the crowd JAMMED at it. The band now runs from the
# steps back toward the lens and carries 170, and the hole moves to where the camera actually is.
door = PP.scatter((17.2, -9.0, 29.0, 9.0), 170, 1, lambda x, y: TP.TER, minsep=.56)
door = [p for p in door if math.hypot(p[0] - 34.0, p[1]) > 4.5]   # room for the lens, no figure on it
# The ONLY place the door is not hidden behind the deula's own plinth and pagas is close and
# nearly head-on - which is inside this band. So the camera stands among the devotees, and they
# leave it room: no figure within 5 m of where it sits, or they are on the lens.
door = [p for p in door if math.hypot(p[0] - 14.0, p[1]) > 5.0]
# nobody standing inside the new flight, and a dozen standing ON it: the eye has to be able to
# read ground -> steps -> threshold, or the door is still a hole in a wall.
door = [p for p in door if not (p[0] < _SXF + .5 and abs(p[1]) < _SW + .85)]
for _k, _n in ((0, 3), (1, 3), (2, 2), (3, 2), (4, 1), (5, 1)):
    for _j in range(_n):
        _rr = random.Random(900 + _k * 10 + _j)
        _hw = 1.75 if _k < 3 else 1.30
        door.append((_rr.uniform(_SXF - (_k + 1) * _SG + .10, _SXF - _k * _SG - .10),
                     _rr.uniform(-_hw, _hw), TP.TER + (_k + 1) * _SR))
for _sg in (1, -1):
    _pts = [p for p in door if (p[1] >= 0) == (_sg > 0)]
    dc = PP.crowd(f'devotees_door{_sg}', _pts, FIG_NAM, CP, face=math.pi / 2, spread=.45, bob=.04); hide(dc, 23.9, 28.35)
    # Owner 2026-12-16: "before sliding the people from the doorway, you started creating the
    # building itself. That sliding does afterwards. So slide a bit more ... first slide the people
    # from the doorway, then only start building the Jagamohan structure." The slide ran 27.85-29.65
    # while the Jagamohana's first tier landed at 28.15, so for a second and a half the hall grew
    # straight through the crowd. The slide is pulled forward to end at 28.10, which is the instant
    # line 10 ('ତେଣୁ ଆଗରେ ...') begins, and the hall now starts 0.35 s later, on 'ଆଗରେ'.
    # He also asked that the crowd not read as a stagnant clump: it now drifts up to the threshold
    # through the whole shot before it parts, so the figures are moving every frame they are on.
    dc.keyframe_insert('location', frame=F(24.00)); dc.location.x += 1.15; dc.location.y += _sg * .5    # pressing up to the threshold
    dc.keyframe_insert('location', frame=F(26.90)); dc.location.y += _sg * 16.5; dc.location.x += 6.0; dc.keyframe_insert('location', frame=F(28.10))
spect = PP.scatter((140, 17, 480, 34), 1500, 2, minsep=.75) + PP.scatter((140, -34, 480, -17), 1500, 3, minsep=.75); sc_ = PP.crowd('spectators', spect, FIG_NAM, CP); hide(sc_, 60.0)
# ———————— nacha and bhoga at the Natamandapa: Odissi dancers on the terrace, servitors carrying pots of mahaprasad ————————
# Owner 2026-12-09: 'ନୃତ୍ୟ' is spoken at picture 28.05-30.54 and the dancers did not appear until
# 32.8 - four and a half seconds after the word. They are dancing on the open ground in front of the
# Jagamohana while the line is spoken, which is the point of it: there is nowhere for them to go yet.
# Owner 2026-12-16: "Why the fuck are there people and there are dancers when it is not even
# mentioned? Why are you showing them and then removing them?" He is right, and the 2026-12-09
# note above read the span table wrong. Picture 28.05-30.54 is line 10 - 'add a hall of tiered
# roofs in front' - not the dance line. The dance is line 12, VO 35.35-37.56 = picture
# 32.63-34.65, with the word itself at VO 35.65-36.00 = picture 32.89-33.21. They came on at
# 27.80, danced through the whole Jagamohana beat and left again. They now arrive at 31.35,
# while the lens is tight on the Jagamohana for its name and they are outside the frame, and
# they stay to 41.0 - the Natamandapa is built for them, so they do not vanish the moment it
# is finished.
PP.dancers(M, CP, [(46.0 + i * 1.6, -12.4 - (i % 2) * 1.5, TP.TER, (i % 3 - 1) * .45 + math.pi * .15) for i in range(8)], 31.35, 41.0)
# removed (owner 2026-12-06: no close figures anywhere) -- bh = [(60.5 + k * 1.15 + random.Random(k).uniform(-.2, .2), -14.0 - (k % 2) * .9, TP.TER) 
# removed (owner 2026-12-06: no close figures anywhere) -- bc = PP.crowd('bhoga_carriers', bh, FIG_BHOGA, CP, bob=.04, face=-math.pi / 2, spread=.12)
# removed with its crowd (owner 2026-12-06) -- bc.keyframe_insert('location', frame=F(33.0)); bc.location.x += 4.5; bc.keyframe
# ———————— thousands of devotees in the outer compound by the Rosaghara ————————
# owner 2026-12-05: fewer, and spaced, so they read as people and not a press of flesh
# removed (owner 2026-12-06: no close figures anywhere) -- ros_c = PP.scatter((58, -60, 126, -48), 150, 41, minsep=1.25) + PP.scatter((114, -95, 126,
# Owner 2026-12-09: 'ଲକ୍ଷେ ଲକ୍ଷେ ଭକ୍ତଙ୍କ ପେଟ ଭରିବ କେମିତି?' played over an empty compound. They are
# back, and they are there from picture 34.6 - while the line is spoken, not after it. Far side of
# the compound only, so they read as a crowd and never as faces: cheap, and correct for the line.
# Owner 2026-12-09, from the storyboard: "the people in front of Rosaghara - don't keep much,
# keep in such a manner that they seem like standing - just figures - no need to define them at
# all". These were the real base-mesh characters (people2), 1020 of them, and right at the lens
# they read as a writhing mass of half-dressed bodies instead of a queue of devotees. They are now
# the plain tube figures from people.py - a silhouette and nothing more - standing, not walking,
# and a quarter of the number. Nothing is close enough to the camera to need a face, so nothing
# has one.
FIG_PLAIN = PP.figure_collection(M, 'figs_plain', 'stand')
# Owner 2026-12-10, f984: with the lens finally pointed at them, 250 figures in a 12 m strip read
# as a village, not a festival, and the near half of the frame was empty dust. The band is deepened
# toward the camera (y -40 instead of -48) so the crowd reaches the foreground, and the count goes
# up by half - still the plain standing figures the owner asked for, still nothing near the lens.
ros_c = PP.scatter((58, -62, 126, -40), 300, 41, minsep=1.35) + PP.scatter((114, -95, 126, -62), 90, 43, minsep=1.35)
rc = PP.crowd('rosei_crowd', ros_c, FIG_PLAIN, CP, bob=.015); hide(rc, 34.6, 45.5)
# ———————— the raths, their ropes and the pullers; they roll east together ————————
CR = coll('raths'); RX = {'taladhwaja': 385, 'darpadalana': 300, 'nandighosa': 215}
# Owner 2026-12-16: "at 1 minute 9th second, you could have created the other Ratha ... It is very
# empty from 1 minute 7th second to 1 minute 9th second. The road, everything is very empty. You
# could have just started structuring or building something." Checked on f1485/f1510/f1530: the
# road reads full at picture 61.88, half empty at 62.92 and bare sand at 63.75, because all three
# chariots only began at 64.0-64.7. Measured on the recording, line 20 runs ତେଣୁ 63.28, ବର୍ଷକେ 63.76,
# ଥରେ 64.31, ମହାପ୍ରଭୁ 64.60, ନିଜେ 65.58, ନୂଆ 66.04, ରଥରେ 66.32. Each rath takes ~1.95 s to assemble,
# so they are started in turn down the road - nearest first - and the last one, the Taladhwaja at
# the far end, tops out on the word 'ରଥରେ'. The empty stretch is now the three of them going up.
RT_T = {'nandighosa': 62.70, 'darpadalana': 63.45, 'taladhwaja': 64.25}
for i, (nm, x, nw, Hh, ca, cb) in enumerate(RT.RATHS):
    par, parts, L_ = RT.rath(M, CR, nm, RX[nm], nw, Hh, ca, cb, RT_T[nm], {'taladhwaja': (.05, .045, .04), 'darpadalana': (.55, .08, .05), 'nandighosa': (.9, .88, .84)}[nm])
    for ob, t in parts: BUILD.append((ob, t))
    rp = RT.ropes(M, CR, nm, L_ / 2 + .2, 72)
    for r in rp: r.parent = par; hide(r, RT_T[nm] + 2.15)
    pull = PP.scatter((L_ / 2 + 4, -5.2, L_ / 2 + 72, 5.2), 640, 10 + i, minsep=.6)
    # spread was .15 - 8 degrees of facing variation made 640 men read as one stamped figure
    pc = PP.crowd(nm + '_pullers', pull, FIG_PULL, CP, bob=.06, face=-math.pi / 2, spread=.32, lean=-.25)
    pc.parent = par; hide(pc, 64.6)
    par.keyframe_insert('location', frame=F(65.6)); par.location.x += 14; par.keyframe_insert('location', frame=F(71.0))
# ———————— armies; the sevayat; the new flag ————————
P2.army(M, CX, PP, hide)
z_rel = lambda z: z - TP.TER
def east_x(z):
    zr = z - TP.TER; u = (zr - TP.H_BADA) / (TP.H_GANDI - TP.H_BADA); w = TP.gandi_w(zr, 11.5); return w * (1 + .17 * (1 - .45 * u)) + .42
wt = v_wt; T_ = TP.TER
# Owner 2026-12-16: "the Sebayata who is climbing to the top of the temple at around 1 minute 20
# to 22 second, why he is like flying on the air... until he has reached the Patitapavana near, it
# is looking good. No need to change after 1 minute 24 or 25 second. But before that, it feels
# clumsy." VO 80-85 is picture 73.8-78.4, so the stretch he means is the gandi, and there were two
# separate faults in it, both measured off the built mesh at a risen frame:
#
#   1. HE WAS NOT TOUCHING THE BUILDING. _silh() below takes the maximum radius over all vertices
#      in a z band, and on a square-plan gandi that maximum is the CORNER diagonal. He climbs the
#      face centre at y=0.3. Ray-cast along -x at y=0.3 against the v_* meshes, the stone is at
#      x 9.54 at z=46 and 6.97 at z=54, while the corner clamp put him at 12.96 and 9.48. He was
#      hanging 2.5 to 3.4 m clear of a flat wall. That alone is the whole look of flying.
#   2. HE WAS CLIMBING AT 5.3 m/s. The six gandi points stepped 1.6 m every 0.3 s while
#      sevayat_hero.climber cycles his reach every 0.45 s - about 2.4 m of rise per hand-over-hand,
#      four times a human arm. 0.45 m per 0.3 s is 1.5 m/s, a 0.68 m pull, which is a climb.
#
# The points from 77.8 on, and the camera keys from 77.6 on, are deliberately left exactly as they
# were: the owner says that part is good, and the amalaka clearances there were hand-measured.
path = [(74.9 + i * .3, east_x(T_ + 49.6 + i * .45), .3, T_ + 49.6 + i * .45, math.pi / 2) for i in range(6)]          # up the gandi, 1.5 m/s
path += [(77.2, wt * .78 + .45, .3, T_ + 52.0, math.pi / 2), (77.8, wt * .75 + .35, .3, T_ + 54.4, math.pi / 2),           # the beki
         (78.3, wt * 1.25 + .4, .3, T_ + 56.0, math.pi / 2), (78.7, wt * .52 + .35, .3, T_ + 58.0, math.pi / 2),          # over the amalaka, the khapuri
         (79.0, 1.6, .3, T_ + 60.5, math.pi / 2), (79.25, .2, -.5, z_pole - 2.2, 0.), (82.0, .2, -.5, z_pole - 2.2, 0.)]     # past the kalasha to the wheel
# The hand-written radii put him INSIDE the amalaka at 77.8 (it bulges to about 5.1 m there and he
# was at 4.66), so that shot was a wall of grey stone with no sevayat in it. Push every point of the
# climb outside the tower's real silhouette, measured off the built mesh rather than guessed.
_rad = {}
for _o in bpy.data.objects:
    if not _o.name.startswith('v_') or _o.name.startswith('v_clamp') or _o.type != 'MESH': continue
    _mw = _o.matrix_world
    for _v in _o.data.vertices:
        _p = _mw @ _v.co; _k = int(_p.z * 2)
        _r = math.hypot(_p.x, _p.y)
        if _r > _rad.get(_k, 0): _rad[_k] = _r
def _silh(z, band=2):
    _c = [_rad[k] for k in range(int(z * 2) - band, int(z * 2) + band + 1) if k in _rad]
    return max(_c) if _c else 0.
def _face(y, z, x_from=40.0):
    """the real surface under his hands: a ray at HIS y, not the corner diagonal _silh() returns."""
    from mathutils import Vector
    best = None
    for _o2 in bpy.data.objects:
        if not _o2.name.startswith('v_') or _o2.name.startswith('v_clamp') or _o2.type != 'MESH': continue
        mi = _o2.matrix_world.inverted()
        ok, loc, _n, _i = _o2.ray_cast(mi @ Vector((x_from, y, z)), mi.to_3x3() @ Vector((-1., 0., 0.)))
        if ok:
            wx = (_o2.matrix_world @ loc).x
            if best is None or wx > best: best = wx
    return best
# The ray has to be cast on a RISEN frame: at frame 1 the beki, amalaka and khapuri are still
# stacked at z 30-40 where the small deula left them, so anything measured there describes a tower
# that no longer exists by the time he climbs it. (_silh's _rad table above is still the frame-1
# read, and is deliberately left that way - the beki and amalaka clearances were hand-tuned against
# it and the owner says that part of the climb looks good. Only the gandi changes here.)
_fr0 = bpy.context.scene.frame_current
bpy.context.scene.frame_set(F(79.0)); bpy.context.view_layer.update()
_clamped = []
for t, x, y, z, rz in path:
    if t < 77.6:                       # the gandi: sit him on the measured face, 0.34 m of body clearance
        fx = _face(y, z)
        x = (fx + .34) if fx is not None else x
    elif t < 79.2:                     # the beki and above: the hand-measured clearances he approved
        x = max(x, _silh(z) + .46)
    _clamped.append((t, x, y, z, rz))
path = _clamped
bpy.context.scene.frame_set(_fr0); bpy.context.view_layer.update()
print('sevayat climb: ' + ' '.join('%.1f/z%.1f/x%.2f' % (t, z, x) for t, x, y, z, rz in path[:9]))

# he was a black silhouette against the sky. A small warm lamp rides with him for this shot only.
_sl = bpy.data.lights.new('sevayat_key', 'AREA'); _sl.shape = 'DISK'; _sl.size = 2.6
_sl.energy = 2600; _sl.color = (1.0, .86, .68)
_slo = bpy.data.objects.new('sevayat_key', _sl); CX.objects.link(_slo)
for _t, _x, _y, _z, _rz in path:
    _n = math.hypot(_x, _y) or 1.
    _slo.location = (_x + 4.2 * _x / _n, _y + 4.2 * _y / _n - 3.0, _z + 2.6)
    _slo.rotation_euler = (math.radians(58), 0, math.atan2(_y, _x) - math.pi / 2)
    _slo.keyframe_insert('location', frame=F(_t)); _slo.keyframe_insert('rotation_euler', frame=F(_t))
hide(_slo, 74.6, 80.6)
# hide=hide is NOT optional: climber() only keys visibility when it is given a hide function
# ("if hide: hide(o, t0 - .1)"), and without it the sevayat stood in the scene for the whole film -
# measured on screen at 8.09 s, 87 m from the lens, floating where the spire would not exist for
# another ten seconds. He belongs to his own line and nowhere else.
import sevayat_hero as SV; SV.climber(M, CX, path, 74.9, 82.0, 79.3, hide=hide)   # owner's call 2026-12-05 (reversed): the real MPFB sevayat from the skill run, not the tube figure
fb = bpy.data.objects['flag_big']   # the old flag comes down the pole into his hands...
fb.keyframe_insert('location', frame=F(79.35)); fb.location.z = -6.6; fb.keyframe_insert('location', frame=F(79.95)); fb.hide_render = True; fb.keyframe_insert('hide_render', frame=F(80.0))
fb.location.z = 0   # restore the resting height: the BUILD loop reads ob.location as each part's home, and would otherwise park the flag 9.1 down inside the Nilachakra for the whole film
nf = TP.flag(M, CT, 'flag_new', .08, 0, z_pole + 7.2, 7.5, 2.8, 'flagcloth'); nf.location.z = -6.6; nf.keyframe_insert('location', frame=F(80.0)); nf.location.z = 0; nf.keyframe_insert('location', frame=F(80.9)); hide(nf, 80.0)   # ...and the new one rises
# ———————— the site at dawn: dressed stones waiting on the sand ————————
rnd2 = random.Random(8)
for k in range(34):
    cx_, cy_ = ((26, -57) if k < 20 else (-22, -53)); x = cx_ + rnd2.uniform(-6, 6); y = cy_ + rnd2.uniform(-3.5, 3.5); z = (k % 3) * .62
    V, Fc = boxv(-.75, -.45, 0, .75, .45, .6); ob = mesh_obj(f'pile{k}', [(a + x, b + y, c + z) for a, b, c in V], Fc, M['stone'], CX); bevel(ob, .04); ob.rotation_euler = (0, 0, rnd2.uniform(-.15, .15)); hide(ob, -1, 24.5)
# ———————— the hook: teams haul dressed stones on wooden sledges up from the beach; masons wait at the site ————————
TEAMS = [(22, -192), (37, -184), (52, -177), (8, -186)]   # on the camera's path over the beach: the hook
for i, (x, y) in enumerate(TEAMS):
    tm = bpy.data.objects.new(f'team{i}', None); CP.objects.link(tm)
    V, Fc = boxv(-.75, -1.3, 0, .75, 1.3, .28); sl = mesh_obj(f'sledge{i}', V, Fc, M['wood'], CP); bevel(sl, .03); sl.parent = tm
    V, Fc = boxv(-.7, -.95, .28, .7, .95, 1.12); bk = mesh_obj(f'haulstone{i}', V, Fc, M['stone'], CP); bevel(bk, .05); bk.parent = tm
    for rx in (-.45, .45):
        rings = []
        for k in range(30):
            u = k / 29; yy = 1.3 + u * 12.5; zz = .25 + .6 * u + .05 * math.sin(u * 3.14)
            rings.append([(rx + .03 * math.cos(2 * math.pi * j / 6), yy, zz + .03 * math.sin(2 * math.pi * j / 6)) for j in range(6)])
        V, Fc = loft(rings); rp = mesh_obj(f'haulrope{i}{rx}', V, Fc, M['rope'], CP, True); rp.parent = tm
    men = [(sx * .62 + random.Random(i * 50 + k).uniform(-.08, .08), 3.2 + k * 1.15, 0) for k in range(9) for sx in (-1, 1)]
# removed (owner 2026-12-06: no close figures anywhere) -- cw = PP.crowd(f'haulers{i}', men, FIG_PULL, CP, bob=.035, face=0., spread=.12, lean=-.30);
    tm.location = (x, y, 0); tm.keyframe_insert('location', frame=F(0)); tm.location = (x, y + 9.0, 0); tm.keyframe_insert('location', frame=F(21.0))
    for fc in fcurves(tm.animation_data.action):
        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
    for o in [tm] + list(tm.children): hide(o, 6.3, 21.0)   # the beach belongs to the house until the surge has gone
def _clear(x, y): return not ((20 < x < 32.8 and -61 < y < -53) or (-28.8 < x < -15.2 and -57 < y < -49))
# removed (owner 2026-12-06: no close figures anywhere) -- mas = [p for p in PP.scatter((17, -64, 36, -49), 34, 31, minsep=1.1) + PP.scatter((-31, -6
# removed (owner 2026-12-06: no close figures anywhere) -- mc = PP.crowd('masons', mas, FIG_WALK, CP, bob=.02); hide(mc, -1, 21.0)   # only by the st
_ga = _gb.inputs['Alpha']
for _t, _v in ((12.2, 0), (12.7, .38), (13.6, .38), (14.3, 0)): _ga.default_value = _v; _ga.keyframe_insert('default_value', frame=F(_t))
# the ship rolls gently
# Owner 2026-12-10: "why there are two boats? Keep only one boat." The decorative boita is BUILT
# 800 m east, off every sight line - but the roll below keyframes her LOCATION, which drags her
# back to x -56..-39: 20 m off the camera axis and 80 m beyond the hero boita, so she sat in
# frame through the whole sighting. framecheck f526/545/575/590 had her hull and sails in every
# one. She carries the early sea and nothing after it, so she leaves at 19.0 s.
# Owner 2026-12-10: "keep only one boat... when you are keeping two boats it's a bit confusing
# and cluttered". Hiding her from 19.0 s only was half the fix - the 10.8 s deck shot has both
# hulls in it too. She is out of the whole film; shipfar is the one boita.
for _o in list(bpy.data.objects):
    if _o.name == 'ship' or (_o.name.startswith('ship_') and not _o.name.startswith('shipfar')):
        _o.hide_render = True
shp = bpy.data.objects['ship']
for k in range(0, 85):
    shp.rotation_euler = (math.radians(1.6 * math.sin(k * 1.3)), math.radians(.8 * math.sin(k * .9)), math.radians(-60)); shp.location.z = -.7 + .15 * math.sin(k * 1.1); shp.location.x = -56 + k * .2
    shp.keyframe_insert('rotation_euler', frame=F(k)); shp.keyframe_insert('location', frame=F(k))
if STATIC:
    pass
else:
    for ob, t in BUILD:
        d_ = .32 if ob.name.startswith(('v_', 'jaga', 'bhoga', 'nata')) else .45
        if ob.name.count('_') >= 2 and ob.name.startswith('v_') or ob.name.startswith(('wheel', 'step', 'ros_wall', 'kurma', 'megha', 'singhadwara', 'gateW', 'gateN', 'gateS', 'innerE', 'hut_')) or ob.parent is not None:
            # hut props drop only half a metre: at 1.4 m the fisherman's water pot hung clear
            # over its own thatch for a third of a second in the opening shot.
            appear(ob, t, d_, 2.0 if ob.name.startswith('v_') else (.5 if ob.name.startswith('hut_') else 1.4))
        else:
            # Owner 2026-12-09: every one of these slid in from 3.5-6.5 m out to the SIDE. On the
            # tower that put dozens of blocks hanging in the air around a structure that is not
            # built yet - "marbles falling apart from the temple". A dressed stone is SET DOWN by
            # masons: it comes straight down the last half metre onto the course below, and nothing
            # ever floats out sideways from the wall. Only scenery away from the temple still
            # drifts in, and only from close.
            rr = random.Random(ob.name)
            loc = ob.location.copy()
            # 'vdoor' is spelled out because startswith('v_') does not catch it: the new small
            # door's jambs, lintel and sill were sliding in sideways onto the finished tower.
            if ob.name.startswith(('v_', 'vdoor', 'jaga', 'nata', 'bhoga', 'ros_', 'chulha', 'handi')):
                off = (0.0, 0.0, rr.uniform(.42, .68))          # straight down onto its bed
                t_in = t - d_ * 1.05
            else:
                ax = rr.random() < .5; sgn = 1 if rr.random() < .5 else -1; mag = rr.uniform(1.1, 2.1)
                off = (sgn * mag if ax else 0, 0 if ax else sgn * mag, rr.uniform(.5, 1.1))
                t_in = t - d_ * 1.3
            ob.location = (loc.x + off[0], loc.y + off[1], loc.z + off[2]); ob.keyframe_insert('location', frame=F(t_in) - 1)
            ob.location = loc; ob.keyframe_insert('location', frame=F(t)); hide(ob, t_in)
        # a stone glows warm gold while it is laid, then settles to its own colour
        # the owner's note: the walls were reading "light and fancy". The gold lay-glow is what did
        # it, so the mud house and the two compound walls are laid plainly; only the temple stones glow.
        if ob.name.startswith(('hut_', 'kurma', 'megha', 'v_clamp', 'devotees', 'spectators', 'rosei', 'bhoga_carriers', 'masons', 'haulers', 'figs_', 'figures')) or '_pullers' in ob.name: continue   # people are not laid stones; a glowing crowd looks absurd
        ob.color = (0, 1, 1, 1); ob.keyframe_insert('color', frame=F(t - d_) - 1); ob.keyframe_insert('color', frame=F(t))
        ob.color = (1, 1, 1, 1); ob.keyframe_insert('color', frame=F(t + .75))
SH.destroy(SHORE)     # the thatch lifts, the courses go inland with the water, the plinth is buried

# (the over-tall tower cracking and shedding masonry at 13.0 s was an element of the PREVIOUS
# script. Owner, 2026-12-05: it has no line to belong to and it is gone.)

# ———————— label masks: pass index per named part ————————
# Owner 2026-12-16: "the writing should be on the outer wall, not the interior wall, because the
# interior wall is Kurmaveda". The Singhadwara shared index 6 with the Meghanada Pacheri, so the
# outer-wall mask included the gate tower and the gate could not be named on its own. It gets
# index 12; 6 is now the outer wall and its lesser gateways alone.
IDX = [(('v_',), 1), (('jaga',), 2), (('nata',), 3), (('bhoga',), 4), (('ros_', 'chulha', 'handi'), 5), (('megha', 'gateW', 'gateN', 'gateS'), 6), (('kurma', 'innerE'), 7), (('singhadwara',), 12), (('nilachakra', 'chakra_staff'), 8), (('flag_pole', 'flag_big', 'flag_small', 'flag_new'), 11), (('nandighosa_',), 9), (('step',), 10)]
for ob in bpy.data.objects:
    for pre, k_ in IDX:
        if ob.name.startswith(pre) and 'rope' not in ob.name: ob.pass_index = k_
# ———————— render settings ————————
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'
cy.samples = 12; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02; cy.use_denoising = True; cy.denoising_prefilter = 'FAST'; cy.denoising_quality = 'BALANCED'
cy.max_bounces = 4; cy.diffuse_bounces = 2; cy.glossy_bounces = 1; cy.transmission_bounces = 2; cy.transparent_max_bounces = 4; cy.caustics_reflective = False; cy.caustics_refractive = False
cy.use_auto_tile = False; sc.render.use_persistent_data = True
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920   # native delivery size; v3 rendered 720p and upscaled, which cost real detail
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Punchy'
except Exception: pass
sc.view_settings.exposure = .35; sc.view_settings.keyframe_insert('exposure', frame=0); sc.view_settings.exposure = -.6; sc.view_settings.keyframe_insert('exposure', frame=F(7))
# under the cyclone the frame is lifted so it reads as weather and not as a black screen, and two
# lightning strikes go through as short exposure spikes (cheaper and sharper than any light rig)
for _t, _x in ((3.35, .32), (4.20, .62), (4.33, 1.38), (4.44, .62),
               (5.08, .60), (5.17, 1.48), (5.28, .60), (5.95, .34), (7.0, -.6)):
    sc.view_settings.exposure = _x; sc.view_settings.keyframe_insert('exposure', frame=F(_t))
sc.view_settings.exposure = -.25
# aerial perspective: depth haze over the geometry (not the sky), in the compositor
vl = sc.view_layers[0]; vl.use_pass_mist = True; vl.use_pass_z = True
ms = sc.world.mist_settings; ms.start = 80; ms.depth = 3200; ms.falloff = 'QUADRATIC'
ng = bpy.data.node_groups.new('comp', 'CompositorNodeTree'); sc.compositing_node_group = ng
ng.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor')
rl = ng.nodes.new('CompositorNodeRLayers'); gout = ng.nodes.new('NodeGroupOutput')
mixh = ng.nodes.new('ShaderNodeMix'); mixh.data_type = 'RGBA'; mixh.inputs['B'].default_value = (.80, .76, .70, 1)
k1 = ng.nodes.new('ShaderNodeMath'); k1.operation = 'MULTIPLY'; k1.inputs[1].default_value = .26
geo_ = ng.nodes.new('ShaderNodeMath'); geo_.operation = 'LESS_THAN'; geo_.inputs[1].default_value = 30000
k2 = ng.nodes.new('ShaderNodeMath'); k2.operation = 'MULTIPLY'
ng.links.new(rl.outputs['Mist'], k1.inputs[0]); ng.links.new(rl.outputs['Depth'], geo_.inputs[0]); ng.links.new(k1.outputs[0], k2.inputs[0]); ng.links.new(geo_.outputs[0], k2.inputs[1])
ng.links.new(k2.outputs[0], mixh.inputs['Factor']); ng.links.new(rl.outputs['Image'], mixh.inputs['A'])
gl = ng.nodes.new('CompositorNodeGlare')    # a soft bloom on the brightest highlights (gold, sun on white plaster)
try:
    gl.inputs['Type'].default_value = 'Bloom'
except Exception: pass
gl.inputs['Threshold'].default_value = 1.0; gl.inputs['Strength'].default_value = .35
ng.links.new(mixh.outputs['Result'], gl.inputs['Image']); ng.links.new(gl.outputs[0], gout.inputs[0])
vl.use_pass_object_index = True
dv_ = ng.nodes.new('ShaderNodeMath'); dv_.operation = 'DIVIDE'; dv_.inputs[1].default_value = 255; ng.links.new(rl.outputs['Object Index'], dv_.inputs[0])
fo = ng.nodes.new('CompositorNodeOutputFile'); fo.name = 'idxout'; fo.directory = '//idx/'; fo.file_name = 'm'
fo.format.media_type = 'IMAGE'; fo.format.file_format = 'PNG'; fo.format.color_mode = 'BW'; fo.format.color_depth = '8'; fo.save_as_render = False
fo.file_output_items.new('FLOAT', 'm'); ng.links.new(dv_.outputs[0], fo.inputs[0])
bpy.ops.object.camera_add(); cam = bpy.context.object; cam.name = 'cam'; sc.camera = cam; cam.data.lens = 35; cam.data.clip_end = 60000   # 6000 cut the sea off 6 km out and left a black band of world
                            # background between the water and the sky in the lowered final aerial; cam.data.sensor_width = 36
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 4
tgt = bpy.data.objects.new('cam_target', None); sc.collection.objects.link(tgt)
tc = cam.constraints.new('TRACK_TO'); tc.target = tgt; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'; cam.data.dof.focus_object = tgt
if not STATIC:
    import anim; anim.camera(cam, tgt, sc)
import json
json.dump({'build': [(o.name, round(t, 3)) for o, t in BUILD], 'ghost': GHOST}, open(os.path.join(HERE, 'events.json'), 'w'))
# ———————— the naked template must not be in the film ————————
# people2._src() links its '_p2_src' collection into the scene on purpose, because the rigging runs
# through operators and those need an active object in the view layer - but nothing ever unlinked
# it. So the UNDRESSED MPFB base mesh stood in the scene: measured on camera at 6.60 s, 36 m from
# the lens and 81 px tall. That is the owner's "naked people, half naked people are already
# crawling" - not a crowd at all, but the template every crowd is stamped from. The figure
# collections are instanced from, never rendered, so taking them out of the scene costs nothing.
# Unlinking the collection segfaults Blender - the armature and the depsgraph still hold
# references to it - so the template stays linked (the rigging operators need it) and is simply
# taken out of the render. _bake() evaluates the depsgraph into NEW mesh data, so the baked
# figures do not depend on the template's own visibility.
_hidden_src = 0
for _o in bpy.context.scene.objects:
    if _o.name.startswith('_p2_') or _o.name.startswith('_p2_src'):
        _o.hide_render = True; _hidden_src += 1
print('naked source template taken out of the render:', _hidden_src)

# The render fleet ships ONLY scene.blend and render.py to each helper, so anything still linked
# by a relative path (the CC0 skin photo under mhskin/) would come back as a pink sevayat on every
# machine but this one. Pack it into the file before saving.
bpy.ops.file.pack_all()
_un = [i.name for i in bpy.data.images if i.source == 'FILE' and not i.packed_file]
print('unpacked images after pack_all:', _un if _un else 'none')
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'srimandir_static.blend' if STATIC else 'srimandir.blend'))
print('built', len(bpy.data.objects), 'objects')
