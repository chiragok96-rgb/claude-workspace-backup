# Odia subtitle overlays, restyled.
#
# The delivered film's subtitles were Noto Sans Oriya 600 at 50 px with a hard black outline
# brute-forced by stamping the glyphs over a 7x7 disc of offsets. That heavy keyline is what made
# them read as "fancy bold characters". This version keeps the same 25 lines and the same measured
# phrase spans and changes only the setting:
#   - Noto Sans Oriya 400 for the body, 600 only on the gold key phrase
#   - warm cream instead of pure white, #f0c672 for the accent
#   - no keyline: a soft blurred shadow of the glyphs themselves, which reads on bright sky and in
#     the dark kitchen alike
#   - balanced two-line breaking instead of greedy
#   - letter-tracking on Latin runs only; Odia runs are drawn whole so RAQM can shape the
#     conjuncts and matras (per-character drawing shatters them into dotted circles)
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = os.environ.get('S', '/home/user/srimandir/subs_v2')
FD = '/home/user/srimandir/fonts'
W, H = 1080, 1920
SZ = 52
TRACK = 1.6                      # Latin only
LEAD = 70
LAST_BASE = H - 470              # 1450: bottom 450 px stays clear
CREAM = (249, 243, 233)
GOLD = (240, 198, 114)

_c = {}
def od(w=400, s=SZ):
    k = ('od', w, s)
    if k not in _c:
        _c[k] = ImageFont.truetype(f'{FD}/NotoSansOriya-{w}.ttf', s, layout_engine=ImageFont.Layout.RAQM)
    return _c[k]
def lat(w=500, s=None):
    k = ('lat', w, s)
    if k not in _c:
        f = ImageFont.truetype(f'{FD}/CormorantGaramond.ttf', int(s or SZ * 1.22))
        try: f.set_variation_by_axes([w])
        except Exception: pass
        _c[k] = f
    return _c[k]

