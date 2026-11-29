"""Video 3 v2 timing: every event keyed to the measured voice (Whisper chunks, film4/asr_chunks.txt).
WB / WD: (new_t, old_t) anchors for the Blender story and the desk section. new = final film time, old = render time."""
import numpy as np
WB = [(0, 0), (6.68, 6.68), (7.6, 7.6), (11.15, 9.45), (12.95, 10.95), (14.35, 11.3), (16.29, 14.2), (16.91, 14.45),
      (17.6, 15.6), (18.75, 17.3), (19.6, 17.95), (20.35, 18.55), (20.95, 19.25), (22.0, 20.3), (23.6, 22.7), (24.2, 23.17)]
WD = [(23.6, 22.5), (24.1, 23.0), (26.1, 23.4), (27.55, 23.95), (28.3, 24.55), (28.95, 25.1), (29.5, 27.05), (30.9, 27.9),
      (32.0, 28.7), (32.55, 29.3), (33.3, 30.4), (33.5, 31.4), (34.67, 31.9), (35.3, 33.25), (37.25, 34.45), (38.95, 37.05),
      (41.0, 38.3), (41.9, 38.8), (43.0, 40.05), (46.56, 43.15), (47.12, 43.75), (47.7, 44.4), (48.4, 45.05), (49.75, 45.9), (50.2, 46.2),
      (50.6, 47.2), (52.0, 48.8), (52.7, 49.5), (53.1, 49.9), (53.3, 50.1), (54.6, 52.05), (55.3, 52.45), (56.0, 53.8),
      (57.6, 55.6), (63.9, 63.9)]
HAND0, HAND1 = 23.6, 24.1          # wet hand-off Blender -> desk (new time)
def _m(tab, x, inv=False):
    a = np.array(tab, float); n, o = (a[:, 1], a[:, 0]) if inv else (a[:, 0], a[:, 1])
    return float(np.interp(x, n, o))
def wb(t): return _m(WB, t)                   # new -> old (Blender)
def wd(t): return _m(WD, t)                   # new -> old (desk)
def old_to_new(s):                            # for the score: old cue time -> new time
    return _m(WB, s, inv=True) if s < 22.5 else _m(WD, s, inv=True)
