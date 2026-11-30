# Prathamashtami "the scale" — voice + score + foley → out/mix4.wav (70.7 s, loops). Run: $LIB/.venv/bin/python mix.py
# In A. A tanpura (A–E) breathes under everything; a bansuri theme (A major pentatonic, sweet, a little wistful) returns three times.
# Dawn: birds, a single piano note; the brass weight lands on "anyaya" (a clink, the scale's creak, a low minor second); each gift lands
# with a soft thump and a rising chime. The younger: the music thins to one falling bansuri line. Silk swish into the appliqué: a festive
# khol pulse, anklet bells, the conch for Mahaprabhu, mirror sparkles. Dusk; a wick catches. Night: crickets, the diya, Aai's lullaby on
# piano; the shadow grows on a string swell. The sunset walk: a walking pizzicato, the theme, a warm bell on each "bada" (each different),
# the kite reeled in, home's window on a chime. The sun sinks into the brass. Night: sparse piano; the three weights land on deep bells and
# the scale comes level on a resolving chord. The understanding: strings rise; on "trust" the lamps light on a full chord. The end runs into the dawn.
import os, sys, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = '/home/user/lemomo-ai/lemo-opuscar'
sys.path.insert(0, os.path.join(LIB, 'core/audio'))
import sampler as S, sfx as X
SR = X.SR; DUR = 70.7; N = int(DUR * SR); TAIL = 4.0; NT = N + int(TAIL * SR)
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
def pad(inst, p, t, d, v, pan=0, g=.6, att=1.2, buf=None): X.add(music if buf is None else buf, S.note(inst, p, d, v, attack=att, release=1.6), t, g, pan)
def note(inst, p, t, d, v, g=.6, pan=0., att=.01, rel=.8, buf=None): X.add(music if buf is None else buf, S.note(inst, p, d, v, attack=att, release=rel), t, g, pan)
def hit(inst, var, t, v, g=.6, pan=0., buf=None): X.add(music if buf is None else buf, S.hit(inst, var, v), t, g, pan)
def fade(x, a=.4, b=.6): n = len(x); e = np.ones(n); ia, ib = min(n, int(a * SR)), min(n, int(b * SR)); e[:ia] = np.linspace(0, 1, ia); e[n - ib:] = np.linspace(1, 0, ib); return (x * e).astype(np.float32)
def stereo(buf, x, t, g=1., pan=0.):
    if t < 0: t += DUR
    X.add(buf, np.asarray(x, np.float32), t, g, pan)
MID = {n: i for i, n in enumerate(['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'])}
def hz(p): n, o = p[:-1], int(p[-1]); return 440 * 2 ** ((MID[n] + 12 * (o + 1) - 69) / 12)
def tanpura_pluck(f, d=3.4, v=.5, seed=0):
    t = tt(d); r = np.random.default_rng(seed); y = np.zeros_like(t)
    for h in range(1, 18):
        bright = np.exp(-((h - (6 + 4 * np.sin(2 * np.pi * .35 * t + seed))) ** 2) / 10)
        y += (1 / h ** .9) * (.35 + bright) * np.sin(2 * np.pi * f * h * t * (1 + r.uniform(-.0006, .0006)) + r.uniform(0, 6))
    y *= np.exp(-t / 2.2) * np.minimum(1, t / .01); return (y / np.abs(y).max() * v).astype(np.float32)
def bansuri(phrase, t0, v=.5, glide=.07, pan=.1):
    total = sum(d for _, d in phrase) + .6; n = int(total * SR); f = np.zeros(n); a = np.zeros(n); pos = 0; prev = None
    for p, d in phrase:
        m = int(d * SR)
        if p is None: pos += m; prev = None; continue
        fr = hz(p); sg = np.full(m, fr)
        if prev: g = min(m, int(glide * SR)); sg[:g] = np.linspace(prev, fr, g)
        ts = np.arange(m) / SR; vib = 1 + .006 * np.sin(2 * np.pi * 5.2 * ts) * np.clip((ts - .25) / .4, 0, 1)
        f[pos:pos + m] = sg * vib; e = np.minimum(1, ts / .07) * np.minimum(1, (d - ts) / .09 + .35); a[pos:pos + m] = np.clip(e, 0, 1); prev = fr; pos += m
    a = np.convolve(a, np.ones(int(.03 * SR)) / int(.03 * SR), 'same'); ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + .22 * np.sin(2 * ph + .3) + .07 * np.sin(3 * ph + 1.1)
    breath = X.bp(R.standard_normal(n), 900, 5200) * .16; y = (tone * .8 + breath) * a
    stereo(music, y * v, t0, 1, pan)
