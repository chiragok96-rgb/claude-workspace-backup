# Upscale the path-traced frames to 1080x1920, draw the captions (key words only, Odia, one gold accent, no bands, adaptive ink),
# the end title, and write JPEG frames for encoding.  Run: $LIB/.venv/bin/python finish.py <in_dir> <out_dir> [first] [last]
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
IN, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True); FPS = 24
F0 = int(sys.argv[3]) if len(sys.argv) > 3 else 0; F1 = int(sys.argv[4]) if len(sys.argv) > 4 else 99999
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
def od(sz, w=600): return ImageFont.truetype(os.path.join(FD, f'NotoSansOriya-{min((400, 500, 600, 700), key=lambda k: abs(k - w))}.ttf'), sz, layout_engine=ImageFont.Layout.RAQM)   # Noto Sans Oriya 2.x: correct conjuncts (ନ୍ଦ, ନ୍ତ, ଷ୍ଟ...)
def cg(sz, w=600): f = ImageFont.truetype(os.path.join(FD, 'CormorantGaramond-Italic.ttf'), sz); f.set_variation_by_axes([w]); return f
def cgn(sz, w=500):
    """Cormorant Garamond ROMAN. The subtitles used to set every line in italic, which is what made
    them look cheap: italic is an accent, not a body face."""
    f = ImageFont.truetype(os.path.join(FD, 'CormorantGaramond.ttf'), sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
CAPS = [  # start, end, text (*gold*), place, size — the Odia key word in the picture; English lives in the subtitles
    # Retimed 2026-12-05 to the Odia voice. The picture runs on the 84.4 s build timeline and
    # assembly stretches it by K_RETIME, so a caption has to sit at (its VO second / K) to land on
    # the word; these were still on the old English cut's clock.
    # Owner 2026-12-06: "when the narrator says white pagoda, at that time only... not before or
    # after that. It kills all the surprise element." In v6 this card opened at 20.90, the START of
    # the line, so the name was on screen for four seconds before it was spoken. Measured off
    # audio/odia_vo_91s.wav: line 8 breaks into two Odia phrases with pauses at 24.74-25.02 and
    # 25.64-25.88, so the English words run VO 25.88-26.71 - picture 23.88-24.64 after /K.
    (23.88, 24.98, '“*White Pagoda*”', 'top', 82),   # VO 22.65-26.66, the sailors' line. Bigger, as the owner asked.
    # Owner 2026-12-16, measured off audio/odia_vo_91s.wav with a 300-900 Hz vowel-nuclei detector.
    # Line 16 is 'କାଠ ଚୁଲିରେ ହାଣ୍ଡି ଉପରେ ହାଣ୍ଡି ଥାକ ଥାକ, ଆଉ ସବା ଉପରଟା ସବୁଠୁ ଆଗ ସିଝେ' (VO 49.45-54.67).
    # Its payoff phrase 'ସବୁଠୁ ଆଗ ସିଝେ' runs VO 53.54-54.67, and the card used to END at VO 52.98 -
    # half a second BEFORE the words it carries. It now holds to the end of the line.
    (46.0, 50.56, 'ନିଆଁ ତଳେ, ସିଝେ *ଉପର ହାଣ୍ଡି*', 'top', 60),
    # Owner 2026-12-16: "why 18 ଥର ଆକ୍ରମଣ text is so before when it has been narrated... And when
    # exactly it is told, the text is vanished." He is exactly right. Line 17 is 'ହେଲେ ମନ୍ଦିରର
    # ଧନସମ୍ପଦ ଲୁଟିବାକୁ ଅଠର ଥର ଆକ୍ରମଣ ହେଲା' (VO 55.09-59.29). Counting syllables against the 23
    # detected vowel nuclei puts 'ମନ୍ଦିରର ଧନସମ୍ପଦ ଲୁଟିବାକୁ' at VO 55.83-57.56 and 'ଅଠର ଥର ଆକ୍ରମଣ'
    # at VO 57.94-59.29. The card ran picture 49.4-53.2 = VO 53.54-57.66: it opened 4.1 s before
    # the words and closed 0.3 s before 'ଅଠର' was even reached. Now it fades up at VO 57.80 so it
    # is fully on by the word, and holds 0.9 s past the sentence into the start of line 18.
    (53.33, 55.54, '*୧୮* ଥର ଆକ୍ରମଣ', 'top', 60),
    (67.90, 69.20, '*ରଥଯାତ୍ରା*', 'top', 60),   # VO 73.64-74.95; was 69.4-70.9, i.e. 1.9 s LATE
    (75.4, 79.6, 'ପ୍ରତିଦିନ *ବାନା* ବଦଳ', 'top', 60),
    # SPELLING. This card read 'ଜଯ' - ଜ + U+0B2F (YA), which is "Ja", not "Jay". The owner's own
    # script and subs_v2/s24 both use ଜୟ - ଜ + U+0B5F (YYA). The film's climax card has been
    # misspelling the sacred phrase. Also retimed: line 24 'ଜୟ ଜଗନ୍ନାଥ' is VO 87.39-88.50, and the
    # card opened 0.46 s before it.
    (80.62, 81.75, '*ଜୟ ଜଗନ୍ନାଥ*', 'top', 60),
]
SUBS = [  # concise English subtitles, one per voice line (start, end)
    (0.15, 5.5, 'Imagine building the Lord a house of stone in Puri'), (5.55, 7.5, 'one that can be seen from the sea.'),
    (7.62, 10.0, 'So set stone upon stone.'), (10.17, 12.85, 'The higher it rises, the slimmer it must get'), (12.95, 14.1, 'or it will fall.'),
    (14.3, 17.0, 'This is the 214-foot *Rekha Deula.*'), (17.26, 21.6, 'So tall that sailors called it the “*White Pagoda*”.'),
    (21.85, 25.3, 'But the sanctum is small. Where will devotees stand?'), (25.43, 29.8, 'So build a hall of tiered roofs in front: the *Jagamohana.*'),
    (30.04, 32.7, 'Dance and offerings need room too,'), (32.84, 37.5, 'so two more halls in line: *Natamandapa* and *Bhogamandapa.*'),
    (37.69, 40.6, 'How do you cook for thousands of devotees?'), (40.71, 42.55, 'Build the kitchen, the *Rosaghara.*'),
    (42.66, 45.8, 'Clay pots stacked on wood-fired stoves.'), (45.91, 49.0, 'Fire only at the bottom, yet the *top pot* cooks too.'),
    (49.24, 53.1, 'Such wealth drew *eighteen* invasions.'), (53.32, 56.45, 'So, two stone walls around it:'),
    (56.57, 59.7, '*Kurma Bedha* inside, *Meghanada Pacheri* outside.'), (59.9, 62.65, 'But not everyone may enter the walls.'),
    (62.77, 65.45, 'So once a year, the Lord himself comes out.'), (65.58, 69.2, 'Three new chariots, pulled by devotees down the Bada Danda.'),
    (69.4, 70.9, 'This is the *Rath Yatra.*'), (71.08, 72.55, 'In front, the *twenty-two steps.*'), (72.69, 74.85, 'On the spire, the *Nilachakra* of eight metals.'),
    (74.98, 80.05, 'And a sevayat climbs it every day, just to change the *flag.*'), (80.25, 81.45, '*Jay Jagannath.*'), (81.58, 84.4, 'You have built Puri’s *Srimandir.*'),
]
Y = {'top': 352, 'bottom': 1388}
CLEAN = len(sys.argv) > 5 and sys.argv[5] == 'clean'
import numpy as np, math
# premium labels: the named part is traced in a glowing gold line (from the render's object-index mask) and a name tag hangs above it
LABELS = [  # start, end, mask indices, Odia name, English, extras
    # Retimed 2026-12-05 to the Odia voice: the three marked below came and went BEFORE the line
    # that names them (Rekha Deula overlapped it by nothing at all). Picture second = VO second /
    # K_RETIME, because assembly stretches the picture to meet the 91.44 s recording.
    (18.04, 20.51, (1,), 'ରେଖା ଦେଉଳ', 'REKHA DEULA', 'height'),   # VO 19.55-22.23 "this is the Rekha Deula, two hundred and fourteen feet"
    # Re-measured 2026-12-16: 'ଏଇଟା' is at picture 30.92 and the word 'ଜଗମୋହନ' itself at
    # 31.62-32.20, so the card opened on the pronoun and was gone a tenth after the name.
    (31.50, 32.60, (2,), 'ଜଗମୋହନ', 'JAGAMOHANA', ''),   # ଜଗମୋହନ: VO 34.27-34.95
    # Owner 2026-12-09: both names arrived two to four seconds after the voice said them. The line
    # 'ସେଇ ଧାଡ଼ିରେ ଆଉ ଦୁଇଟି ଯୋଡ଼ନ୍ତୁ: ନାଟମଣ୍ଡପ ଆଉ ଭୋଗମଣ୍ଡପ' is VO 35.35-37.56, i.e. picture
    # 32.62-34.65, and the two names fall in its last third. They are now named as they are spoken.
    # Owner 2026-12-10: both halls are named in ONE line, so both names are on screen together
    # from 34.55 to 35.40 - and clamped onto their own neighbouring structures they ran into
    # each other. The Natamandapa's name goes ABOVE its spire, the Bhogamandapa's stays on its
    # face, so the two read as separate words on separate buildings.
    # Owner 2026-12-16: "when it is said ସେଇ ଧାଡ଼ିରେ ଆଉ ଦୁଇଟି ଯୋଡ଼ନ୍ତୁ ନାଟମଣ୍ଡପ ଆଉ ଭୋଗମଣ୍ଡପ, at
    # that time these two structures should have been built and shown them along with the names."
    # The 2026-12-09 note above read the span table wrong: VO 35.35-37.56 is line 12 (ନୃତ୍ୟ ଓ ଭୋଗ
    # ପାଇଁ ଜାଗା ନାହିଁ), NOT the line that names the halls. Line 13 is VO 37.95-42.35 = picture
    # 35.01-39.07, and its four measured phrase runs are 37.95-38.86 (ତେଣୁ ସେଇ ଧାଡ଼ିରେ),
    # 38.98-39.76 (ଆଉ ଦୁଇଟି ଯୋଡ଼ନ୍ତୁ), 40.26-41.12 (ନାଟମଣ୍ଡପ) and 41.36-42.15 (ଆଉ ଭୋଗମଣ୍ଡପ).
    # So the names belong at picture 37.14 and 38.16 - the cards were 3.3 s early, which is why
    # both were gone before the voice reached either word. build.py now raises the two halls on
    # this line as well, so each tops out as its own name is spoken.
    (37.05, 38.60, (3,), 'ନାଟମଣ୍ଡପ', 'NATAMANDAPA', 'above'),  # ନାଟମଣ୍ଡପ: VO 40.26-41.12
    (38.10, 39.65, (4,), 'ଭୋଗମଣ୍ଡପ', 'BHOGAMANDAPA', ''),     # ଭୋଗମଣ୍ଡପ: VO 41.36-42.15
    (42.48, 45.25, (5,), 'ରୋଷଘର', 'ROSAGHARA', ''),   # VO 46.04-49.05 "build the Rosaghara"; ends as the camera reaches the door
    # Line 18 'ତେଣୁ ଦୁଇଟି ପାଚେରୀରେ ଘେରନ୍ତୁ: ଭିତରେ କୂର୍ମ ବେଢ଼ା, ବାହାରେ ମେଘନାଦ ପାଚେରୀ' is VO
    # 59.75-64.98. Measured: 'ଭିତରେ କୂର୍ମ ବେଢ଼ା' VO 61.96-63.11, 'ବାହାରେ ମେଘନାଦ ପାଚେରୀ' VO
    # 63.38-64.91. Both cards used to open more than a second before their names.
    # Owner 2026-12-16: "the writing should be on the outer wall, not the interior wall, because
    # the interior wall is Kurmaveda, right? ... keep the writings that you have done just a bit
    # side or this way. But it should not overlap with the subtitle and all."
    # Measured on f1428 (picture 59.50): the id-6 mask spans y 773-1697 because it is a RING -
    # the far wall near the horizon and the near wall at the bottom of frame are one object - so
    # the standard placement, y = top + .32*(bot-top), landed the name at y 1069, which is the
    # middle of the id-7 Kurma Bedha band (y 854-1199). The name was literally written on the
    # inner wall. The 'onwall' extra below places it from the mask itself instead.
    (57.17, 58.40, (7,), 'କୂର୍ମବେଢ଼ା', 'KURMA BEDHA · INNER WALL', ''),
    (58.85, 59.95, (6,), 'ମେଘନାଦ ପାଚେରି', 'MEGHANADA PACHERI · OUTER WALL', 'onwall'),
    # 'ସିଂହଦ୍ୱାର' is VO 75.37-76.47 and 'ଆଉ ବାଇଶି ପାହାଚ ଯୋଡ଼ନ୍ତୁ' VO 76.64-77.95, so the steps are
    # named at picture 70.95-71.59; the card opened at 69.51, during the lion gate.
    (69.60, 70.70, (12,), 'ସିଂହଦ୍ୱାର', 'SINGHADWARA · LION GATE', ''),   # ସିଂହଦ୍ୱାର: VO 75.37-76.47
    (70.85, 72.10, (10,), 'ବାଇଶି ପାହାଚ', 'BAISI PAHACHA · 22 STEPS', ''),   # ଆଉ ବାଇଶି ପାହାଚ ଯୋଡ଼ନ୍ତୁ: VO 76.64-77.95
    (63.27, 67.54, (9,), 'ନନ୍ଦିଘୋଷ', 'NANDIGHOSA', ''),
    # Owner 2026-12-09: "the neelachakra is the golden one Not the flag - write the name card just
    # below the flag and above the golden circle". Mask 8 used to bundle the flags in with the
    # wheel, so the anchor found the FLAG's top edge and the name landed across the cloth. Mask 8
    # is the wheel and its staff alone now, and 'above' lifts the card clear of the rim into the
    # gap between the flag and the chakra.
    # Owner 2026-12-16: "when ଚୂଡ଼ାରେ comes, you should have come to the ଚୂଡ଼ା itself instead of
    # below. So there is a delay, not so much properly synced." The card opened at 72.0 while the
    # wheel itself did not reach the frame until 73.17, so for a second it named empty sky and it
    # also ran on top of the Baisi Pahacha card. Measured: 'ନୀଳଚକ୍ର' is picture 73.65, 'ବସାନ୍ତୁ'
    # 74.23; build.py now sets the wheel at 73.45 and the camera is on the chuda from 72.30.
    (73.55, 75.25, (8,), 'ନୀଳଚକ୍ର', 'NILACHAKRA · ASHTADHATU', 'above'),
]
HALO = (79.6, 81.9, (8, 11))   # a short, soft glow as the new flag rises   # the flag and the wheel glow in the evening light
GOLD = (240, 198, 104)
def cgr(sz): return ImageFont.truetype(os.path.join(FD, 'CormorantGaramond.ttf'), sz)
_mcache = {}
def mask(fi, ids):
    k = (fi, ids)
    if k in _mcache: return _mcache[k]
    p = os.path.join(IN, 'idx', f'f_{fi:05d}.png')
    if not os.path.exists(p): _mcache[k] = None; return None
    a = np.asarray(Image.open(p)); m = np.isin(a, ids)
    _mcache[k] = m; return m
def anchor(fi, ids):
    """the top-centre of the part, smoothed over ±4 frames so the tag glides"""
    pts = []; mw = [None]
    for g in range(fi - 4, fi + 5):
        m = mask(g, ids)
        if m is None or m.sum() < 30: continue
        mw[0] = m.shape[1]
        ys, xs = np.nonzero(m); top = np.percentile(ys, 1.5); band = xs[ys <= top + (ys.max() - top) * .08]
        pts.append((float(np.median(band)), float(top), float(np.percentile(ys, 99.5)), float(np.percentile(xs, 99)),
                    float(np.median(xs)), float(np.percentile(xs, 1))))
    if not pts: return None
    # Scale the index pass into the 1080-wide finish canvas. This was a hard-coded 1.5 from the 720p
    # era; build.py now renders 1080x1920 natively, so 1.5 put x past the right edge and the anchor
    # point half a frame BELOW the structure - the arrow into the water, the 214 ft over the beach.
    sc = 1080.0 / float(mw[0] or 1080)
    return tuple(float(np.mean([p[i] for p in pts])) * sc for i in range(6))

# ———— placing a name ON a wall ring instead of inside its bounding box ————
# Owner 2026-12-16, on the Meghanada Pacheri: "the writing should be on the outer wall, not the
# interior wall". anchor() returns percentiles of the mask's pixel cloud, which is the right thing
# for a tower - a compact blob - and the wrong thing for a 203 x 196 m rectangle of wall seen from
# the air, where the far run sits near the horizon and the near run fills the bottom of the frame
# and the percentiles put the name in the empty courtyard between them. This walks UP the frame
# from just above the subtitle and takes the lowest (= nearest) horizontal run of the part's own
# mask that is wide enough to carry the word, so the name is written on stone that belongs to it.
SUB_TOP = 1270          # the two-line subtitle's glyph tops sit at ~1340; the rule under a name is y+28
def wall_spot(fi, ids, w, gh, ylo=420, yhi=SUB_TOP):
    """(x, y) on the nearest run of this part's own mask, averaged over +-4 frames like anchor()"""
    def _run(b):
        best = run = 0; bs = st = 0
        for i, v in enumerate(b):
            if v:
                if run == 0: st = i
                run += 1
                if run > best: best, bs = run, st
            else: run = 0
        return bs, best
    need = int(w * .62); floor = 110; out = []
    for g in range(fi - 4, fi + 5):
        m = mask(g, ids)
        if m is None or m.sum() < 30: continue
        if m.shape[1] != 1080:
            m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((1080, 1920), Image.NEAREST)) > 127
        hi = int(gh * .78); lo = int(gh * .10); alt = None
        for y in range(yhi, ylo, -10):
            band = m[max(0, y - hi):y + lo, :]
            if band.shape[0] < 4: continue
            st, ln = _run(band.mean(0) > .70)
            if ln >= need: out.append((st + ln / 2.0, float(y))); break
            # Nothing wide enough yet. Keep only the LOWEST row that holds a real band of wall,
            # never the widest: taking the widest walked the name back up the frame and onto the
            # neighbouring ring at the two ends of the card, which is the bug being fixed.
            if alt is None and ln >= floor: alt = (st + ln / 2.0, float(y))
        else:
            if alt: out.append(alt)
    if not out: return None
    return (float(np.mean([p[0] for p in out])), float(np.mean([p[1] for p in out])))
