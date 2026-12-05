# The one-take camera: [t, camera position, look-at point, lens mm, f-stop]. Bezier-smoothed between keys.
import bpy, math
from geo import *

KEYS = [
 # Hook, rebuilt again 2026-12-05 on the owner's note: the opening has to SHOW the line, not fly
 # over water while the line is spoken. "ଯଦି ଆପଣ ପୁରୀ ସମୁଦ୍ରକୂଳରେ ... ଘର ତୋଳିବେ, ପ୍ରଥମ ବାତ୍ୟା ହିଁ ସବୁ
 # ଭସାଇ ନେବ।" — so we sit down on the sand and watch a house actually go up, then the cyclone
 # actually takes it. The house is at (16, -176); the sand there is at z = -0.70.
 # Shot from the EAST of the house, looking south-west: the low sun (azimuth 100°, 6° up) is behind
 # the lens, so the face we see is lit instead of in silhouette, and the sea sits behind the house —
 # which is the point of ସମୁଦ୍ରକୂଳରେ. 24–26 mm from about 8 m, so a 4 m hut fills a 9:16 frame.
 (0.0,  (23.2, -170.6, 1.15), (16.9, -175.4, 1.05), 26, 5.6),  # low on the sand: the plinth is set
 (1.15, (23.6, -171.4, 1.55), (16.7, -175.6, 1.55), 26, 5.6),  # the first courses go on, block by block
 (2.45, (24.4, -172.6, 2.20), (16.5, -175.8, 2.10), 25, 5.6),  # up to the lintel
 (3.35, (25.4, -173.8, 2.80), (16.3, -176.0, 2.35), 24, 5.6),  # the thatch lands: it is a house
 # From 4 s the camera swings round to the NORTH of the house and looks south: the house in the
 # near ground, the sea behind it, and the surge rising up behind the house where both are in one
 # frame. Shot from the beach side the wave is either a flat slab or it eats the lens.
 (4.05, (21.5, -167.5, 3.10), (16.6, -178.5, 2.60), 24, 5.6),  # black water piling up out at sea
 (4.85, (21.0, -167.0, 3.30), (16.6, -180.5, 4.40), 24, 5.6),  # the surge stands up behind the house
 (5.35, (20.6, -166.6, 4.10), (16.4, -177.4, 2.60), 25, 5.6),  # it takes it
 (6.20, (22.0, -163.5, 8.40), (16.4, -177.8, .35), 28, 5.6),   # the water drags back: bare wet sand
 # the spray fills the frame — the carrier off the beach and onto the site. finish.py takes the
 # curtain to full white across 6.45–6.72, which is where the long translate lives.
 (6.45, (22.6, -158.0, 10.2), (15.0, -168.0, .80), 28, 6),
 (6.72, (26.5, -74.0, 14.0),  (4.0, -26.0, 5.00), 32, 7),
 (7.05, (24.6, -58.0, 9.50),  (2.5, -14.0, 4.50), 34, 5),      # out of the white: the platform has risen
# ——— Re-cut 2026-12-05 on the owner's notes. Every line must SHOW what it says; before this the
# sailors' POV played on the Rekha Deula line and the Rekha Deula reveal played out at sea, which is
# why the 214 ft measure ended up over water. Picture second = VO second / 1.083886.
# line 3 (6.09-8.09) "So raise it on a high stone platform" — off the sand and onto the platform.
# Puri's Srimandir does not stand on the beach.
(7.60, (54, -76, 14.0),   (6, -8, 4.0),    30, 6),
(8.10, (41, -59, 9.5),    (4, -5, 3.4),    30, 6),      # the plinth's edge against the ground: it is high, and it is stone
# line 4 (8.48-11.43) "But a low shrine is invisible from the sea" — answer it from the NABIKA's
# own eye: leave the shore, drop to sea level, and the low shrine simply is not on the horizon.
(9.20, (6, -150, 12),     (0, -20, 3.0),   32, 6),      # breaking away southward over the surf
(10.40, (-58, -2400, 2.6), (4, 0, 9),       40, 8),     # standing out to sea
(11.43, (-95, -4300, 1.8), (6, 0, 7),       34, 8),     # the sailors' own eye: empty horizon, their boita in the foreground
# line 5 (11.85-13.81) "So send the tower upward" — rush back in and climb with it.
(11.664, (-82, -2514, 5.0),  (4.8, 0, 10.8),  35, 8),
(11.898, (-69, -1470, 8.2),  (3.6, 0, 14.6),  36, 8),
(12.132, (-56, -859, 11.5),  (2.4, 0, 18.4),  38, 8),
(12.366, (-43, -502, 14.7),  (1.2, 0, 22.2),  39, 8),
(12.60, (-30, -292, 18),  (0, 0, 26),      40, 8),
(13.81, (44, -92, 30),    (0, 0, 33),      30, 8),
# line 6 (14.25-17.53) "Every course steps inward, pinned with iron" — this line had NO visual at
# all. Close on the shoulder, where each course actually steps in and the iron clamps bite.
(14.60, (26, -38, 34),    (6, -2, 37.5),   46, 4),
(16.00, (19, -26, 43),    (5, -1, 45.5),   55, 3.5),   # a clamp is ~47 px wide here
(17.53, (30, -46, 50),    (4, 0, 52.5),    42, 5),
# line 7 (18.04-20.51) "This is the Rekha Deula — two hundred and fourteen feet" — the WHOLE temple,
# held clean and wide, so the height bracket measures the temple and not the sea.
(18.60, (62, -118, 46),   (0, 0, 34),      30, 9),
(20.51, (80, -154, 40),   (0, 0, 32),      32, 10),     # base to kalasha in frame
# line 8 (20.89-24.64) "Sailors steered by it, and called it the White Pagoda" — NOW go to sea, and
# this time the white spire IS on the horizon. Then arc home for the small door.
(22.30, (-56, -425, 5.0), (6, 0, 40),      57, 8),
(23.30, (-30, -320, 22),  (9, 0, 27),      44, 8),
(24.10, (-2, -186, 50),   (12, 0, 12),     32, 8),
(25.01, (36, -30, 7.5),   (15, 0, 5.5),    30, 5),      # line 9: devotees crowd the small door
 (25.6, (40, -36, 9),      (17, 0, 6),      28, 5.6),
 (29.7, (78, -84, 34),     (26, 0, 18),     30, 8),     # Jagamohana
 (33.0, (106, -88, 30),    (50, 0, 12),     30, 8),
 (35.2, (57, -21.5, 4.7),  (51, -13, 4.2),  28, 4),     # nacha: the dancers on the terrace, bhoga carried past
(36.05, (86, -50, 20),   (60, -8, 11),    30, 6),    # line 13: both halls read as HALLS, not a wall
 (37.3, (96, -40, 15),     (70, -6, 6),     28, 8),     # the Bhogamandapa
 (40.2, (118, -46, 24),    (86, -74, 3),    30, 8),     # Rosaghara
 (42.4, (84, -36, 8.2),    (84, -62, 3.4),  30, 6),     # back far enough that the devotees are whole people, not torsos cut by the frame edge
 (43.0, (84, -50, 6.4),    (84, -70, 2.8),  28, 5),
 (43.7, (84, -63, 3.0),    (84, -78, 1.8),  24, 5),     # down to the door only once the crowd is behind
 (45.7, (84, -72.5, 2.0),  (84, -84, 1.8),  28, 4),     # pots stacked on the chulha
 (47.6, (84.3, -79.5, 3.6),(84, -84.6, 3.3), 32, 3.5),  # the topmost pot steams
 (49.1, (84.2, -81.2, 4.3), (84, -84.6, 4.1), 30, 4),    # stay on the steaming top pot
 (50.4, (84.5, -80, 9),    (84, -84, 3),    24, 8),     # out through the roof
 # Owner, 2026-12-05: the raiders have to be SEEN. At 175 m up an eighteen-column army reads as
 # smudges on the sand, so the camera comes down onto the plain and lets the cavalry ride at it.
 # Owner, 2026-12-05: the attack is the BLACK SWARM seen from above, over bare ground with
 # nothing but the temple in it - not a ground-level charge past the town. So the high framing
 # comes back, and the camera descends through the beat until the mass reads as bodies and the
 # cavalry reads as shapes at the front of each column.
 # The ring of columns is ~500 m across, so a 28 mm lens from 175 m framed the temple and left
 # the army outside the picture entirely. Wide enough to hold the whole swarm, then in.
 (53.2, (130, -210, 175),  (25, 0, 10),     20, 11),   # high above: the dark ring closes on the temple
 (55.0, (120, -192, 142),  (28, -4, 9),     21, 11),   # dropping toward them, the ring tightening
 (56.2, (110, -172, 112),  (30, -6, 8),     23, 11),   # near enough that the swarm reads as men and horses
 (56.8, (142, -180, 110), (60, -6, 8),     32, 11),   # lift away as they reach the wall line
 (57.4, (165, -235, 150),  (25, 0, 5),      30, 11),    # two walls
 (59.8, (205, -150, 62),   (128, 0, 8),     32, 11),
 (62.6, (150, -22, 13),    (240, 0, 8),     30, 8),     # out of Singhadwara onto Bada Danda
 (65.6, (256, -22, 7.5),   (228, 0, 8.5),   32, 8),     # three new raths: Nandighosa from the front
 (69.0, (246, -13, 4.5),   (231, 0, 7.5),   30, 7),     # the ropes, the pull: horses, the Lord under the hood
 (69.95, (227, -13.5, 6.5), (205, 0, 8),    30, 8),     # past the rath's side, clear of its canopy
 (70.8, (200, -5, 10),     (150, 0, 8),     30, 8),
 (71.7, (127, -.5, 3.4),    (100, 0, 4.5),   26, 8),     # through the middle of the gate opening
 (72.15, (113.5, -4.5, 2.6), (100, 0, 4.2),  26, 8),
 (72.7, (110.5, -3.6, 3.0), (99, 0, 4.6),    26, 8),     # back through the gate: the 22 steps
 (73.5, (102, -32, 34),    (10, 0, 60),     38, 8),     # rising beside the compound toward the spire
 (74.7, (27, -30, 68.5),   (0, 0, 68.2),    60, 5.6),   # the Nilachakra
 (76.2, (21, -13, 54.0),   (9.7, .3, 55.1),  50, 5.6),   # the sevayat climbing, close
 (77.6, (19, -14, 57.0),   (7.9, .3, 57.6),  50, 5.6),
 (78.8, (14, -12, 61.5),   (3.6, .3, 62.3),  45, 5.6),
 (79.9, (7, -9.5, 69.5),   (0.2, -.5, 69.2), 40, 5.6),   # the flag changed
 (81.2, (18, -24, 74),     (0, 0, 72),      34, 6),
 (84.4, (150, 165, 88),    (22, -12, 12),   30, 11),    # you built Puri's Srimandir: the whole complex, sea beyond
]

