# Konark — voice + original score + foley → out/mix.wav (86.0 s, loops). Run: lemo-opuscar/.venv/bin/python mix.py
# One clock: 86 s = 32 bars of 4/4 (bar 2.6875 s), so the last bar runs into the first. Foley times come from events.json (ev.py: the picture itself).
import os, sys, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = '/home/user/lemomo-ai/lemo-opuscar'; sys.path.insert(0, os.path.join(LIB, 'core/audio'))
import sampler as S, sfx as X
SR = X.SR; DUR = 86.0; N = int(DUR * SR); NT = N + 5 * SR; Bt = DUR / 128; R = np.random.default_rng(11); S.seed(4)
mus, drm, fx, amb = (np.zeros((NT, 2), np.float32) for _ in range(4))
def b(bar, beat=0): return (bar * 4 + beat) * Bt
def tt(d): return np.arange(int(round(d * SR))) / SR
def nz(d): return R.standard_normal(int(round(d * SR)))
def put(buf, x, t, g=1., pan=0.):
    if 0 <= t < DUR + 1.5: X.add(buf, np.asarray(x, np.float32), t, g, float(np.clip(pan, -1, 1)))
def fade(x, a=.4, c=.6): n = len(x); e = np.ones(n); i, j = min(n, int(a * SR)), min(n, int(c * SR)); e[:i] = np.linspace(0, 1, i); e[n - j:] *= np.linspace(1, 0, j); return x * e
CA = {}
def nt(inst, p, t, d, v, g=.5, pan=0., att=.01, rel=.6):
    k = (inst, p, round(d, 2), round(v, 2), att, rel)
    if k not in CA: CA[k] = S.note(inst, p, d, v, attack=att, release=rel)
    put(mus, CA[k], t, g, pan)
def hit(inst, var, t, v, g=.6, pan=0., buf=None): put(drm if buf is None else buf, S.hit(inst, var, v), t, g, pan)

# ———————— instruments that no sample pack has ————————
def bansuri(seq, v=.5, pan=.05, o=0):          # seq: (time, midi, length); one breath, notes joined by meend
    t0 = seq[0][0]; t1 = seq[-1][0] + seq[-1][2] + .35; tm = tt(t1 - t0); m = np.zeros(len(tm)); a = np.zeros(len(tm)); vib = np.zeros(len(tm)); m[:] = seq[0][1]
    for i, (t, p, d) in enumerate(seq):
        k0 = int((t - t0) * SR); g = int(.085 * SR); prev = seq[i - 1][1] if i else p - 1.2; e = np.clip((np.arange(len(tm)) - k0) / g, 0, 1); e = e * e * (3 - 2 * e); on = np.arange(len(tm)) >= k0; m[on] = (prev + (p - prev) * e)[on]
        u = tm - (t - t0); env = np.clip(u / .07, 0, 1) * np.clip((d + .10 - u) / .12, 0, 1) * (.8 + .2 * np.sin(np.pi * np.clip(u / d, 0, 1))); a = np.maximum(a, env); vib += np.clip((u - .28) / .4, 0, 1) * (u < d) * (u > 0)
    f = 440 * 2 ** ((m + o - 69 + .16 * np.clip(vib, 0, 1) * np.sin(2 * np.pi * 5.1 * tm)) / 12); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) + .30 * np.sin(2 * ph + .4) + .17 * np.sin(3 * ph) + .05 * np.sin(4 * ph) + .02 * np.sin(5 * ph); br = X.bp(nz(t1 - t0)[:len(tm)], 900, 5200) * .10 + X.bp(nz(t1 - t0)[:len(tm)], 300, 900) * .05
    put(mus, (y * .16 + br * .33) * a * v, t0, 1, pan)
def mard(t, k, v=1., pan=0.):                  # mardala: the Odissi barrel drum. 'g' deep left head, 'd' both, 'n' ringing right rim, 't' closed slap
    if k == '.': return
    if k in 'gd': tm = tt(.55); f = 74 + 40 * np.exp(-tm * 22) + 9 * np.sin(np.pi * np.clip(tm / .4, 0, 1)); put(drm, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tm * 7.5) * .30 * v + X.lp(nz(.55), 700) * np.exp(-tm * 60) * .1 * v, t, 1, pan - .15)
    if k in 'nd': tm = tt(.42); put(drm, sum(np.sin(2 * np.pi * 293.7 * h * tm) * np.exp(-tm * (9 + 5 * h)) * a for h, a in ((1, .10), (2, .13), (3, .07), (4.02, .035))) * v + X.hp(nz(.42), 2000) * np.exp(-tm * 160) * .09 * v, t, 1, pan + .15)
    if k == 't': tm = tt(.09); put(drm, (X.bp(nz(.09), 500, 5000) * np.exp(-tm * 75) * .17 + np.sin(2 * np.pi * 410 * tm) * np.exp(-tm * 70) * .06) * v, t, 1, pan + .1)
def loop_(b0, b1, pat, v0, v1=None, step=.25, swing=0.):
    v1 = v0 if v1 is None else v1; n = int(round((b1 - b0) * 4 / step))
    for i in range(n): c = pat[i % len(pat)]; mard(b(b0) + i * step * Bt + (swing if i % 2 else 0) + R.uniform(-.004, .004), c.lower(), (v0 + (v1 - v0) * i / n) * (1.25 if c.isupper() else .8) * R.uniform(.88, 1.08))
def gini(t, v=1., pan=.35, ring=True):         # small brass cymbals
    d = .9 if ring else .12; tm = tt(d); put(drm, sum(np.sin(2 * np.pi * f * tm + q) * np.exp(-tm * k) for f, k, q in ((2510, 5, 0), (3980, 7, 1), (5630, 9, 2), (7340, 13, .5))) * .022 * v, t, 1, pan)
def ghanta(t, f=587.3, v=1., pan=0., d=4.5): tm = tt(d); put(mus, sum(np.sin(2 * np.pi * f * h * tm) * np.exp(-tm * k) * a for h, k, a in ((.5, .55, .5), (1, .8, 1), (1.19, 1.2, .55), (1.5, 1.6, .4), (2, 1.9, .5), (2.74, 3, .3), (3.8, 5, .2), (5.2, 8, .12))) * np.minimum(1, tm / .002) * .055 * v, t, 1, pan)
def shankha(t, d=2.2, v=1., f0=293.7):
    tm = tt(d); f = f0 * (1 - .06 * np.exp(-tm / .16)) * (1 + .003 * np.sin(2 * np.pi * 5.5 * tm)); ph = 2 * np.pi * np.cumsum(f) / SR; e = np.minimum(1, tm / .28) ** 1.5 * np.minimum(1, (d - tm) / .5); y = np.sin(ph) + e * (.6 * np.sin(2 * ph) + .42 * np.sin(3 * ph) + .22 * np.sin(4 * ph) + .13 * np.sin(5 * ph) + .06 * np.sin(7 * ph)); put(mus, (y + X.bp(nz(d)[:len(tm)], 300, 2500) * .10) * e * .085 * v, t, 1, 0)
