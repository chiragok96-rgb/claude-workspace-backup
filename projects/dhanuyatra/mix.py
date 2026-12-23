# Dhanu Yatra (Bargarh) — voice + score + foley → out/mix.wav (67.7 s, loops). Run: $LIB/.venv/bin/python mix.py
# In D. A tanpura breathes under everything. Kansa's world leans on the flat second (Eb, Phrygian): seal, gold, brass, spears.
# The town and its cloth are in D major on harp and a reed (mahuri) line; Krishna is always the bansuri. The second half:
# an elephant's shadow walks on dhol-like thuds, officers march, a car arrives; smoke asks "why?" on glass; 1948 in sepia,
# the flag goes up on a held major chord; the linocut chain is iron and breaks on a crash; the petromax hisses into the
# shadow play; Kansa turns into the officer on timpani and low horn; the dawn in the feather on strings; the bow snaps, the
# crown rings down the steps; the town cheers with fireworks under a full dhol rhythm; and back to the court, his head turns
# on one bell, and the seal falls again — the loop has no seam.
import os, sys, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = '/home/user/lemomo-ai/lemo-opuscar'
sys.path.insert(0, os.path.join(LIB, 'core/audio'))
import sampler as S, sfx as X
SR = X.SR; DUR = 67.7; N = int(DUR * SR); TAIL = 4.0; NT = N + int(TAIL * SR)
R = np.random.default_rng(23)
def st(n=NT): return np.zeros((n, 2), np.float32)
music, fx, amb = st(), st(), st()
def tt(d): return np.arange(int(round(d * SR))) / SR
def nz(d): return R.standard_normal(int(round(d * SR)))
wav = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(HERE, 'audio/vo.wav'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
vo = np.frombuffer(wav, np.float32).copy()[:N]; vo = np.pad(vo, (0, NT - len(vo)))
vo = X.hp(vo, 70); vo = vo + .2 * X.bp(vo, 2600, 6000); vo = X.compress(X.norm(vo, .9), thr=.2, ratio=3.0); vo = X.norm(vo, .9)
k = int(.08 * SR); env = np.sqrt(np.convolve(vo ** 2, np.ones(k) / k, 'same')); env /= env.max()
duck = 1 - .6 * np.clip(env * 4, 0, 1); sm = int(.2 * SR); duck = np.convolve(duck, np.ones(sm) / sm, 'same')
def pad(inst, p, t, d, v, pan=0, g=.6, att=1.2): X.add(music, S.note(inst, p, d, v, attack=att, release=1.6), t, g, pan)
def note(inst, p, t, d, v, g=.6, pan=0., att=.01, rel=.8): X.add(music, S.note(inst, p, d, v, attack=att, release=rel), t, g, pan)
def hit(inst, var, t, v, g=.6, pan=0., buf=None): X.add(music if buf is None else buf, S.hit(inst, var, v), t, g, pan)
def fade(x, a=.4, b=.6): n = len(x); e = np.ones(n); ia, ib = min(n, int(a * SR)), min(n, int(b * SR)); e[:ia] = np.linspace(0, 1, ia); e[n - ib:] = np.linspace(1, 0, ib); return (x * e).astype(np.float32)
def stereo(buf, x, t, g=1., pan=0.):
    if t < 0: t += DUR
    X.add(buf, np.asarray(x, np.float32), t, g, pan)
MID = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
def hz(p): n, o = p[:-1], int(p[-1]); return 440 * 2 ** ((MID[n] + 12 * (o + 1) - 69) / 12)

# ———————— instruments made here ————————
def tanpura_pluck(f, d=3.4, v=.5, seed=0):
    t = tt(d); r = np.random.default_rng(seed); y = np.zeros_like(t)
    for h in range(1, 18):
        bright = np.exp(-((h - (6 + 4 * np.sin(2 * np.pi * .35 * t + seed))) ** 2) / 10)
        y += (1 / h ** .9) * (.35 + bright) * np.sin(2 * np.pi * f * h * t * (1 + r.uniform(-.0006, .0006)) + r.uniform(0, 6))
    y *= np.exp(-t / 2.2) * np.minimum(1, t / .01); return (y / np.abs(y).max() * v).astype(np.float32)
def line(phrase, t0, v=.5, glide=.07, pan=.1, reed=False):   # bansuri (Krishna), or with reed=True a mahuri (the town's festival oboe)
    total = sum(d for _, d in phrase) + .6; n = int(total * SR); f = np.zeros(n); a = np.zeros(n); pos = 0; prev = None
    for p, d in phrase:
        m = int(d * SR)
        if p is None: pos += m; prev = None; continue
        fr = hz(p); sg = np.full(m, fr)
        if prev: g = min(m, int(glide * SR)); sg[:g] = np.linspace(prev, fr, g)
        ts = np.arange(m) / SR; vib = 1 + (.009 if reed else .006) * np.sin(2 * np.pi * (5.8 if reed else 5.2) * ts) * np.clip((ts - .2) / .4, 0, 1)
        f[pos:pos + m] = sg * vib; e = np.minimum(1, ts / .06) * np.minimum(1, (d - ts) / .09 + .35); a[pos:pos + m] = np.clip(e, 0, 1); prev = fr; pos += m
    a = np.convolve(a, np.ones(int(.03 * SR)) / int(.03 * SR), 'same'); ph = 2 * np.pi * np.cumsum(f) / SR
    if reed:
        tone = sum((1 / h ** 1.1) * np.sin(h * ph + h * .7) for h in range(1, 12)); tone = X.bp(tone, 350, 5000) * 1.3
        breath = X.bp(R.standard_normal(n), 1500, 6000) * .05
    else:
        tone = np.sin(ph) + .22 * np.sin(2 * ph + .3) + .07 * np.sin(3 * ph + 1.1); breath = X.bp(R.standard_normal(n), 900, 5200) * .16
    y = (tone * .8 + breath) * a; stereo(music, y * v, t0, 1, pan)
def metal(t_, f0=2400, d=.5, v=1., pan=0., decay=9, parts=((1, 1), (2.41, .6), (3.87, .4), (5.3, .25))):   # a struck brass/iron/gold voice
    tm = tt(d); y = np.zeros_like(tm)
    for r_, a_ in parts: y += a_ * np.sin(2 * np.pi * f0 * r_ * tm + R.uniform(0, 6)) * np.exp(-tm * decay * (1 + .4 * r_))
    y += X.bp(nz(d)[:len(tm)], 2000, 9000) * np.exp(-tm * 120) * .3
    stereo(fx, y * .03 * v, t_, 1, pan)
def coin(t_, v=1., pan=0.): metal(t_, R.uniform(3200, 4200), .45, v, pan, 11)
def chainclank(t_, v=1., pan=0.):
    for j in range(5): metal(t_ + j * R.uniform(.015, .04), R.uniform(1300, 2300), .3, v * R.uniform(.5, 1), pan + R.uniform(-.2, .2), 18, ((1, 1), (2.7, .5), (4.9, .3)))
def thud(t_, v=1., pan=0., f=62):   # a heavy footfall / door / stamp
    d = .7; tm = tt(d); y = np.sin(2 * np.pi * (f + 40 * np.exp(-tm * 20)) * tm) * np.exp(-tm * 9) * .12
    y += X.lp(nz(d), 900) * np.exp(-tm * 30) * .08 + X.bp(nz(d), 1500, 4000) * np.exp(-tm * 80) * .03; stereo(fx, y * v, t_, 1, pan)
def footfall(t_, v=1., pan=0.):   # a shoe on stone
    d = .1; y = X.bp(nz(d), 300, 2600) * np.exp(-tt(d) * 45) * .03 * v; stereo(fx, y, t_, 1, pan)
def wick(t_, v=1., pan=0.):
    d = .4; y = X.bp(nz(d), 1800, 7000) * np.exp(-tt(d) * 11) * .012 * v; stereo(fx, y, t_, 1, pan)
def swell(t_, d, v=1., lo=500, hi=9000, pan=0., pw=3):   # air rushing as the camera travels
    y = X.bp(nz(d), lo, hi) * (tt(d) / d) ** pw * .045 * v; stereo(fx, y, t_, 1, pan)
def swish(t_, d=.5, v=1., lo=300, hi=4000, pan=0.):   # cloth / a pass of air, rising and falling
    m = int(round(d * SR)); y = X.bp(nz(d)[:m], lo, hi) * np.sin(np.pi * np.arange(m) / m) ** 1.5 * .04 * v; stereo(fx, y, t_, 1, pan)
def scratch(t_, d, v=1., pan=0., lo=2200, hi=8000, rate=11):   # a nib, a gouge
    m = int(round(d * SR)); tm = np.arange(m) / SR; y = X.bp(nz(d)[:m], lo, hi) * (.55 + .45 * np.sin(2 * np.pi * rate * tm) ** 2) * np.sin(np.pi * tm / d) * .03 * v; stereo(fx, y, t_, 1, pan)
def crackle(t0, t1, v=1., rate=26):
    for _ in range(int((t1 - t0) * rate)):
        t_ = R.uniform(t0, t1); d = .02; y = X.hp(nz(d), 1500) * np.exp(-tt(d) * R.uniform(150, 300)) * R.uniform(.01, .05) * v; stereo(amb, y, t_, 1, R.uniform(-.4, .4))
    d = t1 - t0; m = int(round(d * SR)); y = X.lp(nz(d)[:m], 300) * .02 * v; stereo(amb, fade(y, .3, .4), t0, 1, 0)
def hiss(t0, d, v=1., lo=2500, hi=9000, pan=0.):   # petromax / molten metal
    m = int(round(d * SR)); y = X.bp(nz(d)[:m], lo, hi) * .012 * v; stereo(amb, fade(y, .4, .5), t0, 1, pan)
def crowd(t0, d, v=1., swell_at=None):   # many people: a murmur, rising to a cheer
    m = int(round(d * SR)); tm = np.arange(m) / SR; y = np.zeros(m)
    for j in range(6): y += X.bp(nz(d)[:m], 250 + 140 * j, 600 + 300 * j) * (1 + .5 * np.sin(2 * np.pi * R.uniform(.7, 2.3) * tm + j))
    e = np.ones(m) * .35
    if swell_at is not None: e += np.clip((tm - (swell_at - t0)) / .3, 0, 1) * np.exp(-np.clip(tm - (swell_at - t0) - .3, 0, None) / 1.6) * 1.2
    stereo(amb, fade(y * e * .006 * v, .6, .8), t0, 1, 0)
def firework(t_, v=1., pan=0.):   # a high crack, then sparkle
    d = .25; tm = tt(d); y = X.hp(nz(d), 700) * np.exp(-tm * 40) * .18 + np.sin(2 * np.pi * 80 * tm) * np.exp(-tm * 25) * .1; stereo(fx, y * v, t_, 1, pan)
    for _ in range(30):
        tj = t_ + .1 + R.random() ** .8 * 1.1; d = .015; y = X.hp(nz(d), 4000) * np.exp(-tt(d) * 300) * R.uniform(.01, .04) * v; stereo(fx, y, tj, 1, pan + R.uniform(-.3, .3))
def dhol(t_, big=True, v=1., pan=0.):
    hit('frame_drum', 'large' if big else 'small', t_, (.45 if big else .3) * v, .5, pan)
    if big: thud(t_, .35 * v, pan, 75)
def engine(t0, d, v=1.):   # an old Ambassador, arriving
    tm = tt(d); f = 38 + 10 * np.sin(np.pi * np.clip(tm / d, 0, 1)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.sign(np.sin(ph)) * .3 + np.sin(ph)) * .5; y = X.lp(y, 400) + X.bp(nz(d)[:len(tm)], 150, 900) * .4
    stereo(fx, fade(y * .05 * v, .6, .4), t0, 1, .3)
def crack(t_, v=1., pan=0.):   # wood breaking
    d = .4; tm = tt(d); y = X.bp(nz(d), 400, 6000) * np.exp(-tm * 22) * .2 + np.sin(2 * np.pi * 140 * tm) * np.exp(-tm * 30) * .1
    for j in range(6): s = int((.02 + j * R.uniform(.02, .05)) * SR); y[s:s + 300] += X.hp(nz(300 / SR), 2000)[:len(y[s:s + 300])] * .1
    stereo(fx, y * v, t_, 1, pan)

# ———————— the tanpura, under everything ————————
A2, D3, D2 = 110.0, 146.83, 73.42
t0, i = -2.8 * 2, 0
while t0 < NT / SR:
    g = .55 if 42.0 < t0 < 54.5 else (.75 if 58.2 < t0 < 63.3 else 1.0)
    for f, dt, pan_ in [(A2, 0, -.3), (D3, .7, .2), (D3, 1.4, .25), (D2, 2.1, -.1)]:
        if t0 + dt >= 0: stereo(music, tanpura_pluck(f, v=.065 * g, seed=i), t0 + dt, 1, pan_)
        i += 1
    t0 += 2.8
room = X.lp(nz(NT / SR)[:NT], 180) * .004; amb[:, 0] += room; amb[:, 1] += room
crackle(0, 3.9, .45, 14)   # court torches

# ———————— 0–3.9 the court: "Jay Jagannath" … the seal comes down: JORIMANA ————————
pad('cellos', 'D2', 0, 3.6, .15, -.2, .5, .4); pad('contrabass', 'D1', 0, 3.6, .15, 0, .5, .4); pad('violas', 'A2', .1, 3.4, .1, .2, .5, .6)
note('glass', 'D5', .1, 2.4, .16, .3, -.1); note('hand_chimes', 'A5', .2, 2.0, .12, .26, .3)   # the words leave his lips, gold
note('vibraphone_bowed', 'D#4', 1.6, 1.0, .14, .32, 0, .3)   # they fall: the flat second creeps in
swell(2.0, .5, .9, 400, 6000); thud(2.50, 2.4, 0, 52); hit('timpani', None, 2.50, .75, .52, 0); hit('gong', None, 2.51, .45, .45, 0)   # the seal: ଜୋରିମାନା
X.add(fx, X.rumble(1.2, .7), 2.50, .35, 0); swish(2.75, .45, .6, 500, 3000)   # it lifts away

# ———————— 3.4–5.6 seventy lakh gold mohurs ————————
swell(3.40, .55, .8, 1500, 9000); coin(3.92, 2.0, 0); note('glockenspiel', 'D6', 3.93, 1.4, .3, .4); hit('frame_drum', 'large', 3.92, .5, .45, 0)   # the mohur lands on the stamp
for j in range(46): coin(4.10 + R.random() * 1.35, R.uniform(.4, 1.0), R.uniform(-.8, .8))   # the treasury fills
for j, p in enumerate(['D5', 'F#5', 'A5', 'D6']): note('glockenspiel', p, 4.16 + j * .2, 1.2, .14 + .02 * j, .28, (j - 1.5) * .3)
pad('cellos', 'D2', 3.9, 2.2, .14, -.2, .5, .3); pad('violins_trem', 'A4', 4.0, 1.8, .07, .3, .4, .5)
note('tubular_bells', 'D4', 4.86, 3, .26, .36)   # ମୋହର

# ———————— 5.6–9.3 Maharaja Kansa, cast in brass ————————
swell(5.3, .6, .7, 300, 4000, 0, 2); hiss(6.15, 1.7, 1.2, 1200, 6000); X.add(fx, X.rumble(2.0, .5), 6.2, .3, 0)   # molten brass rising in the mould
d = 1.6; y = X.lp(nz(d), 500) * .05 * np.sin(np.pi * np.clip(tt(d) / d, 0, 1)); stereo(fx, y, 6.2, 1, 0)
pad('contrabass', 'D1', 5.9, 3.4, .18, 0, .5, .6); pad('cellos', 'D2', 5.9, 3.4, .16, -.2, .5, .6); pad('violas', 'D#3', 6.5, 2.8, .11, .2, .5, .8)
pad('horn', 'D3', 6.78, 1.6, .16, -.1, .45, .4)   # ମହାରାଜା
hit('timpani', None, 7.44, .7, .5, 0); hit('gong', None, 7.45, .42, .42, 0); note('cellos', 'D#2', 7.44, 1.5, .3, .42, 0, .05, .8)   # କଂସ — and his eyes kindle
for t_ in np.arange(7.6, 9.0, .23): wick(t_, .5, R.uniform(-.3, .3))   # the metal cooling, ticking
d = 1.3; y = X.hp(nz(d), 4000) * np.exp(-tt(d) * 2.5) * .01; stereo(fx, y, 7.6, 1, 0)

# ———————— 9.0–12.2 his court: the feather writes କୃଷ୍ଣ, the spears cut it ————————
for j, t_ in enumerate(np.arange(9.03, 12.0, .44)): note('contrabass_pizz', ['D2', 'D2', 'D#2', 'D2'][j % 4], t_, .8, .3, .45, 0)
line([('A4', .35), ('B4', .3), ('D5', .7), ('E5', .45)], 10.15, .15, pan=.25)   # Krishna's name in the air: the flute, just a breath
scratch(10.40, .9, 1.1, .2, 1800, 7000, 9); note('glass', 'D6', 10.42, 1.6, .14, .28, .2)
pad('violins_trem', 'D#5', 11.3, 1.0, .07, -.2, .4, .3); swish(11.86, .22, 1.2, 1500, 7000)
metal(12.09, 900, .9, 2.4, -.25, 6); metal(12.10, 1150, .9, 2.0, .25, 6); hit('timpani', None, 12.09, .6, .45, 0)   # the spears cross on ମନା
X.add(fx, X.whoosh(.9, .3), 12.25, .3, .5)   # the feather escapes
pad('cellos', 'D2', 12.1, 1.8, .14, -.2, .45, .3)

# ———————— 12.85–21.6 the ikat pallu: Dhanu Yatra, 11 lamps, Mathura, Yamuna, Gopapura (D major) ————————
swell(12.4, .55, .8, 400, 5000, 0, 2); swish(12.85, .9, .8, 200, 2500)   # the cloth tips up
for j, p in enumerate(['D3', 'A3', 'D4', 'F#4', 'A4', 'D5']): note('harp', p, 13.39 + j * .06, 2.8, .24, .4, (j - 2.5) * .2)
d = .5; tm = tt(d); f = 180 * (1 - .15 * tm); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tm * 7) * .05; stereo(fx, y, 13.72, 1, 0)   # the bow is strung (twang)
pad('cellos', 'D2', 13.4, 8.2, .14, -.2); pad('violas', 'A2', 13.5, 8.0, .1, .2); pad('contrabass', 'D1', 13.4, 8.2, .12, 0, .5)
LAMP = ['D5', 'E5', 'F#5', 'A5', 'B5', 'D6', 'E6', 'F#6', 'A6', 'B6', 'D7']
for j in range(11): t_ = 14.56 + j * 1.2 / 11; wick(t_, .9, (j - 5) * .1); note('glockenspiel', LAMP[j], t_, 1.0, .1 + .006 * j, .26, (j - 5) * .1)   # ଏଗାର: eleven lamps
for j, (t_, p, d_) in enumerate([(14.6, 'F#4', 1.2), (15.8, 'A4', 1.3)]): note('piano', p, t_, d_ + 1, .2, .34, 0, rel=1.4)
for j in range(14): note('harp', ['D4', 'E4', 'F#4', 'A4', 'B4', 'D5', 'E5'][j % 7], 16.05 + j * .07, 2.0, .18, .32, -.6 + j * .09)   # ବରଗଡ଼ rewoven ମଥୁରା
note('tubular_bells', 'D4', 16.9, 3.5, .26, .38); hit('nepal_bells', None, 16.92, .3, .38, .2)
line([('D5', .4), ('E5', .3), ('F#5', .8), ('E5', .3), ('D5', .3), ('B4', .4), ('A4', 1.4)], 16.95, .16, pan=-.1, reed=True)   # the festival: a mahuri over the town
swish(16.9, 2.2, .5, 200, 1800)   # the pan down the cloth
d = 1.6; m = int(d * SR); y = X.bp(nz(d)[:m], 300, 2500) * (1 + .5 * np.sin(2 * np.pi * 3.1 * np.arange(m) / SR)) * .012; stereo(amb, fade(y, .5, .6), 18.5, 1, -.2)   # the Jira runs blue: water
for j, p in enumerate(['A4', 'D5', 'F#5', 'A5']): note('harp', p, 18.78 + j * .08, 2.2, .2, .34, (j - 1.5) * .2)   # ଯମୁନା
for j in range(10): t_ = 19.8 + j * .12 + R.uniform(0, .05); metal(t_, R.uniform(700, 1000), .6, .5, -.4 + j * .08, 5, ((1, 1), (2.1, .5), (3.3, .2)))   # cattle bells
for j in range(16): footfall(19.85 + j * .075, .25, R.uniform(-.5, .5))
note('hand_chimes', 'F#5', 20.74, 2.4, .18, .32, .2); note('glass', 'A5', 20.76, 2.0, .12, .28)   # ଗୋପପୁର

