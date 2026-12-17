# Srimandir — voice + foley + a restrained bed → out/mix.wav (84.4 s). Run: $LIB/.venv/bin/python mix.py
# Accurate and clean: every stone that lands is heard when it lands (times from events.json written by build.py); the sea, the
# wind at height, the kitchen's fire and steam, the crowds of Rath Yatra are real ambiences; music is only a quiet tanpura in D
# and a few bells / a conch at the named reveals (Rekha Deula, Jagamohana, Rath Yatra, Jai Jagannath).
import os, sys, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = '/home/user/lemomo-ai/lemo-opuscar'
sys.path.insert(0, os.path.join(LIB, 'core/audio'))
import sampler as S, sfx as X
SR = X.SR; DUR = 84.4; N = int(DUR * SR); NT = N + int(3 * SR)
R = np.random.default_rng(5)
music, fx, amb = (np.zeros((NT, 2), np.float32) for _ in range(3))
def tt(d): return np.arange(int(round(d * SR))) / SR
def nz(d): return R.standard_normal(int(round(d * SR)))
def stereo(buf, x, t, g=1., pan=0.):
    if t < 0 or t >= DUR + 2.5: return
    X.add(buf, np.asarray(x, np.float32), t, g, pan)
def note(inst, p, t, d, v, g=.6, pan=0., att=.01, rel=.8): X.add(music, S.note(inst, p, d, v, attack=att, release=rel), t, g, pan)
def hit(inst, var, t, v, g=.6, pan=0.): X.add(music, S.hit(inst, var, v), t, g, pan)
def fade(x, a=.4, b=.6): n = len(x); e = np.ones(n); ia, ib = min(n, int(a * SR)), min(n, int(b * SR)); e[:ia] = np.linspace(0, 1, ia); e[n - ib:] = np.linspace(1, 0, ib); return (x * e).astype(np.float32)
def env_seg(d, pts): xs, ys = zip(*pts); return np.interp(tt(d), xs, ys)
# The picture is authored on an 84.4 s clock and stretched to the 91.44 s Odia recording at
# assembly, so the score and the foley are authored on the SAME 84.4 s clock and stretched with
# it at the end of this file - every stone is still heard on the frame where it lands.
DUR_OUT = 91.44; NOUT = int(DUR_OUT * SR); K = DUR_OUT / DUR
wav = subprocess.run(['/home/user/tools/ffmpeg/bin/ffmpeg', '-v', 'error', '-i', os.path.join(HERE, 'audio/odia_vo_91s.wav'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
vo = np.frombuffer(wav, np.float32).copy()[:NOUT]; vo = np.pad(vo, (0, max(0, NOUT - len(vo))))
vo = X.hp(vo, 70); vo = vo + .18 * X.bp(vo, 2600, 6000); vo = X.compress(X.norm(vo, .9), thr=.2, ratio=3.0); vo = X.norm(vo, .9)
k = int(.08 * SR); env = np.sqrt(np.convolve(vo ** 2, np.ones(k) / k, 'same')); env /= env.max()
duck = 1 - .62 * np.clip(env * 4, 0, 1); sm = int(.2 * SR); duck = np.convolve(duck, np.ones(sm) / sm, 'same')   # the voice is the film; the bed goes under it

# ———————— foley ————————
def stone(t, v=1., pan=0., f=70, grit=1.):      # a dressed stone block set down on stone: a deep thump, a short grind of grit
    d = .5; tm = tt(d); y = np.sin(2 * np.pi * (f + 30 * np.exp(-tm * 25)) * tm) * np.exp(-tm * 14) * .16
    y += X.lp(nz(d), 1200) * np.exp(-tm * 22) * .08 + X.bp(nz(d), 1800, 6000) * np.exp(-tm * 45) * .025 * grit
    stereo(fx, y * v, t, 1, pan)
def wood(t, v=1., pan=0.):                      # timber knocked into place
    d = .3; tm = tt(d); f = R.uniform(150, 240); y = np.sin(2 * np.pi * f * tm) * np.exp(-tm * 30) * .1 + np.sin(2 * np.pi * f * 2.7 * tm) * np.exp(-tm * 50) * .04 + X.bp(nz(d), 600, 3000) * np.exp(-tm * 60) * .04
    stereo(fx, y * v, t, 1, pan)
def clay(t, v=1., pan=0.):                      # an earthen handi set on another
    d = .22; tm = tt(d); f = R.uniform(200, 260); y = np.sin(2 * np.pi * f * tm) * np.exp(-tm * 28) * .09 + np.sin(2 * np.pi * f * 2.3 * tm) * np.exp(-tm * 45) * .03 + X.bp(nz(d), 700, 3200) * np.exp(-tm * 60) * .05
    stereo(fx, y * v, t, 1, pan)
def rumble(t, d, v=1., lo=40, hi=400):          # a slide of stone, a wall rising
    y = X.bp(nz(d), lo, hi) * np.sin(np.pi * np.clip(tt(d) / d, 0, 1)) ** .7 * .09 * v; stereo(fx, y, t, 1, 0)
def surf(t0, t1, v=1.):                         # waves breaking and washing up the sand, in long cycles
    d = t1 - t0; tm = tt(d); y = np.zeros(len(tm))
    for c in np.arange(-2, d, 3.4 + R.uniform(-.3, .3)):
        e = np.clip((tm - c) / 1.2, 0, 1) ** 2 * np.exp(-np.clip(tm - c - 1.2, 0, None) / 1.6) * (tm > c)
        y += e * R.uniform(.7, 1.1)
    w = X.bp(nz(d), 150, 5000) * y * .05 + X.lp(nz(d), 300) * .03
    stereo(amb, fade(w * v, .8, 1.2), t0, 1, 0); stereo(amb, fade(X.bp(nz(d), 300, 6000) * y * .03 * v, .8, 1.2), t0 + .07, 1, .3)
def wind(t0, t1, v=1., lo=150, hi=1800):
    d = t1 - t0; e = .7 + .3 * np.sin(tt(d) * .9 + R.uniform(0, 6)); y = X.bp(nz(d), lo, hi) * e * .025 * v; stereo(amb, fade(y, 1, 1.2), t0, 1, -.2); stereo(amb, fade(X.bp(nz(d), lo, hi) * e * .022 * v, 1, 1.2), t0, 1, .3)
def crowd(t0, t1, v=1.):                        # many people talking, far and near (band-limited noise with syllabic flutter)
    d = t1 - t0; tm = tt(d); y = np.zeros(len(tm))
    for k in range(14):
        f = R.uniform(2.5, 5.5); y += X.bp(nz(d), R.uniform(250, 500), R.uniform(1200, 2600)) * (.5 + .5 * np.sin(2 * np.pi * f * tm + R.uniform(0, 6))) ** 2
    stereo(amb, fade(y * .006 * v, 1.2, 1.2), t0, 1, 0)
def flap(t, d=1.5, v=1., pan=.2):               # cloth flapping in wind
    tm = tt(d); y = X.bp(nz(d), 300, 4000) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 7 * tm + 3 * np.sin(tm * 3)))) * np.sin(np.pi * np.clip(tm / d, 0, 1)) * .04 * v; stereo(fx, y, t, 1, pan)
