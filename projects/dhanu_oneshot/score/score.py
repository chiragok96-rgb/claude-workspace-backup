# Dhanu — original score. Raga Bhairav on D (the dawn raga): D Eb F# G A Bb C#.
# A tanpura-ish drone under everything, a bansuri-shaped flute line, one erhu phrase for the
# question, a gong at the dawn and a temple bell on the name.
import sys, os
sys.path.insert(0, '/home/user/lemomo-ai/lemo-opuscar')
import numpy as np, soundfile as sf
from core.audio import sampler as S
from core.audio.sfx import SR, add, limit

DUR = 49.0
ev = []

# ── the drone: cellos on Sa and Pa, laid in long overlapping breaths
for t0 in np.arange(0, DUR, 7.0):
    ev.append((float(t0), 'cellos', 'D2', 8.0, .26, -.25, .9))
    ev.append((float(t0) + .6, 'cellos', 'A2', 7.4, .20, .25, .9))

# ── the tanpura: harp, Sa Pa Sa' falling, once every two seconds, very soft
for i, t0 in enumerate(np.arange(0.2, DUR - 1, 2.0)):
    for j, p in enumerate(['D3', 'A3', 'D4', 'D3']):
        ev.append((float(t0) + j * .13, 'harp', p, 1.6, .17 + .03 * (j == 0), -.1 + .2 * (j % 2), .85))

M = 'flute'
def line(notes, pan=.0, inst=M, g=1.0):
    for (t0, p, d, v) in notes:
        ev.append((t0, inst, p, d, v, pan, g))

# 0–11  she is leaving: a long fall, Sa at the bottom
line([(1.2,'A4',2.4,.40), (3.9,'G4',1.5,.36), (5.6,'F#4',1.9,.36),
      (7.8,'Eb4',1.6,.34), (9.6,'D4',2.6,.32)], pan=-.12)

# 11.5–14.3  the question: erhu, and it does not come home
line([(11.7,'D4',1.1,.36), (12.9,'Eb4',1.0,.36), (14.0,'F#4',1.7,.38)], pan=.18, inst='erhu', g=.95)

# 14.6–17  Yashoda: the warm neighbour note
line([(14.8,'A4',1.5,.38), (16.4,'Bb4',1.0,.36), (17.5,'A4',1.8,.34)], pan=-.1)

# 17.6–23  our own homes: low and plain
line([(19.3,'D4',2.0,.34), (21.4,'F#4',1.8,.33)], pan=.1)

# 23–27  the son eats
line([(23.2,'A4',2.0,.36), (25.3,'G4',1.5,.34), (26.9,'F#4',1.6,.32)], pan=-.14)

# 27.4  dawn
ev.append((27.3, 'gong', None, None, .34, 0, 1.0))
line([(28.6,'D5',2.0,.40), (30.7,'C#5',1.5,.38), (32.3,'Bb4',1.6,.36), (34.0,'A4',2.4,.34)], pan=.08)

# 35.1  the name
ev.append((35.0, 'tubular_bells', 'D4', 3.4, .40, .12, 1.0))
ev.append((35.1, 'hand_chimes', 'A5', 2.6, .26, -.2, 1.0))

# 37.3–41  the three foods: quick harp figures, one per food
for k, (t0, ps) in enumerate([(37.4, ['D4','F#4','A4']), (38.6, ['F#4','A4','D5']), (39.9, ['A4','D5','F#5'])]):
    for j, p in enumerate(ps):
        ev.append((t0 + j * .17, 'harp', p, 1.1, .30, -.25 + k * .25, 1.0))

# 41.5–44  she comes back
ev.append((41.5, 'tubular_bells', 'A3', 3.0, .34, -.14, 1.0))
line([(41.8,'A4',1.6,.40), (43.4,'D5',2.0,.40)], pan=.0)

# 44.2–48.6  only his mother's son: one long Sa, and the drone left alone
line([(44.6,'D4',3.2,.34), (47.0,'D4',2.0,.26)], pan=-.06)
ev.append((44.3, 'hand_chimes', 'D5', 3.0, .20, .22, 1.0))

mix = S.render(ev, dur=DUR)
mix = S.room(mix, size=.52, mix=.20)

# a slow swell under the dawn, and a fade at both ends
n = len(mix); t = np.arange(n) / SR
env = np.ones(n)
env *= np.clip(t / 1.2, 0, 1)
env *= np.clip((DUR - .4 - t) / 2.2, 0, 1)
env *= 1 + .22 * np.clip((t - 27.0) / 4.0, 0, 1) * np.clip((40.0 - t) / 6.0, 0, 1)
mix *= env[:, None]
mix = limit(mix, .92)
sf.write('/home/user/dhanu/score/score.wav', mix.astype(np.float32), SR)
print('score written', mix.shape, mix.shape[0] / SR, 's')
