"""Every caption, laid out exactly as the film lays it out, and measured.
A line must fit the 940 px measure, a caption must never need more than two lines, no line may be
opened by a stray one- or two-letter word, and the whole block - Odia lines plus the English line -
must sit inside the band the owner reserves for text: clear of the top 250 px and the bottom 450 px.
  python3 capcheck9.py
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import ov9
from ov9 import CAPS, W, layout, measure, F, LAT_R

MEASURE = 940
TOP, BOT = 250, 1920 - 450

if __name__ == "__main__":
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    bad = []
    for (t0, t1, od, en) in CAPS:
        px = 56
        for _ in range(6):
            L = layout(od, px, MEASURE, d)
            if len(L) <= 2: break
            px -= 4
        L = layout(od, px, MEASURE, d)
        if len(L) > 2:
            bad.append((od[:34], "needs %d lines" % len(L)))
        gap = px * 0.26
        for ln in L:
            wtot = sum(measure(d, w_, px) for w_, _ in ln) + (len(ln) - 1) * gap
            if wtot > MEASURE:
                bad.append((od[:34], "line %.0f px wide" % wtot))
        for ln in L[1:]:
            if len(ln[0][0]) <= 2:
                bad.append((od[:34], "line opens with '%s'" % ln[0][0]))
        y = int(px * 1.30) * len(L)
        if en:
            y += 16 + int(d.textlength("X", font=F(LAT_R, 23))) + 18
        if 300 < TOP or 300 + y > BOT:
            bad.append((od[:34], "block reaches y %d" % (300 + y)))
        if t1 <= t0:
            bad.append((od[:34], "window ends before it starts"))
    for a, b in zip(CAPS, CAPS[1:]):
        if b[0] < a[1]:
            bad.append((a[2][:34], "overlaps the next caption at %.2f" % b[0]))
    print("captions", len(CAPS), " problems", len(bad))
    for b in bad: print("   ", b[0], " -- ", b[1])
    sys.exit(1 if bad else 0)