def outline(im, m, a, fill=.05, width=3, glow=9, col=GOLD):
    M_ = Image.fromarray((m * 255).astype(np.uint8)).resize(im.size, Image.BILINEAR)
    edge = Image.fromarray(np.clip(np.asarray(M_.filter(ImageFilter.MaxFilter(2 * width + 1)), np.int16) - np.asarray(M_, np.int16), 0, 255).astype(np.uint8))
    g = edge.filter(ImageFilter.GaussianBlur(glow)); g = Image.fromarray(np.clip(np.asarray(g, np.float32) * 2.2, 0, 255).astype(np.uint8))
    for lay, k in ((g, .85 * a), (edge, a), (M_, fill * a)):
        col_ = Image.new('RGBA', im.size, (*col, 0)); col_.putalpha(lay.point(lambda v, k=k: int(v * k))); im.alpha_composite(col_)
_placed = []
def _rule(im, xc, y, w, a, peak=200, thick=1):
    """a hairline that fades to nothing at both ends. A flat line from edge to edge reads as a box;
    a tapered rule reads as an engraved plate, which is what the owner means by premium."""
    if w < 8: return
    w = int(w); lay = Image.new('L', (w, 1), 0); px = lay.load()
    for i in range(w):
        u = abs(i - (w - 1) / 2) / ((w - 1) / 2 or 1)          # 0 at the centre, 1 at the ends
        px[i, 0] = int(peak * a * max(0.0, 1.0 - u ** 1.8))
    lay = lay.resize((w, max(1, thick)), Image.NEAREST)
    bar = Image.new('RGBA', (w, max(1, thick)), (*GOLD, 255)); bar.putalpha(lay)
    im.alpha_composite(bar, (int(xc - w / 2), int(y)))

