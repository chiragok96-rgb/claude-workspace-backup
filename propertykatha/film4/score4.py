"""Legal heirs (video 3) - original score + foley, cut to picture (every hit keyed to an animation event).
Music: FluidSynth + MuseScore General, synthesised low end / risers. Foley: synthesised. Writes audio/music.wav, audio/sfx.wav."""
import os, subprocess, numpy as np, mido
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__)); AD = os.path.join(HERE, "audio"); os.makedirs(AD, exist_ok=True)
SR = 48000; DUR = 63.9; N = int(SR * DUR)
SF = "/usr/share/sounds/sf3/MuseScore_General.sf3"
rng = np.random.default_rng(13)
PROG = {0: 0, 1: 48, 2: 42, 3: 43, 4: 8, 5: 46, 6: 61, 7: 60, 8: 47, 10: 52, 11: 45, 12: 89, 13: 44, 14: 49}
PAN = {0: 60, 1: 50, 2: 74, 3: 64, 4: 84, 5: 40, 6: 64, 7: 56, 8: 64, 10: 64, 11: 80, 12: 64, 13: 46, 14: 70}
import timing4 as TM
_R = TM.old_to_new
CUTS = [6.68, 18.05]                      # the music stops dead on the rewind and when the woman's shadow arrives
def seg(t): return sum(t >= c for c in CUTS)
EVS = [[], [], []]; TPS = 480
def T(s): return int(round(s * TPS))
def note(ch, t, dur, pitches, vel, new=False):
    if not new: t, dur = _R(t), _R(t + dur) - _R(t)
    L = EVS[seg(t)]
    for p in (pitches if isinstance(pitches, (list, tuple)) else [pitches]):
        L.append((T(t), 1, mido.Message('note_on', channel=ch, note=int(p), velocity=int(max(1, min(127, vel))))))
        L.append((T(t + dur), 0, mido.Message('note_off', channel=ch, note=int(p), velocity=0)))
def cc(ch, t, num, val, allb=False):
    t = _R(t); m = (T(t), 0, mido.Message('control_change', channel=ch, control=num, value=int(max(0, min(127, val)))))
    for i, L in enumerate(EVS):
        if allb or i == seg(t): L.append(m)
def ramp(ch, t0, t1, v0, v1, num=11, steps=24):
    for i in range(steps + 1): k = i / steps; cc(ch, t0 + (t1 - t0) * k, num, v0 + (v1 - v0) * k)
for ch in PROG:
    for L in EVS: L.append((0, -1, mido.Message('program_change', channel=ch, program=PROG[ch])))
    for num, val in ((7, 100), (10, PAN[ch]), (11, 100), (91, 0), (93, 0)): cc(ch, 0, num, val, allb=True)
PNO, STR, VC, CB, CEL, HRP, BRS, HRN, TIM, CHO, PIZ, PAD, TRM, SLW = 0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14
E8 = 60 / 96 / 2
def pulse(ch, t0, t1, ch3, vel, step=E8, oct=12):
    i = 0; t = _R(t0); t1 = _R(t1)
    while t < t1 - 0.05: note(ch, t, step * .85, ch3[i % len(ch3)] + oct, vel + (8 if i % 4 == 0 else 0), new=True); t += step; i += 1
# ---------------------------------------------------------------- 0-6.68 hook (D minor): the stalled house, the split, the cage
note(PAD, 0.0, 6.7, [38, 45, 50, 53], 52); ramp(PAD, 0.0, 1.2, 40, 100)
for j, p in enumerate((62, 65, 69, 74)): note(PNO, 0.05 + j * 0.42, 1.6, p, 58 - j * 2)
note(CB, 0.0, 6.7, 26, 70); note(VC, 2.02, 4.6, [38, 45], 76); ramp(VC, 2.02, 6.6, 50, 118)
note(TIM, 2.04, 1.2, 38, 100); note(PNO, 2.04, 2.0, [26, 38], 104)
note(TRM, 3.7, 3.0, [50, 53, 57, 62], 70); ramp(TRM, 3.7, 6.6, 30, 120)
note(PNO, 3.70, 2.0, [41, 53], 84); note(PNO, 5.0, 1.6, [40, 52], 82)
# ---------------------------------------------------------------- 7.6-16.8 registry morning (D major, trust) -> build pulse -> pour peak
note(CEL, 7.62, 1.4, [81, 86], 66); note(HRP, 7.62, 2.0, [62, 69, 74], 58)
note(STR, 7.7, 3.6, [50, 57, 62, 66], 60); ramp(STR, 7.7, 9.4, 40, 96); note(CB, 7.7, 3.6, 38, 54)
for j, p in enumerate((69, 74, 78, 81, 86, 90, 93)): note(HRP, 9.46 + j * 0.13, 1.4, p, 60)
note(CHO, 9.5, 1.8, [62, 66, 69], 60); note(CEL, 9.9, 1.6, [86, 90], 70)
prog = [(11.25, [50, 57, 62], 38), (12.05, [47, 54, 59], 35), (12.85, [43, 50, 55], 31), (13.65, [45, 52, 57], 33)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(14.45, None, None)]):
    note(STR, t0, t1 - t0, c3, 64); note(CB, t0, t1 - t0, b, 62); pulse(PIZ, t0, t1, c3, 52); pulse(PNO, t0, t1, c3, 40, oct=24)
