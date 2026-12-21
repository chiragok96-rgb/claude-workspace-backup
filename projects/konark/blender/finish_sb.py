# Storyboard finishing: glow on emissive lines, sun-wheel rays, Odia keyword caption, English part label, time stamp.
# python3 finish_sb.py  → out/fin/*.jpg + out/storyboard_sheet.jpg
import os, math, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, 'out'); FIN = os.path.join(OUT, 'fin'); os.makedirs(FIN, exist_ok=True)
FD = '/home/user/v8scene/fonts/'
# id: (VO second, Odia caption, kind, English label)   kind: o normal, r problem (red), b big
SB = {
 '01': (0.4, 'ଚନ୍ଦ୍ରଭାଗା କୂଳରେ', 'o', ''), '02': (2.4, 'ସୂର୍ଯ୍ୟଦେବଙ୍କ ମନ୍ଦିର', 'o', ''),
 '03': (4.4, 'ସାଧାରଣ ଦେଉଳ?', 'r', ''), '04': (6.9, 'ରଥ', 'b', ''),
 '05': (10.4, 'ପଥରର ରଥ', 'o', 'The chariot, drawn on the sand'), '06': (14.0, 'ଖାଲି ବାଲି', 'r', ''),
 '07': (16.6, 'ନଦୀ ବାଟେ ପଥର', 'o', 'Stone by river'), '08': (20.5, 'ବସିଯିବ', 'r', ''),
 '09': (23.6, 'ଗଭୀର ମୂଳଦୁଆ', 'o', 'Deep foundation'), '10': (27.0, '୨୪ଟି ଚକ', 'o', '24 wheels'),
 '11': (29.3, '୭ଟି ଘୋଡ଼ା', 'o', '7 horses'), '12': (31.5, 'ଖାଲି ସଜା ପାଇଁ?', 'r', ''),
 '13': (36.0, 'ସୂର୍ଯ୍ୟଘଡ଼ି', 'o', 'Sundial'), '14': (39.5, 'କେଉଁଠି?', 'r', ''),
 '15': (43.5, '୨୩୦ ଫୁଟ', 'o', 'Rekha deula'), '16': (49.0, 'Black Pagoda', 'e', ''),
 '17': (51.0, 'ଏକାଠି କେଉଁଠି?', 'r', ''), '18': (56.8, 'ଜଗମୋହନ', 'o', 'Jagamohana'),
 '19': (59.5, 'କିଏ ଧରିବ?', 'r', ''), '20': (62.9, '୩୫ ଫୁଟ ଲୁହା ବରଗା', 'o', 'Iron beams'),
 '21': (68.5, 'ଦଧିନଉତି', 'o', 'Crowning stone'), '22': (72.8, 'ଧର୍ମପଦ', 'o', ''),
 '23': (75.6, '୧୨୦୦ ଶିଳ୍ପୀ', 'o', ''), '24': (78.4, 'ଆଜି ବି ସମୟ ଚାଲେ', 'o', ''),
 '25': (80.5, 'ଅଭିନନ୍ଦନ', 'b', ''), '26': (82.8, 'କୋଣାର୍କ ସୂର୍ଯ୍ୟମନ୍ଦିର', 'o', ''),
}
def font(name, size): return ImageFont.truetype(FD + name, size, layout_engine=ImageFont.Layout.RAQM)

def glow(im):
    """bloom: only the brightest pixels, blurred and screened back"""
    g = im.convert('L').point(lambda v: 255 if v > 236 else 0)
    hi = Image.composite(im, Image.new('RGB', im.size), g).filter(ImageFilter.GaussianBlur(im.width / 60))
    return ImageChops.screen(im, hi.point(lambda v: int(v * .9)))

