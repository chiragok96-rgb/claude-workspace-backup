# Build the ffmpeg filter graph: retime the 84.4 s picture onto the 91.44 s Odia recording and
# overlay the 25 restyled subtitle plates at their measured phrase spans.
#
# The original pipeline popped each plate on and off with a bare between(); these fade, which is
# the difference between a caption appearing and a caption being switched on.
import re, sys

SRC = '/home/user/claude-workspace-backup/projects/srimandir/subs/filter.txt'
K = 1.083886            # 84.4 -> 91.44 s
FADE = 0.28

spans = [(float(a), float(b)) for a, b in
         re.findall(r"between\(t,([\d.]+),([\d.]+)\)", open(SRC).read())]
if len(spans) != 25:
    sys.exit(f'expected 25 spans, found {len(spans)}')

out = [f'[0:v]setpts={K}*PTS,fps=24[v0]']
for i, (a, b) in enumerate(spans, 1):
    d = max(b - a, 2 * FADE + .05)
    out.append(f'[{i}:v]format=rgba,'
               f'fade=t=in:st={a:.3f}:d={FADE}:alpha=1,'
               f'fade=t=out:st={a + d - FADE:.3f}:d={FADE}:alpha=1[s{i}]')
for i, (a, b) in enumerate(spans, 1):
    src = f'v{i-1}'
    dst = 'vout' if i == 25 else f'v{i}'
    out.append(f'[{src}][s{i}]overlay=0:0:enable=\'between(t,{a - FADE:.3f},{b + FADE:.3f})\'[{dst}]')
print(';'.join(out))
