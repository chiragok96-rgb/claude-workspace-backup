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
 # Owner 2026-12-16: "at the fifth or the sixth second... what the fuck is the transition to the
 # next scene? The transition is really pathetic. It should be feel like one shot."
 # The stills say why. At picture 5.83 the frame is a FLAT WHITE WASH corner to corner: finish.py's
 # spray veil filled the whole frame at full opacity with no texture and no direction, which is a
 # dissolve to white, i.e. a cut. Note what he did NOT object to - the move he calls good (11.43 ->
 # 13.81) covers 1848 m in 2.38 s, 777 m/s. Speed is not the fault. The fault is that nothing
 # carries through the change. So: the veil becomes a thin, partial, streaked curtain you can see
 # through (finish.py), it holds only over the fastest 0.5 s, and the lens emerges 400 m short of
 # the site STILL RUNNING INLAND, closing at 325 m/s - less than half the speed he approved - with
 # the site growing in frame the whole way.
 (5.62, (21.6, -1155.0, 9.33), (15.6, -1166.0, 3.13), 26, 6),  # the water drags back and takes the camera with it
 (5.80, (26.0, -1040.0, 19.0), (14.0, -900.0, 8.0),  28, 7),   # up over the dune crest, the palm band below
 (5.98, (58.0, -690.0, 25.0),  (8.0, -420.0, 8.0),   30, 7),   # inside the spray, carried inland
 (6.14, (112.0, -402.0, 25.0), (9.0, -84.0, 6.0),    34, 7),   # out of it, still running: the bare site ahead
 # line 3 (6.09-8.09) "So raise it on a high stone platform."
 # Owner 2026-12-16: "where is that Uccha Patha Mancha? Where is even that? It did not feel like
 # there is a stage or anything like that." The platform used to be finished and seen from ABOVE by
 # the time the lens settled, which makes a 92 m slab read as a crate. build.py now completes it at
 # 7.20 and the lens drops to z 2.6 at its foot - BELOW its 3 m top edge - so the lift is against
 # the sky with the dressed stones on the sand at its base for scale, and it reads as a stage.
 (6.70, (72.0, -205.0, 14.0),  (6.0, -40.0, 4.0),    32, 6),   # closing hard over the wet sand
 (7.28, (40.0, -80.0, 2.2),    (2.0, -20.0, 3.6),    30, 5.6), # at its foot, looking UP the edge. 7.28, not
                                                               # 7.15: the terrace tops out at 7.20 and the
                                                               # first course of the deula lands at 7.43, so
                                                               # this is the one window where the mancha is
                                                               # finished and still bare - the stage itself.
 (7.55, (36.0, -70.0, 6.0),    (0.5, -10.0, 7.5),    28, 6),   # craning as the first courses land on it
 (7.90, (38.0, -68.0, 19.0),   (0.0, -4.0, 18.0),    28, 6),   # the bada stacking above the mancha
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
 # Owner 2026-12-16: "the transition and the point of view from there, this angle is really
 # pathetic... why the fuck the camera traveled so fastly... It went so far, then it zoomed in. Why
 # the fuck? Only the side angle of like something like that we could have shown."
 # The old move jumped 2 km out to sea in 0.51 s to a point BEHIND the boita, crawled forward onto
 # her, then turned round to look back at the shore. That reversal - out, then in, then about face
 # - is the "it went so far, then it zoomed in". The line is that the small deula is NOT visible to
 # sailors from the far sea, so the shot is now one unbroken retreat: the lens drifts back and
 # round to the east side with the deula held in frame the whole way, shrinking until the sea takes
 # it. No reversal. It lands exactly on the 11.43 key below, which starts the move he calls good
 # and is left untouched.
 # Owner 2026-12-16: "the point of view from there, this angle is really pathetic. Why the fuck the
 # camera traveled so fastly... It went so far, then it zoomed in. Only the side angle of like
 # something like that we could have shown."  He is right on both counts. The retreat used to run
 # straight out to 1500 m on a lens that went 28 -> 40 -> 55 -> 44, so the move read as a rocket
 # followed by a zoom, and at 1500 m with a 55 the deula was not in the picture at all - the frame
 # was open water. The line is 'the small deula cannot be seen by sailors from the far sea', so the
 # temple has to be SEEN going small, not be absent. The camera now swings SIDEWAYS first, holds the
 # deula in profile against the sea, and only then settles low onto the water, where it is a pale
 # notch in the palm line. One lens (35 mm) the whole way: travel, not zoom.
 (8.90, (118.0, -236.0, 20.0),   (2.0, -18.0, 13.0),   35, 7),   # swinging to the SIDE: the little deula in profile, the sea beyond it
 # Owner 2026-12-18: "when the word nabiko is said, the camera should already have been behind
 # the ship, at least some part. It just comes behind and it goes very quickly."  He is right, and
 # it is worse than he put it.  The Odia line was measured off audio/odia_vo_91s.wav with a
 # 300-900 Hz vowel-nuclei detector: speech runs VO 9.22-12.24, i.e. PICTURE 8.51-11.29.  The old
 # keys did not reach the boita until picture 11.43 - 0.14 s AFTER the whole sentence had ended.
 # At picture 10.4, where NABIKA falls, the frame held sand and palm trees and no ship at all.  She
 # was then readable for about seven frames before the camera flew straight THROUGH her rigging on
 # the way out (the exit path passed 4 m from her centre line at z 16, inside a hull 14 m wide with
 # spars above that).
 #
 # The retreat is therefore re-spaced, not sped up.  Its peak speed goes from 1030 m/s to about
 # 1200 m/s, a sixth faster - nothing like the 3900 m/s rocket he rejected in v10 - and every beat
 # now lands on its own words:
 #   CHOTA DEULA      picture  8.51- 9.60  -> 8.90, the deula in profile against the sea
 #   DURA SAMUDRARU   picture  9.74-10.21  -> 10.00, low on the water, a pale notch in the palms
 #   NABIKANKU        picture 10.29-10.77  -> 10.35, over her bow: the sailors, with her sails near
 #   DISHUNI          picture 10.84-11.29  -> held on her, the shore beyond empty
 # The ship (x -56, y -1770, spars above z 12) is in frame from 10.35 to 11.85: 1.35 picture
 # seconds against 0.42 before, three times longer, and she is about a third of frame width instead
 # of a distant speck at 324 m.
 # The object called `ship` in this scene is hide_render=True and never appears.  The boita the
 # audience actually sees is `shipfar`: x -90.3..-41.4, y -1863..-1838, z -5..31 - a far bigger
 # vessel 90 m further out than the hidden one.  Aiming at the hidden hull put the camera 2.5 m
 # inside shipfar's rigging and filled the frame with a wall of sail.  These keys are derived from
 # v13's own f278 instead, the one frame in which she read as a whole ship, and every one of them
 # is checked against shipfar's evaluated bounding box so the camera never enters her again.
 (9.35, (56.0, -700.0, 16.0),    (0.0, -40.0, 12.0),   35, 7),   # still side-on, dropping toward the water; it is already small
 (9.88, (8.0, -1480.0, 12.0),    (-4.0, -300.0, 11.0), 38, 8),   # low ON the sea: a pale notch in the palms, nothing above them
 (10.14, (-22.0, -1895.0, 12.0), (-46.0, -1800.0, 12.0), 42, 8), # passing EAST of her and swinging in behind her stern
 (10.35, (-76.7, -1940.5, 13.7), (-72.0, -1846.0, 14.2), 44, 8), # v13's f278 framing, reached on the word NABIKANKU
 (11.43, (-73.0, -1928.0, 14.2), (-71.5, -1848.0, 13.5), 46, 8), # held through DISHUNI: a 12 m/s drift, she only breathes closer
 # line 5 (11.85-13.81) "So raise the deula upward" - come back in and climb with it.
 # v13's exit ran (-70,-1890) to (-8,-1480) and crossed shipfar's beam at x -57, inside a hull
 # that spans x -90..-53: that is the fly-through at picture 11.9.  The camera now stays south of
 # her until it has swung east of x -41, then runs north past her in clear water.
 (11.85, (-66.0, -1930.0, 15.0), (-71.0, -1846.0, 14.0), 46, 8),
 (12.02, (-24.0, -1900.0, 17.0), (-30.0, -1700.0, 16.0), 44, 8),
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
 # Owner 2026-12-17: "many little things that could have made it more better is missing here...
 # fix it, whatever if you think you can fix". A motion scan of the whole delivered v12 file found
 # two dead stretches he never named, both DEADER than the pagoda hold he did name. This is the
 # worse one: frames 453-492 (out 20.46-22.26) run at a mean frame-to-frame difference of 1.62
 # against a film median of 5.12 -- 40 frames, 1.8 seconds, at a third of the film's normal motion.
 # The reason is that the Deula SHRINKS during its own naming line. The camera retreats from 134 m
 # to 174 m while the lens goes only 30 -> 32, so the 214-foot tower falls from 40.5% of frame
 # height to 33% and the rest is empty sand. The lens now reaches 46, which holds the retreat and
 # turns it into an 18% growth -- the same proportion as the White Pagoda push, which was rendered
 # and compared before it was kept. Base and kalasha both stay in frame with room above the flag:
 # at 174 m on a 46 mm lens the frame is 136 m tall for a 65 m tower.
 (20.51, (80.0, -154.0, 40.0),(0.0, 0.0, 32.0),    46, 10),    # base to kalasha in frame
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
 # Owner 2026-12-16: "at 24th to 25th second, the scene feels a bit stagnant just before White
 # Pagoda and while White Pagoda." He is right and it was two frozen keys: 23.10 and 24.64 held
 # the SAME camera, the same target and the same 210 mm for 1.54 s - thirty-seven identical frames
 # in the middle of the film's biggest reveal. The bracket times stay (they are LINEAR_AT, the
 # whip in and the whip out) but the hold between them is now a slow press astern: 46 m of creep
 # and 210 -> 222 mm across the hold, about 8 % of growth, so the pagoda is still rising out of
 # the sea while the words are spoken. The approach gets a small lateral drift for the same reason.
 (21.90, (-71.0, -2100.0, 16.0), (-6.0, -240.0, 52.0), 60, 6),    # she is whole; the white speck already above her
 (22.70, (-66.5, -2118.0, 17.4), (-14.0, -240.0, 50.0), 95, 6.5),   # 70 -> 95: the tower was 43 px wide here # it grows against the open sky
 (23.10, (-71.0, -2300.0, 30.0), (-45.0, -240.0, 22.0), 210, 7),    # 170 -> 210: owner 2026-12-10, the temple he could not see  # whip astern into the reveal
 # Owner 2026-12-17: "at 23rd second it feels like it's stuck or something". Measured on the v12
 # file, whole-frame movement runs 4.1-5.0 up to out 25.1 s and then drops to a flat 2.1-2.3 and
 # holds there for 1.3 s. The cause: across picture 23.10-24.64 the camera creeps 46 m at 2.05 km,
 # i.e. 2% closer, and the lens went 210 -> 222, a 6% growth over a second and a half. The boita's
 # rigging slides across the foreground, so the frame is not still - but the PAGODA, which is the
 # subject and the thing being named, does not move at all. The lens now carries 210 -> 250, so the
 # tower grows about a fifth through the hold and the name lands on something arriving rather than
 # on a photograph. Nothing else about the shot changes.
 # Owner 2026-12-18, on the v13 cut: "at 24 to 26 it feels like a stagnant video, the video
 # doesn't move properly."  The v13 lens push had already lifted this stretch from a mean
 # frame-to-frame difference of 2.1-2.3 to 4.4-6.1, against a film median of 5.12, so it is no
 # longer a dead hold - but he is still right, and the reason shows up in the geometry rather than
 # in the number.  BOTH subjects were pinned.  The boita sat at 33% right of centre at picture
 # 23.10 and at 33% right of centre at 24.64; the tower sat dead centre throughout.  Nothing
 # TRAVERSED the frame for a second and a half - the shot only grew, which after the 9-12.9 burst
 # that precedes it reads as a stop.
 #
 # The camera now drifts 5 m west and 100 m north instead of 2.4 m and 46 m, at 65 m/s - slower
 # than anything else in this film.  Because the boita is 530 m away and the tower 2060 m, that
 # small move is strongly parallactic: she slides from 33% to 72% right of centre and grows 22%
 # from the approach alone, while the tower holds the middle of the frame.  The lens is pulled back
 # from 250 to 244 so the TOWER's total growth stays at about 21%, exactly what it was in v13 - the
 # part he said was fixed is not touched, the movement is simply made real instead of a zoom.
 (23.55, (-72.6, -2271.0, 30.8), (-45.6, -240.0, 22.6), 219, 7),
 (24.10, (-74.5, -2236.0, 31.7), (-46.2, -240.0, 23.2), 231, 7),
 (24.64, (-76.0, -2200.0, 32.5), (-46.8, -240.0, 23.8), 244, 7),  # the White Pagoda over her rigging, still growing
 # The way home is 4.1 km and line 9 starts at 25.03, so the return rides the second spray veil
 # (finish.py WIPES) in the gap, exactly as the outward carry did at 5.62.
 # Owner 2026-12-09: this key sat 1.5 km out at sea, so the camera swung back over the water in
 # the middle of 'ଛୋଟ ଦ୍ୱାରରେ ଭକ୍ତଙ୍କ ଭିଡ଼ ଜମିଗଲା'. It is on land now, coming straight in to the front.
 # Owner 2026-12-16: "From the um, white pagoda scene to the next scene, it just abruptly lands on
 # the front door. Why the fuck? We know the people are not properly looking good and the face is
 # black. So maybe at a distance, or maybe we can blur a bit at the people."
 # It came out of the spray at 2.3 km and 210 mm, then fell from z 54 to z 9.5 and from 196 m out
 # to 34 m in 0.30 s - a landing, not a move. It now emerges already low and near the east face
 # with the door and the crowd in frame, and closes on them over 1.2 s as a push-in. The crowd is
 # held at f/3.5 and f/3.2 with focus on the doorway behind them, so the faces go soft rather than
 # being read one by one; build.py also lifts the skin and hair out of the black they crushed to.
 (25.10, (68.0, -104.0, 32.0), (16.0, -6.0, 13.0), 30, 7),
 (25.50, (48.0, -50.0, 16.0),  (15.0, 0.0, 8.2),   32, 3.5),   # 'ଛୋଟ ଦ୍ୱାରରେ' lands here
 (26.30, (40.0, -20.0, 11.0),  (14.8, 0.0, 7.4),   36, 3.2),   # in on the crowd, faces soft
 (27.40, (44.0, -20.0, 16.0), (16.0, 0.0, 9.00), 40, 6.5),    # 'ଜମିଗଲା': the whole crowd against the one small opening
 # Owner 2026-12-16, two faults in one beat:
 #   "at the 30th second exactly, how the fuck the next building has already been created? ଆଗରେ
 #    ଥାକ ଥାକ ଛାତର ହଲ୍ ଯୋଡ଼ନ୍ତୁ. At that period, the Jagamohan structure should be built, right?
 #    Why the fuck are there people and there are dancers when it is not even mentioned? Why are
 #    you showing them and then removing them?"
 # The Jagamohana's BUILD was already right - it assembles 28.15-30.45 and line 10 is picture
 # 28.04-30.38. The camera was the fault: keys 28.35 and 29.40 were pointed at the dancers for
 # exactly those seconds (a 2026-12-09 note put the dance at picture 28.05-30.54, which is line 10,
 # not the dance line), so the hall stacked itself off-screen and the lens came back at 29.70 to
 # find it finished. The dancers are moved to line 12 where they belong, in build.py and here, and
 # the lens now watches the Jagamohana go up course by course on its own line.
 # Stand-off matters here: sensor_fit AUTO on a 1080x1920 frame puts the 36 mm sensor on the LONG
 # axis, so frame width is d*20.25/lens. At 34 m on a 35 mm lens that is 20 m of width, and since
 # the deula's 34 m bada stands directly behind the Jagamohana on this sightline, the first pass
 # at these keys rendered as a flat wall of masonry with no building in it. The shot opens wide
 # enough to hold the deula AND the bare site in front of it, and closes as the hall fills it.
 (28.20, (86.0, -62.0, 26.0), (24.0, 0.0, 14.0),  30, 7),    # the site, bare: the first tier lands at 28.15
 (29.30, (66.0, -46.0, 20.0), (26.0, 0.0, 11.0),  30, 7),    # the tiered roofs stacking
 (30.45, (56.0, -38.0, 17.0), (28.0, 0.0, 12.0),  32, 7),    # the last pidha: it is complete on the beat, WHOLE in frame
 # tight for its name (label 30.92-32.25). Tight is also what keeps the dancers, who arrive at
 # 31.35 at x 46-57, outside the frame until the lens goes looking for them.
 (31.30, (60.0, -36.0, 18.0), (28.0, 0.0, 13.0),  32, 5.6),  # settle, the whole Jagamohana held while it is named
 # Owner 2026-12-16: "when it is said ନୃତ୍ୟ ଏବଂ ଭୋଗ ପାଇଁ ଜାଗା ନାହିଁ, at that period you should have
 # zoomed in the dancers and shown the creation of ନାଟ ମଣ୍ଡପ." ... and again the same round:
 # "the next line, ହେଲେ ନୃତ୍ୟ ଆଉ ଭୋଗ ପାଇଁ ଜାଗା ନାହିଁ. At that time, the camera comes to the dance
 # just before the voiceover comes. Sync the voiceover and the visuals."
 # Re-measured on the recording: ହେଲେ 32.66, ନୃତ୍ୟ 33.11, ଓ ଭୋଗ 33.72-33.84, ପାଇଁ 33.98, ଜାଗା 34.16,
 # ନାହିଁ 34.30. Checked on f782/f790: the camera was already down among the dancers at 32.58, half a
 # second before the word. Every key in the drop moves back by 0.45 s so the floor is reached ON
 # 'ନୃତ୍ୟ' and not before it, and the frame widens again onto the bhoga carriers at 'ଭୋଗ'.
 (32.45, (63.0, -38.0, 15.0), (32.0, -4.0, 11.0), 31, 5.6),  # held WHOLE while the name is on it, then the drop
 (33.05, (62.0, -26.0, 6.5), (51.0, -13.0, 3.6),  40, 4),    # down off the spire onto the floor
 (33.65, (58.0, -22.0, 5.0), (51.5, -13.0, 3.2),  50, 3.2),  # on the dancing, at the word
 (34.40, (62.0, -27.0, 6.5), (52.0, -11.0, 4.0),  42, 4),    # there is nowhere for them to go
 # line 13 (35.01-39.07): the two halls are raised on the line that names them. ନାଟମଣ୍ଡପ is spoken
 # at picture 37.14, ଭୋଗମଣ୍ଡପ at 38.16; build.py tops them out at 37.10 and 38.10.
 (35.30, (74.0, -40.0, 13.0), (54.0, -6.0, 8.0),  32, 7),    # widening off the dancers as the Natamandapa breaks ground
 (36.60, (84.0, -46.0, 18.0), (58.0, -4.0, 11.0), 30, 8),    # it rises behind them; the Bhogamandapa starts at 36.20
 (37.60, (94.0, -48.0, 20.0), (62.0, -3.0, 12.0), 30, 8),    # Natamandapa whole, named
 (38.70, (100.0, -44.0, 20.0), (72.0, -4.0, 11.0), 30, 8),   # Bhogamandapa whole, named
 (39.60, (102.0, -36.0, 23.0), (78.0, -10.0, 10.0), 28, 8),  # the row of four in line, turning away to the compound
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
 # Owner 2026-12-16: "the transition out of the Rosaghara should be smooth enough that it shows
 # you are getting out of the Rosaghara." Measured on f1212/f1222 (picture 50.50 / 50.92): a dark
 # top-down plane of roof jumping to a wide aerial in 0.42 s. The fault was angular, not spatial -
 # the 50.4 key stared straight down at the hearth and the next key looked north-west across the
 # compound, so the lens turned 115 degrees in ten frames, 288 deg/s. The exit is now four keys
 # instead of one: the camera backs off the pot, rises through the smoke hole in the roof
 # (x 82-87, y -82..-77, kerb at z 8.0 - it goes up the middle of it, so the kerb passes the lens
 # and you SEE the building being left), then swings out and climbs away. Peak rate 112 deg/s.
 (49.85, (84.4, -80.6, 5.4), (84.0, -85.0, 3.4), 28, 6),   # off the pot, the fire and the stack whole
 (50.35, (84.6, -79.3, 9.6), (83.0, -84.0, 2.0), 24, 8),   # up the smoke hole; the kerb crosses the frame
 (50.85, (87.0, -75.0, 17.5), (74.0, -72.0, 7.0), 22, 8),  # out on the roof, the compound beginning to show
 (51.35, (94.0, -96.0, 38.0), (50.0, -46.0, 15.0), 22, 8), # climbing away, the complex opening out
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
 # (50.80 / 51.30 replaced above by the four-key exit - see the 2026-12-16 note at 49.85)
 (52.20, (100, -155, 86),  (40, -22, 9),    22, 10),   # the complex opening out below
 # Owner 2026-12-16: the compound read as an empty desert here. At 175 m, aimed straight down a
 # 20 mm lens, the frame was 480 m of pale sand with the columns as scattered specks and no horizon
 # to read them against. The descent now runs lower and tilted up, so the sky is in the top third
 # and the ring crosses the frame in silhouette; by 55.6 the near arc is ~90 m out and reads as men,
 # horses and banners. Same move, same beats - at a height where there is something to look at.
 # The second dead stretch the scan found: frames 1270-1300 (out 57.36-58.76), 31 frames at a mean
 # of 2.03. The cause is different -- the camera REVERSES here. It runs out to its widest at 53.2
 # and comes back in, so its velocity passes through zero and the frame stops for a second and a
 # half under the "eighteen invasions" plate. Restaging the move would risk the shot, so the move
 # is untouched and the lens carries instead: 22 -> 25 -> 28 keeps the frame tightening straight
 # through the turn. It also takes back some of the empty sky, which was half the picture here (at
 # 307 m a 22 mm lens frames 502 m of height; 25 mm frames 442, and 28 mm at 260 m frames 334).
 (53.2, (140, -262, 132),  (20, -6, 12),    25, 11),   # the ring crosses frame in silhouette under open sky, not a map of sand
 (54.6, (128, -232, 86),   (24, -6, 10),    28, 11),   # dropping into them, the near columns coming up big
 (55.6, (112, -196, 42),  (34, -24, 16),   21, 11),   # the nearest rank fills the bottom of frame: men, horses and banners
 # Owner 2026-12-09: "when you are building the walls, Pacheri, where the fuck is it visible?" and
 # "inside wall is kurma beda, outside wall is Meghanada Pachir - how would people know?". The two
 # names come up at picture 55.1 and 57.5, and the camera was 110-150 m up: at that height a 5 m
 # laterite ring is a pencil line and the two walls are indistinguishable. So the dive that used to
 # lift AWAY now goes DOWN to wall height, stands between the two rings for the inner name, then
 # crosses the gap and stands outside the outer one - the same continuous move, re-aimed.
 (56.45, (62, -104, 34),   (28, -52, 9),    26, 10),   # the dive: down the gap between the two rings
 # Owner 2026-12-16: "the building of the Pacheri, the Kurmabeda and Meghanatha Pacheri, zoom, the
 # camera movement, the zooming should be good, should be just above it, not like exactly uh, so
 # close that we are not even able to see the pacheris or the walls getting built. It should be bit
 # above, right?"
 # He is exactly right about the geometry. The Kurma Bedha ring is 92 x 90 m and the Meghanada
 # Pacheri 128 x 196 m, and the lens was sitting at z 12.5 INSIDE the inner ring and then z 22.5
 # beside the outer one - from there a wall is a flat face filling the frame and you cannot tell a
 # ring is closing at all. The builds themselves are correctly timed (kurma 55.25-57.40, megha
 # 57.0-59.6, against line 18 at picture 55.13-59.95); only the altitude was wrong. The lens now
 # rises with each ring as it runs out, holding it in plan but still at an angle - "bit above", not
 # a map - so you watch each course chase itself round the corner and close.
 (57.30, (66.0, -104.0, 42.0), (6.0, -26.0, 6.0),  28, 10),  # above the Kurma Bedha as it runs out
 (58.40, (80.0, -140.0, 58.0), (2.0, -18.0, 5.0),  26, 11),  # climbing as the Meghanada Pacheri starts
 (59.50, (86.0, -164.0, 64.0), (4.0, -14.0, 5.0),  26, 11),  # both rings closed, one inside the other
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
 # ———— Owner 2026-12-16, the one stretch he marked as broken ————
 # "everything else till 14 second is so good, really perfect. But from 1 minute 14th or 15 second
 #  to the next scene to 18th second, it becomes clumsy. You shown the bicep archer from the top,
 #  then you come to the doorway again to enter the camera. That shaking and everything looks very
 #  hectic and not so good. Just go through that or go above that... Do one camera movement."
 # and: "ଆଉ ଚୂଡ଼ାରେ ଅଷ୍ଟଧାତୁର ନୀଳଚକ୍ର ବସାନ୍ତୁ. When ଚୂଡ଼ାରେ comes, you should have come to the ଚୂଡ଼ା
 #  itself instead of below. So there is a delay, not so much properly synced."
 #
 # What was there: a wide at 70.8 looking down at the step site, a hold at 71.6, then the lens
 # dived back to z 4.6 to thread the Lion Gate's 8 m opening at 72.05-72.70 (the fix for the two
 # black frames the pop scan found), then climbed 107 m to the spire. Five direction changes and
 # two height reversals in two and a half seconds - exactly the "come down to the doorway again"
 # he describes - and the Nilachakra did not reach the frame until picture 73.17 although 'ଚୂଡ଼ାରେ'
 # is spoken at 72.18.
 #
 # Word onsets measured on the recording (300-900 Hz nuclei, VO/1.083886):
 #   ସିଂହଦ୍ୱାର 69.54-70.55 · ଆଉ ବାଇଶି ପାହାଚ ଯୋଡ଼ନ୍ତୁ 70.71-71.92 · ଚୂଡ଼ାରେ 72.18 · ନୀଳଚକ୍ର 73.65 · ବସାନ୍ତୁ 74.23
 #
 # What replaces it: ONE crane, from the chariot up and in from the north-east, never reversing.
 # The gate is seen whole from outside and above (no pass through the opening, so no stone can
 # cross the lens); the flight of 22 steps comes up beneath it; then the camera tilts up the gandi
 # and flies in to the chuda, arriving on the word. Sight-line checked: from x 146, y -54, z 30 the
 # ray to the top step crosses the Meghanada Pacheri (x 128, coping z 8.4) at y -30, z 17.6 - nine
 # metres of clear air over the wall and twenty-three north of the gate's jamb.
 # Owner 2026-12-16: 'from 1 minute 14th or 15 second to the next scene to 18th second, it becomes
 # clumsy ... Do one camera movement.'  Rebuilt as a single north-east crane off the chariot.
 # Then measured the word: 'singhadwara' lands at picture 69.54-70.55, and the first cut of this
 # crane still had the frame on the rath at 69.6 and only reached the gate at ~70.3 - the same late
 # arrival he objected to on 'chudare'.  So the lift now starts on the held close-up at 68.20 and
 # the gate owns the frame from 69.6: at 69.60 it is 95 m out on a 40 mm lens, 180 x 424 px.
 (68.20, (251.0, -14.0, 8.0),  (214.0, 0.0, 6.0),  52, 6),   # widening off the Lord, the chariot still fills it
 (69.00, (238.0, -26.0, 14.0), (184.0, -1.0, 8.5), 38, 7),   # lifting off the chariot onto the road, the gate ahead
 (69.60, (214.0, -38.0, 20.0), (140.0, -2.0, 11.0),40, 8),   # 'singhadwara' 69.54: the Lion Gate takes the frame
 (70.20, (190.0, -45.0, 23.0), (131.0, -2.0, 11.0),44, 8),   # closing on it: whole, three-quarter, from above
 (70.80, (176.0, -49.0, 25.0), (122.0, -4.0, 9.5), 46, 8),   # 'baisi pahacha' 70.71: the foot of the gate
 (71.25, (168.0, -50.0, 26.0), (114.0, -5.0, 8.0), 48, 8),   # closing; the flight of steps comes up under it
 # The aim used to sit on the foot of the steps at z 3 and then jump to the chuda at z 56 in ten
 # frames.  Measured on the evaluated curve that was a 201 deg/s snap - and the owner's word for
 # this exact stretch was 'hectic'.  Raising the aim to z 12 while the steps are still in frame,
 # and taking the camera back and up instead of standing still and craning the head, turns the
 # same reveal into a 85 deg/s glide that still lands the chuda on 'ଚୂଡ଼ାରେ' at 72.18.
 (71.90, (142.0, -48.0, 27.0), (104.0, -3.0, 20.0), 34, 8),  # the twenty-second course lands, gate and whole flight in frame
 (72.30, (150.0, -60.0, 45.0), (18.0, -8.0, 56.0), 54, 8),   # up the gandi to the chuda, on 'ଚୂଡ଼ାରେ'
 (72.95, (96.0, -41.0, 46.0),  (4.0, -3.0, 64.0), 60, 8),    # flying in along the spire
 (73.60, (48.0, -33.0, 66.0),  (0, 0, 68.2),  66, 6),        # the eight-metal wheel, on 'ନୀଳଚକ୍ର'
 (74.45, (30.0, -31.0, 68.4),  (0, 0, 68.2),  62, 5.6),      # settling onto it, on 'ବସାନ୍ତୁ'
 # the hold used to be two identical keys - the same stagnation he caught at the White Pagoda.
 (75.30, (26.0, -33.0, 67.8),  (0, 0, 68.0),  58, 5.6),      # a slow drift around the wheel to the end of the line
 # Owner 2026-12-16: "why he is like flying on the air... until he has reached the Patitapavana
 # near, it is looking good. No need to change after 1 minute 24 or 25 second." VO 84-85 is picture
 # 77.5-78.4, so this key, and only this key, moves: 77.6 downward is left exactly as it was.
 # build.py now puts him ON the stone instead of 2.5-3.4 m clear of it (the old clamp used the
 # corner diagonal, not the face he actually climbs) and at 1.5 m/s instead of 5.3, so at 76.2 he
 # is at z 54.4 and x 7.3, not z 55.1 and x 9.7. The lens follows him there.
 (75.80, (24, -22, 60.0),  (7.0, .3, 55.2),  42, 5.6),  # coming off the wheel to find him on the gandi
 (76.2, (19, -12, 53.6),   (7.3, .3, 54.4),  50, 5.6),   # the sevayat climbing, close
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
LINEAR_AT = (5.62, 5.98, 6.14, 22.70, 23.10, 24.64, 25.10)   # 6.14 added with the new veil exit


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
    # Owner 2026-12-16: "the transition, the movements, those need to be fixed."  The rule above
    # judges a key by how fast the CAMERA travels through it and then clamps all three channels at
    # once, which misses the commonest overshoot of all: the AIM reversing while the camera glides
    # on.  Auditing the EVALUATED curves frame by frame (not the straight lines between keys) found
    # the aim leaving the bracket its own neighbours set by up to 39 m - at picture 63.6 it flew
    # 39 m past the chariot and drifted back; at 71.75, between the steps at z 3 and the chuda at
    # z 56, it dipped to z -7.09, seven metres UNDER the ground, and came out of the dip at
    # 178 deg/s.  That dip sits exactly where the owner said the film "becomes clumsy".
    # The fix is per-channel and surgical: a key is clamped only in the one channel that actually
    # reverses there, so a key that travels straight through keeps its continuous-velocity AUTO
    # handle and nothing is flattened that was gliding.
    # Rather than guess which keys overshoot from a rule, MEASURE it: walk the evaluated curve
    # between each key's neighbours, and where it leaves the bracket those three keys set by more
    # than 0.6 m, clamp the single worst key and look again.  One channel of one key at a time, so
    # a key that travels straight through keeps its continuous-velocity AUTO handle and nothing
    # that was gliding is flattened.  This took the film from 69 overshooting keys to 2.
    for idb in (cam, tgt):
        for fc in fcurves(idb.animation_data.action):
            if 'location' not in fc.data_path: continue
            for _round in range(40):
                ks = sorted(fc.keyframe_points, key=lambda k: k.co[0]); worst = None
                for i in range(1, len(ks) - 1):
                    if ks[i].interpolation != 'BEZIER' or ks[i].handle_left_type == 'AUTO_CLAMPED': continue
                    f0_, f2_ = int(round(ks[i - 1].co[0])), int(round(ks[i + 1].co[0]))
                    vs = [ks[j].co[1] for j in (i - 1, i, i + 1)]; lo_, hi_ = min(vs), max(vs)
                    d_ = max(max(lo_ - fc.evaluate(fr), fc.evaluate(fr) - hi_) for fr in range(f0_, f2_ + 1))
                    if d_ > .6 and (worst is None or d_ > worst[0]): worst = (d_, i)
                if worst is None: break
                k_ = ks[worst[1]]; k_.handle_left_type = k_.handle_right_type = 'AUTO_CLAMPED'; fc.update()