note(STR, 14.45, 2.4, [38, 50, 57, 62, 66, 69], 78); ramp(STR, 14.45, 16.0, 60, 124); note(HRN, 14.45, 2.3, [50, 57, 62], 70)
note(CB, 14.45, 2.4, 26, 76); pulse(PIZ, 14.45, 16.7, [62, 66, 69], 58); note(TIM, 15.9, 0.8, 38, 80); note(CEL, 15.9, 1.0, [86, 90, 93], 70)
# ---------------------------------------------------------------- 16.8-22: silence, then the reveal (low drone, single notes)
note(PAD, 17.0, 5.2, [26, 33], 46); ramp(PAD, 17.0, 18.5, 20, 96)
note(PNO, 18.55, 2.4, [38, 41], 70); note(PNO, 19.55, 1.6, 44, 52)
note(VC, 20.3, 2.2, [26, 38], 92); note(TIM, 20.3, 1.4, 26, 110); note(BRS, 20.3, 1.4, [38, 45, 50], 72)
# ---------------------------------------------------------------- 22-38.8 the law (D minor, thoughtful pulse)
prog = [(22.0, [50, 53, 57], 38), (24.0, [46, 50, 53], 34), (25.9, [43, 46, 50], 31), (27.6, [45, 49, 52], 33),
        (29.4, [50, 53, 57], 38), (31.9, [46, 50, 53], 34), (34.4, [43, 46, 50], 31), (36.9, [45, 49, 52], 33)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(38.3, None, None)]):
    note(STR, t0, t1 - t0, c3, 56); note(CB, t0, t1 - t0, b, 58); pulse(PNO, t0, t1, c3, 38)
for t0, p in ((23.0, 74), (23.4, 69), (23.95, 77), (24.55, 81)): note(CEL, t0, 0.9, p, 64)
note(CHO, 25.1, 2.0, [62, 65, 69], 54); note(HRP, 27.05, 1.6, [74, 78, 81], 58)
for j, p in enumerate((62, 69, 74)): note(CEL, 29.35 + j * 0.25, 0.9, p + 12, 66)
note(STR, 30.4, 1.6, [62, 69, 74], 64)
note(TIM, 33.53, 0.9, 33, 84); note(PNO, 33.53, 1.4, [26, 38], 86)
note(CEL, 34.45, 0.8, 76, 60); note(CEL, 37.05, 0.8, 81, 64)
# ---------------------------------------------------------------- 38.3-53.7 the remedy (D major, brighter pulse)
note(HRP, 38.3, 1.2, [62, 66, 69, 74], 66)
for j, p in enumerate((66, 69, 74, 78, 81, 86)): note(HRP, 38.35 + j * 0.1, 1.2, p, 60)
prog = [(38.3, [50, 54, 57], 38), (40.9, [47, 50, 54], 35), (42.6, [43, 47, 50], 31), (44.4, [45, 49, 52], 33),
        (46.2, [50, 54, 57], 38), (48.0, [47, 50, 54], 35), (49.8, [43, 47, 50], 31), (51.55, [45, 49, 52], 33)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(52.05, None, None)]):
    note(STR, t0, t1 - t0, c3, 60); note(CB, t0, t1 - t0, b, 58); pulse(PIZ, t0, t1, c3, 50); pulse(PNO, t0, t1, c3, 36, oct=24)