def creak(t, v=1., pan=0.): X.add(fx, X.creak(.6 * v), t, .5, pan)
def ignite(t, v=1.): d = .9; tm = tt(d); y = X.lp(nz(d), 500) * (np.clip(tm / .15, 0, 1) * np.exp(-tm * 2.5)) * .12 * v; stereo(fx, y, t, 1, 0)
def crackle(t0, t1, v=1.):
    for _ in range(int((t1 - t0) * 30)):
        t = R.uniform(t0, t1); d = .02; y = X.hp(nz(d), 1500) * np.exp(-tt(d) * R.uniform(150, 300)) * R.uniform(.01, .05) * v; stereo(amb, y, t, 1, R.uniform(-.4, .4))
    d = t1 - t0; stereo(amb, fade(X.lp(nz(d), 300) * .025 * v, .5, .8), t0, 1, 0)
def hiss(t0, d, v=1.): y = X.bp(nz(d), 2500, 9000) * env_seg(d, [(0, 0), (.6, 1), (d - .8, .8), (d, 0)]) * .02 * v; stereo(fx, y, t0, 1, .1)
def drum(t, v=1., f=55):                        # a distant war drum
    d = .9; tm = tt(d); y = np.sin(2 * np.pi * (f + 25 * np.exp(-tm * 18)) * tm) * np.exp(-tm * 5) * .12 + X.lp(nz(d), 300) * np.exp(-tm * 12) * .05; stereo(fx, X.lp(y, 900) * v, t, 1, R.uniform(-.5, .5))