# ———————— 21.6–29.0 the wall: Kansa's elephant, officers, the CM's car; tilt to the torch ————————
crackle(21.6, 29.3, .7, 22)   # the torch on the wall
pad('contrabass', 'D1', 21.6, 7.0, .16, 0, .5, .8); pad('cellos', 'D2', 21.6, 3.5, .14, -.2); pad('violas', 'D#3', 22.0, 3.2, .09, .2)
for j in range(5): thud(22.05 + j * .44, 1.3, -.6 + j * .25, 48); X.add(fx, X.rumble(.4, .25), 22.05 + j * .44, .2, 0)   # the elephant's feet
note('horn', 'D2', 22.0, 1.8, .15, .38, -.3, .4, 1.0)
for j in range(14): footfall(23.2 + j * .3 + (j % 3) * .03, .9, .5 - j * .04)   # officers march in file
for j, t_ in enumerate(np.arange(23.3, 26.0, .6)): dhol(t_, j % 2 == 0, .8)
metal(24.6, 1800, .8, 1.4, -.2, 7); hit('timpani', None, 24.6, .55, .45, 0); note('violins_trem', 'D#5', 24.62, 1.1, .08, .3, 0, .2)   # the sword points: ଡାକନ୍ତି
engine(25.4, 1.4, 1.0); d = .3; y = X.bp(nz(d), 200, 1500) * np.exp(-tt(d) * 10) * .05; stereo(fx, y, 26.33, 1, .3)   # the car rolls up, stops
for j in range(12): t_ = 25.65 + j * .125; metal(t_, 1400, .2, .18, .3, 20, ((1, 1),))   # the beacon ticking round
X.add(fx, X.creak(.5), 26.45, .3, .3); thud(26.6, .4, .3, 110)   # the door
for j in range(5): footfall(26.35 + j * .16, .7, .2 - j * .04)   # he walks to the court
pad('cellos', 'G2', 25.6, 2.6, .13, -.2); pad('violas', 'D3', 25.7, 2.5, .09, .2); pad('violins', 'A#3', 26.3, 1.8, .06, .3)
hit('nepal_bells', None, 27.09, .3, .38, -.1); note('tubular_bells', 'D4', 27.1, 3, .22, .34)   # he bows: ହାଜର
swell(27.55, 1.4, .7, 300, 4000, 0, 2)   # tilt up the wall to the torch