def shankha(t_, d=1.8, v=1.0, f0=220.0):
    tm = tt(d); f = f0 * (1 + .03 * np.minimum(1, tm / .5)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) + .55 * np.sin(2 * ph) + .35 * np.sin(3 * ph) + .2 * np.sin(5 * ph); y += X.bp(nz(d)[:len(tm)], 400, 3000) * .25
    y *= np.minimum(1, tm / .35) ** 2 * np.minimum(1, (d - tm) / .5) * .04 * v; stereo(fx, y, t_, 1, 0)
def ghungroo(t_, v=1., pan=0.):
    for j in range(R.integers(3, 6)):
        d = .35; tm = tt(d); f0 = R.uniform(4200, 6800); y = np.zeros_like(tm)
        for r_, a_ in [(1, 1), (2.76, .45), (5.4, .2)]: y += a_ * np.sin(2 * np.pi * f0 * r_ * tm + R.uniform(0, 6))
        y *= np.exp(-tm * R.uniform(14, 22)) * .006 * v; stereo(fx, y, t_ + j * R.uniform(.006, .018), 1, pan + R.uniform(-.15, .15))
def brass(t_, f0=880, v=1., pan=0., d=2.6):   # a brass object landing in a brass pan: a bright clink and a long ring
    tm = tt(d); y = np.zeros_like(tm)
    for r_, a_, dk in [(1, 1, 2.2), (2.41, .5, 3.5), (3.9, .3, 5), (5.4, .2, 7), (1.003, .6, 2.0)]: y += a_ * np.sin(2 * np.pi * f0 * r_ * tm + R.uniform(0, 6)) * np.exp(-tm * dk)
    y += X.bp(nz(d)[:len(tm)], 2000, 9000) * np.exp(-tm * 60) * .4; stereo(fx, y * .03 * v, t_, 1, pan)
def creak(t_, v=1., pan=0.):   # the beam swinging on its pivot
    d = .5; tm = tt(d); f = 900 + 260 * np.sin(2 * np.pi * 3.2 * tm); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tm * 5) * (np.sin(2 * np.pi * 26 * tm) > 0) * .004 * v; stereo(fx, y, t_, 1, pan)
def thump(t_, v=1., pan=0., lo=200, hi=1800):   # cloth or a basket set down
    d = .3; tm = tt(d); y = X.bp(nz(d), lo, hi) * np.exp(-tm * 30) * .05 * v + np.sin(2 * np.pi * 110 * tm) * np.exp(-tm * 22) * .03 * v; stereo(fx, y, t_, 1, pan)
def rustle(t_, d=.5, v=1., pan=0.):
    m = int(round(d * SR)); tm = np.arange(m) / SR; y = X.bp(nz(d)[:m], 1500, 7000) * (.5 + .5 * np.sin(2 * np.pi * 14 * tm) ** 2) * np.sin(np.pi * tm / d) * .02 * v; stereo(fx, y, t_, 1, pan)
def wick(t_, v=1., pan=0.):
    d = .5; tm = tt(d); y = X.bp(nz(d), 1800, 7000) * np.exp(-tm * 9) * .014 * v; stereo(fx, y, t_, 1, pan)
def bird(t_, v=1., pan=0.):   # a small morning bird (a koel-ish two-note, soft)
    for j, (f0, f1, d) in enumerate([(2600, 3400, .12), (3300, 2500, .16)]):
        tm = tt(d); f = np.linspace(f0, f1, len(tm)); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tm / d) * .008 * v; stereo(amb, y, t_ + j * .17, 1, pan)
def swell(t_, d=1.2, v=1., lo=500, hi=8000):
    y = X.bp(nz(d), lo, hi) * (tt(d) / d) ** 3 * .04 * v; stereo(fx, y, t_, 1, 0)

# ———— the tanpura, everywhere; softer in the night ————
A2, E3, A1 = 110.0, 164.81, 55.0
t0, i = -3.0 * 2, 0
while t0 < NT / SR:
    g = .7 if 21.4 < t0 < 30.2 or 46.9 < t0 < 59.4 else 1.0
    for f, dt, pan_ in [(A2, 0, -.3), (E3, .75, .2), (E3, 1.5, .25), (A1 * 2, 2.25, -.1)]:
        if t0 + dt >= 0: stereo(music, tanpura_pluck(f, v=.065 * g, seed=i), t0 + dt, 1, pan_)
        i += 1
    t0 += 3.0