def _tracked(d, xc, base, text, font, fill, track=5.0, space=9.0):
    """Latin drawn letter by letter with real tracking. ' '.join(text) - what this used to do - puts
    a full word space between every glyph AND triples the gap between words, which is exactly the
    look of a slide deck. Odia is never drawn this way: per-character drawing shatters its
    conjuncts and matras into dotted circles, so the Odia name stays one RAQM-shaped run."""
    adv = [d.textlength(c, font=font) for c in text]
    tot = sum(adv) + sum((space if c == ' ' else track) for c in text[:-1])
    cx = xc - tot / 2
    for i, c in enumerate(text):
        if c != ' ': d.text((cx, base), c, font=font, fill=fill, anchor='ls')
        cx += adv[i] + (space if c == ' ' else track)

# NOTE 2026-12-16: tag() is NOT called anywhere - name_label() below is the live renderer, and
# has been since the owner's 2026-12-05 note that the plate and the arrowhead 'is looking
# pathetic' and the name reads better placed on the thing it names. Kept verbatim as the
# record of that design; the premium pass went into name_label(), which is what he sees.
def tag(im, x, y_top, odia, eng, a, rise):
    """a premium name tag: a dark glass plate with a fine gold rule, the Odia name in gold foil, the English in spaced capitals,
    a leader line down to a gold diamond on the part. Tags never overlap (a later one moves down)."""
    f1 = od(56, 700); f2 = cgr(23); e = ' '.join(eng)
    d0 = ImageDraw.Draw(im); w1 = d0.textlength(odia, font=f1); w2 = d0.textlength(e, font=f2); W_ = max(w1, w2) + 64; H_ = 118
    x = int(min(1080 - W_ / 2 - 24, max(W_ / 2 + 24, x))); ty = int(min(1330, max(300, y_top - 190))) - int(rise * 14)
    for (px, py, pw) in _placed:
        if abs(px - x) < (pw + W_) / 2 + 10 and abs(py - ty) < H_ + 56: ty = py + H_ + 56
    _placed.append((x, ty, W_))
    A = int(255 * a); x0, x1, y0, y1 = x - W_ / 2, x + W_ / 2, ty, ty + H_
    plate = Image.new('RGBA', im.size, (0, 0, 0, 0)); dp = ImageDraw.Draw(plate)
    dp.rounded_rectangle((x0, y0, x1, y1), 22, fill=(14, 10, 7, int(150 * a)))
    blur = plate.filter(ImageFilter.GaussianBlur(14)); im.alpha_composite(blur); im.alpha_composite(plate)
    dl = ImageDraw.Draw(im)
    dl.rounded_rectangle((x0, y0, x1, y1), 22, outline=(*GOLD, int(210 * a)), width=2)
    dl.rounded_rectangle((x0 + 6, y0 + 6, x1 - 6, y1 - 6), 17, outline=(*GOLD, int(70 * a)), width=1)
    # gold foil Odia
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text((x, y0 + 64), odia, font=f1, fill=A, anchor='ms')
    grad = Image.new('RGBA', im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(grad)
    for yy in range(int(y0 + 10), int(y0 + 76)):
        u = (yy - y0 - 14) / 56; c = (252, 236, 186) if u < .4 else ((232, 186, 98) if u < .7 else (184, 130, 48)); gd.line((x0, yy, x1, yy), fill=(*c, 255))
    gold = Image.new('RGBA', im.size, (0, 0, 0, 0)); gold.paste(grad, (0, 0), m); im.alpha_composite(gold)
    dl.text((x, y0 + 100), e, font=f2, fill=(246, 238, 224, A), anchor='ms')
    for sx in (-1, 1):
        xa = x + sx * (w2 / 2 + 12); dl.line((xa, y0 + 92, xa + sx * 22, y0 + 92), fill=(*GOLD, int(200 * a)), width=1)
    ay = int(y_top)
    if ay > y1 + 14:
        yb = y1 + (ay - y1 - 8) * a
        # an arrow, not a diamond: the owner asked for the named parts to be marked with an arrow,
        # and a small rotated square at the end of a hairline does not read as one at phone size.
        hw, hl = 13, 26
        tip = [(x, yb + 7), (x - hw, yb - hl + 7), (x + hw, yb - hl + 7)]
        sh_ = Image.new('RGBA', im.size, (0, 0, 0, 0)); dsh = ImageDraw.Draw(sh_)
        dsh.line((x, y1, x, yb - hl + 3), fill=(8, 6, 4, int(190 * a)), width=6)
        dsh.polygon(tip, fill=(8, 6, 4, int(190 * a)))
        im.alpha_composite(sh_.filter(ImageFilter.GaussianBlur(5)))      # so it reads on bright sky
        dl.line((x, y1, x, yb - hl + 3), fill=(*GOLD, int(240 * a)), width=3)
        dl.polygon(tip, fill=(*GOLD, A))

WHITE = (255, 246, 226)

# ———————— Odia subtitles ————————
# The English SUBS belonged to the old 84.4 s English cut. The film's voice is a 91.44 s Odia
# recording, and assembly stretches the picture by K to meet it — so each Odia line is burnt at
# its VO time divided by K, and lands on the word once the stretch is applied.
K_RETIME = 1.083886
GATE_8 = 25.88 / K_RETIME       # 23.88: the picture second the word "White" is spoken
OD_FADE = 0.26
OD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'subs_v2')
_odc = {}