def shankha(t, d=1.8, v=1., f0=293.7):
    tm = tt(d); f = f0 * (1 + .03 * np.minimum(1, tm / .5)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) + .55 * np.sin(2 * ph) + .35 * np.sin(3 * ph) + .2 * np.sin(5 * ph); y += X.bp(nz(d)[:len(tm)], 400, 3000) * .25
    y *= np.minimum(1, tm / .35) ** 2 * np.minimum(1, (d - tm) / .5) * .04 * v; stereo(fx, y, t, 1, 0)
def ghanta(t, v=1., pan=0.): hit('tubular_bells', None, t, .25 * v, .4, pan); note('glass', 'D6', t + .01, 2.2, .12 * v, .2, pan)
def tanpura_pluck(f, d=3.4, v=.5, seed=0):
    tm = tt(d); r = np.random.default_rng(seed); y = np.zeros_like(tm)
    for h in range(1, 16):
        bright = np.exp(-((h - (6 + 4 * np.sin(2 * np.pi * .35 * tm + seed))) ** 2) / 10)
        y += (1 / h ** .9) * (.35 + bright) * np.sin(2 * np.pi * f * h * tm * (1 + r.uniform(-.0006, .0006)) + r.uniform(0, 6))
    y *= np.exp(-tm / 2.2) * np.minimum(1, tm / .01); return (y / np.abs(y).max() * v).astype(np.float32)

EV = json.load(open(os.path.join(HERE, 'events.json')))
last = -1
for name, t in sorted(EV['build'], key=lambda e: e[1]):
    if t < 0 or t > DUR: continue
    gap = t - last
    if name.startswith('v_'):
        big = any(k in name for k in ('amalaka', 'khapuri', 'beki'))
        if big: stone(t, 1.3, 0, 48, .6)
        elif 'kalasha' in name: note('glass', 'A5', t, 2.0, .18, .3); hit('tubular_bells', None, t, .12, .25)
        elif gap > .03: stone(t, .55 if t > 9.8 else .9, R.uniform(-.3, .3), R.uniform(62, 85))
    elif name.startswith(('jaga', 'bhoga', 'nata', 'shrine', 'innerE', 'singhadwara', 'gate')):
        # Owner 2026-12-17: "the creation of Jagamohana, Natamandapa and Bhogamandapa - the
        # background music of creation like the first Deula is not here, and some odd music is
        # there." Measured on the v12 file, 40-200 Hz through each build window: the deula's bada
        # stacking .0748 and its raising .0452, against Jagamohana .0231 and Bhogamandapa .0229 -
        # the three halls carry half the weight of stone the first deula does. These blocks were
        # struck at a flat .45 and pitched 65-90 Hz, higher and lighter than the deula's .55-.9 at
        # 62-85. They are smaller halls, so they stay under the deula, but they are stone.
        # Only the three halls he named get the weight. The eleven parsva shrines (one block each,
        # picture 31.0-34.5) and the gate, inner wall and Singhadwara keep the level they had: the
        # shrines are small, they land under the dancers, and lifting them muddied a stretch the
        # owner likes. Measured, that mistake put +99% of sub-bass under picture 31.35-34.0.
        if name.startswith(('jaga', 'nata', 'bhoga')):
            if gap > .05: stone(t, .78, R.uniform(-.4, .4), R.uniform(54, 78))
        elif gap > .05: stone(t, .45, R.uniform(-.4, .4), R.uniform(65, 90))
    elif name.startswith(('kurma', 'megha')):
        if gap > .08: stone(t, .35, R.uniform(-.6, .6), R.uniform(55, 70), .4)
    elif name.startswith('ros_'): stone(t, .5, .2, 75)
    elif name.startswith('handi'):
        main = name.startswith('handi3_'); clay(t, .9 if main else .18, 0 if main else R.uniform(-.7, .7))
    elif name.startswith('step'): stone(t, .25, 0, 95)
    elif name.startswith(('taladhwaja', 'darpadalana', 'nandighosa')):
        if 'canopy' in name: flap(t, 1.0, .9)
        elif gap > .03: wood(t, .5, R.uniform(-.5, .5))
    elif name in ('nilachakra',): note('glass', 'E6', t, 2.5, .2, .3); note('vibraphone_bowed', 'A4', t, 2.4, .15, .25)
    elif name.startswith('flag'): flap(t, 1.4, .9)
    last = t