room = X.lp(nz(NT / SR)[:NT], 180) * .004; amb[:, 0] += room; amb[:, 1] += room

# ———— 0–13.4: dawn; the weight on "anyaya"; three gifts ————
for t_ in (0.4, 1.9, 6.4, 11.2): bird(t_, .9, R.uniform(-.6, .6))
note('piano', 'E5', 0.05, 3.2, .22, .38, 0, rel=2.0); pad('vibraphone_bowed', 'A4', 0.1, 3.0, .1, 0, .4, .8); pad('violins', 'C#5', .3, 2.6, .05, .3, .4, 1.4)
brass(3.02, 1046, 1.2, -.2); creak(3.06, 1.2, 0); creak(3.5, .7, 0)
note('cellos', 'A2', 3.0, 1.8, .3, .46, -.2, .02, .9); note('cellos', 'A#2', 3.02, 1.6, .2, .4, .2, .02, .9); note('contrabass', 'A1', 3.0, 1.8, .26, .44)   # unfair: a low rub
for j, p in enumerate(['A3', 'E4', 'A4', 'C#5', 'E5', 'A5']): note('harp', p, 4.45 + j * .06, 2.8, .24, .42, (j - 2.5) * .2)   # Prathamashtami
note('tubular_bells', 'A4', 4.5, 4, .3, .42); hit('nepal_bells', None, 4.55, .3, .38, .2)
for (t_, f0, p, kind) in [(5.85, 990, 'C#5', 'cloth'), (7.95, 932, 'E5', 'basket'), (10.45, 880, 'A5', 'leaf')]:
    brass(t_, f0, .7, -.2); creak(t_ + .05, .9)
    if kind == 'cloth': thump(t_, .8, -.2, 300, 1600); rustle(t_ - .2, .35, .8)
    if kind == 'basket': thump(t_, 1.2, -.2, 150, 1200); X.add(fx, X.creak(.25), t_ + .05, .15, -.2)
    if kind == 'leaf': rustle(t_ - .15, .4, 1.1, -.2)
    note('glockenspiel', p[:-1] + '6', t_ + .02, 1.6, .16, .36, -.2); note('hand_chimes', p, t_ + .03, 2.4, .18, .38, .1)
pad('cellos', 'A2', 5.6, 4.0, .12, -.2); pad('violas', 'E3', 5.7, 3.9, .08, .2); pad('cellos', 'F#2', 9.6, 3.8, .12, -.2); pad('violas', 'C#3', 9.7, 3.7, .08, .2)
bansuri([('A4', .35), ('B4', .25), ('C#5', .6), ('E5', .5), ('C#5', .3), ('B4', .9)], 5.9, .16)
# ———— 13.4–16.9: the younger; she watches ————
bansuri([('E5', .45), ('C#5', .35), ('B4', .5), ('A4', 1.1), (None, .25), ('F#4', .4), ('A4', 1.2)], 13.65, .2, pan=.25)
pad('cellos', 'F#2', 13.5, 3.2, .1, -.2); note('glass', 'E5', 15.35, 2.4, .16, .3, .3)
swell(15.9, 1.0, .9); X.add(fx, X.whoosh(1.0, .25), 16.05, .3, -.3)   # into the silk
# ———— 16.5–20.9: the appliqué; the bhara procession to Srimandir ————
for j, t_ in enumerate(np.arange(16.9, 20.4, .44)):
    hit('frame_drum', 'large' if j % 4 == 0 else 'small', t_, .32 + (.08 if j % 2 == 0 else 0), .42, (j % 2 - .5) * .3)
    if j % 2: hit('frame_drum', 'small', t_ + .22, .2, .3, .2)
