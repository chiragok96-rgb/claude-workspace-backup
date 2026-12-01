"""The double sale (video 4) - original score + foley, cut to picture (every hit keyed to an animation event).
Music: FluidSynth + MuseScore General, synthesised low end / risers. Foley: synthesised. Writes audio/music.wav, audio/sfx.wav."""
import os, subprocess, numpy as np, mido
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__)); AD = os.path.join(HERE, "audio"); os.makedirs(AD, exist_ok=True)
SR = 48000; DUR = 58.0; N = int(SR * DUR)
SF = "/usr/share/sounds/sf3/MuseScore_General.sf3"
rng = np.random.default_rng(13)
PROG = {0: 0, 1: 48, 2: 42, 3: 43, 4: 8, 5: 46, 6: 61, 7: 60, 8: 47, 10: 52, 11: 45, 12: 89, 13: 44, 14: 49}
PAN = {0: 60, 1: 50, 2: 74, 3: 64, 4: 84, 5: 40, 6: 64, 7: 56, 8: 64, 10: 64, 11: 80, 12: 64, 13: 46, 14: 70}
_R = lambda s: s                          # video 4 is authored directly in final time
CUTS = [13.75, 32.45]                     # the music stops dead at the face-off and again when the advice begins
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
# ---------------------------------------------------------------- 0-13.75 ACT A (D minor): the plot, the advance, the second sale
note(PAD, 0.0, 13.7, [38, 45, 50], 48); ramp(PAD, 0.0, 1.4, 36, 92)
note(CB, 0.0, 13.7, 26, 66)
for j, p in enumerate((62, 65, 69, 74)): note(PNO, 0.14 + j * 0.40, 1.7, p, 58 - j * 3)
note(VC, 0.45, 1.5, [45, 50], 62); ramp(VC, 0.45, 1.4, 48, 104)
note(TIM, 1.90, 1.1, 38, 96); note(PNO, 1.90, 1.9, [26, 38], 100)
note(STR, 1.92, 3.3, [45, 50, 57], 62); ramp(STR, 1.92, 3.3, 46, 92)
note(TRM, 3.82, 2.2, [50, 53, 57, 62], 66); ramp(TRM, 3.82, 5.4, 28, 116)
note(HRP, 5.50, 2.2, [50, 57, 62, 69], 56)
note(CHO, 5.55, 2.8, [50, 53, 57], 54); ramp(CHO, 5.55, 7.3, 30, 92)
note(BRS, 6.50, 1.9, [38, 45, 50], 66); note(TIM, 6.50, 1.2, 38, 86)
prog = [(8.94, [50, 53, 57], 38), (10.00, [48, 51, 55], 36), (10.88, [46, 50, 53], 34), (11.90, [43, 46, 50], 31), (12.80, [41, 45, 48], 29)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(13.75, None, None)]):
    note(STR, t0, t1 - t0, c3, 66); note(CB, t0, t1 - t0, b, 64); pulse(PIZ, t0, t1, c3, 54); pulse(PNO, t0, t1, c3, 42, oct=24)
note(VC, 10.88, 2.8, [34, 41], 84); ramp(VC, 10.88, 13.6, 56, 122)
note(TIM, 13.60, 0.9, 38, 112); note(BRS, 13.60, 1.0, [38, 45, 50], 80)
# ---------------------------------------------------------------- 13.75-32.45 ACT B: which paper wins, and what is left
note(PAD, 14.30, 7.2, [26, 33], 44); ramp(PAD, 14.30, 16.0, 18, 88)
note(PNO, 16.02, 2.0, [50, 57], 62); note(PNO, 17.89, 2.2, [45, 52], 68)
note(CEL, 16.05, 1.3, [81, 86], 54); note(HRP, 17.92, 1.6, [57, 62, 69], 56)
note(VC, 19.90, 3.0, [26, 38], 88); ramp(VC, 19.90, 22.2, 52, 124)
note(TIM, 21.20, 1.4, 26, 112); note(BRS, 21.20, 1.6, [38, 45, 50], 80); note(CHO, 21.25, 2.0, [50, 57, 62], 72)
note(STR, 21.90, 2.6, [38, 50, 57, 62], 76); ramp(STR, 21.90, 23.4, 64, 118)
prog = [(23.93, [50, 53, 57], 38), (25.40, [46, 50, 53], 34), (26.17, [43, 46, 50], 31), (27.60, [45, 48, 52], 33)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(28.54, None, None)]):
    note(STR, t0, t1 - t0, c3, 62); note(CB, t0, t1 - t0, b, 60); pulse(PIZ, t0, t1, c3, 50)
