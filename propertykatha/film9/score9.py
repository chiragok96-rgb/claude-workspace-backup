"""film9 (Mutation / Patta / Bhulekh) - original score + foley, written to picture.

Every musical turn sits on a turn in the film: the bank refusing at 3.34, the reason landing at 6.3,
the pen correction at 12.3-15.4, the offices rising at 16.3 and 18.3, the case opening at 22.3, the
objection at 29.4, the rejection stamp at 33.6, the hero beat at 35.3, the three steps at 40.6 /
45.6 / 51.0, and the record coming back in his name at 52.6 - which is where the mode turns major
and stays there.

Music: FluidSynth + MuseScore General (sitar and tanpura drone, santoor, bansuri, strings, light
tabla from the GM kit). Foley: synthesised here, nothing sampled.
Writes audio/music.wav and audio/sfx.wav (48 kHz stereo float32).   Run: python3 score9.py
"""
import os, subprocess, numpy as np, mido
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

HERE = os.path.dirname(os.path.abspath(__file__))
AD = os.path.join(HERE, "audio"); os.makedirs(AD, exist_ok=True)
SR = 48000; DUR = 66.30; N = int(SR * DUR)
SF = "/usr/share/sounds/sf3/MuseScore_General.sf3"
rng = np.random.default_rng(9)

# ============================================================== the score
#  ch:  0 santoor   1 strings   2 cello   3 contrabass   4 sitar   5 tanpura drone
#       6 bansuri   7 harp      8 timpani  9 kit        10 choir  11 vibraphone
PROG = {0: 15, 1: 48, 2: 42, 3: 43, 4: 104, 5: 104, 6: 73, 7: 46, 8: 47, 10: 52, 11: 11}
PAN  = {0: 48, 1: 64, 2: 58, 3: 64, 4: 82, 5: 64, 6: 72, 7: 44, 8: 64, 9: 64, 10: 64, 11: 86}
VOL  = {0: 96, 1: 92, 2: 96, 3: 98, 4: 86, 5: 70, 6: 104, 7: 88, 8: 100, 9: 92, 10: 72, 11: 84}
SAN, STR, VC, CB, SIT, TAN, BAN, HRP, TIM, KIT, CHO, VIB = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
EV = []
TPS = 480
def T(s): return int(round(s * TPS))
def note(ch, t, dur, pitches, vel):
    for p in (pitches if isinstance(pitches, (list, tuple)) else [pitches]):
        EV.append((T(t), 1, mido.Message('note_on', channel=ch, note=int(p), velocity=int(max(1, min(127, vel))))))
        EV.append((T(t + dur), 0, mido.Message('note_off', channel=ch, note=int(p), velocity=0)))
def cc(ch, t, num, val):
    EV.append((T(t), 0, mido.Message('control_change', channel=ch, control=num, value=int(max(0, min(127, val))))))
def ramp(ch, t0, t1, v0, v1, num=11, steps=20):
    for i in range(steps + 1):
        k = i / steps; cc(ch, t0 + (t1 - t0) * k, num, v0 + (v1 - v0) * k)
for ch in list(PROG) + [KIT]:
    if ch in PROG: EV.append((0, -1, mido.Message('program_change', channel=ch, program=PROG[ch])))
    cc(ch, 0, 7, VOL[ch]); cc(ch, 0, 10, PAN[ch]); cc(ch, 0, 11, 100); cc(ch, 0, 91, 36)

BPM = 84.0
BEAT = 60.0 / BPM          # 0.714 s
BAR = BEAT * 4             # 2.857 s
# D minor through the problem, D major from the moment the record comes back in his name
Dm = [50, 53, 57]; Bb = [46, 50, 53]; F = [41, 45, 48]; C = [48, 52, 55]; Gm = [43, 46, 50]
DM = [50, 54, 57]; G = [43, 47, 50]; A = [45, 49, 52]

def drone(t0, t1, vel=52, root=38):
    """the tanpura: the one thing that runs under the whole film"""
    t = t0
    while t < t1 - 0.4:
        for i, p in enumerate((root, root + 7, root + 12, root + 7)):
            if t + i * 0.42 >= t1 - 0.3: break
            note(TAN, t + i * 0.42, 2.6, p, vel + (6 if i == 2 else 0))
        t += 1.70
drone(0.0, 66.0)

