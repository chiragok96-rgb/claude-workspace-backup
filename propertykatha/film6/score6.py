"""Video 5 - "One Land, Four Measures": original score + foley, cut to picture.
Three busses, hard-stopped at the architect's question and at "the area is the same".
Music: FluidSynth + MuseScore General plus synthesised low end / risers. Foley: synthesised.
Writes audio/music.wav, audio/sfx.wav."""
import os, subprocess, numpy as np, mido
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__)); AD = os.path.join(HERE, "audio"); os.makedirs(AD, exist_ok=True)
SR = 48000; DUR = 73.6; N = int(SR * DUR)
SF = "/usr/share/sounds/sf3/MuseScore_General.sf3"
rng = np.random.default_rng(56)
PROG = {0: 0, 1: 48, 2: 42, 3: 43, 4: 8, 5: 46, 6: 61, 7: 60, 8: 47, 10: 52, 11: 45, 12: 89, 13: 44, 14: 49}
PAN = {0: 60, 1: 50, 2: 74, 3: 64, 4: 84, 5: 40, 6: 64, 7: 56, 8: 64, 10: 64, 11: 80, 12: 64, 13: 46, 14: 70}
CUTS = [33.45, 47.28]              # the music stops dead when the architect turns, and again on "the area is the same"
def seg(t): return sum(t >= c for c in CUTS)
EVS = [[], [], []]; TPS = 480
def T(s): return int(round(s * TPS))
def note(ch, t, dur, pitches, vel):
    L = EVS[seg(t)]
    for p in (pitches if isinstance(pitches, (list, tuple)) else [pitches]):
        L.append((T(t), 1, mido.Message('note_on', channel=ch, note=int(p), velocity=int(max(1, min(127, vel))))))
        L.append((T(t + dur), 0, mido.Message('note_off', channel=ch, note=int(p), velocity=0)))
def cc(ch, t, num, val, allb=False):
    m = (T(t), 0, mido.Message('control_change', channel=ch, control=num, value=int(max(0, min(127, val)))))
    for i, L in enumerate(EVS):
        if allb or i == seg(t): L.append(m)
def ramp(ch, t0, t1, v0, v1, num=11, steps=24):
    for i in range(steps + 1):
        k = i / steps; cc(ch, t0 + (t1 - t0) * k, num, v0 + (v1 - v0) * k)
for ch in PROG:
    for L in EVS: L.append((0, -1, mido.Message('program_change', channel=ch, program=PROG[ch])))
    for num, val in ((7, 100), (10, PAN[ch]), (11, 100), (91, 0), (93, 0)): cc(ch, 0, num, val, allb=True)
PNO, STR, VC, CB, CEL, HRP, BRS, HRN, TIM, CHO, PIZ, PAD, TRM, SLW = 0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14
def pulse(ch, t0, t1, ch3, vel, step=0.3125, oct=12):
    i = 0; t = t0
    while t < t1 - 0.05:
        note(ch, t, step * .85, ch3[i % len(ch3)] + oct, vel + (8 if i % 4 == 0 else 0)); t += step; i += 1