for t_ in np.arange(17.3, 20.6, .44): ghungroo(t_, .6, R.uniform(-.4, .4))
shankha(17.5, 1.8, .9); hit('nepal_bells', None, 17.6, .3, .38, -.3)   # Mahaprabhu
for j in range(10): note('glockenspiel', ['A6', 'C#7', 'E6', 'B6', 'F#6'][j % 5], 16.7 + j * .38, .9, .05, .2, (j % 3 - 1) * .6)   # the mirror-work glinting
bansuri([('A5', .3), ('B5', .3), ('C#6', .5), ('E6', .4), ('C#6', .3), ('B5', .3), ('A5', .8)], 18.9, .17)
pad('cellos', 'A2', 16.8, 4.0, .12, -.2); pad('violas', 'E3', 16.9, 3.9, .09, .2); pad('violins', 'C#4', 17.2, 3.4, .06, .3)
pad('cellos', 'D3', 19.9, 1.6, .1, -.2); wick(20.85, 1.4); note('glass', 'A5', 20.9, 2.4, .2, .32)   # dusk; the cloth flame lights
# ———— 21.4–30.4: night; the diya; Aai's lullaby; the shadow grows ————
crk = X.bp(nz(9.2), 4300, 5300) * (np.sin(2 * np.pi * 4.6 * tt(9.2)) > .6) * .003; stereo(amb, fade(crk, .8, .8), 21.4, 1, .4)
crk2 = X.bp(nz(9.2), 3600, 4400) * (np.sin(2 * np.pi * 3.7 * tt(9.2) + 1) > .7) * .0025; stereo(amb, fade(crk2, .8, .8), 21.4, 1, -.5)
fl = X.lp(nz(9.0), 500) * .006 * (1 + .5 * np.sin(tt(9.0) * 7)); stereo(amb, fade(fl, .6, .6), 21.4, 1, 0)   # the flame
for j, (t_, p) in enumerate([(21.6, 'A4'), (22.6, 'C#5'), (23.6, 'B4'), (24.6, 'E4'), (25.6, 'A4'), (26.6, 'F#4'), (27.6, 'E4')]):   # Aai's lullaby on piano
    note('piano', p, t_, 2.4, .2, .38, (j % 2 - .5) * .2, rel=1.8); note('piano', p[:-1] + str(int(p[-1]) - 1), t_ + .5, 2.0, .12, .3, 0, rel=1.6)
pad('cellos', 'A2', 21.5, 3.4, .1, -.2); pad('violas', 'E3', 21.6, 3.3, .07, .2); pad('cellos', 'F#2', 24.8, 3.2, .1, -.2); pad('violas', 'C#3', 24.9, 3.1, .07, .2)
bansuri([('E5', .4), ('F#5', .3), ('E5', .3), ('C#5', .6), ('B4', .4), ('A4', 1.2)], 24.9, .14, pan=-.2)
swell(28.0, 1.6, 1.0, 300, 6000); pad('violins', 'A4', 28.1, 2.0, .1, -.3, .5, 1.0); pad('violins', 'E5', 28.4, 1.8, .09, .3, .45, 1.0); pad('violins_trem', 'A5', 28.7, 1.5, .07, 0, .45, .8)   # one day he will carry it
hit('gong', None, 29.9, .26, .4, 0); note('horn', 'A3', 29.9, 1.8, .14, .4, 0, .3, 1.0); pad('contrabass', 'A1', 29.8, 2.0, .16, 0, .5)
swell(30.0, 1.0, .9, 600, 9000); note('glass', 'E5', 30.7, 3, .24, .38)   # the glow becomes the sun
# ———— 30.6–46.6: the sunset walk ————
for j, t_ in enumerate(np.arange(59.7, 65.0, .476)): note('contrabass_pizz', ['A1', 'A1', 'E2', 'A1', 'F#1', 'F#1', 'C#2', 'E2'][j % 8], t_, .8, .3, .46, 0)
for j, t_ in enumerate(np.arange(59.7, 65.0, .238)):
    d = .08; y = X.lp(nz(d), 600) * np.exp(-tt(d) * 45) * .016; stereo(fx, y, t_, 1, -.15 + .3 * (j % 2))   # bare feet on the bund
CH = [('A2', 'E3', 'C#4'), ('F#2', 'C#3', 'A3'), ('D2', 'A2', 'F#3'), ('E2', 'B2', 'G#3')]
for j in range(4):
    t_ = 30.8 + j * 3.8; a, b, c_ = CH[j]; pad('cellos', a, t_, 3.9, .12, -.2); pad('violas', b, t_ + .1, 3.8, .09, .2); pad('violins', c_, t_ + .2, 3.6, .06, .3)