# ———————— 29.0–31.1 why? the smoke writes the question ————————
d = 2.0; m = int(d * SR); y = X.bp(nz(d)[:m], 200, 2000) * np.sin(np.pi * np.arange(m) / m) * .03; stereo(fx, y, 29.2, 1, -.2)   # smoke curling up
pad('vibraphone_bowed', 'A4', 29.3, 1.8, .12, 0, .4, .6); note('glass', 'E5', 30.05, 2.4, .2, .34, .1); note('hand_chimes', 'B5', 30.07, 2.0, .1, .26)   # କାହିଁକି ?
pad('cellos', 'B1', 29.0, 2.6, .12, -.2); pad('violas', 'F#2', 29.1, 2.5, .08, .2)
swish(30.95, 1.0, .7, 400, 3000)   # it drifts away

# ———————— 31.5–36.6 1948, a sepia photograph: the flag goes up, the months pass ————————
for j, p in enumerate(['D4', 'A4', 'D5', 'E5', 'F#5']): note('piano', p, 31.5 + j * .2, 2.6, .16, .3, (j - 2) * .15, rel=1.6)   # the year, written in smoke
note('tubular_bells', 'D4', 32.34, 3.0, .24, .34); swish(32.62, .8, .5, 800, 5000); thud(33.47, .35, 0, 140)   # ଅଠଚାଳିଶ: it settles as the caption
d = .05; y = X.hp(nz(d), 2000) * np.exp(-tt(d) * 90) * .03; stereo(fx, y, 33.45, 1, 0)   # the photo settles in its mount
pad('cellos', 'D2', 33.4, 3.2, .14, -.2); pad('violas', 'A2', 33.5, 3.1, .1, .2); pad('violins', 'F#4', 33.95, 2.6, .09, .3)
for j in range(6): t_ = 34.0 + j * .1; metal(t_, 2600, .12, .2, -.1, 30, ((1, 1),))   # the halyard pulley
note('horn', 'A3', 33.95, 2.2, .13, .36, -.1, .4, 1.2); note('horn', 'D4', 34.6, 1.8, .12, .34, .1, .3, 1.2)   # ସ୍ୱାଧୀନ: up it goes, then opens
swish(34.6, .5, 1.0, 300, 3500, .1); swish(34.85, .35, .6, 400, 4000, -.1)   # the flag unfurls
for j in range(9): note('glockenspiel', ['A5', 'B5', 'D6', 'E6', 'F#6'][j % 5], 34.62 + j * .08, 1.0, .06, .2, (j % 3 - 1) * .4)   # petals
for j in range(5): note('hand_chimes', ['F#5', 'E5', 'D5', 'B4', 'A4'][j], 34.95 + j * .19, 1.6, .1, .24, -.5 + j * .25)   # the moons cross: a few months
d = .5; y = X.lp(nz(d), 700) * np.exp(-tt(d) * 6) * .02; stereo(fx, y, 34.9, 1, -.4)   # the cart, creaking past
X.add(fx, X.creak(.4), 35.2, .18, -.3)
swell(35.9, .75, 1.0, 300, 7000)   # into the dark door