LINES = [
 ("ଯଦି ଆପଣ ପୁରୀ ସମୁଦ୍ରକୂଳରେ ମହାପ୍ରଭୁଙ୍କ ପାଇଁ ଘର ତୋଳିବେ,", "ପୁରୀ"),
 ("ପ୍ରଥମ ବାତ୍ୟା ହିଁ ସବୁ ଭସାଇ ନେବ।", "ବାତ୍ୟା"),
 ("ତେଣୁ ଉଚ୍ଚ ପଥର ମଞ୍ଚ ଉପରେ ତୋଳନ୍ତୁ।", "ପଥର ମଞ୍ଚ"),
 ("ହେଲେ ଛୋଟ ଦେଉଳ ଦୂର ସମୁଦ୍ରରୁ ନାବିକଙ୍କୁ ଦିଶୁନି।", "ଦିଶୁନି"),
 ("ତେଣୁ ଦେଉଳକୁ ଉପରକୁ ଉଠାନ୍ତୁ।", "ଉଠାନ୍ତୁ"),
 ("ପ୍ରତି ସ୍ତରକୁ ଟିକେ ଭିତରକୁ ଘୁଞ୍ଚାଇ, ଲୁହା ଖିଲରେ ଜାକନ୍ତୁ।", "ଲୁହା ଖିଲ"),
 ("ଏଇଟା ରେଖା ଦେଉଳ, ଦୁଇଶହ ଚଉଦ ଫୁଟ।", "ରେଖା ଦେଉଳ"),
 ("ନାବିକମାନେ ଏହାକୁ ଦେଖି ବାଟ ଚିହ୍ନିଲେ, ଆଉ ଡାକିଲେ White Pagoda।", "White Pagoda"),
 ("ହେଲେ ଛୋଟ ଦ୍ୱାରରେ ଭକ୍ତଙ୍କ ଭିଡ଼ ଜମିଗଲା।", "ଭିଡ଼"),
 ("ତେଣୁ ଆଗରେ ଥାକ ଥାକ ଛାତର ହଲ୍ ଯୋଡ଼ନ୍ତୁ।", "ଥାକ ଥାକ ଛାତ"),
 ("ଏଇଟା ଜଗମୋହନ।", "ଜଗମୋହନ"),
 ("ହେଲେ ନୃତ୍ୟ ଓ ଭୋଗ ପାଇଁ ଜାଗା ନାହିଁ।", "ଜାଗା ନାହିଁ"),
 ("ତେଣୁ ସେଇ ଧାଡ଼ିରେ ଆଉ ଦୁଇଟି ଯୋଡ଼ନ୍ତୁ: ନାଟମଣ୍ଡପ ଆଉ ଭୋଗମଣ୍ଡପ।", "ନାଟମଣ୍ଡପ"),
 ("ହେଲେ ଲକ୍ଷ ଲକ୍ଷ ଭକ୍ତଙ୍କ ପେଟ ଭରିବ କେମିତି?", "ଲକ୍ଷ ଲକ୍ଷ"),
 ("ତେଣୁ ଦୁଇଶହ ଚାଳିଶ ଚୁଲିର ରୋଷଘର ତୋଳନ୍ତୁ।", "ରୋଷଘର"),
 ("କାଠ ଚୁଲିରେ ହାଣ୍ଡି ଉପରେ ହାଣ୍ଡି ଥାକ ଥାକ, ଆଉ ସବା ଉପରଟା ସବୁଠୁ ଆଗ ସିଝେ।", "ସବୁଠୁ ଆଗ ସିଝେ"),
 ("ହେଲେ ମନ୍ଦିରର ଧନସମ୍ପଦ ଲୁଟିବାକୁ ଅଠର ଥର ଆକ୍ରମଣ ହେଲା।", "ଅଠର ଥର"),
 ("ତେଣୁ ଦୁଇଟି ପାଚେରୀରେ ଘେରନ୍ତୁ: ଭିତରେ କୂର୍ମ ବେଢ଼ା, ବାହାରେ ମେଘନାଦ ପାଚେରୀ।", "ମେଘନାଦ ପାଚେରୀ"),
 ("ହେଲେ ଏବେ ସମସ୍ତେ ତାଙ୍କ ପାଖକୁ ଆସିପାରିବେ ନାହିଁ।", "ଆସିପାରିବେ ନାହିଁ"),
 ("ତେଣୁ ବର୍ଷକେ ଥରେ ମହାପ୍ରଭୁ ନିଜେ ନୂଆ ରଥରେ ସମସ୍ତଙ୍କ ପାଖକୁ ଆସନ୍ତି।", "ନୂଆ ରଥ"),
 ("ଏଇଟା ରଥଯାତ୍ରା।", "ରଥଯାତ୍ରା"),
 ("ସିଂହଦ୍ୱାର ଆଉ ବାଇଶି ପାହାଚ ଯୋଡ଼ନ୍ତୁ। ଚୂଡ଼ାରେ ଅଷ୍ଟଧାତୁର ନୀଳଚକ୍ର ବସାନ୍ତୁ।", "ନୀଳଚକ୍ର"),
 ("ଆଉ ଜଣେ ସେବାୟତ ଯିଏ ପ୍ରତିଦିନ ଖାଲି ପାଦରେ ସେଠିକୁ ଚଢ଼ି ପତିତପାବନ ବାନା ବଦଳାନ୍ତି।", "ପତିତପାବନ ବାନା"),
 ("ଜୟ ଜଗନ୍ନାଥ।", "ଜୟ ଜଗନ୍ନାଥ"),
 ("ଆପଣ ତୋଳିଦେଲେ ପୁରୀର ଶ୍ରୀମନ୍ଦିର।", "ଶ୍ରୀମନ୍ଦିର"),
]


def runs(t):
    """split into Odia and Latin runs. Noto Sans Oriya has the danda but NO comma (it returns a
    49 px tofu box) and Cormorant is the reverse, so each mark goes to the font that has it."""
    out = []; cur = ''; mode = None
    for ch in t:
        m = 'od' if (('଀' <= ch <= '୿') or ch in '।॥') else 'lat'
        if m != mode and cur:
            out.append((mode, cur)); cur = ''
        mode = m; cur += ch
    if cur: out.append((mode, cur))
    return out


_d0 = ImageDraw.Draw(Image.new('L', (8, 8)))


def run_w(m, s, gold):
    f = od(600 if gold else 400) if m == 'od' else lat(600 if gold else 500)
    w = _d0.textlength(s, font=f)
    if m == 'lat':
        w += TRACK * max(0, len(s) - 1)
    return w, f