def tanp(t, f, v=.05, pan=0., sd=0):
    tm = tt(4.2); y = np.zeros_like(tm)
    for h in range(1, 18): y += (.35 + np.exp(-((h - (6.5 + 4 * np.sin(2 * np.pi * .3 * tm + sd))) ** 2) / 10)) / h ** .85 * np.sin(2 * np.pi * f * h * tm + h * 1.3 + sd)
    put(mus, y / np.abs(y).max() * np.exp(-tm / 2) * np.minimum(1, tm / .012) * v, t, 1, pan)
def boom(t, v=1., f=36): tm = tt(2.2); put(drm, np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-tm * 14)) / SR) * np.exp(-tm * 2.3) * .42 * v + X.lp(nz(2.2), 180) * np.exp(-tm * 5) * .2 * v, t); hit('gran_cassa', None, t, min(1, .85 * v), .55 * v)
def swell(t1, d=1.6, v=1., lo=300, hi=7000): u = tt(d) / d; put(drm, X.bp(nz(d), lo, hi) * u ** 3 * .10 * v, t1 - d, 1, -.3); put(drm, X.bp(nz(d), lo, hi) * u ** 3 * .10 * v, t1 - d, 1, .3)
def pad(bar, ch, bars=1, v=.3, hi=True, g=.32, low=True, beat=0, att=.35, rel=1.0):
    d = bars * 4 * Bt * 1.02; t = b(bar, beat); root = ch[0]
    if low: nt('contrabass', root - 12, t, d, v, g * 1.15, -.1, att, rel); nt('cellos', root, t, d, v, g, .25, att, rel)
    for i, p in enumerate(ch[1:]): nt('violas' if p < 62 else 'violins', p, t, d, v, g * .8, (-.45, .4, -.2, .2)[i % 4], att, rel)
    if hi: nt('violins', ch[-1] + 12, t, d, v * .8, g * .5, -.4, att, rel)