# ———————— 36.6–42.1 the linocut: the chain, the break, the fresh wound ————————
pad('contrabass', 'D1', 36.6, 5.4, .16, 0, .5, .6); pad('cellos', 'D2', 36.6, 2.6, .15, -.2); pad('violas', 'D#3', 36.9, 2.2, .1, .2)
for j in range(5): scratch(36.65 + j * .28, .24, .5, -.3 + j * .15, 1200, 5000, 6)   # the gouge cuts the block
chainclank(38.12, 1.4, -.1); hit('frame_drum', 'large', 38.12, .45, .45); chainclank(38.64, 1.6, .1); hit('frame_drum', 'large', 38.64, .5, .45)   # ଇଂରେଜଙ୍କ: the tugs
pad('violins_trem', 'D#5', 38.2, .9, .08, -.2, .4, .2)
X.add(fx, X.crash(1.0), 39.05, .45, 0); chainclank(39.05, 2.2, 0); hit('timpani', None, 39.05, .8, .55, 0); hit('gong', None, 39.06, .4, .4, 0)   # ଘା': the break
for j in range(4): metal(39.25 + j * .17, R.uniform(1500, 2100), .3, .9 - j * .15, (-1) ** j * .4, 15)   # the halves fall
for j in range(8): scratch(39.15 + j * .1, .14, .45, -.5 + j * .14, 2500, 8000, 14)   # rays carved
for j, p in enumerate(['D4', 'F#4', 'A4', 'D5']): note('harp', p, 39.2 + j * .1, 2.4, .18, .32, (j - 1.5) * .2)
pad('cellos', 'G2', 39.3, 2.8, .12, -.2); pad('violas', 'D3', 39.3, 2.8, .08, .2)
note('glass', 'A#5', 40.82, 2.2, .18, .3); note('vibraphone_bowed', 'D#5', 40.85, 1.0, .08, .24, 0, .2)   # ତାଜା: the wound glistens
note('glockenspiel', 'D6', 41.58, 1.4, .18, .3)   # the drop falls
swish(41.35, .8, .6, 300, 2500)

