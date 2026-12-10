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
 # Owner 2026-12-09: the shoreline moved out to 1.25 km, so the house and every key that watches it
 # moves with it. Same framing, same sun, same distances - only the world coordinate changed.
 (0.0,  (23.2, -1164.6, 3.08), (16.9, -1169.4, 2.98), 26, 5.6),  # low on the sand: the plinth is set
 (1.15, (23.6, -1165.4, 3.48), (16.7, -1169.6, 3.48), 26, 5.6),  # the first courses go on, block by block
 (2.45, (24.4, -1166.6, 4.13), (16.5, -1169.8, 4.03), 25, 5.6),  # up to the lintel
 (3.35, (25.4, -1167.8, 4.73), (16.3, -1170.0, 4.28), 24, 5.6),  # the thatch lands: it is a house
 # line 2 (3.79-5.51) "the first cyclone will carry it all away". From 4 s the camera swings round to
 # the NORTH of the house and looks south: the house near, the sea behind it, the surge rising up
 # behind both in one frame. Shot from the beach side the wave is either a flat slab or it eats the lens.
 (4.05, (21.5, -1161.5, 5.03), (16.6, -1172.5, 4.53), 24, 5.6),  # black water piling up out at sea
 (4.85, (21.0, -1161.0, 5.23), (16.6, -1174.5, 6.33), 24, 5.6),  # the surge stands up behind the house
 (5.35, (20.6, -1160.6, 6.03), (16.4, -1171.4, 4.53), 25, 5.6),  # it takes it
 (5.51, (20.9, -1159.4, 6.63), (16.4, -1171.6, 3.53), 25, 5.6),  # bare wet sand where the house stood
 # ——— Rebuilt 2026-12-07. In v6 the inland carry sat at 6.45-6.72 and the camera only reached the
 # site at 7.05, but the bada starts stacking at 6.15 - so about two thirds of the courses, the four
 # individual-block courses among them, landed while the frame was still full white. That is the
 # owner's "why the fuck there is no building up". The carry now runs in the GAP between line 2 and
 # line 3 (5.51-6.09), and the camera is standing on the site before the first block lands.
 # The move is continuously northward (inland) on both sides of the veil, so it reads as a journey
 # away from the sea and not as a cut.
 (5.62, (21.6, -1155.0, 9.33), (15.6, -1166.0, 3.13), 26, 6),  # the water drags back and takes the camera with it
 (5.80, (24.0, -1085.0, 30.0), (12.0, -960.0, 13.0), 28, 7),   # up and over the dune crest, the palm band below
 (5.98, (30.0, -520.0, 34.0), (5.0, -220.0, 9.0),  30, 7),     # carried inland on the blown spray, thinning as it goes
 # line 3 (6.09-8.09) "So build it on the high stone platform". The ucca pathara mancha is ALREADY
 # standing - it is what the line sends us inland to find - and the white stone stacks on top of it.
 (6.09, (36.0, -74.0, 12.0),  (3.0, -18.0, 5.20),  30, 6),     # out of the white: the platform, already there
 # Owner 2026-12-08, second pass. Looking DOWN onto limed stone from close made a blown-out white
 # mass against brown ground - "floating plates", no sky, no scale. The lens now sits BELOW the
 # rising courses and looks slightly up, so the stack is silhouetted against the sky and each
 # course reads as a lip of stone about 23 px deep instead of a white slab seen from above.
 (6.60, (38.0, -56.0, 10.0), (1.0, -6.0, 8.0),    30, 6),
 (7.25, (24.0, -43.0, 12.0),  (0.5, -5.0, 13.0),   28, 6),     # the bada stands: 17 m of stacked courses
 (7.80, (34.0, -60.0, 19.0),  (0.0, -3.0, 22.0),   28, 6),     # the short gandi rises above it
 (8.09, (44.0, -78.0, 26.0),  (0.0, -2.0, 24.0),   26, 7),     # a COMPLETE small deula, whole in frame
 # line 4 (8.48-11.43) "but the small deula cannot be seen from the far sea by the sailors" - answer
 # it from the NABIKA's own eye. v6 flew on past the boita, which is the owner's "the POV dived past
 # the sailors"; the travel now ARRIVES at the boita and stops dead alongside her, and the hold runs
 # further south, never forward. The camera sits east of the hull so the sails (z to 23.7 m) do not
 # block the horizon and the boita reads as foreground at frame left.
 # Rebuilt 2026-12-08. The owner is right twice over. First, v7a changed FOCAL LENGTH inside the
 # shot (34 -> 110 -> 180) to force the tower to be big enough in pixels; that is a lens zoom, not a
 # camera move, and it reads as a random snap-zoom with no smoothness. The lens is now CONSTANT and
 # the camera travels. Second, it went out to the boita 4.1 km offshore, where everything is a speck
 # - "the camera came show deep why? surpassing the first boita which is properly visible". The
 # sailors' eye is the NEAR boita at (-52, -290), the one that is actually modelled: 295 m out, so a
 # 50 mm lens puts the small deula at ~322 px and the finished spire at ~552 px. Visible from her
 # deck, as the owner asked, and the difference between the two is the whole point of the two lines.
 # Corrected 2026-12-08. I had conflated the two sea lines. "Visible from the boita" is LINE 8
 # (ଦେଖି ବାଟ ଚିହ୍ନିଲେ). Line 4 is its opposite - ଛୋଟ ଦେଉଳ ଦୂର ସମୁଦ୍ରରୁ ଦିଶୁନି - the small deula
 # CANNOT be seen from the FAR sea, so this shot has to be far out and the deula has to be nothing.
 # What was wrong in v7a was not the distance, it was the LENS ZOOM inside the shot. So: the far
 # boita at 4.1 km, one steady travel, lens constant at 50 mm, and the camera stops at her deck -
 # it sits SOUTH of her hull the whole time and never passes her. The deula is ~25 px on the
 # horizon there: in the haze, nothing at all, which is exactly what the line says.
 # Owner 2026-12-09: the old run went 4.16 km out and passed a SECOND boita on the way - a ship
 # that could plainly see the tower while the line says sailors cannot. That ship is off the line
 # now, the run is 700 m instead of 4 km, and what hides the deula is the dune's palm band, not
 # distance. The camera settles on the axis tower - boita - lens, so the boita is 60 m ahead and
 # the shore lies dead beyond her. The same axis is used again at 21.9-24.6: demonstrably the same
 # boita in the same water, first with nothing above the palms, then with the white tower above them.
 # A speed audit found the camera covering 370 m in 1.1 s here, then 255 m in 0.9 s - over a
 # thousand km/h, sustained, which reads as a missile rather than a camera. The carry out to the
 # open sea is now done by the whip at 8.09, and from 8.60 the camera simply closes on the boita
 # from astern at 83 then 100 m/s, on the one side she is seen from for the rest of the film.
 (8.60, (-96.0, -2130.0, 34.0), (-71.0, -1850.0, 14.0), 42, 7),  # far astern of her, open water all round
 (9.70, (-86.0, -2040.0, 22.0), (-71.0, -1856.0, 15.0), 44, 8),  # down to the water, closing on her
 (10.60, (-77.0, -1951.0, 13.0), (-70.0, -1862.0, 17.0), 44, 8), # her hull and rig, against the low sun
 (11.43, (-77.2, -1944.0, 13.4), (-64.0, -1620.0, 14.0), 44, 8), # held: past her bow, palms along the shore, nothing above them
 # line 5 (11.85-13.81) "So raise the deula upward" - come back in and climb with it.
 (11.85, (-70.0, -1890.0, 14.0), (-40.0, -1420.0, 18.0), 44, 8),
 (12.20, (-8.0, -1480.0, 21.0), (-6.0, -880.0, 24.0),   44, 8),
 (12.60, (-16.0, -800.0, 29.0), (0.0, -380.0, 32.0),    42, 8),
 (13.10, (-14.0, -290.0, 33.0), (0.0, -90.0, 41.0),     40, 8),
 (13.81, (40.0, -96.0, 34.0), (0.0, 0.0, 46.0),    30, 8),     # back at the tower as the courses begin to go in
 # line 6 (14.25-17.53) "every course stepped a little inward, pinned with iron khila". Close on the
 # shoulder, where the courses actually go in UNDER the crown. The look-at heights are not picked by
 # eye: they are the insertion height of temple.py's own schedule at that second, z = 17 + rg*35 with
 # rg = .22 + .78*((t-11.9)/5.5)^(1/1.12) - so the lens is on the course that is landing.
 (14.60, (26.0, -38.0, 36.0), (6.0, -2.0, 39.2),   46, 4),
 (16.00, (19.0, -26.0, 43.5), (5.0, -1.0, 45.7),   55, 3.5),   # a clamp is ~47 px wide here
 (17.30, (28.0, -43.0, 49.5), (4.0, 0.0, 51.6),    44, 5),
 (17.53, (33.0, -52.0, 51.0), (3.0, 0.0, 53.0),    40, 5),
 # line 7 (18.04-20.51) "This is the Rekha Deula, two hundred and fourteen feet" - the WHOLE temple,
 # held clean and wide, so the height bracket measures the temple and not the sea.
 (18.60, (62.0, -118.0, 46.0),(0.0, 0.0, 34.0),    30, 9),
 (20.51, (80.0, -154.0, 40.0),(0.0, 0.0, 32.0),    32, 10),    # base to kalasha in frame
 # line 8 (20.89-24.64) "the sailors saw it and knew their way, and called it White Pagoda" - back to
 # the SAME deck, at the SAME 34 mm, so the before/after is an honest comparison and not a new frame:
 # at 11.43 the horizon was empty, here the white spire is standing on it.
 # Line 8 returns to the SAME deck, at the SAME 50 mm, so the comparison is honest and the move is
 # one steady travel instead of a zoom. The spire is ~552 px here against ~322 px of squat stone in
 # line 4, and it is white: "when calling White Pagoda it should have been properly visible" - it is
 # now, and the camera is parked for 2.7 s so the naming lands on a still frame.
 # At 22 m from her we were inside one bellied sail: the frame corner filled with a flat cream
 # shape and a brown spar, which is why she read as a crude box rather than a ship. Back to ~40 m
 # and up to 13 m, so the whole boita sits in the lower frame - hull, three masts, her sails - with
 # the spire beyond and above her.
 # Owner 2026-12-09: she was 329 m out - standing in the shallows off the beach. She is where she
 # was on line 4, 600 m off the shore, and from there the 65 m tower clears the palm band that hid
 # the small deula. Same boita, same water: that is the whole point of the two lines.
 # Line 8 runs picture 20.89-24.64 and it is the line about SEEING the tower, so the tower is in
 # frame for the whole of it and only grows: the camera sits astern of her crew looking north over
 # their shoulders (85 mm, the tower a white speck), tightens to 110, then whips astern so she
 # reads whole under it at 210. The crew are lathe figures - they stand and look, they do not point.
 # Measured with tools/tryshot.py, not computed. Two things made the first pass wrong: the main
 # boita is the object called shipfar_* (plain 'ship' is a decorative one 800 m east), and
 # sensor_fit AUTO puts 20.25 mm across a 1080-wide frame, so at 40 m she overflowed it 3.8x and
 # the shot was a wall of hull. From 250 m she reads whole with the tower clear above her rigging.
 (21.90, (-71.0, -2100.0, 16.0), (-6.0, -240.0, 52.0), 60, 6),    # she is whole; the white speck already above her
 (22.70, (-71.0, -2118.0, 17.0), (-14.0, -240.0, 50.0), 95, 6.5),   # 70 -> 95: the tower was 43 px wide here # it grows against the open sky
 (23.10, (-71.0, -2300.0, 30.0), (-45.0, -240.0, 22.0), 210, 7),    # 170 -> 210: owner 2026-12-10, the temple he could not see  # whip astern into the reveal
 (24.64, (-71.0, -2302.0, 30.0), (-45.0, -240.0, 22.0), 210, 7),  # held 1.54 s: the White Pagoda over her rigging
 # The way home is 4.1 km and line 9 starts at 25.03, so the return rides the second spray veil
 # (finish.py WIPES) in the gap, exactly as the outward carry did at 5.62.
 # Owner 2026-12-09: this key sat 1.5 km out at sea, so the camera swung back over the water in
 # the middle of 'ଛୋଟ ଦ୍ୱାରରେ ଭକ୍ତଙ୍କ ଭିଡ଼ ଜମିଗଲା'. It is on land now, coming straight in to the front.
 (25.10, (112.0, -196.0, 54.0), (18.0, -18.0, 28.0), 34, 8),
 # Owner 2026-12-10: at 42 m on a 30 mm lens the opening was 44 px wide behind a crowd. The camera
 # now comes in to 19 m on an 85 mm: the jambs, lintel and dark recess read 400 px across, clear
 # above the devotees' heads, and it HOLDS there for the whole of the line instead of pulling back.
 # Line 9 is 'ହେଲେ ଛୋଟ ଦ୍ୱାରରେ | ଭକ୍ତଙ୍କ ଭିଡ଼ ଜମିଗଲା' - the DOOR is named first and the crowd second,
 # so the camera lands tight on the door on 'ଛୋଟ ଦ୍ୱାରରେ' and pulls back to reveal the press on
 # 'ଭିଡ଼ ଜମିଗଲା', which also carries it straight out into the 29.7 Jagamohana wide.
 # Searched, not computed: from anywhere further back the deula's own plinth and pagas cut the
 # sightline, so the camera stands IN the crowd at 8.8 m, nearly head-on, on a wide lens - which
 # also does the line's work, showing how small the opening is against the whole face of the bada.
 # Owner 2026-12-10, f610: the nearest devotees stood five metres from the lens at 487 px tall,
 # and at that size a crowd figure is a tube of cloth however the profile is cut. The owner's own
 # note on the Rosaghara crowd applies here too - "just figures, no need to define them at all" -
 # so the lens backs off to about thirteen metres and lengthens to hold the same framing on the
 # door. The devotees come down to ~240 px: a press of people at a small door, which is the line.
 (25.40, (34.0, 0.00, 9.50), (14.5, 0.0, 7.20), 34, 5.6),     # 'ଛୋଟ ଦ୍ୱାରରେ': the opening, small in a great wall
 (26.30, (39.0, -9.00, 12.00), (15.5, 0.0, 7.60), 36, 5.6),    # 'ଭକ୍ତଙ୍କ ଭିଡ଼': the press fills in around it
 (27.40, (44.0, -20.0, 16.0), (16.0, 0.0, 9.00), 40, 6.5),    # 'ଜମିଗଲା': the whole crowd against the one small opening
 (29.7, (78, -84, 34),     (26, 0, 18),     30, 8),     # Jagamohana
 # Owner 2026-12-09: "why it is getting inside that small temple at the outskirt?" From (106,-88)
 # the sightline to the halls ran straight across the subsidiary shrines, so on the line that adds
 # the Natamandapa and the Bhogamandapa the frame was full of a small outlying deula instead. The
 # camera swings round to the EAST front, where the four stand in one line - tower, Jagamohana,
 # Natamandapa, Bhogamandapa - which is both the clean sightline and the real Srimandir profile.
 (31.3, (122, -72, 30),    (44, -4, 15),    30, 8),     # coming round to the front, clear of the shrines
 (33.4, (152, -50, 23),    (62, -3, 13),    32, 8),     # the row in line, the two halls rising in front
 # Owner 2026-12-09: the camera reached the dancing four seconds after the word. It is on them
 # while 'ନୃତ୍ୟ' is being spoken (picture 28.05-30.54), and it comes round the halls on open ground
 # instead of passing through the side shrine.
 # Owner 2026-12-10 sweep: 'zoom into their dances at that same wording'. At 8.8 m on a 30 mm
 # lens a dancer was 142 px of a 1920 px frame - five small figures on an empty floor, not a
 # zoom. 42 mm at the same stand-off puts her at about 415 px, and 29.40 still widens away.
 (28.35, (52.0, -20.0, 4.2), (47.6, -12.6, 2.8), 42, 3.2),  # on the dancing, at the word
 (29.40, (58.0, -28.0, 7.0), (49.0, -12.5, 4.2), 34, 5),  # widening: there is nowhere for them to go
 # Owner 2026-12-10: the Bhogamandapa's name was landing on the Natamandapa. Half the cause was
 # the label placement (fixed in finish.py), the other half was here: this close terrace shot at
 # 35.2 pulled the camera in to x=57 while BOTH names were still up (Natamandapa to 35.40,
 # Bhogamandapa to 36.25), so the Bhogamandapa at x=71 was half out of the right edge and its name
 # had nowhere to sit but over its neighbour. The two-hall framing is held until both names are
 # finished; the terrace is reached afterwards.
 (35.00, (140, -46, 20),   (64, -4, 12),    30, 8),    # both halls whole in frame, named
 (36.30, (112, -44, 17),   (66, -5, 10),    30, 7),    # held to the end of the Bhogamandapa's name
 (37.3, (96, -40, 15),     (70, -6, 6),     28, 8),     # the Bhogamandapa
 # Owner 2026-12-08, look-pass: this looked straight down at a bare patch of sand where the
 # kitchen was not built yet - a completely dead frame on the line that asks how you feed lakhs.
 # Turned to look NW across that empty ground so the temple stands behind it: the question and
 # the thing it is being asked about are in the same shot.
 # Owner's open item, settled 2026-12-10. framecheck on f984 (picture 41.00) returned NOTHING from
 # the temple, the halls or the crowd: the lens was pointed at bare compound paving while the line
 # asks "ହେଲେ ପର୍ବରେ ଏକ ଲକ୍ଷ ପେଟ ଭରିବ କେମିତି?" - how will a lakh of stomachs be filled at the festival.
 # The subject of that question is the crowd, which is scattered over x 58..126, y -48..-60 and was
 # off-camera behind us. The shot now looks south across them and goes on looking south into the
 # Rosaghara door at 42.4, so the whole passage is one continuous move in one direction.
 (40.2, (102, -20, 27),    (92, -54, 6),    24, 8),     # the compound, full of the people the line is about
 (41.4, (93, -31, 10),     (91, -54, 2.8),  30, 7),     # dropping toward them
 (42.4, (84, -36, 8.2),    (84, -62, 3.4),  30, 6),     # back far enough that the devotees are whole people, not torsos cut by the frame edge
 (43.0, (84, -50, 6.4),    (84, -70, 2.8),  28, 5),
 (43.7, (84, -52.5, 4.2),  (84, -67, 2.6),  34, 5),     # down to the door only once the crowd is behind
 (45.7, (84, -72.5, 2.0),  (84, -84, 1.8),  28, 4),     # pots stacked on the chulha
 # Measured at f1160: at 32 mm aimed at z 3.3 the fire mouth sat at y 1596-1818 and the hearth's
 # own flames were off the bottom of the frame, so the one thing the line is about - wood fire
 # only beneath - was never seen. 30 mm aimed at 2.4 holds the fire, all seven pots and the steam.
 (47.6, (84.3, -79.5, 3.0),(84, -84.6, 2.4), 30, 3.5),  # fire, stack and steam in one frame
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
 # Owner 2026-12-10 sweep, f1220 at picture 50.8: between 50.4 and 53.2 the camera climbed 230 m
 # in one span while still AIMED STRAIGHT DOWN at (84,-84,3), so for most of three seconds the
 # frame is a dark tilted roof plane with two rectangles on it - it reads as nothing at all. The
 # climb now carries the aim up with it, so the kitchen falls away and the compound opens out.
 # Owner 2026-12-10, f1220 (picture 50.83): still a tilted plane of paving with three wall stubs
 # and no subject. The 50.4 key aims at the hearth (84,-84,3) and the next key aimed at (60,-60,8),
 # so for half a second after the roof the lens was looking at the floor. Measured with tryshot at
 # 1220: cam (85,-92,18) aim (30,-32,24) 22 mm puts the khapuri at y 622 and the jagamohana across
 # the bottom - the whole complex, read in one frame, from the first frame of the invasion line.
 (50.80, (85, -92, 18),     (30, -32, 24),   22, 8),    # clear of the roof, already on the temple
 (51.30, (86, -110, 34),   (22, -22, 26),   24, 8),    # off the roof, the compound coming in
 (52.20, (100, -155, 86),  (40, -22, 9),    22, 10),   # the complex opening out below
 (53.2, (130, -210, 175),  (25, 0, 10),     20, 11),   # high above: the dark ring closes on the temple
 (54.6, (118, -188, 134),  (28, -4, 9),     21, 11),   # dropping toward them, the ring tightening
 (55.6, (100, -160, 96),   (30, -6, 8),     23, 11),   # near enough that the swarm reads as men and horses
 # Owner 2026-12-09: "when you are building the walls, Pacheri, where the fuck is it visible?" and
 # "inside wall is kurma beda, outside wall is Meghanada Pachir - how would people know?". The two
 # names come up at picture 55.1 and 57.5, and the camera was 110-150 m up: at that height a 5 m
 # laterite ring is a pencil line and the two walls are indistinguishable. So the dive that used to
 # lift AWAY now goes DOWN to wall height, stands between the two rings for the inner name, then
 # crosses the gap and stands outside the outer one - the same continuous move, re-aimed.
 (56.45, (62, -104, 34),   (28, -52, 9),    26, 10),   # the dive: down the gap between the two rings
 (57.30, (52, -64.0, 12.5),(-6, -44.0, 6.5), 26, 6),  # KURMA BEDHA (label 56.45-58.10): the ring, the tower over it
 (58.40, (44, -94, 20.0),  (-6, -97.5, 5.0), 28, 6),   # over the gap, the outer wall swings in
 (59.40, (40, -131, 22.5), (2, -98.5, 5.2),  28, 7),   # MEGHANADA PACHERI (label 58.10-60.30): merlons, tower behind
 # Owner 2026-12-09: "at 1 minute 6 second, at least properly show the walls". VO 1:06 is picture
 # 60.9, and the old cut had left the wall line at 59.8. The camera now runs the whole gap between
 # the two rings to the Singhadwara, so both walls are still in frame at 61.5 - and at an even
 # ~48 m/s, the pace this stretch of the film already flew at, not the 150 m/s a straight dive took.
 (60.50, (77, -94, 19.3),  (40, -70, 7),     28, 8),   # in the gap: inner wall ahead, outer wall behind
 (61.50, (113, -59, 16.1), (120, -30, 7),    28, 8),   # still between them, swinging toward the east gate
 (62.6, (150, -22, 13),    (240, 0, 8),     30, 8),     # out of Singhadwara onto Bada Danda
 (65.6, (256, -22, 7.5),   (228, 0, 8.5),   32, 8),     # three new raths: Nandighosa from the front
 # Owner 2026-12-10: "the Nandi Ghosa in the Ratha, where is the deity? Where is Lord Jagannath?
 # We cannot see anything." At 40 m on a 32 mm lens His face was 28 px wide. The camera now comes
 # in to 11.7 m on an 85 mm, inside the Nandighosa line (picture 63.27-67.54): the face reads
 # ~250 px, the Tahia above Him, and it HOLDS to the end of the line. The hood rim crosses the
 # crown of His head, which is what it does on the real chariot. The ropes pass below the lens.
 # Found by SEARCH over the built scene at this frame (tools/camsearch.py), not by arithmetic, after
 # two wrong guesses: build.py puts the Nandighosa at x 215 (RATHS says 222), appear() leaves it
 # 1.4 m off its rest pose, sensor_fit is AUTO so a 1080x1920 frame gives 20.25 mm across the WIDTH
 # (hand lens maths is 1.78x too wide), and the camera aims through a TRACK_TO on cam_target, so its
 # own rotation is ignored. These two positions have every key point of Him - both eyes, mouth,
 # Tahia, head - raycast clear, with His head 320 px wide and centred.
 # At 320 px His face is scrutinised, and procedural geometry at that size reads as a toy - which
 # is the one thing in this film that can do real harm. Framed instead the way Odia film and
 # television show Them: the whole chariot front, the Lord unmistakable under His canopy by the
 # Tahia, the garlands and the dark form, with the face present but not forensic (109 -> 139 px).
 (66.40, (244.0, -5.0, 6.00), (219.23, 0, 4.80), 50, 5.6),  # the Lord on the Nandighosa, the chariot around Him
 (67.40, (252.0, -6.0, 6.50), (219.23, 0, 4.59), 85, 5.6),  # a little closer, held to the end of the line
 (69.0, (246, -13, 4.5),   (231, 0, 7.5),   30, 7),     # the ropes, the pull: horses, the Lord under the hood
 (69.95, (227, -13.5, 6.5), (205, 0, 8),    30, 8),     # past the rath's side, clear of its canopy
 (70.8, (200, -5, 10),     (150, 0, 8),     30, 8),
 (71.7, (127, -.5, 3.4),    (100, 0, 4.5),   26, 8),     # through the middle of the gate opening
 (72.15, (113.5, -4.5, 2.6), (100, 0, 4.2),  26, 8),
 (72.7, (110.5, -3.6, 3.0), (99, 0, 4.6),    26, 8),     # back through the gate: the 22 steps
 # Owner 2026-12-09: "ଚୂଡ଼ାରେ ଅଷ୍ଟଧାତୁର ନୀଳଚକ୍ର ବସାନ୍ତୁ ... at least keep it there for few
 # milliseconds". The line runs 72.69-74.85 and the camera used to reach the wheel only at 74.7,
 # as the line ended, then sweep straight off it. The rise is now quicker, the wheel is in frame
 # on its own word, and it is held until the line is finished.
 # (The first attempt at this inserted keys at 72.6 and 73.6 BETWEEN the existing 72.7 and 73.5,
 #  which made the camera jump 107 m in a tenth of a second. A speed audit over anim.py caught it.)
 (73.35, (72, -27, 41),    (10, 0, 62),     38, 8),     # rising beside the compound toward the spire
 (73.95, (34, -38, 69.5),  (0, 0, 68.4),    52, 5.6),   # the Nilachakra comes into frame, on its word
 (74.45, (28.5, -31.5, 68.7), (0, 0, 68.2), 60, 5.6),   # settling onto the eight-metal wheel
 (75.30, (27, -30, 68.5),  (0, 0, 68.2),    60, 5.6),   # held through the end of the line
 (76.2, (21, -13, 54.0),   (9.7, .3, 55.1),  50, 5.6),   # the sevayat climbing, close
 (77.6, (19, -14, 57.0),   (7.9, .3, 57.6),  50, 5.6),
 (78.8, (14, -12, 61.5),   (3.6, .3, 62.3),  45, 5.6),
 (79.9, (7, -9.5, 69.5),   (0.2, -.5, 69.2), 40, 5.6),   # the flag changed
 (81.2, (18, -24, 74),     (0, 0, 72),      34, 6),
 # Owner 2026-12-09: "at the last scene, why the fuck Srimandira seems so near to the sea itself?"
 # The old key sat 195 m up looking SOUTH past the temple at a target 430 m out to sea, so the
 # temple fell into the bottom-right corner and the water filled the frame behind it - a beach
 # temple, the one thing this film must not say. The camera now stands north of the complex and
 # looks south ACROSS it: the Srimandir holds the middle of the frame, the town and a kilometre
 # and a quarter of land run away beyond it, and the sea is a thin bright strip at the horizon.
 # Owner 2026-12-10: "the aerial view of 'Apana Tolidele Srimandira' is very high maybe, you can
 # just lower it a bit down". It was 390 m up and 935 m out: the spire measured 272 px of a 1920
 # px frame. The camera now tops out at 210 m and 640 m out, which is 383 px of spire - half again
 # as tall - on a wider 46 mm lens. Measured, because the thing he complained about BEFORE this
 # was the temple looking close to the sea, and a lower camera on a longer lens squashes exactly
 # that: temple base to shoreline is 936 px here, against 1214 px at the old height, and the sea
 # still reads as a far band across the top. The 82.6 key comes down with it so the rise is one
 # continuous climb off the spire instead of a rise and a dip.
 (82.6, (80, 230, 140),    (10, -150, 34),  40, 9),      # rising off the spire, the complex opening out below
 (84.4, (110, 360, 210),   (12, -240, 36),  46, 11),     # held: the temple, then the land, then a far line of sea
]