for t0, p in ((43.15, 74), (43.75, 78), (44.4, 81)): note(CEL, t0, 0.8, [p, p + 12], 70)
note(STR, 45.05, 1.2, [62, 66, 69, 74], 70)
for t0, p in ((47.2, 69), (48.0, 71), (48.8, 74)): note(HRP, t0, 0.9, p, 58)
note(TIM, 52.05, 1.2, 38, 112); note(BRS, 52.05, 1.2, [38, 45, 50, 54], 80); note(STR, 52.05, 1.7, [38, 50, 57, 62, 66], 86); note(PNO, 52.05, 1.8, [26, 38, 50], 100)
# ---------------------------------------------------------------- 53.8-63.9 fan of papers, CTA, end card sting
for j, p in enumerate((62, 66, 69, 74, 78, 81)): note(HRP, 53.8 + j * 0.2, 1.4, p, 62)
note(STR, 53.8, 4.6, [43, 55, 59, 62], 64); note(CB, 53.8, 4.6, 31, 56)
for p, t0 in ((78, 54.4), (76, 55.0), (74, 55.6), (69, 56.2), (71, 56.9), (69, 57.5)): note(PNO, t0, 1.4, p, 56)
note(CEL, 58.71, 1.6, 81, 78); note(HRP, 58.71, 1.6, 69, 70); note(CEL, 59.0, 3.2, 86, 82); note(HRP, 59.0, 3.2, [74, 62], 72)
note(PNO, 59.0, 3.4, [38, 50, 57, 62], 72); note(STR, 58.71, 4.6, [38, 50, 57, 62, 66, 69], 74); ramp(STR, 60.5, 63.6, 96, 0)
def render(events, name):
    events = events + [(T(DUR + 3.0), 2, mido.Message('control_change', channel=0, control=11, value=100))]
    mid = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); mid.tracks.append(tr)
    tr.append(mido.MetaMessage('set_tempo', tempo=1000000, time=0)); last = 0
    for tick, order, msg in sorted(events, key=lambda e: (e[0], e[1])):
        tr.append(msg.copy(time=tick - last)); last = tick
    mid.save(os.path.join(AD, name + ".mid"))
    subprocess.run(["fluidsynth", "-ni", "-g", "0.45", "-r", str(SR), "-R", "0", "-C", "0", "-F", os.path.join(AD, name + ".wav"), SF,
                    os.path.join(AD, name + ".mid")], check=True, capture_output=True)
    _, w = wavfile.read(os.path.join(AD, name + ".wav")); w = w.astype(np.float32) / 32768.0
    X = np.zeros((N, 2), np.float32); n = min(N, len(w)); X[:n] = w[:n]; return X
BUS = [render(EVS[i], "score_%d" % i) for i in range(3)]
# ============================================================== DSP helpers
def tt(d): return np.arange(int(d * SR)) / SR
def sos(kind, f, o=2): return butter(o, f, kind, fs=SR, output='sos')
def lp(x, f, o=2): return sosfilt(sos('low', f, o), x)
def hp(x, f, o=2): return sosfilt(sos('high', f, o), x)
def bp(x, a, b, o=2): return sosfilt(sos('band', [a, b], o), x)
def noise(d): return rng.standard_normal(int(d * SR))
def addm(sig, t0, g=1.0, pan=0.0, new=False): add(BUS[seg(t0 if new else _R(t0))], sig, t0, g, pan, new)
def add(bus, sig, t0, g=1.0, pan=0.0, new=False):
    i0 = int((t0 if new else _R(t0)) * SR)
    if i0 >= N or len(sig) == 0: return
    if i0 < 0: sig = sig[-i0:]; i0 = 0
    n = min(len(sig), N - i0); l = np.cos((pan + 1) * np.pi / 4) * 1.414; r = np.sin((pan + 1) * np.pi / 4) * 1.414
    bus[i0:i0 + n, 0] += sig[:n] * g * l; bus[i0:i0 + n, 1] += sig[:n] * g * r
def env_ar(d, a, r):
    t = tt(d); return np.minimum(1, t / max(a, 1e-4)) * np.clip((d - t) / max(r, 1e-4), 0, 1)

# ---- synthesised low end and transitions (music bus) ----
def boom(f0=58, f1=30, d=2.6, drive=1.6):
    t = tt(d); f = f1 + (f0 - f1) * np.exp(-t * 6); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(np.sin(ph) * drive) * np.exp(-t * 2.2) * np.minimum(1, t / 0.004)