# ———————— 42.1–52.7 the shadow play: petromax, Kansa, Krishna, the audience's own story, Kansa becomes the officer ————————
hiss(42.1, 12.4, 1.0, 3000, 9000, .1); d = .8; y = X.bp(nz(d), 1000, 8000) * (tt(d) / d) ** 2 * .04; stereo(fx, y, 42.1, 1, 0)   # the petromax pumps up
crowd(42.4, 10.4, .7)
pad('contrabass', 'D1', 42.2, 4.4, .14, 0, .5); pad('cellos', 'D2', 42.2, 4.4, .13, -.2); pad('violas', 'A2', 42.4, 4.2, .09, .2)
for j, t_ in enumerate(np.arange(42.6, 43.5, .3)): dhol(t_, j == 0, .9, -.2)   # Kansa strides onto the screen
line([('D5', .3), ('E5', .3), ('F#5', .7), ('A5', .45), ('B5', .3), ('A5', .3), ('F#5', 1.2)], 43.57, .2, pan=.2)   # କୃଷ୍ଣ ଲୀଳା: the flute is Krishna
note('harp', 'D5', 43.57, 2, .16, .3, .2)
note('piano', 'F#4', 44.35, 2.6, .2, .34, -.1, rel=1.6); note('piano', 'A4', 44.6, 2.4, .18, .32, .1, rel=1.6); note('tubular_bells', 'D4', 44.38, 3, .18, .3)   # ନିଜ କାହାଣୀ: a hand with a scar rises
for j, t_ in enumerate(np.arange(46.58, 49.2, .33)): dhol(t_, j % 4 == 0, .75 + .1 * (j % 2), (j % 2 - .5) * .3)   # cruel Kansa: the dhol darkens
pad('cellos', 'D2', 46.6, 2.8, .15, -.2); pad('violas', 'D#3', 46.8, 2.6, .11, .2); pad('violins_trem', 'A4', 47.8, 1.5, .07, -.3, .4, .5)
swell(48.9, .45, .7, 400, 5000); hit('timpani', None, 49.27, .75, .52, 0); hit('gong', None, 49.28, .45, .45, 0); note('horn', 'D2', 49.27, 2.0, .2, .44, -.1, .05, 1.0); note('horn', 'D#3', 49.3, 1.8, .14, .36, .1, .05, 1.0)   # ଇଂରେଜ ଶାସନ: crown → topi, sword → cane
X.add(fx, X.whoosh(.6, .4), 49.27, .3, 0); X.add(fx, X.creak(.4), 49.45, .2, .2)   # the lamp swings
pad('cellos', 'D2', 50.0, 2.0, .12, -.2)
line([('A4', .3), ('D5', .5), ('E5', .4), ('F#5', .9)], 50.98, .19, pan=-.1)   # କୃଷ୍ଣଙ୍କ: the flute again
pad('violins', 'D4', 51.0, 1.6, .07, .3, .4, .6)
line([('D5', .45), ('E5', .3), ('F#5', .9), (None, .25), ('A5', .35), ('F#5', .35), ('E5', .3), ('D5', 1.1)], 44.6, .12, pan=.35)   # v3: he lifts the flute and plays — quiet, under the voice