def spic(b0, b1, chords, v0, v1, inst='violas', sub=.5, g=.42):
    n = int(round((b1 - b0) * 4 / sub))
    for i in range(n): c = chords[int(i * sub // 4) % len(chords)]; p = c[(0, 1, 2, 1, 3, 1, 2, 1)[i % 8] % len(c)]; v = v0 + (v1 - v0) * i / n; nt('cellos_spic' if p < 57 else 'violins_spic', p, b(b0) + i * sub * Bt, .16, min(1, v * (1.25 if i % 4 == 0 else .85)), g, -.35 if i % 2 else .3, .002, .2)
def brass(t, ps, d, v=.6, g=.3):
    for i, p in enumerate(ps): nt('horn' if p < 66 else 'trumpet', p, t, d, v, g * (1 if p < 66 else .55), (-.35, .15, .4)[i % 3], .03, .5)
D, G_, A, Bm, Em, Fs = (50, 57, 62, 66), (43, 59, 62, 67), (45, 57, 61, 64), (47, 59, 62, 66), (40, 59, 64, 67), (42, 57, 61, 66)

# ———————— the score ————————
for i, bar in enumerate(np.arange(0, 32, 1.0)):                       # the tanpura is the ground under everything
    q = .25 if 25.9 < bar < 28 else 1.
    for j, (f, p) in enumerate(((110, -.3), (146.8, .25), (146.8, .3), (73.4, 0))): tanp(b(bar, j), f * 1.0, .035 * q, p, i * 4 + j)
# 0-1 the temple stands, then time runs backwards
boom(0, 1.0); brass(0, (50, 57, 62, 66), 1.5, .75, .34); pad(0, D, 1, .55, att=.02); ghanta(0, 587.3, .8); hit('sus_cymbal', None, 0, .4, .2); spic(0, 1.25, [(62, 66, 69, 74), (57, 62, 64, 69)], .75, .25, g=.34); pad(1, (45, 57, 62, 64), 1, .22, hi=False)
bansuri([(3.52, 69, .5), (4.02, 71, .28), (4.30, 69, .55)], .34)                                                      # the question
swell(5.66, 1.0, 1.0)
# 2 the chariot
boom(5.70, .9); brass(5.72, (50, 57, 62), .5, .8); brass(b(2, 1), (57, 62, 66), .5, .8); brass(b(2, 2), (62, 66, 69), 1.35, .9, .34); pad(2, D, 1, .5, att=.03); shankha(5.75, 1.9, .55); nt('timpani', 38, 5.7, 1.5, .8, .5); hit('sus_cymbal', None, 5.72, .5, .22)
# 3-4 a chariot of stone: the main theme for the first time
pad(3, G_, 1, .42); pad(4, A, .5, .5); spic(3, 4.4, [(55, 59, 62, 67), (57, 61, 64, 69)], .4, .85); loop_(3, 4.4, 'G.ntG.nt', .35, .8, .5); bansuri([(b(3), 69, .95), (b(3, 1.5), 71, .3), (b(3, 2), 74, 1.25), (b(4, 0), 76, .62), (b(4, 1), 78, .85)], .5); swell(11.42, 1.2, .8); boom(11.42, .8); brass(b(3), (55, 62), 2.4, .45, .22)
# 5 sand: almost nothing
nt('cellos', 47, 12.2, 2.9, .3, .3, .2, .5, .8); bansuri([(13.45, 66, .5), (13.95, 64, .4), (14.35, 62, 1.0)], .32)
# 6 the river
pad(6, G_, 1, .33, att=.6); pad(15.36 / (4 * Bt), (50, 57, 62), .4, .2, hi=False)
for i in range(18): nt('harp', (55, 62, 66, 69, 71, 74, 71, 69, 66)[i % 9] + (0 if i < 9 else -2 if i % 9 in (0,) else 0), 15.45 + i * Bt / 4, 1.6, .42, .34, -.4 + .8 * (i % 9) / 9)
bansuri([(15.55, 71, .75), (16.3, 74, .5), (16.8, 73, .22), (17.0, 71, .4), (17.4, 69, .35), (17.75, 71, .85)], .5)
# 7 it sinks
nt('contrabass', 40, 18.8, 2.7, .6, .6, 0, .1, .5); nt('cellos', 47, 18.8, 1.3, .5, .4, .2, .2, .3); nt('cellos', 46, 20.1, 1.5, .6, .42, .2, .1, .3); nt('trombone', 40, 20.6, .9, .5, .26, -.3, .15, .4); hit('gran_cassa', None, 20.05, .6, .5); hit('gran_cassa', None, 20.9, .8, .6)
# 8-10 the foundation, the platform, wheels, horses: the work groove
CH = [(47, 59, 62, 66), (43, 59, 62, 67), (50, 62, 66, 69)]; boom(21.80, .9)
for i, c in enumerate((Bm, G_, D)): pad(8 + i, c, 1, .34 + .08 * i, att=.12)
spic(8.1, 11.1, [(59, 62, 66, 71), (55, 59, 62, 67), (57, 62, 66, 69)], .45, .9); loop_(8.1, 9.5, 'G.t.n.t.G.gtn.tt', .5, .7); loop_(9.5, 11.1, 'D.tnt.ntG.gtnnTt', .7, 1.0)
for i in range(12): gini(b(8, 1 + i), .7 if i % 2 else .4, ring=i % 2 == 0)
brass(b(9), (55, 62), 2.4, .5, .22); brass(b(10), (57, 62, 66), 1.1, .6, .24); brass(28.12, (62, 66), .4, .75, .26); brass(28.72, (62, 69), .4, .8, .26); brass(29.32, (66, 74), .75, .9, .28); boom(28.12, .7); boom(29.32, .75)
# 11 only for show?
bansuri([(30.25, 69, .4), (30.65, 71, .3), (30.95, 73, .85)], .36); swell(32.55, .9, .6)
# 12-13 No: the wheel is a clock
boom(32.57, .9); pad(32.57 / (4 * Bt), Bm, .75, .3, att=.03, hi=False)
for i in range(16): t = 33.03 + i * Bt / 2 * .86; nt('violins_pizz', (59, 66, 62, 66, 59, 67, 62, 67)[i % 8] + 12, t, .3, .45, .28, .3 * (-1) ** i); hit('snare', None, t, 0, 0) if False else None
bansuri([(34.0, 74, .9), (34.95, 73, .3), (35.25, 71, .85), (36.2, 69, .5), (36.7, 71, .3), (37.0, 74, .75)], .48); pad(13, G_, .9, .34, att=.4)
# 14 the empty seat
pad(14.1, (50, 57, 61, 64), .8, .26, att=.6); bansuri([(38.65, 66, .55), (39.2, 69, .5), (39.7, 68.0, .22), (39.92, 66, .75)], .42); swell(40.95, 1.1, 1.1)
# 15-16 the spire
boom(41.0, 1.0); spic(15.25, 17.0, [(59, 62, 66, 71), (62, 67, 71, 74)], .55, 1.0); loop_(15.25, 16.55, 'D.tnG.ntD.gtnnTt', .65, 1.1); pad(15.25, Bm, .75, .45, att=.05); pad(16, (43, 59, 62, 67), .57, .6, att=.05); brass(41.0, (47, 54, 59), 1.6, .65, .26); brass(b(16), (55, 59, 62), 1.4, .75, .28)
nt('violins', 74, 41.0, 1.0, .6, .36, -.3, .05); nt('violins', 78, 41.98, .95, .65, .36, -.3, .05); nt('violins', 81, b(16), .7, .75, .38, -.3, .05); nt('violins', 83, 43.75, .75, .8, .38, -.3, .05)
swell(44.53, 1.2, 1.3); boom(44.53, 1.15); brass(44.53, (50, 57, 62, 66, 69), 1.5, .95, .34); pad(44.53 / (4 * Bt), D, .55, .7, att=.02); ghanta(44.56, 587.3, 1.1); hit('sus_cymbal', None, 44.53, .8, .3); shankha(44.7, 1.5, .5)
# 17-18 far out at sea
pad(17.15, Bm, .85, .3, att=.7, hi=False); pad(18, Fs, .55, .28, att=.5, hi=False); nt('horn', 59, 47.0, 1.3, .4, .3, -.5, .25, .8); nt('horn', 62, 48.35, 1.2, .4, .28, -.5, .2, .9); bansuri([(47.6, 71, .6), (48.2, 69, .3), (48.5, 66, 1.05)], .36, .4)
# 19 a stream of lamps
pad(18.65, G_, .85, .24, att=.8)
for i, p in enumerate((74, 78, 81, 78, 76, 74)): nt('glass', p, 50.15 + i * .39, 1.6, .35, .22, (-1) ** i * .4)
gini(50.2, .5); gini(51.55, .5); swell(52.95, 1.1, 1.0)
# 19.7-21 the great hall
boom(52.98, 1.0); spic(19.72, 21.0, [(59, 62, 66, 71), (62, 67, 71, 74)], .6, 1.0); loop_(19.72, 21, 'D.tnG.ntDngtnnTt', .7, 1.15); pad(19.72, (52, 59, 64, 67), .5, .42, att=.05); pad(20.22, G_, .4, .5, att=.05); pad(20.62, A, .4, .6, att=.05)
for i in range(9): gini(b(19, 3 + i * .5), .5 + .05 * i, ring=i % 2 == 0)
nt('violins', 76, 53.0, 1.2, .6, .36, -.3, .05); nt('violins', 79, 54.35, .95, .7, .36, -.3, .05); nt('violins', 81, 55.4, 1.0, .8, .38, -.3, .05); swell(56.42, 1.2, 1.3)
boom(56.44, 1.2); brass(56.44, (50, 57, 62, 66, 69), 1.3, .95, .36); pad(21, D, .5, .72, att=.02); ghanta(56.46, 587.3, 1.1); hit('sus_cymbal', None, 56.44, .85, .3); bansuri([(56.5, 78, .45), (56.95, 81, .75)], .4)
# 22 who holds the roof?
nt('contrabass', 40, 58.1, 2.8, .5, .6, 0, .5, .6); nt('cellos', 46, 58.6, 2.2, .35, .34, .3, .6, .5); nt('violins_trem', 70, 58.9, 1.8, .28, .2, -.3, .7, .4)
# 23-24 iron: the blows are the drum
nt('cellos', 47, 61.05, 2.4, .5, .36, .2, .1); nt('contrabass', 35, 61.05, 2.4, .5, .5, 0, .1)
for i in range(7): hit('gran_cassa', None, 61.08 + .36 * i, .5 + .04 * i, .34)
spic(63.5 / (4 * Bt), 65.55 / (4 * Bt), [(55, 59, 62, 67)], .5, 1.0); pad(63.5 / (4 * Bt), G_, .75, .5, att=.05); brass(64.62, (55, 62, 67), .8, .8, .28); boom(64.6, .8); boom(65.51, .95)
# 24.5-25 the crown stone goes up
pad(65.7 / (4 * Bt), (50, 57, 62, 66), .7, .4, att=.3); pad(25.15, A, .75, .42, att=.3)
for i in range(11): nt('violins_trem', 69 + (0, 0, 2, 2, 4, 4, 5, 5, 7, 7, 9)[i], 65.9 + i * .31, .36, .3 + .04 * i, .22, -.3, .05, .25)
hit('gran_cassa', None, 68.38, .9, .7)
# 26-27 a boy, one lamp
bansuri([(65.95, 74, .7), (66.65, 76, .3), (66.95, 78, .95), (68.0, 76, .3), (68.3, 74, .35), (68.7, 71, .85)], .34, -.1); bansuri([(70.0, 66, .75), (70.8, 69, .45), (71.25, 71, .95), (72.25, 69, .3), (72.6, 74, .75)], .42, 0); nt('cellos', 47, 70.6, 2.0, .2, .26, .2, .8, .8)
for t in (70.3, 71.1, 71.85): put(drm, X.heartbeat(.5), t, .45)
ghanta(72.58, 293.7, .9); boom(72.56, .6); pad(27.1, G_, .55, .5, att=.6, g=.36); nt('violins', 86, 73.45, .95, .5, .26, .2, .5, .25); swell(74.44, 1.15, 1.2)
# 27.7-28 the lamp falls in silence; the ring lights twelve hundred
ghanta(74.98, 880, .8, 0, 3.5); pad(75.0 / (4 * Bt), (50, 57, 62, 66), .72, .42, att=.8, g=.4); nt('organ_soft', 62, 75.1, 1.8, .35, .2, 0, .5, .8); nt('organ_soft', 69, 75.1, 1.8, .3, .16, 0, .6, .8)
for i in range(14): nt('glass', (74, 78, 81, 86, 90)[i % 5], 75.25 + i * .105, 1.4, .25 + .01 * i, .15, R.uniform(-.8, .8))
bansuri([(75.35, 74, .5), (75.85, 76, .25), (76.1, 78, .75)], .44)
# 28.7-29 even today the wheel turns
for i in range(7): nt('violins_pizz', (71, 78, 74, 78, 71, 79, 74)[i], 77.05 + i * Bt / 2, .3, .42, .26, .3 * (-1) ** i)
pad(28.72, G_, .85, .3, att=.4, hi=False); bansuri([(77.3, 74, .55), (77.85, 73, .25), (78.1, 71, .7)], .42); swell(79.5, 1.0, .9)
# 29.6-31 you built it
boom(79.5, 1.0); spic(29.58, 31.0, [(57, 61, 64, 69), (62, 66, 69, 74)], .6, 1.0); loop_(29.58, 30.4, 'D.tnG.ntDngtnnTt', .7, 1.15); pad(29.58, A, .42, .5, att=.04); pad(30, G_, .42, .6, att=.04); brass(80.45, (55, 62, 67), .85, .8, .3)
nt('violins', 81, 79.5, .55, .7, .36, -.3, .04); nt('violins', 83, 80.05, .5, .75, .36, -.3, .04); nt('violins', 86, 80.6, 1.1, .85, .38, -.3, .04)
swell(81.75, 1.1, 1.3); boom(81.75, 1.15); brass(81.75, (50, 57, 62, 66, 69), 1.5, 1.0, .36); pad(81.75 / (4 * Bt), D, 1.45, .62, att=.02, rel=2.2); ghanta(81.77, 587.3, 1.2); hit('sus_cymbal', None, 81.75, .85, .3); shankha(82.95, 2.4, .8)
bansuri([(83.2, 69, .45), (83.65, 71, .3), (83.95, 74, .8), (84.8, 76, .3), (85.1, 74, .85)], .46); swell(86.0, .9, .7)

# ———————— the temple's own sounds ————————
for t, f, v in ((9.9, 587.3, .5), (21.84, 440.0, .5), (32.6, 587.3, .45), (38.4, 880.0, .32), (41.02, 587.3, .5), (53.0, 587.3, .5), (62.0, 293.7, .4), (79.52, 587.3, .5)): ghanta(t, f, v, .1)
shankha(41.1, 1.7, .32); shankha(79.55, 1.8, .42)
for t0, n, v in ((81.8, 20, .55), (41.02, 16, .4), (53.0, 16, .45)):
    for i in range(n): gini(t0 + i * Bt / 2, v * (1 if i % 4 == 0 else .55), .4 if i % 2 else -.4, ring=i % 4 == 0)
loop_(30.45, 31.9, 'G..n.tn.G.ntn.tn', .35, .45)

# ———————— foley ————————
def stone_s(sz, k):                            # a dressed block set down: body, crack, grit; bigger is lower and longer
    r = np.random.default_rng(k); d = .35 + .3 * sz; tm = tt(d); f = 150 - 85 * sz + r.uniform(-9, 9); nn = r.standard_normal(len(tm)); y = np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-tm * 40)) / SR) * np.exp(-tm * (24 - 12 * sz)) * (.35 + .5 * sz)
    for q in range(3): fq = r.uniform(380, 1700) * (1.3 - .5 * sz); y += np.sin(2 * np.pi * fq * tm + q) * np.exp(-tm * r.uniform(50, 95)) * .13
    return y + X.lp(nn, 1500) * np.exp(-tm * 38) * .30 + X.bp(nn, 2000, 7500) * np.exp(-tm * 70) * .16 + X.bp(nn, 700, 3500) * (tm > .04) * np.exp(-np.clip(tm - .04, 0, None) * 26) * .06