# =============================================== BUS 0  0 - 33.45   D minor -> D dorian: the four measures, then the conversions
# -- 0.07-9.86  four voices name the same land four different ways: one entry each, each a step higher
note(PAD, 0.00, 10.1, [38, 45, 50], 46); ramp(PAD, 0.00, 1.3, 34, 90)
note(CB, 0.00, 10.1, 26, 64)
note(VC, 0.07, 1.9, [38, 50], 60); ramp(VC, 0.07, 1.8, 46, 96)                       # grandfather - maana
for j, p in enumerate((50, 53, 57)): note(HRP, 0.20 + j * 0.26, 1.5, p, 54 - j * 3)
note(STR, 2.20, 1.9, [45, 50, 57], 60); ramp(STR, 2.20, 3.9, 48, 98)                 # father - guntha
note(PNO, 2.24, 1.6, [50, 57], 56)
note(TRM, 4.24, 2.1, [46, 50, 53, 58], 62); ramp(TRM, 4.24, 6.2, 30, 108)            # broker - decimal
note(PNO, 4.28, 1.5, [46, 53], 54)
note(CHO, 6.58, 3.3, [48, 51, 55], 52); ramp(CHO, 6.58, 9.6, 30, 96)                 # architect - square feet
note(HRN, 6.62, 2.0, [43, 48, 51], 62); note(CEL, 8.40, 1.4, [79, 84], 50)
note(VC, 8.95, 1.3, [31, 43], 80); ramp(VC, 8.95, 10.2, 58, 124)
# -- 10.26  the title hit: ONE LAND, FOUR MEASURES
note(TIM, 10.26, 1.2, 38, 112); note(BRS, 10.26, 1.3, [38, 45, 50], 84)
note(STR, 10.30, 2.0, [38, 50, 57, 62], 78); ramp(STR, 10.30, 12.1, 70, 112)
note(CEL, 10.34, 1.6, [86, 90, 93], 62)
note(PAD, 12.45, 2.1, [38, 45, 50], 44); ramp(PAD, 12.45, 13.3, 86, 40)              # "let's understand"
note(PNO, 12.50, 1.5, [50, 57, 62], 50)
# -- 14.40-33.24  the arithmetic: a steady, bright, countable groove, one chord per fact
prog = [(14.40, [50, 53, 57], 38), (18.50, [48, 53, 55], 36), (20.99, [46, 50, 53], 34),
        (24.08, [45, 50, 57], 33), (28.15, [48, 53, 57], 36), (30.31, [50, 55, 59], 38)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(33.24, None, None)]):
    note(STR, t0, t1 - t0, c3, 58); note(CB, t0, t1 - t0, b, 58)
    pulse(PIZ, t0, t1, c3, 50); pulse(PNO, t0, t1, c3, 38, oct=24)
note(HRP, 14.45, 2.2, [50, 57, 62, 69], 56)                                           # 435
note(CEL, 18.56, 1.5, [81, 86], 56)                                                   # 2.5 decimal
note(VC, 20.99, 2.6, [34, 46], 70)                                                    # maana varies - one shadow
note(PNO, 24.12, 1.9, [45, 52, 57], 56)                                               # the father's two guntha
note(TIM, 28.15, 0.8, 36, 92); note(BRS, 28.15, 0.9, [36, 48, 53], 68)                # five decimal
note(CEL, 30.35, 1.8, [86, 90, 93], 64); note(HRN, 30.38, 1.6, [50, 55, 59], 66)      # 2,178 sq ft - gold
for j, p in enumerate((62, 69, 74, 81, 86)): note(HRP, 30.40 + j * 0.12, 1.4, p, 60)
note(STR, 32.00, 1.4, [50, 55, 62, 67], 72); ramp(STR, 32.00, 33.3, 96, 30)
# =============================================== BUS 1  33.45 - 47.28  the architect's second question, and the two shapes
note(PAD, 33.90, 5.0, [31, 38, 43], 44); ramp(PAD, 33.90, 35.4, 16, 86)
note(PNO, 33.94, 1.9, [43, 50], 56); note(VC, 36.11, 2.1, [31, 43], 76); ramp(VC, 36.11, 38.2, 54, 118)
note(TIM, 36.11, 0.9, 31, 96); note(BRS, 36.13, 1.0, [31, 38, 43], 72)                # "length and width?"
note(CHO, 38.56, 1.4, [43, 50, 55], 60); note(CEL, 38.60, 1.2, [79, 86], 56)          # "why? look -"
prog = [(40.20, [45, 50, 57], 33), (41.90, [43, 50, 55], 31), (43.96, [46, 53, 58], 34), (45.70, [45, 52, 57], 33)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(47.21, None, None)]):
    note(STR, t0, t1 - t0, c3, 60); note(CB, t0, t1 - t0, b, 58); pulse(PIZ, t0, t1, c3, 48)