def braam(d=2.4):
    t = tt(d); s = np.zeros_like(t)
    for f, a in ((36.7, 1.0), (55.0, 0.7), (73.4, 0.55), (110.0, 0.3)):
        for det in (-0.4, 0, 0.35):
            ph = 2 * np.pi * (f + det) * t; s += a * (2 * ((ph / (2 * np.pi)) % 1) - 1)
    s = lp(s, 380, 3) * np.exp(-t * 1.5) * np.minimum(1, t / 0.015)
    return np.tanh(s * 0.9)
def riser(d, f0=300, f1=5000, nb=10):
    t = tt(d); x = noise(d); out = np.zeros_like(x)
    for i in range(nb):
        k = i / (nb - 1); fc = f0 * (f1 / f0) ** k
        w = np.exp(-((t / d - k) ** 2) / (2 * 0.12 ** 2))
        out += bp(x, max(40, fc * 0.75), min(20000, fc * 1.3)) * w
    return out * (t / d) ** 1.5
def rev_swell(d, notes=(62, 69, 74), bright=1.0):
    t = tt(d); s = sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * t) for m in notes) / len(notes)
    s += lp(noise(d), 1800) * 0.5 * bright
    return s * (t / d) ** 3
def shimmer(d, notes):
    t = tt(d); s = sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * t + rng.random() * 6) * (1 + 0.3 * np.sin(2 * np.pi * (5 + j) * t))
                       for j, m in enumerate(notes))
    return s / len(notes) * np.sin(np.pi * t / d) ** 2
addm(rev_swell(0.5, (38, 45, 50)), 1.55, 0.14); addm(boom(56, 30, 2.4), 2.04, 0.5); addm(braam(2.0), 2.04, 0.16)
addm(riser(2.9, 200, 3000), 3.75, 0.06); addm(boom(50, 28, 2.4, 1.4), 6.3, 0.25)
addm(shimmer(2.0, (86, 90, 93)), 9.5, 0.06); addm(rev_swell(0.7, (62, 69, 74)), 13.8, 0.10); addm(boom(46, 30, 2.4, 1.2), 15.9, 0.22)
addm(rev_swell(1.2, (38, 45, 50), 0.6), 19.1, 0.14); addm(boom(50, 26, 3.2, 1.8), 20.3, 0.55); addm(braam(2.6), 20.3, 0.22)
addm(rev_swell(0.7, (50, 57, 62)), 21.4, 0.10); addm(shimmer(2.0, (86, 90, 93)), 25.1, 0.04); addm(boom(44, 28, 2.0, 1.1), 33.53, 0.22)
addm(shimmer(2.2, (86, 90, 93, 98)), 38.3, 0.05); addm(riser(0.55, 400, 6000), 51.5, 0.06); addm(boom(52, 26, 2.8, 1.8), 52.05, 0.5)
addm(shimmer(3.2, (86, 90, 93)), 58.71, 0.05)

# ============================================================== FOLEY (sfx bus)
S = np.zeros((N, 2), np.float32)
t_all = tt(DUR)
wind = lp(noise(DUR), 420) * 0.022 + bp(noise(DUR), 600, 2400) * 0.004 * (1 + np.sin(2 * np.pi * 0.13 * t_all))
wg = np.clip(1 - (t_all - 23.3) / 0.9, 0, 1)                                   # land wind until the desk
add(S, wind * wg, 0, 1, 0); add(S, lp(noise(DUR), 260) * 0.008 * (1 - wg), 0, 1, 0)  # quiet room on the desk
def whoosh(d, f=900, q=0.8):
    t = tt(d); x = bp(noise(d), f * (1 - q * 0.5), f * (1 + q)); return x * np.sin(np.pi * t / d) ** 2
def paper(d=0.5, f0=2500, f1=7000):
    t = tt(d); x = bp(noise(d), f0, f1) * (0.6 + 0.4 * np.sin(2 * np.pi * 31 * t) ** 2); return x * np.sin(np.pi * t / d)
def nib(d):
    t = tt(d); x = bp(noise(d), 3000, 9000) * (0.5 + 0.5 * np.sin(2 * np.pi * 17 * t) ** 2); return x * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.08)