def santoor(t0, t1, scale, step=BEAT / 2, vel=58, oct_=0, seed=1):
    """a santoor figure that wanders inside the chord instead of running a scale"""
    r = np.random.default_rng(seed); t = t0; i = 0
    shape = [0, 2, 1, 3, 2, 4, 3, 2]
    pool = [p + 12 * oct_ for p in scale] + [p + 12 + 12 * oct_ for p in scale]
    while t < t1:
        p = pool[shape[i % len(shape)] % len(pool)]
        note(SAN, t, step * 1.6, p, vel + int(r.integers(-6, 7)))
        t += step; i += 1

def tabla(t0, t1, vel=76, dense=True):
    """GM has no tabla; low and high bongo with a muted conga is the nearest honest thing, and at
    this level under a voice it reads as a hand drum, which is all it has to do"""
    t = t0; i = 0
    while t < t1 - 0.05:
        b = i % 8
        if b in (0, 3, 6): note(KIT, t, 0.12, 61, vel)                 # low bongo - the bass stroke
        if b in (2, 4, 7): note(KIT, t, 0.10, 60, vel - 14)            # high bongo
        if dense and b in (1, 5): note(KIT, t, 0.08, 62, vel - 26)     # muted conga, the fill
        t += BEAT / 2; i += 1

def phrase(ch, t0, notes, vel=86, leg=1.25):
    """a melodic phrase as (offset-in-beats, length-in-beats, pitch)"""
    for off, ln, p in notes:
        note(ch, t0 + off * BEAT, ln * BEAT * leg, p, vel)

# ---- 0.00-3.30  he bought land. Open, warm, unhurried ------------------------------------------
santoor(0.10, 3.30, Dm, BEAT / 2, 54, 0, seed=3)
note(STR, 0.05, 3.2, [38, 45, 50], 46); ramp(STR, 0.05, 2.0, 60, 92)
phrase(BAN, 0.55, [(0, 2, 69), (2, 1, 72), (3, 1.4, 74), (4.4, 2, 72)], 84)
note(HRP, 0.08, 1.4, [50, 57, 62], 62); note(HRP, 1.80, 1.4, [53, 57, 65], 58)
note(CB, 0.05, 2.8, 38, 72)
note(SIT, 2.05, 1.1, [62, 69], 64)                 # registry done: one bright sitar stroke

# ---- 3.34-6.30  the bank refuses. The floor drops out ------------------------------------------
note(TIM, 3.34, 1.6, 38, 104); note(CB, 3.34, 2.9, 34, 92); note(VC, 3.36, 2.8, [41, 46], 80)
note(STR, 3.34, 2.9, [34, 41, 46], 58); ramp(STR, 3.34, 5.9, 86, 54)
phrase(BAN, 3.90, [(0, 1.5, 65), (1.5, 1, 63), (2.5, 2.2, 62)], 76)
note(SAN, 5.60, 0.9, [46, 53], 48)

# ---- 6.33-9.60  the reason: the old name is still on the patta ---------------------------------
note(TIM, 6.36, 1.2, 33, 96)
note(CB, 6.36, 3.1, 33, 86); note(VC, 6.40, 3.0, [45, 50], 70)
note(CHO, 6.45, 2.9, [57, 62, 65], 48); ramp(CHO, 6.45, 9.3, 40, 84)
santoor(7.30, 9.45, Bb, BEAT, 44, 0, seed=5)
phrase(BAN, 7.60, [(0, 2, 70), (2, 1.4, 69)], 72)

# ---- 9.64-16.40  what he assumed, and the pen that cannot do it --------------------------------
note(STR, 9.70, 2.4, [38, 45, 50], 52); ramp(STR, 9.70, 11.9, 54, 86)
santoor(9.80, 12.20, Dm, BEAT / 2, 52, 0, seed=7)
tabla(10.10, 12.10, 62, dense=False)
# the red pen strikes: a rising line that promises a resolution
phrase(SAN, 12.30, [(0, .5, 62), (.5, .5, 65), (1, .5, 69), (1.5, .5, 72)], 72)
note(VIB, 13.35, 1.3, [74, 81], 64)                            # his name, written in
phrase(SAN, 13.40, [(0, .5, 69), (.5, .5, 72), (1, .5, 74), (1.5, 1.4, 77)], 70)
note(STR, 13.30, 1.9, [41, 45, 48], 68); ramp(STR, 13.30, 15.0, 90, 104)
# and the correction is struck out: the same line, inverted, landing a semitone under where it left
note(TIM, 14.78, 1.1, 38, 92)
phrase(SAN, 14.80, [(0, .5, 76), (.5, .5, 72), (1, .5, 68), (1.5, 1.6, 65)], 76)
note(VC, 14.80, 1.7, [41, 46], 84); note(CB, 14.80, 1.7, 34, 88)
note(STR, 15.00, 1.5, [34, 41, 46], 72)
note(CHO, 15.30, 1.3, [53, 58, 62], 44)