bansuri([('A4', .3), ('C#5', .3), ('E5', .6), ('F#5', .4), ('E5', .3), ('C#5', .3), ('B4', .6), (None, .3), ('C#5', .3), ('E5', .3), ('A5', .9), ('F#5', .4), ('E5', 1.2)], 31.0, .2)
for t_, kind in [(35.67, 0), (39.95, 1), (45.82, 2)]:   # each "bada" — three different warm beats
    if kind == 0: note('tubular_bells', 'A4', t_, 4, .28, .4); pad('violins', 'E5', t_, 1.6, .1, .2, .5, .3)
    if kind == 1: hit('nepal_bells', None, t_, .34, .42, -.2); note('harp', 'A5', t_, 2.6, .24, .36); note('harp', 'E5', t_ + .07, 2.6, .2, .34)
    if kind == 2: note('glass', 'A5', t_, 3, .26, .4); note('hand_chimes', 'C#6', t_ + .02, 2.6, .2, .36, .2); pad('violins_trem', 'A5', t_, 1.4, .07, 0, .45, .3)
rustle(33.0, 1.4, 1.0, .3); thump(34.3, .5, .3, 300, 1500)   # the sari unfurls on the line
for t_ in (31.6, 32.3, 33.1): bird(t_, 1.0, R.uniform(-.6, .6))
thump(29.9, 1.2, 0, 90, 900); rustle(29.9, .5, 1.2, 0); X.add(fx, X.creak(.9), 28.4, .2, 0)   # the roof settles on the beam; the pole creaks up
rustle(37.1, .5, 1.0, -.2)   # the cover opens
for k_ in range(4): rustle(37.9 + k_ * .4, .3, .9, (k_ % 2 - .5) * .4)   # pages turn through the years
for k_ in range(6): brass(37.2 + k_ * .26, 1900 + 120 * (k_ % 3), .35, .3, 1.2)   # the fee, coin by coin
rustle(39.95, .6, 1.4, .2); X.add(fx, X.whoosh(.9, .25), 40.5, .4, 0)   # the page tears and folds
bansuri([('B5', .35), ('A5', .35), ('F#5', .5), ('E5', 1.0)], 41.1, .16, pan=-.3)   # his own wish
X.add(fx, X.whoosh(3.4, .22), 41.0, .35, .2)   # the plane glides over the city
cty = X.lp(nz(6.0), 240) * .006; stereo(amb, fade(cty, .8, .8), 40.9, 1, 0)   # far traffic
X.add(fx, X.creak(.5), 42.6, .22, -.3); thump(43.1, .5, -.3, 150, 900)   # the shutter comes down: later
note('hand_chimes', 'E6', 44.1, 2.8, .2, .36, .4); note('glass', 'C#6', 44.15, 2.4, .12, .3, .4)   # home's window lights
swell(46.0, 1.3, 1.1); brass(47.0, 784, .9, 0, 3.2); hit('gong', None, 46.95, .24, .38, 0)   # the sun sinks into the brass
# ———— 46.9–59.4: night; what he gets; birth, duty, sacrifice ————
fl = X.lp(nz(12.4), 500) * .005 * (1 + .5 * np.sin(tt(12.4) * 6)); stereo(amb, fade(fl, .6, .6), 46.9, 1, 0)
for j, (t_, p) in enumerate([(47.0, 'C#5'), (48.4, 'B4'), (49.6, 'A4'), (51.9, 'E4'), (53.2, 'F#4')]): note('piano', p, t_, 2.6, .2, .38, 0, rel=1.8)
pad('cellos', 'F#2', 47.0, 6.2, .1, -.2); pad('violas', 'C#3', 47.1, 6.0, .07, .2)
thump(49.55, .5, -.2, 300, 1600); brass(49.55, 1175, .45, -.2, 1.6)   # the small dress
rustle(51.7, .3, .7, -.2); brass(51.85, 1318, .35, -.2, 1.4)            # two enduri
for t_, f0, p in [(55.3, 523, 'A2'), (56.62, 587, 'C#3'), (57.93, 659, 'E3')]:   # the weights: deep brass bells, each a step up
    brass(t_, f0, 1.4, -.2, 3.4); creak(t_ + .06, 1.0); note('tubular_bells', p[:-1] + '4', t_, 4, .26, .4); note('cellos', p, t_, 2.6, .22, .44, -.1, .05, 1.2); note('contrabass', 'A1', t_, 2.6, .16, .4)
