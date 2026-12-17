import numpy as np, soundfile as sf
SR = 48000
LINES = [(0.00,3.42),(3.99,7.97),(8.63,10.81),(11.51,13.80),(14.52,16.50),(17.07,21.81),
         (22.80,26.95),(27.42,34.64),(35.10,36.75),(37.26,40.99),(41.51,43.61),(44.13,47.84)]
vo, sr1 = sf.read('/home/user/dhanu/vo.wav', always_2d=True)
sc, sr2 = sf.read('/home/user/dhanu/score/score.wav', always_2d=True)
assert sr1 == SR and sr2 == SR, (sr1, sr2)
if vo.shape[1] == 1: vo = np.repeat(vo, 2, axis=1)
n = vo.shape[0]
sc = sc[:n] if sc.shape[0] >= n else np.pad(sc, ((0, n - sc.shape[0]), (0, 0)))

# the duck: the score steps back under every spoken line and comes up in the breath between them
t = np.arange(n) / SR
duck = np.ones(n)
RAMP, FLOOR = 0.30, 0.42                 # -7.5 dB under speech
for (a, b) in LINES:
    i0, i1 = int((a - RAMP) * SR), int((b + RAMP) * SR)
    i0, i1 = max(0, i0), min(n, i1)
    seg = np.full(i1 - i0, FLOOR)
    r = int(RAMP * SR)
    if r > 0:
        k = min(r, len(seg) // 2)
        seg[:k]  = np.linspace(1, FLOOR, k)
        seg[-k:] = np.linspace(FLOOR, 1, k)
    duck[i0:i1] = np.minimum(duck[i0:i1], seg)
# smooth the envelope so no step is audible
w = int(.06 * SR); k = np.hanning(w); k /= k.sum()
duck = np.convolve(duck, k, mode='same')
duck[:w] = duck[w]; duck[-w:] = duck[-w - 1]

mix = vo + sc * duck[:, None] * 1.10
pk = np.max(np.abs(mix))
print('peak before limit', pk)
mix = np.tanh(mix / .98) * .98 if pk > .98 else mix
sf.write('/home/user/dhanu/out/mix_pre.wav', mix.astype(np.float32), SR)
print('written', mix.shape, n / SR)