# ---- 16.14-22.25  registry is only the beginning: the process starts moving --------------------
note(SIT, 16.20, 1.3, [50, 57, 62], 72)
note(HRP, 16.30, 1.6, [38, 45, 50, 57], 70)                    # the sub-registrar office rises
note(HRP, 18.30, 1.6, [41, 48, 53, 60], 70)                    # the tahasil rises
santoor(16.40, 22.20, Dm, BEAT / 2, 54, 0, seed=11)
tabla(17.20, 22.20, 72)
note(CB, 16.30, 2.5, 38, 76); note(CB, 18.90, 3.2, 41, 74)
phrase(BAN, 17.10, [(0, 1.5, 69), (1.5, 1, 72), (2.5, 1.5, 74), (4, 2, 72)], 86)
phrase(BAN, 19.70, [(0, 1, 74), (1, 1, 77), (2, 2.2, 79)], 84)   # Form 3 crossing

# ---- 22.37-29.30  the case opens. Steady, procedural, patient ----------------------------------
santoor(22.40, 29.20, Gm, BEAT / 2, 50, 0, seed=13)
tabla(22.40, 29.20, 70)
note(CB, 22.40, 3.0, 43, 74); note(CB, 25.50, 3.6, 38, 72)
note(STR, 22.45, 6.6, [43, 50, 55], 46); ramp(STR, 22.45, 29.0, 72, 60)
phrase(BAN, 23.00, [(0, 2, 70), (2, 1, 69), (3, 2, 67)], 78)
phrase(BAN, 26.50, [(0, 1.5, 65), (1.5, 1.5, 67), (3, 2.2, 70)], 76)
note(SIT, 24.05, 1.0, [55, 62], 62)                            # the register entry

# ---- 29.42-35.20  the objection, the months, the rejection -------------------------------------
note(CB, 29.45, 3.0, 32, 88); note(VC, 29.50, 3.0, [44, 49], 76)
note(STR, 29.45, 4.0, [32, 39, 44], 58); ramp(STR, 29.45, 33.4, 64, 100)
santoor(29.60, 31.80, Bb, BEAT, 44, 0, seed=17)
tabla(29.60, 31.85, 64, dense=False)
# the months: the same two notes, over and over, going nowhere
for i in range(5):
    t0 = 31.95 + i * 0.26
    note(VIB, t0, 0.22, [62 - i, 69 - i], 60 - i * 4)
note(STR, 32.00, 1.6, [39, 44, 49], 70)
# the order: everything stops
note(TIM, 33.58, 1.6, 31, 112); note(CB, 33.58, 2.2, 31, 100)
note(STR, 33.58, 2.0, [31, 38, 43], 84)
note(CHO, 33.70, 1.9, [50, 55, 58], 56)

# ---- 35.38-38.90  the hero beat: weight, and one held note ------------------------------------
note(CB, 35.45, 3.4, 33, 84); note(VC, 35.50, 3.3, [45, 50], 82)
note(STR, 35.45, 3.4, [33, 45, 50], 62); ramp(STR, 35.45, 38.7, 74, 96)
phrase(BAN, 35.80, [(0, 3.4, 69)], 92)
note(SAN, 37.60, 1.0, [57, 62], 54)

# ---- 39.02-40.45  so, after the registry: a breath, then the lift ------------------------------
note(HRP, 39.10, 1.3, [38, 45, 50, 57], 76)
santoor(39.20, 40.45, Dm, BEAT / 2, 52, 0, seed=19)
note(CB, 39.10, 1.5, 38, 74)