# ———————— 52.15–54.75 the feather: a dawn, the flag in Krishna's eye (D major in full) ————————
swell(51.95, .6, .7, 600, 9000)
for j, p in enumerate(['D3', 'A3', 'D4', 'F#4', 'A4', 'D5', 'F#5', 'A5', 'D6']): note('harp', p, 52.15 + j * .065, 3.0, .24, .4, (j - 4) * .15)   # the colour blooms
pad('cellos', 'D2', 52.2, 2.6, .17, -.2, .55, .6); pad('violas', 'A2', 52.3, 2.5, .12, .2, .5, .6); pad('violins', 'F#4', 52.4, 2.3, .11, .3, .5, .7); pad('violins', 'D5', 52.6, 2.1, .09, -.3, .5, .8); pad('contrabass', 'D1', 52.2, 2.6, .15, 0, .5, .6)
line([('F#5', .3), ('A5', .35), ('B5', .4), ('D6', .9), ('B5', .25), ('A5', .6)], 52.4, .22, pan=0)   # the dawn
note('tubular_bells', 'D4', 53.45, 3.5, .3, .4); hit('nepal_bells', None, 53.46, .3, .38, .2); note('horn', 'A3', 53.45, 1.4, .14, .36, 0, .2, 1)   # ସ୍ୱପ୍ନ: the flag rises
swell(54.05, .7, 1.0, 400, 9000)   # into the eye