note(PNO, 40.24, 1.6, [57, 62], 54); note(PNO, 44.00, 1.6, [58, 65], 54)
note(VC, 46.10, 1.1, [33, 45], 84); ramp(VC, 46.10, 47.2, 62, 124)
# =============================================== BUS 2  47.28 - 73.6  D major: the same area, two different houses, then the call
note(TIM, 47.33, 1.0, 38, 110); note(BRS, 47.33, 1.1, [38, 45, 50], 82)               # "THE AREA IS THE SAME"
note(STR, 47.33, 1.6, [50, 57, 62, 66], 76); ramp(STR, 47.33, 48.5, 72, 108)
note(CEL, 47.38, 1.4, [86, 90, 93], 64)
note(PAD, 48.68, 4.0, [38, 45, 50], 46); ramp(PAD, 48.68, 49.9, 30, 88)
note(HRP, 48.72, 2.0, [50, 57, 62, 69], 56); note(PNO, 48.76, 1.8, [62, 69], 56)      # the open house - air
note(VC, 50.63, 2.0, [31, 43], 74); note(PNO, 50.67, 1.7, [46, 51], 52)               # the corridor house - squeezed
note(TRM, 50.70, 1.9, [43, 46, 51], 58); ramp(TRM, 50.70, 52.6, 34, 100)
prog = [(52.82, [50, 57, 62], 38), (55.11, [52, 59, 64], 40), (56.66, [50, 57, 62], 38),
        (59.67, [47, 54, 59], 35), (62.05, [50, 57, 62], 38)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(64.17, None, None)]):
    note(STR, t0, t1 - t0, c3, 60); note(CB, t0, t1 - t0, b, 58); pulse(PIZ, t0, t1, c3, 50); pulse(PNO, t0, t1, c3, 36, oct=24)
note(CEL, 55.15, 1.6, [86, 90], 66); note(HRN, 55.15, 1.6, [50, 57, 62], 66)          # check the patta
note(HRP, 56.70, 1.8, [57, 62, 69], 54)                                               # call the amin
note(CEL, 62.09, 1.8, [86, 90, 93], 68)                                               # the thesis, in gold
for j, p in enumerate((62, 69, 74, 78, 81, 86)): note(HRP, 62.12 + j * 0.11, 1.4, p, 62)
note(STR, 64.17, 2.2, [50, 57, 62, 66], 70); ramp(STR, 64.17, 66.0, 60, 104)
note(PAD, 64.43, 5.0, [38, 45, 50], 48); note(PNO, 64.47, 2.0, [57, 64], 54)          # the question to camera
note(PNO, 68.08, 1.4, [62, 69], 56); note(CEL, 68.12, 1.3, [81, 86], 58)
note(STR, 69.24, 4.4, [38, 50, 57, 62, 66], 74); ramp(STR, 69.24, 73.4, 100, 24)      # CTA / logo
note(HRN, 69.28, 2.0, [50, 57, 62], 68); note(CEL, 69.90, 2.2, [86, 90, 93], 64); note(CB, 69.24, 4.4, 26, 62)
note(TIM, 69.90, 0.8, 38, 90)                                                         # the logo lands
def render(events, name):
    events = events + [(T(DUR + 3.0), 2, mido.Message('control_change', channel=0, control=11, value=100))]
    mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=1000000, time=0)); last = 0
    for tick, order, msg in sorted(events, key=lambda e: (e[0], e[1])):
        tr.append(msg.copy(time=tick - last)); last = tick
    mid.save(os.path.join(AD, name + ".mid"))
    subprocess.run(["fluidsynth", "-ni", "-g", "0.45", "-r", str(SR), "-R", "0", "-C", "0",
                    "-F", os.path.join(AD, name + ".wav"), SF, os.path.join(AD, name + ".mid")], check=True, capture_output=True)
    _, w = wavfile.read(os.path.join(AD, name + ".wav")); w = w.astype(np.float32) / 32768.0
    X = np.zeros((N, 2), np.float32); n = min(N, len(w)); X[:n] = w[:n]; return X
BUS = [render(EVS[i], "score_%d" % i) for i in range(3)]
# =============================================== DSP helpers
def tt(d): return np.arange(int(d * SR)) / SR
def sos(kind, f, o=2): return butter(o, f, kind, fs=SR, output='sos')
def lp(x, f, o=2): return sosfilt(sos('low', f, o), x)
def bp(x, a, b, o=2): return sosfilt(sos('band', [a, b], o), x)
def noise(d): return rng.standard_normal(int(d * SR))
def add(bus, sig, t0, g=1.0, pan=0.0):
    i0 = int(t0 * SR)
    if i0 >= N or len(sig) == 0: return
    if i0 < 0: sig = sig[-i0:]; i0 = 0
    n = min(len(sig), N - i0)
    l = np.cos((pan + 1) * np.pi / 4) * 1.414; r = np.sin((pan + 1) * np.pi / 4) * 1.414
    bus[i0:i0 + n, 0] += sig[:n] * g * l; bus[i0:i0 + n, 1] += sig[:n] * g * r