for name, t in EV['ghost']: stone(t, .3, R.uniform(-.5, .5), 60, 1.5)
rumble(12.98, 1.0, 1.2); rumble(13.3, .7, .8, 80, 900)
# Measured against the Deula raise (picture 11.9-17.4), which is the weight the owner is asking
# for when he says "the background music of creation like the first Devula is not here". In the
# 38-85 Hz band, below the voice fundamental, the Deula sits at 0.01319. After the first pass the
# Natamandapa reached 0.01566 but the Jagamohana was still 0.00493 and the Bhogamandapa 0.00572 --
# 37% and 43% of it. Each hall now gets a third rumble inside its own window so the whole window
# carries, not just its opening.
rumble(28.50, 1.30, 1.25); rumble(29.40, .90, 1.05, 40, 800)      # the Jagamohana rising
rumble(29.95, 1.20, 1.20, 40, 700)                                # ... and still rising at its close
rumble(35.30, 1.20, 1.15); rumble(36.40, 1.10, 1.10, 40, 800)              # the Nata and Bhoga mandapa rising
rumble(37.00, 1.15, 1.15, 40, 800)                                # the Bhoga mandapa's own weight
# the deula's rise carries a frame-drum pulse that climbs (11.9-17.4). The Jagamohana gets the
# same, and it closes at 30.45 - well before the dancers' mardala opens at 31.35, so the two
# never overlap and the dance is left exactly as it was.
for _k, _t in enumerate(np.arange(28.45, 30.45, .50)): hit('frame_drum', 'small', _t, .09 + .11 * _k / 4, .3, -.1)

# ———————— ambience by place ————————
surf(0, 6.0, 1.0); wind(0, 84.4, .7)
wind(3.70, 5.70, 2.2, 220, 2600)        # line 2: the cyclone itself, the only place the wind rises
surf(8.50, 11.50, 1.1); surf(21.30, 24.80, 1.1)   # the two shots from the sailors' boita; in v6 this surf played over the tower reveal, on dry land
# the hook: teams haul stones on sledges up the sand (scrape in heaving pulls, rope creaks), masons' chisels at the site
def scrape(t0, t1, v=1., period=1.45):
    d = t1 - t0; tm = tt(d); ph = (tm % period) / period; e = np.clip(ph / .25, 0, 1) * np.exp(-np.clip(ph - .25, 0, None) * 4.5)
    y = X.bp(nz(d), 180, 1400) * e * .05 * v + X.lp(nz(d), 160) * e * .03 * v; stereo(fx, fade(y, .8, 1.0), t0, 1, .15)