def zap(d):                                                                      # the red line drawing
    t = tt(d); f = 900 + 2600 * t / d; x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.3 + bp(noise(d), 2500, 7000)
    return x * np.minimum(1, t / 0.03) * np.clip((d - t) / 0.25, 0, 1)
def thunk(f=62, d=0.5, click=0.6):
    t = tt(d); return np.sin(2 * np.pi * f * t * (1 + 0.8 * np.exp(-t * 40))) * np.exp(-t * 14) + lp(noise(d), 1500) * np.exp(-t * 45) * click
def clack(f=1800):                                                               # brass token on wood
    t = tt(0.35); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 22), (1.48, .5, 30), (2.6, .25, 40))) + lp(noise(0.35), 3000) * np.exp(-t * 70) * 0.8
def step(): t = tt(0.22); return bp(noise(0.22), 300, 2500) * np.exp(-t * 26) * (0.7 + 0.3 * rng.random())
def rewind(d):
    t = tt(d); x = noise(d); out = np.zeros_like(x)
    for i in range(14):
        k = i / 13; fc = 6000 * (0.06 ** k); w = np.exp(-((t / d - k) ** 2) / (2 * .08 ** 2)); out += bp(x, fc * .8, fc * 1.25) * w
    chirp = np.sin(2 * np.pi * np.cumsum(2400 - 2000 * t / d) / SR) * 0.15 * (0.5 + 0.5 * np.sin(2 * np.pi * 23 * t))
    return (out + chirp) * np.sin(np.pi * t / d) ** 0.5
add(S, zap(1.4), 2.0, 0.05, -0.2); add(S, thunk(58, 0.6), 2.04, 0.3)
add(S, whoosh(2.6, 400, 0.8), 3.8, 0.10)
for t0 in (5.55, 5.85, 6.1): add(S, clack(2600 + rng.random() * 800) * 0.6, t0, 0.04, rng.uniform(-.5, .5))   # rebar ring as we enter the cage
add(S, rewind(0.95), 6.68, 0.16)
for i in range(26): add(S, bp(noise(0.03), 1500, 5000) * np.exp(-tt(0.03) * 150), 11.3 + i * 0.12 + rng.random() * 0.03, 0.05, rng.uniform(-.6, .6))  # trowels / bricks
for t0 in (11.35, 11.95, 12.75, 13.85): add(S, thunk(70, 0.4, 0.4), t0, 0.12)
tp = tt(1.5); pour = lp(noise(1.5), 500) * np.sin(np.pi * tp / 1.5) ** 0.6 + bp(noise(1.5), 200, 900) * 0.4 * np.sin(np.pi * tp / 1.5)
add(S, pour, 14.45, 0.35)
for i, t0 in enumerate((17.05, 17.32, 17.58, 17.84)): add(S, step(), t0, 0.12 - i * 0.012, -0.3)              # her footsteps at the gate
add(S, paper(0.6, 1800, 6000), 18.55, 0.10, -0.2); add(S, whoosh(1.4, 1600, 0.9), 19.55, 0.10, 0.2)
add(S, paper(0.25, 1500, 5000) * 1.4, 20.92, 0.12); add(S, zap(1.3), 20.3, 0.05, 0.0)
add(S, whoosh(0.9, 700, 0.8), 23.0, 0.10)                                       # the notice slides away
for t0 in (23.05, 23.45, 24.00, 24.62): add(S, clack(1500 + rng.random() * 600), t0, 0.08, rng.uniform(-.3, .3))
tb = tt(1.2); add(S, sum(a * np.sin(2 * np.pi * f * tb) * np.exp(-tb * d) for f, a, d in ((2093, 1, 3), (3140, .5, 4))), 27.1, 0.03, 0.3)    # the ring
add(S, thunk(54, 0.6), 28.2, 0.16); add(S, bp(noise(0.25), 400, 2500) * np.exp(-tt(0.25) * 18), 28.75, 0.14)
for t0 in (29.35, 29.6, 29.85): add(S, clack(1200) * 0.6, t0 + 0.4, 0.05)
add(S, paper(0.8, 1200, 5000), 31.95, 0.09, 0.4); add(S, thunk(48, 0.5, 0.9), 33.53, 0.30)
add(S, paper(0.7), 34.5, 0.09, -0.4); add(S, paper(0.7), 37.1, 0.09, 0.4)
add(S, paper(0.9, 1200, 5000), 40.1, 0.10); add(S, paper(0.9, 1200, 5000), 46.25, 0.10); add(S, paper(0.9, 1200, 5000), 50.1, 0.10)
for t0 in (43.15, 43.75, 44.4): add(S, nib(0.35), t0, 0.08, 0.3)
for a, b in ((47.2, 47.9), (48.0, 48.7), (48.8, 49.5)): add(S, nib(b - a), a, 0.08, 0.2)
add(S, whoosh(0.5, 1200, 0.8), 51.55, 0.08); add(S, thunk(66, 0.6, 1.0), 52.05, 0.42)
for t0 in (53.9, 54.2, 54.5): add(S, paper(0.6), t0, 0.07, rng.uniform(-.4, .4))
add(S, whoosh(0.5, 2200, 0.8), 56.4, 0.06, 0.5)