ST = {z: [stone_s(z / 4, z * 50 + i) for i in range(9)] for z in range(5)}
def stone(t, sz=.5, v=1., pan=0.): put(fx, ST[int(np.clip(round(sz * 4), 0, 4))][R.integers(9)], t, .34 * v, pan)
def rumble(t, d, v=1., lo=32, hi=260, p=.8): put(fx, X.bp(nz(d), lo, hi) * np.sin(np.pi * np.clip(tt(d) / d, 0, 1)) ** p * .17 * v, t)
def grind(t, d, v=1., pan=0.): tm = tt(d); put(fx, X.bp(nz(d), 160, 1500) * (.6 + .4 * np.sin(2 * np.pi * 17 * tm + 2 * np.sin(9 * tm))) * np.sin(np.pi * np.clip(tm / d, 0, 1)) ** .6 * .09 * v, t, 1, pan)
def whoosh(t, d=.6, v=1., pan=0., lo=250, hi=3200): put(fx, X.bp(nz(d), lo, hi) * np.sin(np.pi * np.clip(tt(d) / d, 0, 1)) ** 2 * .12 * v, t, 1, pan)
def chisel(t, v=1., pan=0.): f = R.uniform(2300, 3300); tm = tt(.16); put(fx, (np.sin(2 * np.pi * f * tm) * np.exp(-tm * 48) + .6 * np.sin(2 * np.pi * f * 1.53 * tm) * np.exp(-tm * 70)) * .055 * v + X.bp(nz(.16), 1500, 8000) * np.exp(-tm * 130) * .07 * v, t, 1, pan)
def anvil(t, v=1.):
    tm = tt(1.3); put(fx, sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * k) * a for f, k, a in ((1180, 6, .3), (2210, 8, .45), (3390, 10, .3), (4870, 16, .2), (430, 14, .3))) * .16 * v + X.lp(nz(1.3), 900) * np.exp(-tm * 55) * .3 * v, t, 1, .05); d = .7; put(fx, X.hp(nz(d), 3500) * np.exp(-tt(d) * 7) * (R.uniform(0, 1, int(round(d * SR))) > .985) * .3 * v, t + .01, 1, .1)
