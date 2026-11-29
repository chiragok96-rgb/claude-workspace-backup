# Lay the Prathamashtami storyboard frames out as one labelled sheet, plus a two-part phone version.
import sys, os
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; OUT = sys.argv[2]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts')
fT = ImageFont.truetype(os.path.join(F, 'CormorantGaramond.ttf'), 25); fT.set_variation_by_axes([600])
fS = ImageFont.truetype(os.path.join(F, 'CormorantGaramond-Italic.ttf'), 23); fS.set_variation_by_axes([500])
fH = ImageFont.truetype(os.path.join(F, 'Cinzel.ttf'), 44)
B = [
 ('0.6', '0.0–3.0', 'HOOK · THE BRASS TARAZU', 'Frame 1 is already lit: dawn through a lattice window, a brass weighing scale in perfect balance, the two children’s shadows on the wall. “For the younger ones…”'),
 ('3.2', '3.0–4.4', '“ANYAYA” — IT TIPS', 'On the exact word “unfair” a small brass weight drops into the eldest’s pan; the beam swings and settles down on his side.'),
 ('5.0', '4.5–5.7', 'PRATHAMASHTAMI', 'The day’s name in gold (Noto Sans Oriya), above the scale.'),
 ('6.6', '5.8–7.7', 'GIFT 1 · NEW DRESS', 'Folded saffron silk with a red-gold border falls into his pan on “badanka pain”; the beam dips again.'),
 ('8.8', '7.9–10.1', 'GIFT 2 · THE BHARA', 'A woven basket of fruit and a coconut (the uncle’s bhara) lands on it. Each drop is a fast, satisfying beat.'),
 ('11.8', '10.3–13.4', 'GIFT 3 · ENDURI', 'Turmeric-leaf enduri crown the heap. His pan is low and full; the other pan hangs high and empty.'),
 ('14.4', '13.6–15.2', '“AND THE YOUNGER?”', 'The camera drifts to the empty pan and the little girl’s shadow beside it on the wall.'),
 ('16.1', '15.3–16.9', 'BRIDGE · INTO THE SILK', '“Just watches.” Her look carries us back to the gifts; we push into the dress until the silk border fills the lens.'),
 ('17.0', '16.5–17.8', 'BRIDGE · SILK → APPLIQUÉ', 'The red-gold silk border becomes the stitched border of a Pipili appliqué canopy, Jagannath’s own cloth craft; we pull out of it.'),
 ('18.8', '17.2–20.6', 'MAHAPRABHU’S BHARA', 'Pipili appliqué: cut-cloth bhara bearers walk toward a stitched Srimandir with its Nilachakra and flag. Clean, festive, Odia.'),
 ('20.7', '20.3–21.4', 'BRIDGE · THE CLOTH FLAME LIGHTS', 'Dusk falls on the canopy; its stitched diya’s cloth flame begins to truly glow, and we go into it…'),
 ('21.6', '21.4–22.6', 'BRIDGE · A REAL DIYA', '…and it is a real flame on the floor at night. We pull back from it to the wall.'),
 ('22.8', '21.5–23.3', '“WHY ONLY THE ELDEST?”', 'The diya throws Aai’s shadow and the boy’s shadow up the wall: the grandmother’s story, told in light.'),
 ('25.8', '23.6–27.2', 'AAI SAYS', 'Her shadow’s hand rests on his head: “the uncle’s bhara comes to the eldest…”'),
 ('28.9', '27.4–29.2', '“ONE DAY HE’LL CARRY IT”', 'The boy steps toward the lamp: his shadow swells and softens across the wall…'),
 ('29.9', '29.2–30.4', 'THE SHADOW GROWS UP', '…and as it settles it is a man with the bhara pole on his shoulder. (Swap hidden at the peak of the blur.)'),
 ('30.7', '30.2–31.2', 'BRIDGE · WALL-GLOW → SUN', 'The lamp-glow on the wall swells into a low sun; the man’s shadow is now his silhouette walking against it.'),
 ('33.8', '30.6–36.4', 'FIRST SALARY', '“And he truly did.” The sunset walk on a paddy bund. A folded sari (its red border catches the sun) goes into his basket. On “bada” the sun flares behind him.'),
 ('37.9', '36.5–40.7', 'THE FEES', 'Copies and a slate with ଅ join the load; the pole bends a little more. “That eldest.”'),
 ('42.8', '41.0–43.8', 'HIS OWN WISH — “LATER”', 'His kite has been flying all along. On “pare dekhiba” he reels it in and puts it away.'),
 ('44.8', '43.9–46.6', 'HOME FIRST', 'A hut’s window lights ahead; he lifts his head toward it. “That eldest.”'),
 ('46.9', '46.2–47.6', 'BRIDGE · THE SUN INTO THE PAN', 'The sun sinks and flares; out of its gold we land on the brass pan of the same scale, at night.'),
 ('48.6', '46.95–49.4', '“WHAT DOES HE GET?”', 'The scale has turned: the other pan is heavy with what he gave (Maa’s sari, the younger’s books). His own pan rides high.'),
 ('52.6', '49.4–53.5', 'ONE DRESS, TWO ENDURI', 'A small dress and just two enduri fall into his pan. It barely moves.'),
 ('56.9', '53.8–59.3', 'BIRTH · DUTY · SACRIFICE', 'Three brass weights drop into his pan on their words; ଜନ୍ମ · ଦାୟିତ୍ୱ · ତ୍ୟାଗ appear in gold. The scale comes level.'),
 ('60.4', '59.4–61.4', '“AS A CHILD IT FELT UNFAIR”', 'Wide again, the hook’s frame at night: the little girl’s shadow is back on the wall beside the scale.'),
 ('62.6', '61.4–62.9', '“GROWING UP, I UNDERSTOOD”', 'Her shadow steps toward the lamp and comes back a woman.'),
 ('64.0', '62.9–64.8', '“NEVER A GIFT”', 'Everything in both pans rises as gold motes…'),
 ('65.8', '64.9–66.3', '“IT WAS TRUST”', '…and the two pans become two lamps. The balanced scale lights the room.'),
 ('68.5', '66.4–70.6', 'SEND IT TO YOUR ELDEST', 'Pull back on the lamp-lit, balanced scale; gold ପ୍ରଥମାଷ୍ଟମୀ. Loop: the lamplight becomes frame 1’s dawn.'),
]
TW, TH, PAD, LAB = 330, 587, 22, 330
COLS = 10
def sheet(items, out, title, n0=0):
    rows = (len(items) + COLS - 1) // COLS; cols = min(COLS, len(items))
    Wd = cols * (TW + PAD) + PAD; Hd = 120 + rows * (TH + LAB + PAD) + PAD
    im = Image.new('RGB', (Wd, Hd), '#140d0a'); d = ImageDraw.Draw(im)
    d.text((PAD, 34), title, font=fH, fill='#efe2c6')
    for k, (ts, span, med, txt) in enumerate(items):
        x = PAD + (k % COLS) * (TW + PAD); y = 120 + (k // COLS) * (TH + LAB + PAD)
        im.paste(Image.open(os.path.join(D, f't_{ts}.jpg')).resize((TW, TH), Image.LANCZOS), (x, y))
        d.text((x, y + TH + 8), f'{k + 1 + n0:02d}  ·  {span} s', font=fT, fill='#e7b45a')
        mw = med
        while d.textlength(mw, font=fT) > TW and len(mw) > 4: mw = mw[:-2]
        d.text((x, y + TH + 36), mw, font=fT, fill='#b98f52')
        words, line, ly = txt.split(), '', y + TH + 70
        for w in words:
            if d.textlength(line + ' ' + w, font=fS) > TW and line: d.text((x, ly), line, font=fS, fill='#d9ccb4'); ly += 26; line = w
            else: line = (line + ' ' + w).strip()
        d.text((x, ly), line, font=fS, fill='#d9ccb4')
    im.save(out, quality=92); print(out, im.size)
sheet(B, OUT, 'PRATHAMASHTAMI  ·  “THE SCALE”  ·  STORYBOARD v2')
COLS = 3
sheet(B[:15], OUT.replace('.jpg', '_part1.jpg'), 'STORYBOARD v2  ·  1 / 2'); sheet(B[15:], OUT.replace('.jpg', '_part2.jpg'), 'STORYBOARD v2  ·  2 / 2', 15)