def addm(sig, t0, g=1.0, pan=0.0): add(BUS[seg(t0)], sig, t0, g, pan)
def boom(f0=58, f1=30, d=2.6, drive=1.6):
    t = tt(d); f = f1 + (f0 - f1) * np.exp(-t * 6); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(np.sin(ph) * drive) * np.exp(-t * 2.2) * np.minimum(1, t / 0.004)
def braam(d=2.4):
    t = tt(d); s = np.zeros_like(t)
    for f, a in ((36.7, 1.0), (55.0, 0.7), (73.4, 0.55), (110.0, 0.3)):
        for det in (-0.4, 0, 0.35):
            ph = 2 * np.pi * (f + det) * t; s += a * (2 * ((ph / (2 * np.pi)) % 1) - 1)
    return np.tanh(lp(s, 380, 3) * np.exp(-t * 1.5) * np.minimum(1, t / 0.015) * 0.9)
def riser(d, f0=300, f1=5000, nb=10):
    t = tt(d); x = noise(d); out = np.zeros_like(x)
    for i in range(nb):
        k = i / (nb - 1); fc = f0 * (f1 / f0) ** k
        w = np.exp(-((t / d - k) ** 2) / (2 * 0.12 ** 2))
        out += bp(x, max(40, fc * 0.75), min(20000, fc * 1.3)) * w
    return out * (t / d) ** 1.5
def rev_swell(d, notes=(62, 69, 74), bright=1.0):
    t = tt(d); s = sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * t) for m in notes) / len(notes)
    return (s + lp(noise(d), 1800) * 0.5 * bright) * (t / d) ** 3
def shimmer(d, notes):
    t = tt(d)
    s = sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * t + rng.random() * 6) * (1 + 0.3 * np.sin(2 * np.pi * (5 + j) * t))
            for j, m in enumerate(notes))
    return s / len(notes) * np.sin(np.pi * t / d) ** 2
addm(rev_swell(0.7, (38, 45, 50)), 0.05, 0.13)
addm(riser(1.9, 200, 2600), 2.20, 0.05); addm(riser(2.0, 250, 3400), 4.24, 0.055)
addm(riser(2.6, 300, 4200), 7.40, 0.07)
addm(boom(56, 28, 2.8, 1.7), 10.26, 0.50); addm(braam(2.4), 10.26, 0.20)               # the title hit
addm(shimmer(2.2, (86, 90, 93)), 10.40, 0.055)
addm(rev_swell(0.8, (38, 45, 50), 0.6), 12.40, 0.11)
addm(shimmer(2.0, (86, 90, 93)), 14.50, 0.045); addm(rev_swell(0.7, (50, 57, 62), 0.7), 18.50, 0.10)
addm(boom(44, 28, 2.0, 1.1), 28.15, 0.24)
addm(shimmer(2.4, (86, 90, 93, 98)), 30.40, 0.05); addm(riser(1.4, 400, 6000), 31.90, 0.055)
addm(riser(1.1, 300, 4800), 35.00, 0.06); addm(boom(48, 28, 2.4, 1.3), 36.11, 0.30); addm(braam(2.0), 36.11, 0.15)
addm(riser(1.6, 350, 6000), 45.70, 0.075)
addm(boom(54, 28, 3.0, 1.8), 47.33, 0.50); addm(braam(2.4), 47.33, 0.19)               # "the area is the same"
addm(shimmer(2.2, (86, 90, 93, 98)), 47.40, 0.055)
addm(rev_swell(0.9, (50, 57, 62)), 48.60, 0.11); addm(shimmer(2.4, (86, 90, 93)), 55.15, 0.045)
addm(shimmer(2.6, (90, 93, 98)), 62.10, 0.05); addm(rev_swell(1.0, (50, 57, 62)), 69.20, 0.12)
addm(shimmer(3.4, (86, 90, 93)), 69.90, 0.05); addm(boom(40, 26, 2.0, 1.0), 69.90, 0.22)
# =============================================== FOLEY
S = np.zeros((N, 2), np.float32); t_all = tt(DUR)
wind = lp(noise(DUR), 420) * 0.024 + bp(noise(DUR), 600, 2400) * 0.0045 * (1 + np.sin(2 * np.pi * 0.11 * t_all))
add(S, wind, 0, 1, 0)                                                                  # we never leave the land
birds = np.zeros(N)
for t0 in (3.1, 9.4, 19.8, 29.6, 42.4, 53.1, 66.3):
    d = 0.5; t = tt(d); ch = np.sin(2 * np.pi * (2300 + 900 * np.sin(2 * np.pi * 9 * t)) * t) * np.exp(-t * 7)
    add(S, ch, t0, 0.013, rng.uniform(-.7, .7))