# ---- 40.61-55.20  the three steps. One motif, a step higher each time --------------------------
STEP = [(0, 1, 0), (1, 1, 3), (2, 2.4, 7)]            # the shape, in semitones above the root
for i, (t0, t1, root, ch) in enumerate(((40.70, 45.45, 62, Dm), (45.70, 50.90, 65, F), (51.00, 52.55, 69, Gm))):
    santoor(t0, t1 - 0.1, ch, BEAT / 2, 52, 0, seed=23 + i)
    tabla(t0 + 0.3, t1 - 0.15, 72)
    note(CB, t0, min(3.0, t1 - t0), ch[0] - 12, 76)
    phrase(BAN, t0 + 0.25, [(o, l, root + s) for o, l, s in STEP], 88)
    note(HRP, t0, 1.2, [p - 12 for p in ch] + [ch[0]], 66)
phrase(BAN, 43.20, [(0, 1, 69), (1, 1, 67), (2, 2, 65)], 80)
phrase(BAN, 48.10, [(0, 1, 72), (1, 1, 70), (2, 2.2, 69)], 80)

# ---- 52.60-55.20  the record comes back in his name. D major, and it stays ---------------------
note(TIM, 52.62, 1.4, 38, 92)
note(HRP, 52.62, 2.0, [38, 45, 50, 54, 57], 84)
note(STR, 52.62, 2.6, [38, 50, 54, 57], 62); ramp(STR, 52.62, 55.1, 80, 104)
note(CHO, 52.70, 2.4, [57, 62, 66], 58)
santoor(52.75, 55.10, DM, BEAT / 2, 58, 0, seed=29)
tabla(52.80, 55.10, 76)
phrase(BAN, 52.90, [(0, 1.4, 74), (1.4, 1, 78), (2.4, 2.2, 81)], 94)
note(SIT, 52.64, 1.5, [50, 57, 62, 66], 76)

# ---- 55.34-59.15  check the patta after the registry: plain, certain ---------------------------
santoor(55.40, 59.10, DM, BEAT / 2, 54, 0, seed=31)
tabla(55.40, 59.10, 74)
note(CB, 55.40, 3.0, 38, 78)
note(STR, 55.40, 3.7, [38, 45, 50, 54], 56); ramp(STR, 55.40, 59.0, 86, 76)
phrase(BAN, 55.70, [(0, 2, 69), (2, 1.2, 71), (3.2, 2, 74)], 86)

# ---- 59.36-66.30  save it, follow, and let it loop ---------------------------------------------
note(HRP, 59.42, 1.8, [38, 45, 50, 54, 57], 78)
santoor(59.50, 64.40, DM, BEAT / 2, 50, 0, seed=37)
tabla(59.60, 62.20, 66, dense=False)
note(CB, 59.42, 3.0, 38, 72); note(CB, 62.40, 3.2, 38, 76)
phrase(BAN, 60.00, [(0, 1.5, 74), (1.5, 1, 72), (2.5, 2, 69)], 84)
note(STR, 62.35, 3.9, [38, 45, 50, 54], 58); ramp(STR, 62.35, 66.0, 92, 40)
note(CHO, 62.40, 3.6, [57, 62, 66], 54)
note(SIT, 62.38, 2.2, [50, 57, 62, 66], 78)
phrase(BAN, 62.90, [(0, 2, 81), (2, 3, 78)], 88)
note(HRP, 65.10, 1.1, [38, 50, 57], 56)

# ============================================================== render the MIDI
mid = mido.MidiFile(ticks_per_beat=TPS); tr = mido.MidiTrack(); mid.tracks.append(tr)
tr.append(mido.MetaMessage('set_tempo', tempo=1000000))          # 1 tick = 1 ms-ish: TPS ticks/second
last = 0
for tick, order, msg in sorted(EV, key=lambda e: (e[0], e[1])):
    tr.append(msg.copy(time=tick - last)); last = tick
MIDP = os.path.join(AD, "score9.mid"); mid.save(MIDP)
RAW = os.path.join(AD, "music_raw.wav")
subprocess.run(["fluidsynth", "-ni", "-F", RAW, "-r", str(SR), "-g", "0.80", "-R", "1", SF, MIDP],
               check=True, capture_output=True)