def creakw(t, d=.9, v=1., pan=0., f=95): tm = tt(d); fr = f * (1 + .35 * np.sin(np.pi * tm / d) + .04 * np.sin(23 * tm)); p = np.cumsum(fr) / SR; y = X.bp((np.mod(p, 1) < .09).astype(float) - .09, 250, 2600) * np.sin(np.pi * tm / d) ** .7; put(fx, y * .30 * v, t, 1, pan)
def foot(t, v=1., pan=0., sand=True): d = .13; tm = tt(d); put(fx, X.bp(nz(d), 350 if sand else 180, 2600 if sand else 1500) * np.sin(np.pi * tm / d) ** 1.5 * .055 * v + (0 if sand else np.sin(2 * np.pi * 95 * tm) * np.exp(-tm * 45) * .08 * v), t, 1, pan)
def feet(t0, t1, rate, n, v=1., pan=0., sand=True):
    for k in range(n):
        t = t0 + R.uniform(0, 1 / rate)
        while t < t1: foot(t + R.uniform(-.02, .02), v * R.uniform(.5, 1), pan + R.uniform(-.5, .5), sand); t += 1 / rate * R.uniform(.96, 1.04)
def surf(t0, t1, v=1., near=False, wrap=False):
    d = t1 - t0; tm = tt(d); 
    for ps in (-.35, .4):
        y = np.zeros(len(tm)); c = -R.uniform(1, 3)
        while c < d: y += np.where(tm > c, np.clip((tm - c) / 1.1, 0, 1) ** 2 * np.exp(-np.clip(tm - c - 1.1, 0, None) / 1.4), 0) * R.uniform(.7, 1.1); c += R.uniform(3, 4.4)
        put(amb, fade((X.bp(nz(d)[:len(tm)], 130, 5200 if near else 2400) * y * .055 + X.lp(nz(d)[:len(tm)], 260) * .035) * v, 0 if wrap else .7, 0 if wrap else .9), t0, 1, ps)
def wind(t0, t1, v=1., lo=170, hi=1500):
    d = t1 - t0; tm = tt(d)
    for ps in (-.5, .5): put(amb, fade(X.bp(nz(d)[:len(tm)], lo, hi) * (.65 + .35 * np.sin(tm * R.uniform(.7, 1.3) + R.uniform(0, 6))) * .035 * v, .8, .9), t0, 1, ps)
def crowd(t0, t1, v=1.):
    d = t1 - t0; tm = tt(d)
    for k in range(18): put(amb, fade(X.bp(nz(d)[:len(tm)], R.uniform(240, 520), R.uniform(900, 2300)) * np.clip(np.sin(2 * np.pi * R.uniform(1.8, 4) * tm + R.uniform(0, 6)) * np.sin(2 * np.pi * R.uniform(.2, .5) * tm + R.uniform(0, 6)), 0, 1) * .017 * v, .7, .8), t0, 1, R.uniform(-.8, .8))
def lap(t0, t1, v=1.):
    for t in np.arange(t0, t1, .42): tm = tt(.5); f = R.uniform(260, 520); put(amb, (np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * tm)) / SR) * np.exp(-tm * 13) * .02 + X.bp(nz(.5), 300, 2200) * np.sin(np.pi * tm / .5) ** 2 * .035) * v, t + R.uniform(0, .25), 1, R.uniform(-.7, .7))
def gull(t, v=1., pan=0.):
    for k in range(int(R.integers(2, 4))): d = .28; tm = tt(d); f = 1500 + 700 * np.sin(np.pi * tm / d) - 250 * tm / d; put(amb, X.bp(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 1200, 4500) * np.sin(np.pi * tm / d) * .012 * v, t + k * .36, 1, pan)
def flap(t, d=.8, v=1., pan=0.): tm = tt(d); put(fx, X.bp(nz(d), 120, 2600) * np.clip(np.sin(2 * np.pi * 6.5 * tm + 2 * np.sin(4 * tm)), 0, 1) ** 2 * np.sin(np.pi * tm / d) * .17 * v, t, 1, pan)
def fire(t0, t1, v=1.):
    d = t1 - t0; put(amb, fade(X.lp(nz(d), 420) * (.7 + .3 * np.sin(tt(d) * 11)) * .05 * v, .4, .4), t0)
    for _ in range(int(d * 26)): tm = tt(.018); put(amb, X.hp(nz(.018), 1600) * np.exp(-tm * 220) * R.uniform(.03, .13) * v, R.uniform(t0, t1), 1, R.uniform(-.5, .5))
def splash(t, v=1.): tm = tt(1.1); put(fx, X.bp(nz(1.1), 500, 7000) * np.exp(-tm * 6) * np.minimum(1, tm / .01) * .16 * v, t); f = 330 + 900 * tm; put(fx, np.sin(2 * np.pi * np.cumsum(f[:int(.22 * SR)]) / SR) * np.exp(-tm[:int(.22 * SR)] * 16) * .22 * v, t + .05)

def knock(t, v=1., pan=0., f=210):              # seasoned timber taking weight: a warm, short, woody 'tok' with a little air, never a groan
    d = .5; tm = tt(d); put(fx, sum(np.sin(2 * np.pi * f * h * tm + h) * np.exp(-tm * k) * a for h, k, a in ((1, 15, 1), (1.98, 22, .5), (3.03, 34, .28), (5.4, 60, .12))) * np.minimum(1, tm / .003) * .15 * v + X.bp(nz(d), 400, 2400) * np.exp(-tm * 80) * .07 * v, t, 1, pan)