# Owner 2026-12-06: "why the fuck is stacking up sound always coming?" These times are PICTURE
# seconds (mix.py is written on the 84.4 s build clock and resampled by K to meet the voice), and
# in v6 the sledges and chisels ran 2.4-12.4 straight through the cyclone AND through the shots
# four kilometres out at sea. Stone now sounds only while stone is actually moving: the house going
# up (0.6-3.4), the bada and the short gandi stacking (6.1-8.1), and the raising (11.9-17.4).
scrape(0.6, 3.4, .55)
scrape(6.1, 8.1, .95)
scrape(11.9, 17.4, 1.0)
# Owner 2026-12-17, on v12. The haul bed, the chisels and the rope creaks ALL stopped at picture
# 17.4 and never returned, so the only thing that said "building" over the Jagamohana (28.45-30.25),
# the Natamandapa (35.20-37.09) and the Bhogamandapa (36.20-37.90) was a light stone tap - while
# the dancers' mardala and ghungroo ran from 31.35 to 38.40 right across them. That is what he
# heard as the creation sound being absent and odd music in its place. The halls get the deula's
# own construction signature, pitched under it because they are smaller buildings. The dance is
# NOT touched: the dancers are on the terrace and should be heard.
scrape(28.40, 30.45, .95)
scrape(35.10, 38.10, .95)
for t in (6.4, 7.0, 7.6): creak(t, .35, .25)
for t in (28.70, 29.60, 35.60, 36.70, 37.50): creak(t, .30, -.2)
# removed (owner 2026-12-06: no figures anywhere in phase 1, so no crowd to hear) -- crowd(3.8, 12.5, .3)
for k, t in enumerate(list(np.arange(6.1, 8.1, .37)) + list(np.arange(11.9, 17.4, .37))
                      + list(np.arange(28.45, 30.45, .41)) + list(np.arange(35.20, 38.05, .41))):
    if R.uniform() < .7:
        tm = tt(.12); y = np.sin(2 * np.pi * R.uniform(1900, 2600) * tm) * np.exp(-tm * 60) * .03 + X.bp(nz(.12), 2000, 7000) * np.exp(-tm * 90) * .02
        stereo(fx, y * R.uniform(.4, .8), t, 1, R.uniform(-.5, .5))
for t in (9.7, 10.6, 22.6, 23.8): creak(t, .6, -.5)            # the boita's rigging, at the deck shots
flap(9.3, 2.2, .5, -.5); flap(22.4, 2.4, .5, -.5)
surf(81.0, 84.4, .35)
crowd(23.6, 28.1, .7)      # the door crowd: it presses to the threshold until 26.9 and has parted by 28.10
hiss(42.4, .9, .5); stereo(amb, fade(X.lp(nz(7.5), 200) * .018, .8, 1), 43.0, 1, 0)   # into the kitchen: room tone
for t in (45.95, 46.02, 46.1, 46.2, 46.3): ignite(t, 1.0 if t == 45.95 else .35)
crackle(45.95, 51.2, 1.0); hiss(47.3, 3.6, 1.0)
for i in range(18): drum(49.3 + i * .38, .5 + .5 * i / 17, 52 + (i % 3) * 3)              # eighteen approaches
X.add(music, S.note('horn', 'D3', 1.8, .2, attack=.4, release=.8), 50.2, .25, -.4); X.add(music, S.note('horn', 'A2', 1.8, .2, attack=.4, release=.8), 52.0, .25, .4)
rumble(54.2, 3.2, 1.0); rumble(57.0, 2.8, 1.2)
crowd(61.0, 72.5, 1.4)
for t in np.arange(65.6, 71.0, .55): stereo(fx, X.lp(nz(.6), 180) * .06, t, 1, R.uniform(-.3, .3))       # wheels rolling
for t in (66.0, 67.3, 68.6, 70.1): creak(t, .8, .3)
for k, t in enumerate(np.arange(62.7, 72.0, .45)):                                               # ghanta, mardala
    hit('frame_drum', 'large' if k % 4 == 0 else 'small', t, .22, .35, (k % 2 - .5) * .4)
for t in (64.2, 66.5, 68.8, 70.2): ghanta(t, .8, .3)
shankha(69.45, 1.6, 1.2)
wind(72.3, 80.5, 1.6, 300, 3000)                                                                 # at the top of the spire (the camera reaches the chuda at 72.30)
for t in np.arange(75.0, 79.4, .55): stereo(fx, X.lp(nz(.12), 900) * np.exp(-tt(.12) * 30) * .03, t, 1, .2)   # hands and feet on stone
flap(75.5, 4.0, 1.2, .3); flap(79.3, 1.6, 1.6, .2)