note(TIM, 26.17, 1.0, 31, 104); note(BRS, 26.17, 1.2, [31, 38, 43], 74)
note(PAD, 28.54, 3.9, [26, 31, 34], 52); ramp(PAD, 28.54, 30.4, 80, 30)
note(VC, 29.57, 2.6, [26, 33], 70); note(PNO, 29.60, 2.0, 38, 48); note(PNO, 30.90, 1.4, 36, 42)
# ---------------------------------------------------------------- 32.45-61.2 ACT C (D major): the three shields, then the call
note(STR, 32.45, 3.4, [50, 57, 62, 66], 64); ramp(STR, 32.45, 34.0, 44, 100); note(CB, 32.45, 3.4, 38, 58)
note(CEL, 32.50, 1.4, [81, 86], 66); note(HRP, 32.50, 2.0, [62, 69, 74], 58)
note(HRN, 33.95, 2.0, [50, 57, 62], 72); note(TIM, 34.95, 0.7, 38, 92)
for j, p in enumerate((69, 74, 78, 81, 86)): note(HRP, 35.05 + j * 0.13, 1.3, p, 60)
prog = [(36.31, [50, 57, 62], 38), (37.70, [52, 59, 64], 40), (39.65, [50, 57, 62], 38), (41.10, [47, 54, 59], 35),
        (42.57, [45, 52, 57], 33), (44.00, [50, 57, 62], 38)]
for (t0, c3, b), (t1, _, _) in zip(prog, prog[1:] + [(45.83, None, None)]):
    note(STR, t0, t1 - t0, c3, 62); note(CB, t0, t1 - t0, b, 58); pulse(PIZ, t0, t1, c3, 52); pulse(PNO, t0, t1, c3, 38, oct=24)
note(CEL, 37.80, 1.6, [86, 90, 93], 68)
note(VC, 43.20, 1.6, [41, 48], 78)                                   # the old sale: one minor shadow inside the major
for j, p in enumerate((62, 66, 69, 74, 78, 81, 86)): note(HRP, 45.90 + j * 0.11, 1.5, p, 62)
note(STR, 45.83, 2.4, [50, 57, 62, 66], 72); ramp(STR, 45.83, 47.6, 58, 116); note(CEL, 46.10, 1.6, [86, 90], 70)
note(TIM, 48.38, 0.8, 31, 88); note(BRS, 48.38, 0.9, [31, 38, 43], 66)
note(PAD, 49.72, 7.4, [50, 57, 62], 50); ramp(PAD, 49.72, 51.2, 34, 86)
note(PNO, 49.80, 2.2, [62, 69], 58); note(PNO, 52.52, 1.6, [66, 73], 56); note(CEL, 53.71, 1.8, [81, 86, 90], 62)
note(STR, 56.03, 1.6, [50, 57, 62, 66], 70); note(HRN, 56.03, 1.5, [50, 57], 64)
note(STR, 57.40, 3.4, [38, 50, 57, 62, 66], 74); ramp(STR, 57.40, 60.9, 104, 26)
note(CEL, 57.45, 2.4, [86, 90, 93], 66); note(CB, 57.40, 3.4, 26, 62)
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
addm(rev_swell(0.6, (38, 45, 50)), 1.30, 0.14); addm(boom(56, 30, 2.4), 1.90, 0.48); addm(braam(2.0), 1.90, 0.15)
addm(riser(2.6, 200, 3000), 3.80, 0.07); addm(rev_swell(1.4, (50, 57, 62), 0.7), 5.50, 0.13)
addm(shimmer(2.4, (86, 90, 93)), 5.70, 0.055); addm(boom(50, 28, 2.4, 1.3), 6.50, 0.24)
addm(riser(1.5, 300, 4000), 12.25, 0.07); addm(boom(44, 28, 2.6, 1.5), 13.60, 0.42); addm(braam(2.2), 13.60, 0.18)
addm(rev_swell(1.0, (38, 45, 50), 0.6), 20.40, 0.13); addm(riser(1.1, 400, 6000), 20.20, 0.06)
addm(boom(50, 26, 3.2, 1.8), 21.25, 0.52); addm(braam(2.6), 21.25, 0.21); addm(shimmer(2.0, (86, 90, 93, 98)), 21.95, 0.055)
addm(boom(46, 28, 2.2, 1.2), 26.17, 0.26); addm(rev_swell(0.8, (31, 38, 43), 0.5), 28.40, 0.11)
addm(shimmer(2.4, (86, 90, 93)), 32.50, 0.05); addm(boom(44, 28, 2.0, 1.1), 34.95, 0.24)
addm(shimmer(2.2, (86, 90, 93, 98)), 37.85, 0.05); addm(shimmer(2.6, (90, 93, 98)), 45.95, 0.05)
addm(boom(40, 26, 1.8, 1.0), 48.40, 0.20); addm(shimmer(3.0, (86, 90, 93)), 53.75, 0.045)
addm(rev_swell(0.9, (50, 57, 62)), 57.40, 0.12); addm(shimmer(3.4, (86, 90, 93)), 57.45, 0.05)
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
def clink(f=3100):
    t = tt(0.4); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 9), (2.05, .5, 13), (3.1, .22, 18)))