def ropes(t, d=.5, v=1., pan=0.):               # hemp drawn tight: small dry ticks that quicken, high and soft
    n_ = int(d * 34); [put(fx, X.bp(nz(.02), 1400, 5200) * np.exp(-tt(.02) * 240) * .10 * v * np.sin(np.pi * (i + .5) / n_), t + d * (i / n_) ** .8 + R.uniform(-.004, .004), 1, pan) for i in range(n_)]
def trickle(t, d=1.2, v=1., pan=0.):            # grains running down stone
    y = X.hp(nz(d), 2600) * (.35 + .65 * (R.uniform(0, 1, int(round(d * SR))) > .93)) * np.sin(np.pi * np.clip(tt(d) / d, 0, 1)) ** .8; put(fx, y * .055 * v, t, 1, pan); [put(fx, X.bp(nz(.03), 900, 3800) * np.exp(-tt(.03) * 170) * R.uniform(.02, .07) * v, t + R.uniform(0, d), 1, pan + R.uniform(-.3, .3)) for _ in range(int(d * 12))]
def ironring(t, v=1., pan=0., f=523.3, d=3.2):  # a long clean bar of iron ringing like a temple bell, tuned to the score
    tm = tt(d); put(fx, sum(np.sin(2 * np.pi * f * h * tm + h) * np.exp(-tm * k) * a for h, k, a in ((1, 1.4, .8), (2.76, 2.4, .45), (5.4, 4.2, .22), (8.93, 7, .10))) * np.minimum(1, tm / .003) * .075 * v, t, 1, pan)
def ghungur(t, d=.6, v=1., pan=0.):             # a string of tiny brass bells
    for _ in range(int(d * 26)): f = R.uniform(4200, 7200); tm = tt(.16); put(fx, (np.sin(2 * np.pi * f * tm) + .5 * np.sin(2 * np.pi * f * 1.51 * tm)) * np.exp(-tm * 42) * .016 * v * R.uniform(.4, 1), t + R.uniform(0, d), 1, pan + R.uniform(-.25, .25))

E_ = json.load(open(os.path.join(HERE, 'events.json')))
last = {}
for t, k, sz, pan, dist in E_['land']:         # one sound per stone, thinned only where stones land closer together than the ear can part them
    gap = {'un': .032, 'plat': .030, 'tower': .028, 'hall': .028, 're': .030}[k]; big = sz > 5
    if t - last.get(k, -1) < gap and not (big and t - last.get(k + 'B', -1) > .12): continue
    last[k] = t; v = {'un': .34, 'plat': .60, 'tower': .72, 'hall': .74, 're': .60}[k] * R.uniform(.55, 1.05) * (1.35 if big else 1)
    if big: last[k + 'B'] = t
    z = np.clip(np.log2(max(sz, .25) + .6) / 3.2, 0, 1)
    if k == 'un': put(fx, ST[int(round(z * 4))][R.integers(9)][::-1], t - .15, .34 * v, pan)          # time runs backwards, so does the sound
    else: stone(t, z, v, pan)
l = -1
for t, g, sz, pan, dist, off in E_['fly']:
    if g == 'pit' and t - l > .03: stone(t, .75, .62 * R.uniform(.6, 1.1), pan); l = t
    if g == 'shrine' and t < 5: stone(t, .5, .6, pan)
for t, k, n_, pan, dist in E_['burst']:
    if k == 'chip': whoosh(t, .25, .5 * min(1.5, n_ / 200), pan, 1200, 7000); [chisel(t + R.uniform(0, .18), .5, pan) for _ in range(2)]
    if k == 'sand' and n_ > 200: d = 1.1; put(fx, X.hp(nz(d), 1400) * np.exp(-tt(d) * 3.5) * np.minimum(1, tt(d) / .03) * .045 * min(1.6, n_ / 700), t, 1, pan)
rumble(.2, 3.0, 1.0); grind(.5, 2.4, .6); wind(0, 6, .8); surf(0, 5.3, 1.0, wrap=True); gull(.7, 1, .5); gull(2.0, .8, -.4)
# the shrine crumbles, the chariot comes: wind, hooves, a rush of light
rumble(5.1, .9, .5); d = 1.5; put(fx, X.bp(nz(d), 1200, 9000) * np.sin(np.pi * np.clip(tt(d) / d, 0, 1) ** .7) * .085, 4.98); trickle(5.05, 1.5, 1.2, -.1)
for i in range(30):
    t = 5.75 + i * .066
    if i % 4 != 3 and t < 7.75: tm = tt(.14); put(fx, (np.sin(2 * np.pi * (105 + 30 * (i % 3)) * tm) * np.exp(-tm * 38) * .22 + X.bp(nz(.14), 400, 2600) * np.exp(-tm * 60) * .07) * (.35 + .9 * (t - 5.75) / 2), t, 1, (-.3, 0, .3)[i % 3])