# ———————— the restrained music: a tanpura in D; bells and a conch at the named reveals ————————
D2, A2, D3 = 73.42, 110.0, 146.83; t0 = 6.5; i = 0
while t0 < DUR - 1:
    g = .0 if 48.8 < t0 < 59.0 else 1.0
    if g:
        for f, dt, pan in ((A2, 0, -.3), (D3, .7, .2), (D3, 1.4, .25), (D2, 2.1, -.1)): stereo(music, tanpura_pluck(f, v=.06, seed=i), t0 + dt, 1, pan); i += 1
    t0 += 2.8
ghanta(18.10, .9); note('harp', 'D4', 18.15, 3, .2, .3, -.2); note('harp', 'A4', 18.30, 3, .2, .3, .2)   # 'This is the Rekha Deula, 214 feet' is picture 18.04-20.51; in v6 this chimed at 14.4, on the wrong line
note('glass', 'A5', 23.90, 2.4, .16, .28, .2)                                                       # "White Pagoda": the words are picture 23.88-24.64, not 20.65
ghanta(31.55, .7, -.2)   # Jagamohana: the bell was on the first tier (28.55); the NAME is spoken at picture 31.62
# Owner 2026-12-10, "fix every fucking thing": the dancers are on the terrace from picture 27.80 to
# 38.60 and the score gave them SIX drum taps at 30.4. 'ନୃତ୍ୟ' is the word being spoken; Odissi is
# danced to the mardala with ghungroo on the ankles, and this stretch was otherwise the quietest in
# the film - one bell at 28.55, one at 35.25, one at 40.75 across thirteen seconds of picture.
# Owner 2026-12-16: "the sound effects of structuring is not syncing and all." Caught here too -
# the mardala and the ghungroo opened at 27.95/28.10 while PP.dancers() does not put a dancer on
# the terrace until 31.35, so for three and a half seconds ankle bells rang over an empty floor.
# They now start with the dancers and run to the end of their shot.
for k, t_ in enumerate(np.arange(31.35, 38.40, .295)):                                   # mardala
    _v = .26 if k % 8 == 0 else (.185 if k % 4 == 0 else (.130 if k % 2 else .100))
    hit('frame_drum', 'large' if k % 8 == 0 else 'small', t_, _v, .30, ((k % 3) - 1) * .22)
for k, t_ in enumerate(np.arange(31.42, 38.30, .1475)):                                  # ghungroo
    _tm = tt(.09)
    _y = sum(np.sin(2 * np.pi * f * _tm) for f in (3100, 4150, 5300, 6400)) * np.exp(-_tm * 52) * .006
    stereo(fx, _y * (1.0 if k % 2 else .55), t_, 1.8, ((k % 5) - 2) * .18)
ghanta(35.25, .5, .3); ghanta(40.75, .45, -.2)
shankha(80.3, 2.0, 1.2); ghanta(80.35, 1.0); ghanta(81.2, .7, .3)                                    # Jai Jagannath
for j, p in enumerate(['D3', 'A3', 'D4', 'F#4', 'A4', 'D5']): note('harp', p, 81.6 + j * .09, 3.2, .2, .32, (j - 2.5) * .15)
X.add(music, S.note('cellos', 'D2', 3.0, .25, attack=1.0, release=1.6), 81.4, .4, 0); X.add(music, S.note('violins', 'A4', 3.0, .15, attack=1.2, release=1.6), 81.6, .3, 0)

# a quiet string bed under the whole film (cellos and violins drone on D), a mardala-like pulse while the tower rises and at Rath Yatra
for t_ in np.arange(1.5, DUR - 3, 7.5):
    X.add(music, S.note('cellos', 'D2', 8.4, .11, attack=2.2, release=2.5), t_, .35, -.15); X.add(music, S.note('violins', 'A3' if int(t_ / 7.5) % 2 else 'F#4', 8.4, .06, attack=2.6, release=2.5), t_ + .4, .25, .2)