add(S, lp(noise(0.9), 900) * np.exp(-tt(0.9) * 3.5), 0.45, 0.10)                      # the price rises out of the plot
add(S, thunk(58, 0.7), 1.90, 0.34); add(S, bp(noise(0.5), 900, 4200) * np.exp(-tt(0.5) * 9), 1.92, 0.16)   # the fifth breaks off
add(S, whoosh(1.2, 1100, 0.8), 2.10, 0.09); add(S, clack(1900), 3.26, 0.16, -0.25)     # ... and lands at the buyer
add(S, whoosh(2.4, 420, 0.8), 3.82, 0.10)                                              # the sun sweeps: registry day
add(S, clink(2600) * 0.8, 5.55, 0.10, 0.3); add(S, clink(3300) * 0.6, 6.15, 0.07, -0.3)  # the ghost outline ignites
add(S, paper(0.7, 1400, 5200), 6.15, 0.07, 0.2)
for i in range(16): add(S, clack(1400 + 500 * rng.random()) * 0.55, 8.95 + i * 0.145 + rng.random() * 0.03, 0.07, rng.uniform(-.6, .6))
add(S, paper(0.8, 1600, 5600), 11.00, 0.10, 0.25); add(S, thunk(64, 0.45, 0.5), 12.70, 0.18)   # the card goes across a second time
add(S, zap(1.5), 13.60, 0.055, 0.0)                                                    # the red line splits the plot
for t0 in (16.05, 16.35): add(S, paper(0.6, 1800, 6000), t0, 0.09, -0.3)
for t0 in (17.92, 18.25): add(S, paper(0.7, 1200, 5000), t0, 0.10, 0.25)
add(S, riser(1.0, 500, 7000) * 0.5, 20.30, 0.07); add(S, thunk(60, 0.8), 21.25, 0.40)  # the seal flares
add(S, zap(1.1), 21.80, 0.05, 0.0); add(S, clink(2200), 22.10, 0.10, 0.1)              # the gold re-draws round the winner
add(S, whoosh(1.0, 800, 0.8), 23.10, 0.10)                                             # into the paper: the desk
for t0 in (24.05, 24.70): add(S, paper(0.55, 1800, 6000), t0, 0.09, -0.3)
add(S, clack(1500), 24.78, 0.10, 0.3)
add(S, whoosh(0.7, 500, 0.7), 26.10, 0.12); add(S, thunk(50, 0.7, 1.0), 26.70, 0.42)   # the OWNER bar comes down
add(S, clink(1800) * 0.5, 27.32, 0.08); add(S, bp(noise(0.4), 300, 1800) * np.exp(-tt(0.4) * 12), 27.34, 0.10)
for i in range(9): add(S, thunk(66 - i * 2, 0.4, 0.5), 28.35 + i * 0.22, 0.14, rng.uniform(-.5, .5))   # the files stack up
add(S, clack(1100) * 0.7, 30.35, 0.10, 0.3)
add(S, paper(0.8, 1200, 5000), 32.60, 0.10, -0.3)
add(S, whoosh(0.4, 900, 0.7), 34.60, 0.09); add(S, thunk(52, 0.6, 1.0), 34.95, 0.40)   # the seal press
add(S, paper(0.7), 36.45, 0.09, 0.35); add(S, paper(0.6), 37.85, 0.09, -0.25)
add(S, paper(1.0, 1200, 5000), 40.15, 0.11)                                            # the certificate unrolls
add(S, thunk(44, 0.5, 0.3), 43.25, 0.16); add(S, clink(1500) * 0.4, 43.30, 0.07)       # the old sale lights up
tr = tt(1.3); add(S, (np.sin(2 * np.pi * np.cumsum(500 + 1700 * tr / 1.3) / SR) * 0.25 + bp(noise(1.3), 2000, 7000) * 0.5) * np.sin(np.pi * tr / 1.3) ** 1.2, 46.90, 0.08)
add(S, clink(2800), 48.05, 0.09, 0.3)
add(S, bp(noise(1.0), 300, 2600) * np.clip(1 - tt(1.0) / 1.0, 0, 1) ** 2, 48.60, 0.08, -0.2)   # cash leaves nothing
for i, t0 in enumerate((50.35, 50.60, 50.85)): add(S, paper(0.55, 1500, 5500), t0, 0.09, (i - 1) * 0.35)
add(S, clack(1700), 51.00, 0.09, 0.35)
add(S, whoosh(0.5, 2200, 0.8), 53.75, 0.07, 0.4)
add(S, whoosh(0.8, 600, 0.7), 56.90, 0.08)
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