whoosh(6.5, 1.5, 1.6, 0, 150, 2600); whoosh(7.25, .8, 1.8, -.2, 300, 5000); boom(7.62, .65)
# the drawing, then stone rising out of it
for i in range(16): nt('glass', (74, 78, 81, 83, 86, 90)[i % 6], 8.1 + i * .085, 1.0, .25, .10, -.7 + i * .09)
d = 1.6; put(fx, X.bp(nz(d), 3000, 9000) * np.sin(np.pi * tt(d) / d) * .025, 8.0); rumble(9.7, 1.8, 1.1); grind(9.8, 1.6, .9); stone(11.42, 1, 1.5)
wind(8, 15.4, .7); d = 3.0; put(fx, X.bp(nz(d), 1500, 9000) * np.sin(np.pi * np.clip(tt(d) / d, 0, 1)) ** .8 * .06, 12.3); rumble(12.35, 2.2, .7); wind(12, 15.2, 1.2, 300, 3200); trickle(12.2, 2.2, 1.6, -.2); trickle(12.5, 1.9, 1.4, .25)
# river, sails, oars
lap(14.6, 18.0, 1.2); surf(14.4, 19.2, .9, near=True); [knock(t, v, p, f) for t, v, p, f in ((15.5, .6, -.4, 196), (16.35, .7, .3, 220), (17.1, .8, -.1, 185), (17.62, 1.0, .1, 165), (17.74, .6, .2, 247))]; [ropes(t, .6, .8, p) for t, p in ((15.9, .3), (16.9, .2))]; flap(15.3, 1.0, .7, .1); flap(16.7, .9, .7, .3); [gull(t, .9, p) for t, p in ((15.6, .6), (17.2, -.6))]
d = 1.1; put(fx, X.bp(nz(d), 350, 3800) * np.sin(np.pi * tt(d) / d) ** .8 * .10, 17.0, 1, .05); splash(17.3, .35); [ghungur(t, .7, .8, p) for t, p in ((15.2, -.3), (16.6, .3), (18.0, .2))]; crowd(16.6, 19.4, .8); feet(17.0, 19.2, 2.1, 7, .8, .3); whoosh(17.9, 1.3, .55, 0, 200, 1800)
# the cart
wind(18.5, 58, .45); feet(18.65, 21.3, 2.2, 9, 1.1, .4); [knock(t, v, -.2, f) for t, v, f in ((18.8, .8, 175), (19.15, .6, 208), (19.5, .9, 165), (20.06, 1.1, 147), (20.5, .8, 156), (20.95, 1.0, 139))]; [ropes(t, .7, 1.0, .4) for t in (18.9, 19.7, 20.5)]; trickle(20.0, 1.6, 1.3, -.2); grind(18.7, 2.6, .8, -.2); rumble(19.4, 2.2, 1.4); stone(20.05, 1, 1.1, -.2); d = 1.5; put(fx, X.bp(nz(d), 700, 5000) * np.sin(np.pi * tt(d) / d) * .07, 20.0, 1, -.2); whoosh(21.4, .7, 1.3, 0, 90, 900)
# pit, platform, wheels, horses
feet(21.9, 25.2, 1.9, 6, .7); rumble(21.9, 2.4, .9); rumble(23.6, 1.9, 1.2); grind(23.5, 1.9, 1.0); stone(25.12, 1, 1.4)
for t0, t1, dn, v in ((25.2, 30.1, 9, .8), (15.2, 15.2, 0, 0), (41.5, 44.4, 4, .35), (53, 56.2, 4, .35), (32.7, 35, 2, .3)):
    for _ in range(int((t1 - t0) * dn)): chisel(R.uniform(t0, t1), v * R.uniform(.5, 1), R.uniform(-.8, .8))
for t, k, x in E_['ev']:
    if k == 'wheel': grind(t - .05, .45, .8, 0); stone(t + .3, .6, .7)
    if k == 'horse': chisel(t, 2.2, np.clip((x - 38) / 6, -.6, .6)); chisel(t - .62, 1.0, .2); stone(t + .02, .7, 1.1); whoosh(t - .2, .2, .5, 0, 300, 2500); [stone(t + q, .5, .75 * R.uniform(.7, 1.1), R.uniform(-.6, .6)) for q in (.38, .47, .55, .66)]; trickle(t + .3, .8, .8); d = .8; put(fx, X.bp(nz(d), 500, 6000) * np.exp(-tt(d) * 6) * .14, t); [stone(t + R.uniform(.1, .5), .1, .5, R.uniform(-.5, .5)) for _ in range(6)]
    if k == 'hammer': anvil(t, 1.0)
    if k == 'beam': stone(t, .9, .9); anvil(t, .3)
    if k == 'creak': knock(t, .9, .1, 150); knock(t + .13, .45, -.15, 190); trickle(t + .08, 1.1, 1.5, R.uniform(-.4, .4))
    if k == 'crown': stone(t, 1, 1.6); rumble(t, 1.0, 1.0)
whoosh(30.2, .8, 1.0, .3, 200, 2600)
for i in range(16): t = 33.03 + i * Bt / 2 * .86; tm = tt(.09); put(fx, (np.sin(2 * np.pi * (1050 if i % 2 else 820) * tm) * np.exp(-tm * 60) * .09 + X.bp(nz(.09), 1500, 6000) * np.exp(-tm * 120) * .04), t, 1, .15 * (-1) ** i)   # the stone clock
surf(38, 40.9, .6); whoosh(40.6, 1.0, 1.0, 0, 120, 1500)
rumble(41.0, 3.4, 1.5); grind(41.2, 3.0, .9); [knock(t, .8, p, f) for t, p, f in ((41.8, .5, 196), (42.35, -.4, 220), (42.7, -.5, 185), (43.5, .4, 208), (43.9, -.2, 247))]; [ropes(t, .5, .7, p) for t, p in ((41.6, .4), (43.0, -.4))]; stone(44.53, 1, 1.7); feet(41.2, 44.5, 1.9, 5, .4)
lap(46.1, 49.8, 1.3); surf(45.6, 50, .8); [knock(t, .8, p, f) for t, p, f in ((46.6, -.5, 185), (47.4, .3, 220), (47.9, .5, 196), (49.0, -.3, 175))]; ropes(46.9, .7, .8, .4); ropes(48.6, .6, .7, -.4); flap(47.1, 1.2, .7, .5); gull(46.9, .8, .6)
crowd(49.9, 53.2, .9); feet(50.2, 52.8, 1.7, 9, .7); surf(49.8, 53, .5)
for t in np.arange(50, 52.6, .19): tm = tt(.09); put(amb, np.sin(2 * np.pi * 4350 * tm) * np.sin(np.pi * tm / .09) * np.sin(2 * np.pi * 45 * tm) * .010, t, 1, .7)
rumble(52.95, 3.3, 1.5); grind(53.1, 3.0, .9); [knock(t, .8, p, f) for t, p, f in ((53.5, -.5, 196), (54.05, .4, 220), (54.5, .5, 185), (55.2, -.3, 208))]; stone(56.42, 1, 1.7); feet(53, 57.4, 1.8, 5, .5); whoosh(57.2, .9, 1.0, 0, 100, 1200)
d = 8.2; put(amb, fade(X.lp(nz(d), 150) * .05, .7, .3), 57.5); fire(58, 65.5, 1.0); [stone(R.uniform(58.9, 60.8), .05, .35, R.uniform(-.7, .7)) for _ in range(22)]
[whoosh(t - .17, .2, .5, 0, 300, 2500) for t, k, x in E_['ev'] if k == 'hammer']; d = 1.2; put(fx, X.bp(nz(d), 2500, 9000) * np.exp(-tt(d) * 2.2) * .05, 63.3); [ironring(t, v, p, f, 3.0) for t, v, p, f in ((63.55, .55, .3, 784.0), (64.05, .5, -.3, 987.8), (64.62, .72, 0, 1174.7))]; [ropes(t, .55, .9, p) for t, p in ((63.6, .4), (64.2, -.4))]; whoosh(63.7, 1.4, .8, 0, 120, 1400); whoosh(65.25, .6, 1.5, 0, 90, 1100)
def wood(t, v=1., pan=0., f=170): tm = tt(.7); put(fx, sum(np.sin(2 * np.pi * f * h * tm) * np.exp(-tm * k) * a for h, k, a in ((1, 9, 1), (2.35, 14, .55), (4.1, 22, .3))) * .16 * v + X.bp(nz(.7), 200, 2600) * np.exp(-tm * 38) * .16 * v, t, 1, pan)
[(knock(64.40 + j * .07, .6, p_, 175 + 22 * j), whoosh(64.62 + j * .04, .34, .55, p_, 200, 1800), wood(65.0 + j * .045, .8 - .1 * j, p_, 150 + 26 * j), wood(65.13 + j * .06, .3, p_, 210 + 20 * j)) for j, p_ in enumerate((-.45, .5, -.15, .3))]      # the props go: the iron has the roof
rumble(65.32, .62, 1.0); whoosh(65.34, .56, 1.0, 0, 90, 1300); whoosh(21.46, .72, .75, 0, 900, 7000)      # iron, then sand, crossing the lens
wind(65.6, 74.5, 1.2, 200, 1700); [ropes(t, .8, .9, p) for t, p in ((65.9, -.3), (66.9, .3), (67.8, -.2))]; [knock(t, .6, p, f) for t, p, f in ((66.35, .3, 196), (67.3, -.3, 220), (68.05, .2, 185))]; surf(65.7, 77, .9, near=True); [ghanta(t, f, v, p, 3.6) for t, f, v, p in ((66.2, 880.0, .34, .5), (67.5, 1174.7, .28, -.5), (69.1, 880.0, .34, .4), (70.7, 1174.7, .26, -.4))]; [ghungur(t, .9, .8, p) for t, p in ((66.7, .5), (69.6, -.5))]; whoosh(71.7, .9, .35, 0, 500, 2600); stone(72.42, .9, .7); trickle(72.44, .7, .9)
[foot(t, 1.0, 0, False) for t in np.arange(70.0, 70.9, .3)]; [foot(73.2 + i * .19, 1.25, .1, False) for i in range(7)]; whoosh(74.0, .9, 1.0, 0, 200, 3000)
whoosh(74.55, .45, .35, 0, 700, 4000); splash(74.98, 1.1); lap(75.1, 76.8, 1.0); crowd(75.6, 77.0, .5); whoosh(76.5, .7, .9, 0, 90, 1100); fire(76.4, 77.3, .8)
wind(77, 80, .9); crowd(77.2, 86, .55); surf(79.4, 86, 1.0, wrap=True); rumble(79.4, 2.4, 1.4); grind(79.5, 2.1, .9); stone(81.75, 1, 1.6); [gull(t, 1, p) for t, p in ((78.2, .5), (82.6, -.5), (84.4, .6))]; feet(82, 86, 1.7, 6, .35)