def _od_spans():
    import re
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spans.txt')
    sp = [(float(a), float(b)) for a, b in
          re.findall(r"between\(t,([\d.]+),([\d.]+)\)", open(src).read())]
    return [(i, a / K_RETIME, b / K_RETIME) for i, (a, b) in enumerate(sp, 1)]


OD_SPANS = [] if CLEAN else _od_spans()


def odia_sub(im, i, a):
    ov = _odc.get(i)
    if ov is None:
        ov = Image.open(os.path.join(OD_DIR, 's%02d.png' % i)).convert('RGBA')
        if len(_odc) > 3:
            _odc.pop(next(iter(_odc)))
        _odc[i] = ov
    if a >= .999:
        im.alpha_composite(ov)
        return
    al = ov.getchannel('A').point(lambda v, a=a: int(v * a))
    t = ov.copy(); t.putalpha(al)
    im.alpha_composite(t)

# ———————— bottom line: a concise ENGLISH gloss of each Odia voice line ————————
# Owner, 2026-12-05: the picture carries the Odia NAME of each structure next to the structure
# itself; the bottom line says, in English, what the voice is saying, so a viewer with no Odia
# follows the whole film. One gold accent word a line. Indices match subs_v2/sNN.png and spans.txt.
ENG = {
 1:  "Build the Lord a house on *Puri’s shore* —",
 2:  "the first *cyclone* takes it all away.",
 3:  "So raise it on a high *stone platform*.",
 4:  "But a low shrine is *invisible* from the sea.",
 5:  "So send the tower *upward*.",
 6:  "Every course steps *inward*, pinned with iron.",
 7:  "This is the *Rekha Deula* — two hundred and fourteen feet.",
 8:  "Sailors steered by it, and knew their way.",
 # Owner 2026-12-06: the English name is the surprise, so it is a line of its own that appears only
 # on the spoken words. Measured off audio/odia_vo_91s.wav: "White Pagoda" runs VO 25.88-26.71,
 # i.e. picture 23.88-24.64. GATE_8 swaps the gloss at that second; the gold card above does the same.
 108: "They called it the *White Pagoda*.",
 9:  "But crowds gathered at the *small door*.",
 10: "So add a hall of *tiered roofs* in front.",
 11: "This is the *Jagamohana*.",
 12: "But dance and offering have *no room*.",
 13: "So two more halls in line: *Natamandapa* and *Bhogamandapa*.",
 14: "How do you feed *lakhs* of devotees?",
 15: "Build the *Rosaghara* — two hundred and forty hearths.",
 16: "Pots stacked on one wood fire, and the *top pot* cooks first.",
 17: "Such wealth drew *eighteen invasions*.",
 18: "So ring it twice: *Kurma Bedha* within, *Meghanada Pacheri* without.",
 19: "But now *not everyone* may reach him.",
 20: "So once a year he comes out on *new chariots*.",
 21: "This is the *Rath Yatra*.",
 22: "Add the lion gate and the *twenty-two steps*, and crown the spire with the *Nilachakra*.",
 23: "And a sevayat climbs it barefoot each day to change the *flag*.",
 24: "*Jay Jagannath.*",
 25: "You have built Puri’s *Srimandir*.",
}

_lpos = {}
# Label positions are precomputed once (scripts/labelpos.json) and shipped with the scene.
# Without this, label_pos scans a label's whole time span, so a distributed render had to keep
# every span inside one worker — which forced 98-frame chunks and set the wall-clock floor.
import json as _json
_LPFILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'labelpos.json')
_LPFIX = {}
if os.path.exists(_LPFILE):
    try:
        _LPFIX = {k: tuple(v) for k, v in _json.load(open(_LPFILE)).items()}
    except Exception as _e:
        print('labelpos.json unreadable:', _e)


def label_pos(L):
    """one still place per label, chosen once: the clean sky or ground band where the text covers least of the part (and of other labels)"""
    t0_, t1_, ids, odn, eng = L[:5]
    if L in _lpos: return _lpos[L]
    key = f'{t0_}|{t1_}|{eng}'
    if key in _LPFIX:
        b = _LPFIX[key]
        _lpos[L] = (tuple(b), t0_, t1_); return _lpos[L]
    # A worker holds only its own chunk of frames, so scanning the span here picks a DIFFERENT
    # band in every chunk and the label jumps at the seams - which is why the boxes above are
    # precomputed. A label with no precomputed box is placed from the part's own per-frame anchor
    # instead (see name_label): identical in every worker, and it puts the name right beside the
    # structure with a short arrow, which is what the owner asked for anyway.
    # Set LABELPOS_SCAN=1 on a machine holding every frame to regenerate labelpos.json.
    if not os.environ.get('LABELPOS_SCAN'):
        _lpos[L] = (None, t0_, t1_); return _lpos[L]
    f0, f1 = int(t0_ * FPS), int(t1_ * FPS); U = None; ax = []; mw = 1080
    for g in range(f0, f1 + 1, 3):
        m = mask(g, ids)
        if m is None: continue
        mw = m.shape[1]
        U = m if U is None else (U | m)
        if m.sum() > 30: ys, xs = np.nonzero(m); ax.append(np.median(xs))
    if U is None: _lpos[L] = None; return None
    U = np.asarray(Image.fromarray((U * 255).astype(np.uint8)).resize((1080, 1920)).filter(ImageFilter.MaxFilter(31))) > 0
    # index pass is at the render size; scale into the 1080-wide finish canvas (it was a fixed
    # 1.5 from the 720p era, which now throws every x off by half a frame)
    xc = float(np.median(ax)) * (1080.0 / mw) if ax else 540.
    d0 = ImageDraw.Draw(Image.new('L', (8, 8))); w = max(d0.textlength(odn, font=od(54, 700)), d0.textlength('  '.join(eng.split()), font=cgr(22)) * 1.25) + 40
    best = None
    for y in list(range(300, 620, 30)) + list(range(1170, 1300, 30)):
        for dx in (0, -160, 160, -300, 300):
            x = min(1080 - w / 2 - 40, max(w / 2 + 40, xc + dx)); box = (x - w / 2, y - 58, x + w / 2, y + 40)
            cov = U[int(box[1]):int(box[3]), int(box[0]):int(box[2])].mean()
            clash = any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) and not (t1_ < bt0 or t0_ > bt1) for (b, bt0, bt1) in (v for v in _lpos.values() if v) if b)
            sc = cov * 10 + clash * 50 + abs(dx) / 600 + (0 if y < 900 else 1.2)
            if best is None or sc < best[0]: best = (sc, x, y, box)
    _lpos[L] = ((best[3]), t0_, t1_); return _lpos[L]