for j, p in enumerate(['A3', 'C#4', 'E4', 'A4', 'C#5', 'E5']): note('harp', p, 58.35 + j * .07, 3.0, .22, .4, (j - 2.5) * .2)   # level
pad('violins', 'A4', 58.4, 1.6, .08, -.3, .45, .6); pad('violins', 'E5', 58.5, 1.5, .07, .3, .45, .6)
# ———— 59.4–70.7: the understanding; trust; the lamps; the theme, into the dawn ————
pad('cellos', 'F#2', 59.4, 3.6, .14, -.2); pad('violas', 'C#3', 59.5, 3.5, .1, .2); pad('violins', 'A3', 59.7, 3.3, .08, .3); note('piano', 'C#5', 59.5, 2.6, .22, .4, rel=2.0)
pad('cellos', 'D2', 61.45, 1.6, .16, -.2); pad('violas', 'A2', 61.5, 1.5, .12, .2); pad('violins', 'F#4', 61.5, 1.5, .1, .3, .5, .6); pad('violins', 'D5', 61.7, 1.3, .09, -.3, .5, .6); swell(61.0, 1.3, .8, 400, 6000)   # growing up, I understood
pad('cellos', 'E2', 62.95, 2.0, .16, -.2); pad('violas', 'B2', 63.0, 1.9, .12, .2); pad('violins', 'G#4', 63.0, 1.9, .1, .3); pad('violins_trem', 'E5', 63.2, 1.7, .08, -.3, .5, .5)
for j in range(20): note('glockenspiel', ['A5', 'C#6', 'E6', 'A6', 'B6', 'C#7'][j % 6], 62.95 + j * .1, 1.0, .05 + .004 * j, .24, (j % 3 - 1) * .5)   # the gifts rise as light
wick(64.9, 1.6, -.3); wick(65.0, 1.6, .3)
pad('cellos', 'A2', 64.95, 5.6, .2, -.2); pad('violas', 'E3', 64.95, 5.6, .15, .2); pad('violins', 'C#4', 64.97, 5.4, .12, .3); pad('violins', 'A4', 65.0, 5.4, .1, -.3); pad('contrabass', 'A1', 64.95, 5.6, .2, 0, .5)   # trust: the full chord
note('tubular_bells', 'A4', 64.95, 5, .34, .44); hit('nepal_bells', None, 65.0, .34, .42, .2); shankha(65.0, 2.0, .7)
for j, p in enumerate(['A3', 'E4', 'A4', 'C#5', 'E5', 'A5', 'C#6']): note('harp', p, 64.95 + j * .06, 3.4, .24, .42, (j - 3) * .2)
bansuri([('A4', .3), ('C#5', .3), ('E5', .6), ('F#5', .4), ('E5', .3), ('C#5', .3), ('B4', .5), ('C#5', .3), ('E5', .3), ('A5', 1.4)], 66.4, .21)
for j, t_ in enumerate(np.arange(66.4, 70.5, .476)): hit('frame_drum', 'large' if j % 4 == 0 else 'small', t_, .26, .34, (j % 2 - .5) * .3)
note('piano', 'E5', 69.9, 2.4, .18, .34, 0, rel=2.0); bird(70.2, .8, .3)   # back into the dawn

for t_, kind in [(47.55, 0), (48.1, 1), (48.65, 2), (49.15, 3)]: thump(t_, .6, .3, 250, 1800 - 200 * kind); brass(t_, 760 + 90 * kind, .25, .3, 1.0)   # what he carries home lands in the right basket
X.add(fx, X.whoosh(1.4, .3), 58.8, .35, 0)   # the brass disc rises and becomes the sun
# ———— mix ————
E = np.clip(env * 4, 0, 1)
bus = music * .62 * duck[:, None] + fx * .9 * (1 - .3 * E)[:, None] + amb * (1 - .4 * E)[:, None]
bus = S.room(bus, size=.65, mix=.24)
out = bus + np.stack([vo, vo], 1) * .82
w = out[N:].copy(); out = out[:N]; out[:len(w)] += w   # the tail wraps onto the start: the loop has no seam
sp = env[:N] > .15; rms = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
print('voice %.1f dB | bed under speech %.1f dB | bed in gaps %.1f dB' % (rms(vo[:N][sp] * .82), rms(bus[:N][sp].mean(1)), rms(bus[:N][~sp].mean(1))))
out = np.stack([X.limit(out[:, 0], .95), X.limit(out[:, 1], .95)], 1).astype(np.float32)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
import soundfile as sf; sf.write(os.path.join(HERE, 'out/mix4.wav'), out, SR)
print('mix', out.shape, 'peak', float(np.abs(out).max()))
print('\n'.join(S.credits(['hand_chimes', 'tubular_bells', 'harp', 'nepal_bells', 'glockenspiel', 'glass', 'frame_drum', 'gong', 'vibraphone_bowed', 'piano', 'cellos', 'violas', 'violins', 'violins_trem', 'contrabass', 'contrabass_pizz', 'horn'])))