sr, M = wavfile.read(RAW)
M = M.astype(np.float64)
if M.ndim == 1: M = np.stack([M, M], 1)
if M.dtype != np.float64: M = M.astype(np.float64)
if np.abs(M).max() > 1.5: M = M / 32768.0
M = np.pad(M, ((0, max(0, N - len(M))), (0, 0)))[:N]

# ============================================================== foley
def tt(d): return np.arange(int(SR * d)) / SR
def noise(d): return rng.standard_normal(int(SR * d))
def lp(x, f, o=4):  return sosfilt(butter(o, f / (SR / 2), 'low',  output='sos'), x)
def hp(x, f, o=4):  return sosfilt(butter(o, f / (SR / 2), 'high', output='sos'), x)
def bp(x, a, b, o=4): return sosfilt(butter(o, [a / (SR / 2), min(0.99, b / (SR / 2))], 'band', output='sos'), x)

def paper(d=0.5, a=700, b=4800):
    """a sheet moving: filtered noise with a few crackles riding on it"""
    t = tt(d); x = bp(noise(d), a, b) * (np.exp(-t * 7) * 0.8 + 0.2)
    k = rng.random(len(t)) > 0.9985
    x += np.where(k, rng.standard_normal(len(t)) * 1.6, 0) * np.exp(-t * 3)
    return x * np.hanning(len(x)) ** 0.3

def pen(d=0.55, f=2600):
    """a nib dragged across paper - fine, dry, slightly uneven"""
    t = tt(d)
    g = 1 + 0.45 * np.sin(2 * np.pi * 11 * t + rng.random() * 6)
    return bp(noise(d), f * 0.45, f * 2.4) * g * np.minimum(1, t * 40) * np.exp(-np.maximum(0, t - d * 0.8) * 26)

def thump(d=0.6, f=72, bright=0.55):
    """a stamp coming down on a desk: the wood, then the ink pad"""
    t = tt(d)
    body = np.sin(2 * np.pi * f * t * (1 + 0.9 * np.exp(-t * 42))) * np.exp(-t * 15)
    click = lp(noise(d), 2600) * np.exp(-t * 60) * bright
    return body + click

def whoosh(d=0.8, f=1500, q=0.7):
    t = tt(d); e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    return bp(noise(d), f * (1 - q * 0.6), f * (1 + q)) * e

def tick_(d=0.09, f=2800):
    t = tt(d); return (np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2 * t)) * np.exp(-t * 90)

def cloth(d=0.45):
    t = tt(d); return bp(noise(d), 300, 2200) * np.exp(-t * 9) * np.minimum(1, t * 30)

def shimmer(d=1.4, f=1760):
    t = tt(d)
    return sum(np.sin(2 * np.pi * f * m * t + rng.random()) * (1.0 / m) * np.exp(-t * (2.4 + m))
               for m in (1, 1.5, 2, 3, 4.5))

S = np.zeros((N, 2))
def add(x, t0, gain=0.1, pan=0.0):
    i = int(t0 * SR)
    if i >= N: return
    x = np.asarray(x, dtype=np.float64)[: N - i]
    l, r = gain * (1 - max(0, pan)), gain * (1 + min(0, pan))
    S[i:i + len(x), 0] += x * l; S[i:i + len(x), 1] += x * r

# registry seal pressed, then the loan slip refused - the second one heavier and darker
add(paper(0.7), 1.95, 0.085, 0.35)
add(thump(0.55, 92, 0.7), 2.52, 0.26, 0.30); add(paper(0.2, 1400, 5200), 2.54, 0.05, 0.30)
add(paper(0.7), 3.70, 0.085, 0.35)
add(thump(0.75, 58, 0.5), 4.54, 0.34, 0.28); add(paper(0.22, 900, 4000), 4.56, 0.05, 0.28)
# the land goes down a stop while the reason lands
add(whoosh(1.3, 420, 0.85), 6.05, 0.11)
add(paper(0.85), 6.42, 0.095)
# the pen: strike, write, strike again
add(pen(0.85, 2400), 12.32, 0.115, -0.10)
add(pen(0.95, 3100), 13.34, 0.085, -0.10)
add(pen(0.60, 2400), 14.78, 0.125, -0.10)
add(whoosh(0.7, 900, 0.7), 15.45, 0.065)
# the two offices rising out of the ground
for t0, p in ((16.28, -0.35), (18.28, 0.35)):
    add(lp(noise(1.1), 320) * np.exp(-tt(1.1) * 3.4), t0, 0.085, p)
    add(whoosh(0.9, 700, 0.8), t0 + 0.10, 0.07, p)