def name_label(im, L, an, a, la, fi=None):
    """The Odia name in gold foil, sitting ON the structure itself. No plate, no leader, no
    arrowhead - the owner's note 2026-12-05: the arrow 'is looking pathetic', and the name reads
    better placed over the thing it names. The named part is glow-outlined separately, which is what
    actually points at it.

    Owner 2026-12-16: "the way you are portraying all the text, right? That is good only, but that
    should be more premium looking. Okay, this is looking like something an intern would write it
    like this. The Rekha Deolo 214 feet... the Rekha Deolo can be more premium. And this is for all
    the text that you are mentioning."

    He is right, and the reason is specific. The name was flat GOLD stamped three times with
    stroke_width 7, 4 and 3, plus a paler copy offset 1.6 px up as a "sheen", plus two gold blooms
    composited twice each. A letter carrying a 7 px dark keyline and a 4 px gold halo is not
    lettering, it is WordArt - the thick outline is the single strongest cheap-text signal there is,
    and it was doing the job that a soft bloom should do. What replaces it:
      - the gold is real foil now, a vertical gradient from pale cream at the top of the glyph
        through gold to a deep bronze at the foot, which is how struck metal reads;
      - legibility over white lime comes from one wide, very soft dark bloom BEHIND the letters,
        not from a keyline on them, so the stone stays visible through it;
      - the contact edge is a single 1.5 px dark stroke, enough to seat the foil, not enough to see;
      - the two flat 24 px stubs become tapered hairlines that fade out into the air, with a small
        gold lozenge centred under the name - the Bali Jatra setting, done properly.
    """
    if not an: return
    odn = L[3]
    f1 = od(60, 700)
    A = int(255 * a)
    probe = ImageDraw.Draw(Image.new('RGBA', (8, 8)))
    w1 = probe.textlength(odn, font=f1)
    # Owner 2026-12-10: "the Natamandapa should be on that Natamandapa temple itself. Even the
    # Bhogamandapa should be on the Bhogamandapa temple itself, not any other temple." The placement
    # only ever clamped x into the FRAME, so when a hall sat half off the right edge its name was
    # pushed back inward and came to rest over its neighbour - the Bhogamandapa's name sitting on
    # the Natamandapa. The word is now clamped into its OWN structure's horizontal extent first,
    # and centred on the structure's median column rather than the top band's, so a tapering spire
    # does not drag it off to one side.
    x = an[0]
    if len(an) > 5:
        xlo, xhi = an[5], an[3]
        if xhi - xlo > w1 + 30: x = min(xhi - w1 / 2 - 14, max(xlo + w1 / 2 + 14, an[4]))
        else:                   x = an[4]            # too narrow to hold the word: centre it anyway
    x = min(1080 - w1 / 2 - 40, max(w1 / 2 + 40, x))
    y = max(330, min(1430, an[1] + .32 * (an[2] - an[1])))   # upper third, clear of the height bracket's own text
    if 'above' in (L[5] or ''): y = max(330, an[1] - 30)     # sit the card just clear of the part's top edge
    if 'onwall' in (L[5] or '') and fi is not None:
        sp = wall_spot(fi, L[2], w1, f1.size)
        if sp: x, y = min(1080 - w1 / 2 - 40, max(w1 / 2 + 40, sp[0])), sp[1]

    # 1. the bloom: a wide, soft darkening of the stone behind the word. Drawn from the glyphs
    #    themselves so it follows the word's shape instead of putting a rectangle on the building.
    bl = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(bl).text((x, y), odn, font=f1, fill=(5, 3, 1, A), anchor='ms',
                            stroke_width=9, stroke_fill=(5, 3, 1, A))
    im.alpha_composite(bl.filter(ImageFilter.GaussianBlur(30)))   # the wide, shapeless one
    im.alpha_composite(bl.filter(ImageFilter.GaussianBlur(11)))   # one tighter pass to seat it

    # 2. the foil. A glyph mask, then a vertical gradient poured through it.
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).text((x, y), odn, font=f1, fill=A, anchor='ms')
    top = y - f1.size * 0.92
    grad = Image.new('RGBA', im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(grad)
    x0g, x1g = x - w1 / 2 - 20, x + w1 / 2 + 20
    for yy in range(int(top) - 6, int(y) + 20):
        u = (yy - top) / (f1.size * 1.0)
        c = (248, 226, 170) if u < .30 else ((236, 193, 101) if u < .62 else ((192, 137, 52) if u < .86 else (146, 97, 34)))
        gd.line((x0g, yy, x1g, yy), fill=(*c, 255))
    # the contact edge: one thin dark stroke under the foil, so it seats on pale lime
    edge = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(edge).text((x, y), odn, font=f1, fill=(0, 0, 0, 0), anchor='ms',
                              stroke_width=2, stroke_fill=(22, 14, 5, int(A * .85)))
    im.alpha_composite(edge.filter(ImageFilter.GaussianBlur(1.1)))
    foil = Image.new('RGBA', im.size, (0, 0, 0, 0)); foil.paste(grad, (0, 0), m); im.alpha_composite(foil)

    # 3. one tapered hairline under the word with a small lozenge at its centre. The two stubs that
    #    used to flank the name sat at mid-glyph height and read as stray dashes; a single rule the
    #    word stands on is the older, quieter and more expensive gesture.
    ly = int(y + 28); lz = 6; half = max(60, w1 / 2 + 26)
    _rule(im, x - half / 2 - lz - 7, ly, half, a, 215, 2)
    _rule(im, x + half / 2 + lz + 7, ly, half, a, 215, 2)
    dl = ImageDraw.Draw(im)
    dsh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(dsh).polygon([(x, ly - lz - 1), (x + lz + 1, ly), (x, ly + lz + 1), (x - lz - 1, ly)], fill=(6, 4, 2, int(170 * a)))
    im.alpha_composite(dsh.filter(ImageFilter.GaussianBlur(3)))
    dl.polygon([(x, ly - lz), (x + lz, ly), (x, ly + lz), (x - lz, ly)], fill=(*GOLD, int(215 * a)))

def _sub_words(txt):
    """[(word, is_gold, is_latin)] — gold runs survive the split so an accent can be mid-sentence"""
    out = []
    for p, g, lat in parts_of(txt):
        for w in p.split(' '):
            if not w: continue
            # a gold run ends before its full stop, so the trailing mark arrived as its own
            # token and the layout put a word space in front of it ("White Pagoda ."). Glue it on.
            if out and all(c in '.,;:!?…)]»' for c in w):
                pw, pg, plat = out[-1]; out[-1] = (pw + w, pg, plat)
            else:
                out.append((w, g, lat))
    return out


def _sub_font(g, lat, sz):
    if not lat: return od(int(sz * .88), 500)
    return cg(int(sz * 1.04), 600) if g else cgn(sz, 500)


def _sub_w(d0, word, f):
    return d0.textlength(word, font=f) + SUB_TRACK * max(0, len(word) - 1)


def _sub_lay(txt, sz, d0):
    """one line if it fits, else the BALANCED two-line split.

    Greedy wrapping left widows like "... in front: the / Jagamohana." — so instead every split
    point is scored and the most even one wins.
    """
    ws = [(w, g, lat, _sub_font(g, lat, sz)) for w, g, lat in _sub_words(txt)]
    ws = [(w, g, lat, f, _sub_w(d0, w, f)) for w, g, lat, f in ws]
    sp = d0.textlength(' ', font=cgn(sz, 500)) * 1.25

    def width(seg):
        return sum(it[4] for it in seg) + sp * max(0, len(seg) - 1)

    full = width(ws)
    if full <= SUB_W:
        return [(ws, full)], sp
    best = None
    for k in range(1, len(ws)):
        a_, b_ = ws[:k], ws[k:]
        wa, wb = width(a_), width(b_)
        if wa > SUB_W or wb > SUB_W:
            continue
        # even lines first; a one-word tail is penalised even when the widths are close
        sc = abs(wa - wb) + (260 if len(b_) == 1 else 0) + (160 if len(a_) == 1 else 0)
        if best is None or sc < best[0]:
            best = (sc, [(a_, wa), (b_, wb)])
    if best:
        return best[1], sp
    lines, cur, cw = [], [], 0.0
    for it in ws:
        add = it[4] + (sp if cur else 0)
        if cur and cw + add > SUB_W:
            lines.append((cur, cw)); cur, cw = [it], it[4]
        else:
            cur.append(it); cw += add
    if cur: lines.append((cur, cw))
    return lines, sp


def _sub_draw(dl, x, base, word, f, col, alpha):
    """per-character so the tracking is real letter-spacing, not word gaps"""
    for ch in word:
        dl.text((x, base), ch, font=f, fill=(*col, alpha), anchor='ls')
        x += dl.textlength(ch, font=f) + SUB_TRACK
    return x


SUB_TRACK = 1.7          # letter-spacing: the single thing that separates editorial from default
SUB_SZ = 46
SUB_W = 880
SUB_CREAM = (249, 243, 233)
SUB_GOLD = (240, 198, 114)       # #f0c672, the house accent

def subtitle(im, txt, a):
    """English line low in the frame: Cormorant roman, tracked, gold italic accent, no plate.

    Owner's note 2026-12-05 — the old setting (38 px, all italic, on a visible dark band) read as
    cheap. No band now: a wide soft shadow of the glyphs themselves carries them over any ground,
    and the ink flips dark on a bright sky.
    """
    d0 = ImageDraw.Draw(im)
    sz = SUB_SZ
    while sz > 30:
        lines, sp = _sub_lay(txt, sz, d0)
        if len(lines) <= 2: break
        sz -= 2
    lines = lines[:2]
    lead = int(sz * 1.30)
    base0 = 1462 - lead * (len(lines) - 1)        # safe zone: last baseline stays <= 1470

    top = base0 - int(sz * 1.15)
    box = (60, max(0, top), 1020, min(im.height, 1462 + int(sz * .35)))
    reg = im.crop(box).convert('L').resize((32, 8)); lum = sum(reg.getdata()) / (32 * 8) / 255
    ink = lum > .72
    col = (30, 23, 16) if ink else SUB_CREAM
    gld = (138, 92, 22) if ink else SUB_GOLD
    halo = (255, 252, 246) if ink else (6, 4, 2)

    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    dl, ds = ImageDraw.Draw(layer), ImageDraw.Draw(sh)
    A = int(255 * a)
    for li, (ws, cw) in enumerate(lines):
        base = base0 + li * lead
        x = 540 - cw / 2
        for word, g, lat, f, w in ws:
            c = gld if g else col
            _sub_draw(ds, x, base + 2, word, f, halo, int(190 * a))
            x = _sub_draw(dl, x, base, word, f, c, A)
            x += sp
    # two blurs: a wide one to lift the words off the ground, a tight one for the edge
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    im.alpha_composite(layer)


def height_line(im, an, a):
    """the measured height beside the tower: a fine gold rule with end ticks, '୨୧୪ ଫୁଟ' at its middle"""
    # anchor() returns SIX numbers (xc, top, bot, right, xmid, left); this unpacked four and
    # raised "too many values to unpack" on every frame carrying a 'height' annotation, so the
    # 214-foot rule beside the deula has never once been drawn. Take the four it wants.
    xc, top, bot, right = an[:4]; x = int(min(1020, right + 40)); top = int(max(270, top)); bot = int(min(1460, bot))
    if bot - top < 120: return
    # 2026-12-16: brought into the same system as name_label - a 1 px rule instead of 2 px, serif
    # end ticks instead of blunt crossbars, and the figure in the same struck foil rather than flat
    # gold under a 2 px keyline. The owner's note was that the NAME wanted to be premium and the
    # height readout was "somewhat okay"; two different treatments side by side is what made the
    # pair read as a draft.
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl, ds = ImageDraw.Draw(layer), ImageDraw.Draw(sh)
    yb = bot - (bot - top) * a
    dl.line((x, bot, x, yb), fill=(*GOLD, 225), width=1)
    for ty_, on in ((bot, True), (top, a > .97)):
        if not on: continue
        dl.line((x - 11, ty_, x + 11, ty_), fill=(*GOLD, 235), width=1)
        dl.line((x - 4, ty_ - 4, x - 4, ty_ + 4), fill=(*GOLD, 150), width=1)
        dl.line((x + 4, ty_ - 4, x + 4, ty_ + 4), fill=(*GOLD, 150), width=1)
    f = od(40, 600); ym = (top + bot) // 2
    if a > .5:
        al = int(255 * ss((a - .5) / .4)); txt = '୨୧୪ ଫୁଟ'
        tw = dl.textlength(txt, font=f); tx = x - 16
        ds.text((tx, ym + 2), txt, font=f, fill=(6, 4, 2, int(al * .92)), anchor='rm', stroke_width=7, stroke_fill=(6, 4, 2, int(al * .92)))
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text((tx, ym), txt, font=f, fill=al, anchor='rm')
        grad = Image.new('RGBA', im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(grad)
        for yy in range(ym - 30, ym + 24):
            u = (yy - (ym - 26)) / 44.
            c = (248, 226, 170) if u < .30 else ((236, 193, 101) if u < .62 else ((192, 137, 52) if u < .86 else (146, 97, 34)))
            gd.line((tx - tw - 8, yy, tx + 8, yy), fill=(*c, 255))
        foil = Image.new('RGBA', im.size, (0, 0, 0, 0)); foil.paste(grad, (0, 0), m); layer.alpha_composite(foil)
    sh = sh.filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(sh); im.alpha_composite(sh); im.alpha_composite(layer)
def halo(im, m, a):
    M_ = Image.fromarray((m * 255).astype(np.uint8)).resize(im.size, Image.BILINEAR).filter(ImageFilter.MaxFilter(5))
    for r, k in ((80, .12), (30, .06)):
        g = M_.filter(ImageFilter.GaussianBlur(r)); col = Image.new('RGBA', im.size, (255, 214, 140, 0)); col.putalpha(g.point(lambda v, k=k: int(min(255, v * 2.4) * k * a))); im.alpha_composite(col)

def ss(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def parts_of(s):
    """runs of (text, gold, latin): Odia letters go to the Odia font; punctuation and Latin to Cormorant (the Odia font has no · , “ ”)"""
    out = []
    for j, p in enumerate(s.split('*')):
        cur, lat = '', None
        for c in p:
            cl = lat if c == ' ' and lat is not None else not (0x0B00 <= ord(c) <= 0x0B7F)
            if lat is not None and cl != lat: out.append((cur, j % 2 == 1, lat)); cur = ''
            cur += c; lat = cl
        if cur: out.append((cur, j % 2 == 1, lat))
    return out
def draw_line(im, text, cx, base, a, sz=60):
    ps = parts_of(text); d0 = ImageDraw.Draw(im)
    while True:   # shrink to fit 920 px so nothing is ever cut at the frame edge
        fonts = [cg(int(sz * 1.15)) if lat else od(sz) for _, _, lat in ps]
        widths = [d0.textlength(p, font=f) for (p, _, _), f in zip(ps, fonts)]; W_ = sum(widths)
        if W_ <= 920 or sz <= 24: break
        sz -= 2
    x0 = cx - W_ / 2
    # what is behind the line decides the ink: bright → dark ink with a light halo; otherwise cream with a dark shadow
    box = (int(max(0, x0 - 20)), int(base - sz * 1.1), int(min(im.width, x0 + W_ + 20)), int(base + sz * .35))
    reg = im.crop(box).convert('L').resize((32, 8)); lum = sum(reg.getdata()) / (32 * 8) / 255
    ink = lum > .74
    col = (34, 26, 18) if ink else (248, 240, 227); gold = (150, 98, 20) if ink else (238, 190, 100); halo = (255, 251, 244) if ink else (8, 5, 3)
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl, ds = ImageDraw.Draw(layer), ImageDraw.Draw(sh)
    x = x0
    for (p, g, lat), f, w in zip(ps, fonts, widths):
        dl.text((x, base), p, font=f, fill=(*(gold if g else col), int(255 * a)), anchor='ls'); ds.text((x, base + 2), p, font=f, fill=(*halo, int(200 * a)), anchor='ls'); x += w
    sh = sh.filter(ImageFilter.GaussianBlur(9)); im.alpha_composite(sh); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(3))); im.alpha_composite(layer)
def end_title(im, t):
    a = ss((t - 81.65) / .6); a2 = ss((t - 82.0) / .7); a3 = ss((t - 82.4) / .7)
    if a <= 0: return
    layer = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); dl, ds = ImageDraw.Draw(layer), ImageDraw.Draw(sh)
    f1, f2, f3 = od(40, 500), od(124, 700), od(42, 600)
    dl.text((540, 400), 'ଆପଣ ତୋଳିଦେଲେ', font=f1, fill=(236, 214, 170, int(255 * a)), anchor='ms'); ds.text((540, 403), 'ଆପଣ ତୋଳିଦେଲେ', font=f1, fill=(8, 5, 3, int(200 * a)), anchor='ms')
    hw = int(150 * a); dl.rectangle((540 - 190 - hw, 390, 540 - 190, 391), fill=(227, 197, 138, int(220 * a))); dl.rectangle((540 + 190, 390, 540 + 190 + hw, 391), fill=(227, 197, 138, int(220 * a)))
    # the name in gold foil: a vertical gradient through the letters
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).text((540, 560), 'ଶ୍ରୀମନ୍ଦିର', font=f2, fill=int(255 * a2), anchor='ms')
    grad = Image.new('RGBA', im.size); gd = ImageDraw.Draw(grad)
    for y in range(420, 600):
        u = (y - 430) / 150; c = (248, 231, 178) if u < .35 else ((220, 174, 88) if u < .62 else (168, 119, 42)); gd.line((0, y, 1080, y), fill=(*c, 255))
    ds.text((540, 566), 'ଶ୍ରୀମନ୍ଦିର', font=f2, fill=(8, 5, 3, int(210 * a2)), anchor='ms')
    gold = Image.new('RGBA', im.size, (0, 0, 0, 0)); gold.paste(grad, (0, 0), m)
    rw = int(200 * a3); dl.rectangle((540 - 22 - rw, 612, 540 - 22, 613), fill=(227, 197, 138, int(230 * a3))); dl.rectangle((540 + 22, 612, 540 + 22 + rw, 613), fill=(227, 197, 138, int(230 * a3)))
    dl.regular_polygon((540, 613, 8), 4, fill=(227, 197, 138, int(240 * a3)))
    dl.text((540, 680), 'ପୁରୀ', font=f3, fill=(243, 233, 216, int(255 * a3)), anchor='ms'); ds.text((540, 683), 'ପୁରୀ', font=f3, fill=(8, 5, 3, int(200 * a3)), anchor='ms')
    sh = sh.filter(ImageFilter.GaussianBlur(10)); im.alpha_composite(sh); im.alpha_composite(gold); im.alpha_composite(layer)