# the two keys that bracket the spray wipe: held LINEAR so the 90 m translate inside the white does
# not bleed its velocity back into the frames before it through Bezier handles.
# the keys that bracket the two spray veils - the inland carry at 5.62-5.98 and the way home at
# 24.64-25.40 - held LINEAR so the kilometres of translate inside the white do not bleed their
# velocity back into the frames either side through Bezier handles.
LINEAR_AT = (5.62, 5.98, 22.70, 23.10, 24.64, 25.10)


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
        v = [d / max(dt, 1e-3) for dt, d in seg]
        # Owner 2026-12-09, found by auditing the camera's own f-curves frame by frame: at picture
        # 6.12-6.46 the camera flew 420 m PAST its mark and sat eleven metres UNDER the ground for
        # nine frames - a black screen in the middle of the opening - and it did the same thing
        # again under the spire at 72.8-73.5. The cause is this rule: a key that LANDS one of the
        # whip transitions had neither neighbour slower than 12 m/s, so it was given a plain AUTO
        # handle, and AUTO carries the whip's velocity straight through the key. A whip must be
        # able to stop. Any key with a very fast neighbour is now clamped too, which is what makes
        # the camera decelerate into the shot instead of sailing through it.
        if any(x < 12.0 for x in v) or any(x > 150.0 for x in v): slow.add(F(t_))
    for idb in (cam, tgt, cam.data):
        for fc in fcurves(idb.animation_data.action):
            for k in fc.keyframe_points:
                ht = 'AUTO_CLAMPED' if round(k.co[0]) in slow else 'AUTO'
                k.interpolation = 'BEZIER'; k.handle_left_type = ht; k.handle_right_type = ht
            lf = {F(t) for t in LINEAR_AT}
            for k in fc.keyframe_points:
                if round(k.co[0]) in lf or round(k.co[0]) == F(5.51): k.interpolation = 'LINEAR'
            fc.update()