# Form 3 crossing from one office to the other
add(paper(0.5, 1200, 6000), 19.55, 0.085, -0.45)
add(whoosh(1.5, 2100, 0.85), 19.80, 0.075, -0.35)
add(paper(0.45, 900, 5000), 21.45, 0.085, 0.40)
# the file lands on the step, the register entry comes out of it
add(thump(0.5, 110, 0.35), 22.42, 0.17, -0.35); add(cloth(0.5), 22.46, 0.09, -0.35)
add(paper(0.8), 24.05, 0.095, 0.25)
# the objection
add(paper(0.9), 29.48, 0.10, 0.20)
# five leaves torn off the calendar
for i in range(5):
    add(paper(0.26, 1500, 7000), 31.97 + i * 0.26, 0.075 - i * 0.004, -0.55)
# the order
add(thump(0.95, 52, 0.75), 33.62, 0.42, 0.18); add(paper(0.25, 800, 4200), 33.64, 0.06, 0.18)
# the small patta, and the red line through the sale board
add(paper(0.6), 35.38, 0.075, 0.30)
add(pen(0.62, 2200), 37.58, 0.10, 0.35)
# the three numbered slips going into the soil
for t0 in (40.62, 45.66, 51.00):
    add(tick_(0.12, 1900), t0, 0.085, -0.40)
    add(paper(0.3, 1100, 5200), t0 + 0.03, 0.055, -0.40)
# the phone
add(tick_(0.08, 3200), 41.35, 0.055, 0.30)
add(tick_(0.07, 2400), 42.38, 0.05, 0.30)
add(tick_(0.07, 2000), 44.15, 0.05, 0.30)
add(tick_(0.09, 1500), 46.65, 0.055, 0.30)
# the deed copy travelling to the counter
add(paper(0.5, 1200, 6000), 47.98, 0.085, -0.30)
add(whoosh(1.7, 1700, 0.8), 48.25, 0.07, 0.0)
add(paper(0.45, 900, 5000), 50.50, 0.085, 0.35)
# the record comes back in his name
add(paper(0.9), 52.62, 0.10)
add(shimmer(1.6, 1760), 52.70, 0.055, 0.25)
# the payoff pair, then the file tied shut
add(paper(0.7), 56.55, 0.085, 0.30)
add(cloth(0.6), 59.40, 0.11, -0.20); add(paper(0.6), 59.44, 0.075, -0.20)
add(tick_(0.14, 1200), 60.10, 0.06, -0.20)
# the end card
add(shimmer(2.2, 1320), 62.34, 0.06)

# ============================================================== room, master
def ir(rt=1.9, d=2.4, damp=5200):
    t = tt(d); tau = rt / 6.91; L = []
    for s in (5, 6):
        x = np.random.default_rng(s).standard_normal(len(t)) * np.exp(-t / tau)
        x = lp(x, damp) * 0.6 + x * 0.4 * np.exp(-t / (tau * 0.4))
        x[: int(0.011 * SR)] *= np.linspace(0, 1, int(0.011 * SR))
        L.append(x / np.sqrt(np.sum(x ** 2)))
    return np.stack(L, 1)
IR = ir()
def verb(x, wet):
    y = np.stack([fftconvolve(x[:, 0], IR[:, 0])[:N], fftconvolve(x[:, 1], IR[:, 1])[:N]], 1)
    return x * (1 - wet * 0.3) + y * wet
M = verb(M, 0.30); S = verb(S, 0.14)
# the film has to loop: the last half second goes to silence and the first 150 ms comes up clean
fo = np.ones(N); k = int(0.55 * SR); fo[-k:] = np.linspace(1, 0, k) ** 2
fi = np.ones(N); k2 = int(0.12 * SR); fi[:k2] = np.linspace(0, 1, k2)
M *= (fo * fi)[:, None]; S *= fo[:, None]
for name, X in (("music", M), ("sfx", S)):
    wavfile.write(os.path.join(AD, name + ".wav"), SR, X.astype(np.float32))
print("music peak %.3f   sfx peak %.3f   %.2f s" % (np.abs(M).max(), np.abs(S).max(), N / SR))
