"""Mix the Odia voice with the score (ducked under it) and the foley.
Writes audio/mix_full.wav and audio/mix_nomusic.wav, 48 kHz stereo, -14 LUFS integrated,
true peak under -1.2 dBTP.   Usage: python3 mix9.py [music_rel_LU=-13] [sfx_rel_LU=-15]
"""
import os, sys, subprocess, numpy as np, pyloudnorm as pyln
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d

HERE = os.path.dirname(os.path.abspath(__file__)); AD = os.path.join(HERE, "audio")
SR = 48000; DUR = 66.30; N = int(SR * DUR)
MREL = float(sys.argv[1]) if len(sys.argv) > 1 else -13.0
SREL = float(sys.argv[2]) if len(sys.argv) > 2 else -15.0
VO = os.path.join(HERE, "vo.mp3")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", VO, "-ac", "1", "-ar", str(SR),
                "-c:a", "pcm_f32le", os.path.join(AD, "vo48.wav")], check=True)
_, v = wavfile.read(os.path.join(AD, "vo48.wav"))
v = np.pad(v.astype(np.float64), (0, max(0, N - len(v))))[:N]
_, M = wavfile.read(os.path.join(AD, "music.wav")); M = M.astype(np.float64)
_, S = wavfile.read(os.path.join(AD, "sfx.wav")); S = S.astype(np.float64)
meter = pyln.Meter(SR)
V = np.stack([v, v], 1)
lv = meter.integrated_loudness(V)

# sidechain: the voice's own activity drives the music gain, 7 dB down while he is speaking
rms = np.sqrt(uniform_filter1d(v ** 2, int(0.03 * SR)) + 1e-12)
act = (20 * np.log10(rms + 1e-12) > -42).astype(float)
act = uniform_filter1d(act, int(0.12 * SR))
att, rel = np.exp(-1 / (0.05 * SR)), np.exp(-1 / (0.38 * SR))
g = np.empty(N); y = 0.0
for i in range(N):
    a = act[i]; c = att if a > y else rel
    y = c * y + (1 - c) * a; g[i] = y
duck = 10 ** (-7.0 * g / 20)

# how loud the score sits under the voice, section by section - written to the film, not to a rule
TARGET = [(0.00, 3.30, -12), (3.30, 6.30, -10), (6.30, 9.60, -11), (9.60, 12.20, -14),
          (12.20, 15.40, -11), (15.40, 16.10, -8),  (16.10, 22.30, -13), (22.30, 29.30, -15),
          (29.30, 31.90, -13), (31.90, 33.50, -12), (33.50, 35.30, -8),  (35.30, 39.00, -10),
          (39.00, 40.60, -11), (40.60, 52.55, -14), (52.55, 55.30, -9),  (55.30, 59.20, -12),
          (59.20, 62.30, -13), (62.30, 66.30, -8)]
vact = v[g > 0.5]
vref = 20 * np.log10(np.sqrt(np.mean(vact ** 2)))
Mx = M * duck[:, None]
gdb = np.zeros(N)
for a0, b0, rel_ in TARGET:
    sl = slice(int(a0 * SR), int(b0 * SR))
    m = 20 * np.log10(np.sqrt(np.mean(Mx[sl] ** 2)) + 1e-9)
    gdb[sl] = np.clip(vref + rel_ - m, -20, 20)
gdb = uniform_filter1d(gdb, int(0.35 * SR)); gdb[: int(0.2 * SR)] = gdb[int(0.2 * SR)]
Md = Mx * (10 ** (gdb / 20))[:, None]

def setrel(X, rel_lu):
    l = meter.integrated_loudness(X)
    return X * 10 ** ((lv + rel_lu - l) / 20)
Ss = setrel(S, SREL)

def finish(X, name):
    l = meter.integrated_loudness(X)
    X = X * 10 ** ((-14.0 - l) / 20)
    raw = os.path.join(AD, name + "_pre.wav"); wavfile.write(raw, SR, X.astype(np.float32))
    out = os.path.join(AD, name + ".wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af",
                    "alimiter=limit=0.84:attack=2:release=80:level=disabled",
                    "-c:a", "pcm_s16le", out], check=True)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    I = [x for x in r.splitlines() if x.strip().startswith("I:")][-1].split()[1]
    P = [x for x in r.splitlines() if x.strip().startswith("Peak:")][-1].split()[1]
    print("%-12s I %s LUFS   true peak %s dBTP" % (name, I, P))
    os.remove(raw)

finish(V + Md + Ss, "mix_full")
finish(V + Ss, "mix_nomusic")

def lu(x, a, b):
    s = slice(int(a * SR), int(b * SR))
    return 20 * np.log10(np.sqrt(np.mean(x[s] ** 2)) + 1e-9)
print("voice reference while speaking %.1f dB" % vref)
for a, b, lab in ((0.1, 3.2, "opening"), (3.4, 6.2, "bank refuses"), (12.3, 15.3, "the pen"),
                  (16.2, 22.2, "the process"), (29.5, 35.2, "objection"), (35.4, 38.9, "hero"),
                  (52.6, 55.2, "new patta"), (62.4, 66.2, "end card")):
    print("%-13s voice %6.1f   music %6.1f   sfx %6.1f" % (lab, lu(V[:, 0], a, b), lu(Md[:, 0], a, b), lu(Ss[:, 0], a, b)))