# ———————— 54.75–58.24 the last night: eleven lamps, the throne, the bow, the crown falls ————————
for j in range(10): note('glass', ['D5', 'A4', 'F#4', 'D4', 'A3'][j % 5], 54.8 + j * .03, .8, .04, .16, (j - 5) * .15)
wick(55.15, 1.6, .3); note('glockenspiel', 'D7', 55.15, 1.6, .22, .3, .3); note('hand_chimes', 'A5', 55.17, 2, .12, .26, .3)   # the eleventh lamp: ଶେଷ ଦିନ
pad('contrabass', 'D1', 54.9, 3.3, .16, 0, .5, .6); pad('cellos', 'D2', 55.0, 3.2, .14, -.2); pad('violins_trem', 'A4', 55.4, 1.6, .07, .3, .4, .6)
swell(55.5, .6, .6, 1500, 9000); note('glass', 'D6', 56.05, 2, .14, .26)   # the shaft of light
hit('timpani', None, 56.55, .55, .45, 0); note('horn', 'D2', 56.55, .7, .16, .36, 0, .05, .6)   # କଂସଙ୍କୁ: the light on the empty seat
crack(57.16, 2.2, 0); hit('timpani', None, 57.16, .85, .58, 0); hit('gong', None, 57.17, .5, .48, 0); X.add(fx, X.rumble(1.2, .6), 57.16, .35, 0)   # ବଧ: the bow snaps
for j, (dt, f) in enumerate([(.12, 2100), (.42, 1900), (.66, 2300), (.85, 2000), (.98, 2200)]): metal(57.25 + dt, f, .6, 1.3 - .18 * j, -.3 + j * .15, 8)   # the crown, down the steps
note('cellos', 'D#2', 57.2, 1.0, .25, .36, 0, .05, .6)