def whoosh(d, f=900, q=0.8):
    t = tt(d); return bp(noise(d), f * (1 - q * 0.5), f * (1 + q)) * np.sin(np.pi * t / d) ** 2
def paper(d=0.5, f0=2500, f1=7000):
    t = tt(d); return bp(noise(d), f0, f1) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * t) ** 2) * np.sin(np.pi * t / d)
def thunk(f=62, d=0.5, click=0.6):
    t = tt(d)
    return np.sin(2 * np.pi * f * t * (1 + 0.8 * np.exp(-t * 40))) * np.exp(-t * 14) + lp(noise(d), 1500) * np.exp(-t * 45) * click
def clack(f=1800):
    t = tt(0.35)
    return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 22), (1.48, .5, 30), (2.6, .25, 40))) \
        + lp(noise(0.35), 3000) * np.exp(-t * 70) * 0.8
def clink(f=3100):
    t = tt(0.4); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 9), (2.05, .5, 13), (3.1, .22, 18)))
def peg(d=0.45):                                                                        # a survey peg going into soil
    t = tt(d); return (lp(noise(d), 900) * np.exp(-t * 20) + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 16) * 0.6) * np.minimum(1, t / 0.003)
def tape(d=1.2):                                                                        # a measuring tape running out
    t = tt(d); return bp(noise(d), 1200, 5200) * (0.5 + 0.5 * np.sin(2 * np.pi * 42 * t) ** 2) * np.sin(np.pi * t / d) ** 0.8
def scuff(): t = tt(0.24); return bp(noise(0.24), 280, 2400) * np.exp(-t * 24) * (0.7 + 0.3 * rng.random())
# the four voices arrive: one footfall each, left to right across the plot
for t0, pn in ((0.10, -0.45), (2.22, -0.15), (4.26, 0.20), (6.60, 0.50)):
    add(S, scuff(), t0, 0.10, pn); add(S, scuff(), t0 + 0.26, 0.07, pn)
add(S, whoosh(1.5, 500, 0.8), 7.40, 0.09)                                               # the camera pushes in
add(S, thunk(56, 0.8), 10.26, 0.40); add(S, bp(noise(0.5), 900, 4200) * np.exp(-tt(0.5) * 9), 10.28, 0.15)
add(S, clink(2600) * 0.8, 10.34, 0.09, 0.3)                                             # the title's gold accent
add(S, whoosh(0.8, 700, 0.7), 12.40, 0.09)
# the cards fly in: 435, 2.5 decimal, maana, 2 guntha, 2,178
for t0 in (14.70, 18.62, 21.10, 24.30, 28.35):
    add(S, whoosh(0.45, 2400, 0.9), t0 - 0.10, 0.065, 0.0); add(S, clack(2100) * 0.6, t0, 0.075, 0.0)
add(S, peg(), 14.52, 0.17, -0.3); add(S, tape(1.3), 14.60, 0.075, 0.1)                  # one decimal measured out
add(S, peg(), 18.54, 0.15, 0.25)
add(S, whoosh(1.0, 420, 0.8), 20.99, 0.08)                                              # maana drifts region to region
add(S, peg(), 24.14, 0.16, -0.2); add(S, peg(), 24.52, 0.14, 0.3)                       # the father's plot pegged out
add(S, thunk(46, 0.6, 0.8), 28.15, 0.26); add(S, clink(1900) * 0.6, 30.36, 0.09, 0.25)
add(S, whoosh(1.2, 600, 0.8), 31.90, 0.10)                                              # the lift to the wide
add(S, scuff(), 33.70, 0.09, 0.4); add(S, scuff(), 33.96, 0.07, 0.4)                    # the architect steps up
add(S, thunk(50, 0.7, 0.9), 36.11, 0.30); add(S, bp(noise(0.4), 800, 3800) * np.exp(-tt(0.4) * 10), 36.13, 0.12)
add(S, whoosh(0.5, 1800, 0.8), 38.56, 0.08, 0.2)
# the two shapes are drawn on the ground
for t0, pn in ((40.35, -0.25), (44.05, 0.25)):
    add(S, whoosh(0.5, 2400, 0.9), t0 - 0.10, 0.065, 0.0); add(S, clack(2000) * 0.6, t0, 0.075, 0.0)
    add(S, tape(1.5), t0 + 0.05, 0.08, pn); add(S, peg(), t0 + 0.06, 0.15, pn); add(S, peg(), t0 + 1.30, 0.13, -pn)