for k, t_ in enumerate(np.arange(11.9, 17.4, .55)): hit('frame_drum', 'small', t_, .08 + .1 * k / 10, .3, -.1)   # the raising, 11.9-17.4
for k, t_ in enumerate(np.arange(63.2, 72.0, .33)): hit('frame_drum', 'small' if k % 2 else None, t_, .16 if k % 4 == 0 else .09, .3, .15)   # with the raths, which now start at 62.70

# ———————— mix ————————
def stretch(buf):
    """84.4 s of score onto the 91.44 s cut, so every cue stays on its frame"""
    src = np.arange(buf.shape[0], dtype=np.float64); dst = np.arange(NOUT) / K
    return np.stack([np.interp(dst, src, buf[:, c]) for c in range(2)], 1).astype(np.float32)
music, fx, amb = stretch(music), stretch(fx), stretch(amb)
E = np.clip(env * 4, 0, 1)
# Owner's note 2026-12-05 - "a subtle background score must be there ... things are building, so
# that sound". Measured, the score was 21.5 dB under the voice (music -40.1 dB against voice -18.6),
# i.e. present in the file but below the threshold where it reads as a score at all; the bed the ear
# actually heard was the foley. Music comes up 3.5 dB, and ONLY music - the foley stays exactly where
# it is, because every stone has to still be heard on the frame it lands. That leaves the voice
# ~12.5 dB over the bed, still comfortably "clearly audible".
_MG, _FG, _AG = 1.08, 1.25, 1.05
# ... and it rises as the temple rises instead of droning flat: ~-2 dB at the shoreline to ~+2 dB by
# Jai Jagannath. Gentle on purpose - a crescendo you notice is a crescendo that distracts.
_build = .80 + .45 * (np.arange(NOUT) / SR / DUR_OUT) ** 1.25
_fduck, _aduck = 1 - .3 * E, 1 - .4 * E
bus = _MG * music * (duck * _build)[:, None] + _FG * fx * _fduck[:, None] + _AG * amb * _aduck[:, None]
bus = S.room(bus, size=.55, mix=.18)
out = (bus + np.stack([vo, vo], 1) * .92)[:NOUT]
sp = env[:NOUT] > .15
def rms(x):
    x = np.asarray(x); return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
# Per-bus balance report. The owner's note is that the voice must be clearly audible over a subtle
# score, so the number that matters is VOICE-TO-BED under speech: aim +12..+14 dB. The gap-minus-
# speech figure must be POSITIVE - the bed is meant to breathe up between lines, not fight them.
_bm = _MG * music * (duck * _build)[:, None]; _bf = _FG * fx * _fduck[:, None]; _ba = _AG * amb * _aduck[:, None]
_v = vo[:NOUT] * .92
_bs, _bg = rms(bus[:NOUT][sp]), rms(bus[:NOUT][~sp])
print('voice             %6.1f dB' % rms(_v[sp]))
print('bed speech/gap    %6.1f / %6.1f dB   gap-speech %+.1f dB' % (_bs, _bg, _bg - _bs))
print('   music          %6.1f / %6.1f dB' % (rms(_bm[:NOUT][sp]), rms(_bm[:NOUT][~sp])))
print('   fx             %6.1f / %6.1f dB' % (rms(_bf[:NOUT][sp]), rms(_bf[:NOUT][~sp])))
print('   amb            %6.1f / %6.1f dB' % (rms(_ba[:NOUT][sp]), rms(_ba[:NOUT][~sp])))
print('VOICE-TO-BED under speech %+.1f dB   (target +12..+14)' % (rms(_v[sp]) - _bs))
out = np.stack([X.limit(out[:, 0], .95), X.limit(out[:, 1], .95)], 1).astype(np.float32)
os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
import soundfile as sf; sf.write(os.path.join(HERE, 'out/mix.wav'), out, SR)
print('mix', out.shape)