# ———————— the cyclone, drawn over the frame (picture 3.5 – 7.25 s) ————————
# The 3D plate only dims the sun. Everything that makes it read as ବାତ୍ୟା — the blue-grey overcast
# grade, the rain, the lightning and the spray that carries us off the beach — is done here, in 2D.
# It costs a few milliseconds a frame instead of a volume shader, and it is deterministic: every
# streak is seeded from the frame number, so two workers meeting at a chunk seam draw the same rain.
import random as _rnd
# Owner 2026-12-08: the cyclone was still hammering down over the platform and the stacking.
# Line 2 ends at picture 5.51, so the rain has to be gone by then - it was running to 7.25, which
# is most of the way through line 3, and it is what made the most important shot in the film dark,
# grey and unreadable.
RAIN_T0, RAIN_T1 = 3.50, 5.55
# Two spray veils now, not one. The first is the inland carry out of the drowned shore and onto the
# stone platform; in v6 it sat at 6.40-6.78, which buried the whole bada stacking behind white. It
# now lives in the GAP between line 2 and line 3. The second carries the lens the 4.1 km back from
# the sailors' boita to the small door, in the gap between line 8 and line 9.
# Owner 2026-12-16: "what the fuck is the transition to the next scene? The transition is really
# pathetic. It should be feel like one shot." At picture 5.83 the frame was white corner to corner,
# which is a dissolve to white - a cut with extra steps. The first veil now holds only over the
# fastest half second and is drawn as weather rather than as a wash (see storm() below); the
# second, off the pagoda sighting, is unchanged in shape but gets the same treatment.
# (start, end, rise, fall) in PICTURE seconds. Owner 2026-12-17 asked twice about the same
# transition -- "when it is said NABIKA MANE EHAKU CHIHNILE WHITE PAGODA the transition that is
# there, is it correct?" and "at 26th second exactly, the transition, is it good? I'm not sure."
# Measured on the delivered v12 file, mean abs frame-to-frame difference over the carry: the local
# baseline is 4.6, and frames 592 and 593 jump 17.93 and 14.19 while this curtain is still at 0.00
# and 0.07. The camera key hands over at picture 24.64 (frame 591) but the veil did not start until
# 24.68 and was not half-opaque until 24.78, so the first two frames of a 4 km jump played in the
# clear. The curtain now leads the cut by a tenth of a second and rises a little more slowly, so it
# is already 28% at frame 592 and 63% at 593. The far side is untouched: it still clears at 25.20
# over .15, which measured as a clean reveal (22.6 then 17.6, both inside the veil).
WIPES = ((5.60, 6.16, .17, .15), (24.58, 25.20, .22, .15))