def seg_w(txt, gold):
    return sum(run_w(m, s, gold)[0] for m, s in runs(txt))


def parts(line, key):
    """[(text, is_gold)] for one wrapped line"""
    if key and key in line:
        a, b = line.split(key, 1)
        return [p for p in ((a, False), (key, True), (b, False)) if p[0]]
    return [(line, False)]


def line_w(line, key):
    return sum(seg_w(t, g) for t, g in parts(line, key))


def wrap(txt, key, maxw):
    """balanced two-line break: a greedy fill leaves widows like a lone last word"""
    ws = txt.split(' ')
    if line_w(txt, key) <= maxw:
        return [txt]
    best = None
    for k in range(1, len(ws)):
        a = ' '.join(ws[:k]); b = ' '.join(ws[k:])
        wa, wb = line_w(a, key), line_w(b, key)
        if wa > maxw or wb > maxw:
            continue
        sc = abs(wa - wb) + (300 if len(ws[k:]) == 1 else 0) + (200 if k == 1 else 0)
        if best is None or sc < best[0]:
            best = (sc, [a, b])
    if best:
        return best[1]
    out, cur = [], ''
    for w in ws:
        t = (cur + ' ' + w).strip()
        if line_w(t, key) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out[:2]


def draw_seg(d, x, y, m, s, f, col, alpha):
    if m == 'lat':
        for ch in s:
            d.text((x, y), ch, font=f, fill=(*col, alpha), anchor='ls')
            x += d.textlength(ch, font=f) + TRACK
    else:
        # whole run: RAQM has to see the cluster or the conjuncts come apart
        d.text((x, y), s, font=f, fill=(*col, alpha), anchor='ls')
        x += d.textlength(s, font=f)
    return x


def main():
    os.makedirs(S, exist_ok=True)
    maxw = W - 170
    for i, (txt, key) in enumerate(LINES, 1):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        dl, ds = ImageDraw.Draw(im), ImageDraw.Draw(sh)
        ls = wrap(txt, key, maxw)[:2]
        base0 = LAST_BASE - LEAD * (len(ls) - 1)
        for j, ln in enumerate(ls):
            y = base0 + j * LEAD
            x = (W - line_w(ln, key)) / 2
            for seg, gold in parts(ln, key):
                for m, s in runs(seg):
                    w, f = run_w(m, s, gold)
                    draw_seg(ds, x, y + 2, m, s, f, (5, 3, 2), 200)
                    draw_seg(dl, x, y, m, s, f, GOLD if gold else CREAM, 255)
                    x += w
        out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
        out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
        out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
        out.alpha_composite(im)
        out.save(f'{S}/s{i:02d}.png')
        if key and any(ch.isascii() and ch.isalpha() for ch in key):
            # Owner 2026-12-06: "when the narrator says white pagoda, at that time only the white
            # pagoda English yellow writing should come - not before or after. It kills all the
            # surprise element." Line 8 names the temple in English at its very end, so the burnt
            # subtitle must not carry those gold words for the four seconds before they are spoken.
            # This is the SAME layout with the gold run simply not drawn - x still advances by its
            # width - so the words fade in at their own word without the Odia shifting a pixel.
            im2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            sh2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            dl2, ds2 = ImageDraw.Draw(im2), ImageDraw.Draw(sh2)
            for j, ln in enumerate(ls):
                y = base0 + j * LEAD
                x = (W - line_w(ln, key)) / 2
                for seg, gold in parts(ln, key):
                    for m, s_ in runs(seg):
                        w, f = run_w(m, s_, gold)
                        if not gold:
                            draw_seg(ds2, x, y + 2, m, s_, f, (5, 3, 2), 200)
                            draw_seg(dl2, x, y, m, s_, f, CREAM, 255)
                        x += w
            o2 = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            for r in (16, 16, 5): o2.alpha_composite(sh2.filter(ImageFilter.GaussianBlur(r)))
            o2.alpha_composite(im2)
            o2.save(f'{S}/s{i:02d}h.png')
    print('subs', len(LINES), '->', S)


if __name__ == '__main__':
    main()