# ———————— 58.24–63.55 the whole town: the theatre, the crowd, the curtain, fireworks: ଉତ୍ସବ ————————
crowd(58.0, 5.8, 1.2, 61.56)
for j, t_ in enumerate(np.arange(58.3, 60.9, .325)): dhol(t_, j % 4 == 0, .6 + .05 * (j % 4), (j % 2 - .5) * .3)
for j, t_ in enumerate(np.arange(60.9, 63.4, .1625)): dhol(t_, j % 4 == 0, .7 + (.25 if j % 4 == 0 else 0), (j % 2 - .5) * .4)   # the festival rhythm doubles
for j, t_ in enumerate(np.arange(60.9, 63.3, .325)): metal(t_ + .08, 3000, .15, .35, (j % 2 - .5) * .6, 25, ((1, 1), (2.3, .4)))   # jhanj cymbals
pad('cellos', 'D2', 58.3, 2.6, .13, -.2); pad('violas', 'A2', 58.4, 2.5, .09, .2); note('tubular_bells', 'A3', 59.32, 2.6, .18, .3); note('cellos_pizz', 'D2', 60.0, .8, .3, .4)   # ନାଟକ · ନୁହେଁ
swish(60.95, .6, 1.2, 150, 2200, 0)   # the curtain comes down
line([('D5', .25), ('F#5', .25), ('A5', .5), ('B5', .25), ('A5', .25), ('F#5', .25), ('A5', .45), ('D6', 1.3)], 60.75, .2, pan=-.1, reed=True)   # the mahuri: ସ୍ୱାଧୀନତାର ଉତ୍ସବ
pad('contrabass', 'D1', 60.8, 2.8, .16, 0, .5, .3); pad('cellos', 'D2', 60.8, 2.8, .15, -.2, .5, .3); pad('violas', 'A2', 60.8, 2.8, .12, .2, .5, .3); pad('violins', 'F#4', 61.0, 2.4, .1, .3, .5, .4); pad('violins', 'D5', 61.2, 2.2, .09, -.3, .5, .5)
for t_, pan_ in [(61.58, -.4), (61.68, .45), (61.8, .1)]: firework(t_, 1.0, pan_)
hit('sus_cymbal', 'roll', 61.0, .25, .28, 0); hit('gong', None, 61.56, .4, .42, 0)
swish(62.2, .65, 1.0, 150, 2200, 0)   # the curtain rises again
swell(62.4, 1.1, .7, 300, 5000, 0, 2)   # the camera pushes back into the stage

# ———————— 63.55–67.7 back in the court: ଜୟ ଜଗନ୍ନାଥ … look around ————————
crackle(63.5, 67.7, .45, 14)
pad('cellos', 'D2', 63.5, 4.4, .14, -.2, .5, .6); pad('violas', 'A2', 63.6, 4.3, .1, .2, .5, .6); pad('contrabass', 'D1', 63.5, 4.4, .13, 0, .5, .6)
note('glass', 'D5', 64.12, 2.4, .16, .3, -.1); note('hand_chimes', 'A5', 64.2, 2, .12, .26, .3)   # the words, as at the start
swish(64.92, .5, .4, 1500, 6000)   # they retract
note('cellos_pizz', 'D2', 66.08, .8, .35, .42, -.2); hit('nepal_bells', None, 66.08, .22, .34, -.3); X.add(fx, X.whoosh(.25, .3), 66.06, .25, -.3)   # ଚାରିପାଖକୁ: his head turns
note('glockenspiel', 'A6', 66.15, 1.0, .14, .26, -.3); note('glockenspiel', 'A6', 66.7, 1.0, .12, .24, .3)   # the eyes glint · ଚାହିଁନେବେ
note('vibraphone_bowed', 'D#4', 67.1, 1.2, .12, .3, 0, .3)   # and the seal is about to fall again (it lands at 2.50 of the loop)
X.add(fx, X.whoosh(.3, .25), 67.16, .2, .3)
# v3 beats: the word swallowed back, Kansa's eyes kindling as he hesitates, the second glance
d = .18; tm = tt(d); y = np.sin(2 * np.pi * (220 - 300 * tm) * tm) * np.exp(-tm * 30) * .03; stereo(fx, y, 64.95, 1, -.2)   # a dry swallow
note('vibraphone_bowed', 'D#5', 64.9, .8, .1, .26, -.2, .05, .4)
note('tubular_bells', 'D#3', 65.6, 2.2, .2, .34, .2); hit('timpani', None, 65.62, .3, .32, .2)   # Kansa's eyes
X.add(fx, X.whoosh(.25, .3), 66.7, .25, -.3); note('cellos_pizz', 'D#2', 66.72, .7, .3, .4, -.2)   # he looks behind him again

# ———————— mix ————————
E = np.clip(env * 4, 0, 1)
bus = music * .62 * duck[:, None] + fx * .9 * (1 - .3 * E)[:, None] + amb * (1 - .4 * E)[:, None]
bus = S.room(bus, size=.65, mix=.24)
out = bus + np.stack([vo, vo], 1) * .82
w = out[N:].copy(); out = out[:N]; out[:len(w)] += w   # the tail wraps onto the start: the loop has no seam
sp = env[:N] > .15; rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
print('voice %.1f dB | bed under speech %.1f dB | bed in gaps %.1f dB' % (rms(vo[:N][sp] * .82), rms(bus[:N][sp].mean(1)), rms(bus[:N][~sp].mean(1))))
out = np.stack([X.limit(out[:, 0], .95), X.limit(out[:, 1], .95)], 1).astype(np.float32)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
import soundfile as sf; sf.write(os.path.join(HERE, 'out/mix.wav'), out, SR)
print('mix', out.shape, 'peak', float(np.abs(out).max()))
print('\n'.join(S.credits(['hand_chimes', 'tubular_bells', 'harp', 'nepal_bells', 'glockenspiel', 'glass', 'frame_drum', 'gong', 'sus_cymbal', 'vibraphone_bowed', 'piano', 'cellos', 'cellos_pizz', 'violas', 'violins', 'violins_trem', 'contrabass', 'contrabass_pizz', 'horn', 'timpani'])))