# ———————— the navigator's compass, only while we are aboard the boita ————————
# Owner 2026-12-07: "keep it as it is, and you can add a small compass at the right side."
# It is an instrument, not an assertion: it says where the lens is pointing and nothing else. The
# boita lies at (-50, -4150) and the temple at the origin, a bearing of 0.7 degrees - due north -
# so the needle points N truthfully. No distance, no horizon geometry, no claim about what can or
# cannot be seen; the shot itself carries that. Right edge, inside the safe zone (top 250 px and
# bottom 450 px stay clear), small enough to read as a margin mark rather than a HUD.
# Owner 2026-12-08: "when it says 'bata chinhile' there compass would show... But in the earlier
# shot why compass shows???" - he is right and I had it backwards. Line 4 is the sailors NOT being
# able to see it; a compass there says nothing. The way-finding is in line 8: "ନାବିକମାନେ ଏହାକୁ ଦେଖି
# ବାଟ ଚିହ୍ନିଲେ" runs VO 22.64-24.74 and "ବାଟ ଚିହ୍ନିଲେ" is its last two words, VO ~23.6-24.74,
# i.e. picture 21.77-22.82. The compass lives there and nowhere else.
# Owner 2026-12-08: "even the compass as well. Where is it? I don't even find it." Fair - it was
# 104 px wide, at 214/255 alpha, fading in over 0.40 s across a span only 1.15 s long, so at the
# frame he looked at it was sitting at 15% opacity. It is now 196 px across, opaque, snaps in over
# 0.14 s, and runs the whole way-finding phrase (VO 22.64-26.71 -> picture 20.89-24.64).
# Owner 2026-12-10: "the small right side below small compass would be there, so that they are
# able to find the thing" - the compass was correct but it DIED at 23.10, and the pagoda reveal
# runs 23.10-25.10, so the one frame he was looking at had no compass in it. It now holds all
# the way through the sighting and goes out with the whip to the door.
COMPASS_SPANS = ((21.00, 25.00),)


def compass(im, a, bearing=0.7):
    # Owner 2026-12-10: "the compass is a small thing at the right bottom corner or somewhere at
    # the top right. Just need to notify that they are searching for direction, not like it's a
    # major part of the scene." It was 196 px across in the middle of the right edge - a HUD.
    # It is now 92 px, tucked into the top-right corner. Not bottom-right: the bottom 450 px is
    # the caption's safe zone and it would land on the subtitle. Every dimension below is derived
    # from R, so the rose, the needle, the ticks and the N shrink together instead of blobbing.
    cx, cy, R = 988, 338, 46
    k = R / 98.
    px = lambda v: max(1, int(round(v * k)))
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d, dsh = ImageDraw.Draw(lay), ImageDraw.Draw(sh)
    pad = Image.new('RGBA', im.size, (0, 0, 0, 0))
    _p = 16 * k
    ImageDraw.Draw(pad).ellipse((cx - R - _p, cy - R - _p, cx + R + _p, cy + R + _p),
                                fill=(8, 10, 14, int(92 * a)))
    im.alpha_composite(pad.filter(ImageFilter.GaussianBlur(14 * k)))
    A = int(252 * a)
    for dd, w_, col in ((dsh, px(5), (6, 4, 2, int(185 * a))), (d, px(3), (*GOLD, A))):
        dd.ellipse((cx - R, cy - R, cx + R, cy + R), outline=col, width=w_)
    for kk in range(16):                                 # the rose: a fine ring of ticks
        th = math.radians(kk * 22.5 - bearing)
        ln = R - (17 if kk % 4 == 0 else 8) * k
        p0 = (cx + math.sin(th) * ln, cy - math.cos(th) * ln)
        p1 = (cx + math.sin(th) * (R - 1), cy - math.cos(th) * (R - 1))
        d.line([p0, p1], fill=(*GOLD, int(A * (.98 if kk % 4 == 0 else .62))), width=px(4 if kk % 4 == 0 else 2))
    th = math.radians(-bearing)                          # the needle: north, which is where she is headed
    tip = (cx + math.sin(th) * (R - 24 * k), cy - math.cos(th) * (R - 24 * k))
    tail = (cx - math.sin(th) * (R - 48 * k), cy + math.cos(th) * (R - 48 * k))
    sd = (cx + math.cos(th) * 13 * k, cy + math.sin(th) * 13 * k)
    se = (cx - math.cos(th) * 13 * k, cy - math.sin(th) * 13 * k)
    dsh.polygon([tip, sd, tail, se], fill=(6, 4, 2, int(150 * a)))
    d.polygon([tip, sd, tail, se], fill=(*GOLD, int(A * .96)))
    _h = 6 * k
    d.ellipse((cx - _h, cy - _h, cx + _h, cy + _h), fill=(252, 244, 226, A))
    f = cgn(max(14, int(44 * k)), 600)
    for dd, dy_, col in ((dsh, 1, (6, 4, 2, int(160 * a))), (d, 0, (*GOLD, A))):
        dd.text((cx, cy - R - 7 * k + dy_), 'N', font=f, fill=col, anchor='ms')
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(1, 4 * k))))
    im.alpha_composite(lay)
WIPE_A, WIPE_B = WIPES[0][:2]
LIGHTNING = (4.33, 5.17)


def _rain(fi, n, slant, length, width, seed):
    lay = Image.new('L', (1080, 1920), 0); d = ImageDraw.Draw(lay)
    r = _rnd.Random(seed * 100003 + fi * 7919)
    for _ in range(n):
        x = r.uniform(-260, 1340); y = r.uniform(-300, 2220); L = length * r.uniform(.55, 1.5)
        d.line((x, y, x + slant * L, y + L), fill=int(255 * r.uniform(.30, 1.0)), width=width)
    return lay


def storm(im, fi, t):
    # The spray curtain used to live behind the rain's own `k` guard. The rain envelope dies at
    # RAIN_T1 + .5 = picture 6.05 while WIPES[0] runs to 6.16, so the curtain was CUT OFF at full
    # opacity one frame into the carry: picture frame 145 -> 146 dropped the frame mean from 95.7
    # to 59.5 in 1/24 s, a white flash in the first ten seconds, at the very transition the owner
    # called pathetic. Worse, WIPES[1] (24.68-25.20, the carry off the White Pagoda sighting that
    # he called stagnant) sits far past the rain and so had NEVER drawn a single pixel in any
    # version. Both envelopes are now computed before the guard and gate their own block.
    k = ss((t - RAIN_T0) / .55) * (1 - ss((t - RAIN_T1) / .5))
    w_ = max(ss((t - wa) / ri) * (1 - ss((t - wb) / fa)) for wa, wb, ri, fa in WIPES)
    if k <= 0 and w_ <= 0: return im
    if k <= 0:
        im = im.convert('RGBA')
    else:
        im = _storm_weather(im, fi, t, k)
    if w_ > 0: im = _spray(im, fi, w_)
    return im