# ———————— mix ————————
wav = subprocess.run(['/home/user/tools/ffmpeg/bin/ffmpeg', '-v', 'error', '-i', '/home/user/claude-workspace-backup/projects/konark/vo/konark_vo_owner.mp3', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
vo = np.frombuffer(wav, np.float32).copy(); vo = np.pad(vo, (0, max(0, NT - len(vo))))[:NT]; vo = X.hp(vo, 75); vo = vo + .16 * X.bp(vo, 2600, 6500); vo = X.norm(X.compress(X.norm(vo, .9), thr=.2, ratio=2.6), .9)
def smooth(x, s): from scipy.ndimage import uniform_filter1d as u; return u(x, int(s * SR))
env = np.sqrt(np.maximum(smooth(vo ** 2, .06), 0)); env /= np.percentile(env, 99); act = smooth(np.clip(env * 4, 0, 1), .22)
def mid_cut(x, k):                             # under speech, clear 700-4500 Hz a little rather than push the whole bed down
    m = np.stack([X.bp(x[:, c], 700, 4500) for c in (0, 1)], 1); return x - m * (k * act)[:, None]
mw = S.room(mus, size=.62, mix=.30); dw = S.room(drm, size=.45, mix=.14); fw = S.room(fx, size=.40, mix=.13)
ins = np.zeros(NT); ins[int(57.9 * SR):int(65.6 * SR)] = 1; ins = smooth(ins, .3); wet = S.room(fx * ins[:, None].astype(np.float32), size=.85, mix=1.); fw = fw + wet[:NT] * .5
lift = np.ones(NT)      # moments whose own sound sat under the music: raise only their foley (dB)
for t0, t1, d in ((.15, 1.7, 4), (4.95, 5.9, 5), (28.0, 29.6, 3), (63.4, 65.3, 2), (12.6, 14.5, 4), (14.8, 18.6, 5), (32.7, 37.6, 6), (60.95, 63.45, 7), (69.95, 70.95, 7), (73.1, 74.4, 5)): lift[int(t0 * SR):int(t1 * SR)] = 10 ** (d / 20)
lift = smooth(lift, .12)[:, None].astype(np.float32); fw = fw[:NT] * lift; amb = amb[:NT] * (1 + (lift - 1) * .8)
G = dict(mus=float(os.environ.get('GM', 1.32)), drm=float(os.environ.get('GD', .85)), fx=float(os.environ.get('GF', .97)), amb=.95)
bus = lambda x, g, dk, mc: mid_cut(np.asarray(x[:NT], np.float32), mc) * (g * (1 - dk * act))[:, None]
bed = [bus(mw, G['mus'], .40, .50), bus(dw, G['drm'], .30, .25), bus(fw, G['fx'], .30, .30), bus(amb, G['amb'], .28, .2)]
gap = np.ones(NT); a0, a1 = int(74.46 * SR), int(74.95 * SR); gap[a0:a1] = .12; gap = smooth(gap, .05)   # the half second in which the lamp falls
bed = [x * gap[:, None] for x in bed]; vo2 = np.repeat(vo[:, None], 2, 1) * .92
full = sum(bed); full[:NT - N] += full[N:]; full = full[:N]; out = full + vo2[:N]
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True); import soundfile as sf
pk = np.abs(out).max(); out = np.stack([X.limit(out[:, c] * .85, .89) for c in (0, 1)], 1); sf.write(os.path.join(HERE, 'out/mix.wav'), out.astype(np.float32), SR); sf.write(os.path.join(HERE, 'out/bed.wav'), (full * .85).astype(np.float32), SR)
db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9)
print('peak before limiter %.2f' % pk); print('sec   voice music drums foley amb  (dB)')
for t0 in range(0, 86, 4): s = slice(int(t0 * SR), int(min(86, t0 + 4) * SR)); print('%5.1f' % t0, *['%6.1f' % db(q[s]) for q in [vo2] + bed])