for t0 in (0.32, 0.58, 2.57): add(S, clack(1700 + 400 * rng.random()), t0, 0.06, rng.uniform(-.4, .4), new=True)      # tokens: brother, buyer, sister
add(S, paper(0.5, 1800, 6000), 0.78, 0.06, -0.2, new=True); add(S, clink() if 'clink' in dir() else clack(3000), 0.9, 0.04, 0.2, new=True)
for j in range(3): add(S, clack(3200 + 300 * j) * 0.5, 5.42 + j * .12, 0.04, -0.3, new=True)                        # the coins behind the bars
for t0 in (9.5, 10.45): add(S, clack(1500), t0, 0.06, 0, new=True)                                                      # father, the one son
tb = tt(1.6); add(S, sum(a * np.sin(2 * np.pi * f * tb) * np.exp(-tb * d) for f, a, d in ((1568, 1, 3), (2349, .5, 4))), 13.72, 0.035, 0, new=True)  # trust spark
addm(shimmer(1.8, (86, 90, 93, 98)), 14.4, 0.05, new=True)                                                               # the dream home in gold
add(S, zap(0.8), 22.02, 0.05, 0, new=True); add(S, clack(1300), 22.48, 0.05, 0.2, new=True)
note(CEL, 9.45, 1.2, [81, 86], 60, new=True); note(CEL, 10.45, 1.6, 86, 66, new=True); note(HRP, 13.72, 1.4, [74, 81, 86], 58, new=True)

# ============================================================== space + write
def ir(rt=2.6, d=3.2, damp=5000):
    t = tt(d); tau = rt / 6.91; L = []
    for s in (3, 4):
        x = np.random.default_rng(s).standard_normal(len(t)) * np.exp(-t / tau)
        x = lp(x, damp) * 0.6 + x * 0.4 * np.exp(-t / (tau * 0.4)); x[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
        L.append(x / np.sqrt(np.sum(x ** 2)))
    return np.stack(L, 1)
IR = ir()
def verb(x, wet):
    y = np.stack([fftconvolve(x[:, 0], IR[:, 0])[:N], fftconvolve(x[:, 1], IR[:, 1])[:N]], 1)
    return x * (1 - wet * 0.3) + y * wet
IR = ir()
def verb(x, wet):
    y = np.stack([fftconvolve(x[:, 0], IR[:, 0])[:N], fftconvolve(x[:, 1], IR[:, 1])[:N]], 1)
    return x * (1 - wet * 0.3) + y * wet
BUS = [verb(b, 0.38) for b in BUS]; S = verb(S, 0.16)
ts = np.arange(N) / SR; M = np.zeros((N, 2), np.float32)
for i, b in enumerate(BUS):
    cut = np.ones(N)
    if i < len(CUTS):
        c = CUTS[i]; k = ts >= c; cut[k] = 0.1 * np.exp(-(ts[k] - c) / 0.09); k2 = (ts >= c) & (ts < c + 0.025); cut[k2] = np.linspace(1, 0.1, k2.sum())
    M = M + b * cut[:, None]
fo = np.ones(N); k = int(0.5 * SR); fo[-k:] = np.linspace(1, 0, k) ** 2; fi = np.minimum(1, ts / 0.02)
M *= (fo * fi)[:, None]; S *= (fo * fi)[:, None]
for name, X in (("music", M), ("sfx", S)): wavfile.write(os.path.join(AD, name + ".wav"), SR, X.astype(np.float32))
print("peaks music %.2f sfx %.2f" % (np.abs(M).max(), np.abs(S).max()))
