"""Split the 2208 frames into render parts. Usage: python3 split6.py <frames-per-part> [first-part-no]
Prints one 'part spec' line per chunk, ready to hand to helper6.sh."""
import sys
NF = 2208
per = int(sys.argv[1]); base = int(sys.argv[2]) if len(sys.argv) > 2 else 201
parts = []
f = 0
while f < NF:
    b = min(NF - 1, f + per - 1); parts.append((base + len(parts), "%d-%d" % (f, b))); f = b + 1
for n, spec in parts: print(n, spec)
print("# %d parts of <=%d frames" % (len(parts), per), file=sys.stderr)
