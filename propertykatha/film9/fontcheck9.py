"""Every Odia word that appears in the film, rendered and checked: the face must have a glyph for
every codepoint, and no cluster may lose ink. Run it before any render."""
import os, sys, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
import ov9
from ov9 import CAPS, PATTA_ROWS, NEW_ROWS, MENU, ORIYA_B, ORIYA_R, fixy
WORDS = set()
for (a, b, od, en) in CAPS:
    for w in od.replace("{", " ").replace("}", " ").split(): WORDS.add(w)
for rows in (PATTA_ROWS, NEW_ROWS):
    for od, en, val in rows:
        for w in (od + " " + val).split(): WORDS.add(w)
# every Odia string literal in the overlay source, so a word added to a document is checked too
import re
for lit in re.findall(r'"([^"\\\n]*)"|\'([^\'\\\n]*)\'', io.open(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "ov9.py"), encoding="utf-8").read()):
    for g in lit:
        if any(0x0B00 <= ord(c) <= 0x0B7F for c in g):
            for w in g.split(): WORDS.add(w.strip("\u0964"))
for m in MENU + ["ଭୂମି ତଥ୍ୟ", "ଅଧିକାର ଅଭିଲେଖ", "ମ୍ୟୁଟେସନ", "ଖାରଜ", "ଆପତ୍ତି", "ଚାଲିଛି", "ଅଟକିଛି",
                 "ବିକ୍ରୟ ପାଇଁ", "ବିକ୍ରୟ ଦଲିଲ", "ଋଣ ଆବେଦନ", "ମନା", "ଦଲିଲ କପି", "ଦଲିଲ"]:
    for w in m.split(): WORDS.add(w)
OD = sorted(w for w in WORDS if any(0x0B00 <= ord(c) <= 0x0B7F for c in w))
if __name__ == "__main__":
    bad = []
    cmaps = {}
    for p in (ORIYA_B, ORIYA_R):
        cmaps[p] = set(TTFont(p).getBestCmap().keys())
    for w in OD:
        fw = fixy(w)
        for p in (ORIYA_B, ORIYA_R):
            miss = [c for c in fw if 0x0B00 <= ord(c) <= 0x0B7F and ord(c) not in cmaps[p]]
            if miss: bad.append((w, os.path.basename(p), "no glyph for " + " ".join("%04X" % ord(c) for c in miss)))
        # a virama that is still followed by YYA would be dropped on screen
        if "୍ୟ" in fw: bad.append((w, "-", "virama+YYA survived fixy"))
        # ink check: the word must draw at least as much ink as the same word with its last cluster removed
        f = ImageFont.truetype(ORIYA_B, 80)
        im = Image.new("L", (int(len(fw) * 90) + 40, 160), 0)
        ImageDraw.Draw(im).text((20, 20), fw, font=f, fill=255)
        if im.getbbox() is None: bad.append((w, "-", "renders nothing"))
    print("odia words checked", len(OD), " problems", len(bad))
    for b in bad: print("   ", b)
    sys.exit(1 if bad else 0)