def _storm_weather(im, fi, t, k):
    a = np.asarray(im.convert('RGB'), np.float32) / 255.
    lum = a @ np.array([.299, .587, .114], np.float32)
    tint = np.stack([lum * .74, lum * .81, lum * .93], -1) + np.array([.028, .036, .052], np.float32)
    a = a * (1 - .74 * k) + tint * (.74 * k)
    a = np.clip((a - .5) * (1 - .20 * k) + .5 - .030 * k, 0, 1)
    im = Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')
    for n, sl, L, w, al, sd, bl in ((760, .26, 125, 2, .17, 1, 1.1), (400, .32, 235, 3, .29, 2, 0.0),
                                    (115, .39, 430, 5, .33, 3, 0.0)):
        lay = _rain(fi, n, sl, L, w, sd)
        if bl: lay = lay.filter(ImageFilter.GaussianBlur(bl))
        col = Image.new('RGBA', im.size, (206, 216, 230, 0))
        col.putalpha(lay.point(lambda v, m=al * k: int(v * m))); im.alpha_composite(col)
    for lt in LIGHTNING:                       # the strike itself is an exposure spike in the render
        fl = max(0., 1 - abs(t - lt) / .085)
        if fl > 0: im.alpha_composite(Image.new('RGBA', im.size, (234, 240, 255, int(115 * fl))))
    return im


def _spray(im, fi, w_):
    # the spray curtain: the physical carrier off the beach and onto the temple site
    if True:
        # A curtain of blown spray, not a wash. Three things make the difference, and all three
        # were missing: it never goes fully opaque, so the land keeps streaming past underneath and
        # the eye has something to follow through the change; it is DENSER ON ONE SIDE and the
        # dense edge travels, so the veil itself has a direction and that direction is the one the
        # camera is going; and it is made of torn horizontal streaks, which is what wind-driven
        # spray looks like, instead of a flat fill with a sine ripple in it.
        W, H = im.size
        cap = .82 * min(1., w_ * 1.18)                      # never opaque: you can always see through it
        sweep = (fi * .055) % 2.6 - .8                      # the dense edge, crossing left to right
        g = Image.new('L', im.size, 0); px = np.zeros((H, W), np.float32)
        xs = np.linspace(0., 1., W, dtype=np.float32)
        band = np.clip(1.25 - np.abs(xs - sweep) * 1.35, .34, 1.)       # across: the travelling front
        ys = np.arange(H, dtype=np.float32)
        vert = (.88 + .12 * np.sin(ys * .011 + fi * .31))[:, None]      # along: a slow swell
        px[:] = band[None, :] * vert
        r = _rnd.Random(fi * 48611)
        g = Image.fromarray((np.clip(px, 0, 1) * 255 * cap).astype(np.uint8))
        st = Image.new('L', im.size, 0); ds = ImageDraw.Draw(st)
        for _ in range(130):                                 # torn streaks of spray, nearly flat, fast
            yy = r.uniform(-40, H + 40); xx = r.uniform(-500, W + 200)
            L = r.uniform(260, 1100); th = r.uniform(3, 15)
            ds.line((xx, yy, xx + L, yy + r.uniform(-26, 26)), fill=int(190 * r.uniform(.35, 1.)), width=int(th))
        st = st.filter(ImageFilter.GaussianBlur(9))
        g = ImageChops.lighter(g, st.point(lambda v, m=cap: int(v * m)))
        veil = Image.new('RGBA', im.size, (226, 233, 239, 0))
        veil.putalpha(g.filter(ImageFilter.GaussianBlur(5))); im.alpha_composite(veil)
    return im



# ———————— photographic grade: the cheapest cure for "it looks like CG" ————————
# Owner, 2026-12-05: the film reads artificial and cartoonish next to the reference. Three things
# do most of the work, and all three are 2D and cost about 25 ms a frame: highlight bloom (a real
# lens spills light), a vignette (a real lens falls off at the corners) and fine grain (nothing
# shot on a camera is noiseless). Applied before the text, so the captions stay clean and sharp.
_VIG = None


def grade(im, fi):
    global _VIG
    a = np.asarray(im.convert('RGB'), np.float32) / 255.0
    hi = np.clip((a.max(axis=2) - 0.74) / 0.26, 0, 1)
    blo = np.asarray(Image.fromarray((hi * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(30)),
                     np.float32)[..., None] / 255.0
    a = 1.0 - (1.0 - a) * (1.0 - blo * 0.20)                      # screen the bloom back in
    if _VIG is None or _VIG.shape[0] != a.shape[0]:
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
        rr = np.hypot((xx / a.shape[1] - .5) * 1.02, (yy / a.shape[0] - .5) * 1.26) / .72
        _VIG = (1.0 - 0.30 * np.clip(rr, 0, 1.25) ** 2.4)[..., None]
    a *= _VIG
    lum = a @ np.array([.299, .587, .114], np.float32)
    rng = np.random.default_rng(fi * 7919 + 13)
    g = rng.normal(0.0, 1.0, (a.shape[0] // 2, a.shape[1] // 2)).astype(np.float32)
    g = np.asarray(Image.fromarray(((g * 40) + 128).clip(0, 255).astype(np.uint8)).resize(
        (a.shape[1], a.shape[0]), Image.BILINEAR), np.float32) / 40.0 - 3.2
    a += (g * 0.016 * (0.42 + 0.58 * (1.0 - lum)))[..., None]     # more grain in the shadows
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')


files = sorted(f for f in os.listdir(IN) if f.startswith('f_') and f.endswith('.png') and '.tmp' not in f)
for fn in files:
    fi = int(fn[2:7])
    if not (F0 <= fi <= F1): continue
    dst = os.path.join(OUT, fn.replace('.png', '.jpg'))
    if os.path.exists(dst): continue
    t = fi / FPS
    im = Image.open(os.path.join(IN, fn)).convert('RGB').resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 40, 2)).convert('RGBA')
    im = storm(im, fi, t)
    im = grade(im, fi)
    _placed.clear()
    for t0_, t1_, ids, odn, eng, ex in ([] if CLEAN else LABELS):
        k = ss((t - t0_) / .45) * (1 - ss((t - t1_ + .35) / .35))
        if k <= 0: continue
        m = mask(fi, ids)
        if m is None or m.sum() < 30: continue
        # (no outline flash: it traced the silhouette of anything standing in front of the
        #  structure, people included. Owner 2026-12-05: "looking pathetic". The glossy name carries it.)
        an = anchor(fi, ids); name_label(im, (t0_, t1_, ids, odn, eng, ex), an, k, ss((t - t0_ - .15) / .5), fi)
        if an and ex == 'height': height_line(im, an, ss((t - t0_ - .2) / 1.2) * (1 - ss((t - t1_ + .35) / .35)))
    k = 0 if CLEAN else .6 * ss((t - HALO[0]) / .5) * (1 - ss((t - HALO[1] + .8) / .8))
    if k > 0:
        m = mask(fi, HALO[2])
        if m is not None and m.sum() > 10: halo(im, m, k)
    for a_, b_, txt, pl, sz_ in ([] if CLEAN else CAPS):
        k = ss((t - a_ + .05) / .35) * (1 - ss((t - b_ + .3) / .32))
        if k > 0: draw_line(im, txt, 540, Y[pl] + (1 - ss((t - a_) / .5)) * 10, k, sz=sz_)
    for a_, b_ in ([] if CLEAN else COMPASS_SPANS):
        k = ss((t - a_) / .14) * (1 - ss((t - b_ + .20) / .18))
        if k > 0: compass(im, k)
    for i_, a_, b_ in ([] if CLEAN else OD_SPANS):
        k = ss((t - a_) / OD_FADE) * (1 - ss((t - b_ + OD_FADE) / OD_FADE))   # wholly inside the span: two lines can never double up at the same baseline
        if i_ == 8 and t >= GATE_8:          # the name itself, only once it is spoken
            i_ = 108
        if k > 0 and i_ in ENG: subtitle(im, ENG[i_], k)
    if not CLEAN: end_title(im, t)
    im.convert('RGB').save(dst, quality=95)
print('finished')