def sun_rays(im):
    """the sun as a chariot wheel of light (shot 04): 24 rays around the brightest point"""
    L = im.convert('L'); px = L.load(); W, H = im.size; best = (0, W // 2, H // 2)
    for y in range(0, H, 6):
        for x in range(0, W, 6):
            if px[x, y] > best[0]: best = (px[x, y], x, y)
    _, cx, cy = best
    lay = Image.new('RGB', im.size, (0, 0, 0)); d = ImageDraw.Draw(lay); R0, R1 = W * .07, W * .55
    for k in range(24):
        a = k / 24 * 2 * math.pi + .1; wdt = .022 if k % 2 == 0 else .011
        pts = [(cx + R0 * math.cos(a - wdt * 3), cy + R0 * math.sin(a - wdt * 3)), (cx + R1 * math.cos(a), cy + R1 * math.sin(a)), (cx + R0 * math.cos(a + wdt * 3), cy + R0 * math.sin(a + wdt * 3))]
        d.polygon(pts, fill=(255, 205, 120) if k % 2 == 0 else (200, 150, 80))
    for r, wd in ((W * .075, 6), (W * .11, 3)): d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 220, 150), width=wd)
    lay = lay.filter(ImageFilter.GaussianBlur(3))
    return ImageChops.screen(im, lay)

def caption(im, text, kind, label, t):
    W, H = im.size; s = W / 1080
    q = text.endswith('?') and kind != 'e'; text = text.rstrip('?')
    d = ImageDraw.Draw(im, 'RGBA')
    if kind == 'e': f = font('CormorantGaramond-Italic.ttf', int(104 * s)); col = (240, 198, 114)
    else: f = font('NotoSansOriya-600.ttf', int((120 if kind == 'b' else 84) * s)); col = (251, 246, 236)
    y = int(1400 * s)
    bb = d.textbbox((W / 2, y), text, font=f, anchor='ms')
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); ds.text((W / 2, y + 3 * s), text, font=f, anchor='ms', fill=(0, 0, 0, 170))
    im.paste(Image.alpha_composite(im.convert('RGBA'), sh.filter(ImageFilter.GaussianBlur(10 * s))).convert('RGB'))
    d = ImageDraw.Draw(im, 'RGBA'); d.text((W / 2, y), text, font=f, anchor='ms', fill=col)
    if q: fq = font('CormorantGaramond.ttf', int(f.size * 1.15)); d.text((bb[2] + 6 * s, y), '?', font=fq, anchor='ls', fill=col); bb = (bb[0], bb[1], bb[2] + fq.getlength('?') + 6 * s, bb[3])
    ul = (255, 90, 60) if kind == 'r' else (240, 198, 114)
    d.rectangle((bb[0], y + 22 * s, bb[2], y + 26 * s), fill=ul)
    if kind == 'r': d.rectangle((bb[0] - 10 * s, (bb[1] + bb[3]) / 2, bb[2] + 10 * s, (bb[1] + bb[3]) / 2 + 5 * s), fill=ul)
    if label:
        fl = font('CormorantGaramond.ttf', int(54 * s)); ly = int(330 * s)
        d.text((W / 2 + 2 * s, ly + 2 * s), label, font=fl, anchor='ms', fill=(0, 0, 0, 150)); d.text((W / 2, ly), label, font=fl, anchor='ms', fill=(251, 246, 236))
        lb = d.textbbox((W / 2, ly), label, font=fl, anchor='ms'); d.rectangle((lb[0], ly + 16 * s, lb[2], ly + 18 * s), fill=(240, 198, 114))
    ft = font('CormorantGaramond.ttf', int(34 * s)); d.text((40 * s, H - 60 * s), '%.1f s' % t, font=ft, fill=(255, 255, 255, 150))
    return im

ims = []
for k in sorted(SB):
    p = os.path.join(OUT, 'sb_%s.jpg' % k)
    if not os.path.exists(p): continue
    t, text, kind, label = SB[k]
    im = Image.open(p).convert('RGB'); im = glow(im)
    if k == '04': im = sun_rays(im)
    im = caption(im, text, kind, label, t); im.save(os.path.join(FIN, 'k_%s.jpg' % k), quality=90); ims.append(im)
if ims:
    tw, th = 300, int(300 * ims[0].height / ims[0].width); cols = 7; rows = (len(ims) + cols - 1) // cols
    sheet = Image.new('RGB', (tw * cols, th * rows), (12, 10, 8))
    for i, im in enumerate(ims): sheet.paste(im.resize((tw, th), Image.LANCZOS), ((i % cols) * tw, (i // cols) * th))
    sheet.save(os.path.join(OUT, 'storyboard_sheet.jpg'), quality=86)
print('finished', len(ims))