# the two keys that bracket the spray wipe: held LINEAR so the 90 m translate inside the white does
# not bleed its velocity back into the frames before it through Bezier handles.
LINEAR_AT = (6.45, 6.72)


def camera(cam, tgt, sc):
    for t, loc, look, lens, fs in KEYS:
        f = F(t); cam.location = loc; tgt.location = look; cam.data.lens = lens; cam.data.dof.aperture_fstop = fs
        cam.keyframe_insert('location', frame=f); tgt.keyframe_insert('location', frame=f)
        cam.data.keyframe_insert('lens', frame=f); cam.data.keyframe_insert('dof.aperture_fstop', frame=f)
    # Owner, 2026-12-05: the move has to GLIDE. AUTO_CLAMPED flattens the curve at every key that
    # is a local extremum, so a travelling camera stopped dead twice a second and started again -
    # that was the "not smooth". Travelling keys now get continuous-velocity AUTO handles; only
    # keys where the camera is genuinely slow or holding stay clamped, so they cannot overshoot.
    import math as _m
    slow = set()
    for i, (t_, loc_, look_, _l, _f) in enumerate(KEYS):
        seg = []
        if i: seg.append((t_ - KEYS[i - 1][0], _m.dist(loc_, KEYS[i - 1][1])))
        if i + 1 < len(KEYS): seg.append((KEYS[i + 1][0] - t_, _m.dist(loc_, KEYS[i + 1][1])))
        if any(d / max(dt, 1e-3) < 12.0 for dt, d in seg): slow.add(F(t_))
    for idb in (cam, tgt, cam.data):
        for fc in fcurves(idb.animation_data.action):
            for k in fc.keyframe_points:
                ht = 'AUTO_CLAMPED' if round(k.co[0]) in slow else 'AUTO'
                k.interpolation = 'BEZIER'; k.handle_left_type = ht; k.handle_right_type = ht
            lf = {F(t) for t in LINEAR_AT}
            for k in fc.keyframe_points:
                if round(k.co[0]) in lf or round(k.co[0]) == F(6.20): k.interpolation = 'LINEAR'
            fc.update()