add(S, riser(1.5, 500, 7000) * 0.5, 45.75, 0.07)
add(S, thunk(58, 0.9), 47.33, 0.40); add(S, clink(2300), 47.42, 0.10, 0.1)              # the two overlay as one area
add(S, whoosh(0.9, 500, 0.7), 48.68, 0.09)                                              # the open house rises
add(S, thunk(42, 0.5, 0.4), 49.20, 0.14, -0.2); add(S, thunk(44, 0.5, 0.4), 49.70, 0.13, 0.2)
add(S, whoosh(0.7, 1400, 0.8), 50.63, 0.08)                                             # the narrow one squeezes up
for i in range(4): add(S, thunk(52 - i * 3, 0.4, 0.5), 50.90 + i * 0.26, 0.12, rng.uniform(-.4, .4))
for t0 in (55.20, 55.70): add(S, paper(0.6, 1600, 5600), t0, 0.10, -0.25)               # the patta
add(S, clack(1500), 55.95, 0.09, 0.3)
add(S, scuff(), 56.72, 0.09, 0.35); add(S, tape(1.6), 56.90, 0.085, 0.15)               # the amin measures
add(S, peg(), 57.00, 0.15, -0.25); add(S, peg(), 58.60, 0.14, 0.3)
add(S, clink(2800) * 0.7, 62.10, 0.08, 0.3)
add(S, whoosh(0.45, 2400, 0.9), 64.40, 0.065); add(S, clack(2100) * 0.6, 64.50, 0.075)  # the comment card
add(S, whoosh(0.8, 600, 0.7), 69.10, 0.09); add(S, clink(2400), 69.95, 0.09, 0.2)       # the logo forms
# =============================================== space + write
def ir(rt=2.8, d=3.4, damp=5200):
    t = tt(d); tau = rt / 6.91; L = []
    for s in (3, 4):
        x = np.random.default_rng(s).standard_normal(len(t)) * np.exp(-t / tau)
        x = lp(x, damp) * 0.6 + x * 0.4 * np.exp(-t / (tau * 0.4))
        x[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
        L.append(x / np.sqrt(np.sum(x ** 2)))
    return np.stack(L, 1)
IR = ir()
def verb(x, wet):
    y = np.stack([fftconvolve(x[:, 0], IR[:, 0])[:N], fftconvolve(x[:, 1], IR[:, 1])[:N]], 1)
    return x * (1 - wet * 0.3) + y * wet
BUS = [verb(b, 0.36) for b in BUS]; S = verb(S, 0.15)
ts = np.arange(N) / SR; M = np.zeros((N, 2), np.float32)
for i, b in enumerate(BUS):
    cut = np.ones(N)
    if i < len(CUTS):
        c = CUTS[i]; k = ts >= c
        cut[k] = 0.1 * np.exp(-(ts[k] - c) / 0.09)
        k2 = (ts >= c) & (ts < c + 0.025); cut[k2] = np.linspace(1, 0.1, k2.sum())
    M = M + b * cut[:, None]
fo = np.ones(N); k = int(0.6 * SR); fo[-k:] = np.linspace(1, 0, k) ** 2; fi = np.minimum(1, ts / 0.02)
M *= (fo * fi)[:, None]; S *= (fo * fi)[:, None]
for name, X in (("music", M), ("sfx", S)): wavfile.write(os.path.join(AD, name + ".wav"), SR, X.astype(np.float32))
print("peaks music %.2f sfx %.2f" % (np.abs(M).max(), np.abs(S).max()))
