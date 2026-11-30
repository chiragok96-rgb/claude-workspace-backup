# Lay the Prathamashtami storyboard frames out as one labelled sheet, plus a two-part phone version.
import sys, os
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]; OUT = sys.argv[2]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts')
fT = ImageFont.truetype(os.path.join(F, 'CormorantGaramond.ttf'), 25); fT.set_variation_by_axes([600])
fS = ImageFont.truetype(os.path.join(F, 'CormorantGaramond-Italic.ttf'), 23); fS.set_variation_by_axes([500])
fH = ImageFont.truetype(os.path.join(F, 'Cinzel.ttf'), 44)
B = [
 ('0.6', '0.0–4.3', 'THE HOOK', 'First frame, already lit: dawn through a lattice window falls on one child only, the eldest, in his new kurta, standing in a lotus jhoti. The younger kneels at the edge of the light, in shade, watching. “For the younger ones… the most unfair day of the year.”'),
 ('2.8', '0.2–4.3', 'THE UNFAIR LIGHT', 'The sun-patch with the window bars’ shadows; his long shadow; dust in the beams. Nothing moves but the light and his breathing.'),
 ('5.0', '4.5–5.7', 'PRATHAMASHTAMI', 'The day’s name is gilded into the wall as it is spoken (Noto Serif Oriya, gold).'),
 ('6.6', '5.8–7.7', 'GIFT 1 · NEW DRESS', '“Nua dress — badanka pain.” The new clothes, tied with a red thread, land in the light beside him. The patch narrows round him.'),
 ('8.8', '7.9–10.1', 'GIFT 2 · THE BHARA', '“Mamu-ghara bhara — for the eldest.” The uncle’s bhara, two baskets of fruit and new cloth on a bamboo pole, lands in the light. The pole is the film’s spine.'),
 ('11.8', '10.3–13.4', 'GIFT 3 · ENDURI', 'The camera pushes to a brass plate of enduri pitha in turmeric leaf, steaming. For the eldest too. Three gifts, three quick landings.'),
 ('14.4', '13.6–15.2', '“AND THE YOUNGER?”', 'The camera drifts to her. Her face is lit only by spill.'),
 ('16.0', '15.3–16.5', 'SHE LOOKS UP', '“She keeps looking.” Her gaze lifts, and the camera lifts with it.'),
 ('17.3', '16.3–18.0', 'BRIDGE · THE CRANE UP', 'The camera rises up the mud wall, past the window, over the thatch edge into the sunrise. The style changes inside the clear sky: no cut, no dissolve.'),
 ('18.5', '17.5–19.0', 'SRIMANDIR AT SUNRISE', '“Even to Mahaprabhu…” Soft watercolour dawn: the rekha deula, Nilachakra, flag, the wall and the Singhadwara.'),
 ('20.3', '19.0–21.0', 'THE BHARA ARRIVES', '“…the bhara comes from Niali.” We push toward the gate. Bhara-bearers on the Bada Danda: the same pole, the same baskets. (No deity face shown: sources disagree on which deity receives the Niali bhara.)'),
 ('21.3', '20.6–22.1', 'BRIDGE · INTO THE CLOTH', 'We go in on the nearest carrier’s white kurta until the lens is all cloth. That cloth is Aai’s white sari, and we draw back out of it. No wipe, no edge.'),
 ('22.4', '21.5–23.3', '“WHY ONLY THE ELDEST?”', 'A paddy bund at golden hour. Aai rests her hand on the boy’s head. The question hangs in the light.'),
 ('25.8', '23.6–27.2', 'AAI SAYS', 'The low sun throws the boy’s shadow along the path, and the shadow already carries a loaded pole. He has nothing on his shoulders; his shadow has.'),
 ('28.8', '27.4–30.4', '“ONE DAY HE WILL CARRY IT”', 'The sun sinks and the sky turns amber; the shadow lengthens. The camera begins to pan away from them.'),
 ('30.9', '30.6–32.3', 'BRIDGE · THE BANYAN', 'A banyan trunk passes the lens; behind it, the man, the same pole, walks out. “And he truly did.” Years pass behind a tree.'),
 ('33.8', '32.6–36.4', 'THE FIRST SALARY', '“Who bought Maa’s sari?” A sari folds into his front basket; the pole bends a little more. “The eldest.”'),
 ('40.3', '36.5–40.7', 'THE FEES · “THAT ELDEST”', 'A slate (ଅ ଆ ଇ) and two copies join the load. On every “bada” the light closes softly round him (three different beats: the sari glows, the slate glows, his head is haloed).'),
 ('42.0', '41.0–43.8', 'HIS OWN WISH', 'A small brass lamp, his own wish, glows in the back basket. Then he covers it with cloth: “later.”'),
 ('44.6', '43.9–46.6', 'HOME FIRST', 'A hut ahead lights its door and window. He lifts his head toward it.'),
 ('46.6', '46.2–47.6', 'BRIDGE · THE DOORWAY’S LIGHT', 'The lit doorway blooms warm gold and floods the frame; we come out of the glow into the lamp-lit dark of the next shot.'),
 ('48.0', '46.95–49.4', '“WHAT DOES HE GET?”', 'Macro: his open palm, empty. Out-of-focus lamps. It answers the hook: three heaped gifts then, almost nothing now.'),
 ('52.9', '49.4–53.5', 'ONE DRESS, TWO ENDURI', '“One new dress a year, and two pieces of enduri.” The same dress, small, and two parcels land on his palm.'),
 ('54.6', '53.8–55.2', 'BRIDGE · UP HIS ARM', '“Such is the eldest—” The camera runs along his arm: forearm, cuff, sleeve, shoulder, the gamchha under the pole. (The quickest move in the film.)'),
 ('56.9', '55.2–59.3', 'FIRST IN BIRTH · DUTY · SACRIFICE', 'We travel along the bamboo; three words are inlaid in gold and light up on their spoken words: ଜନ୍ମ · ଦାୟିତ୍ୱ · ତ୍ୟାଗ.'),
 ('59.3', '59.0–60.6', 'BRIDGE · DOWN INTO THE LAMP', 'At the pole’s end the camera goes down the rope into the basket’s glow, then pulls back out of that glow into the night courtyard.'),
 ('61.2', '59.5–62.9', 'THE MIRROR', 'Night, the same courtyard. She stands where she once knelt, in shade, watching him. “As a child it felt unfair… growing up, I understood.”'),
 ('64.5', '62.9–65.9', 'LOAD → TRUST', '“That load was never a gift; it was trust (bharasa).” The sari, slate and wish rise as gold motes; the two baskets become two brass lamps; the light reaches her.'),
 ('66.0', '65.8–67.3', 'BRIDGE · TILT TO THE FLOOR', 'The camera tilts from the wall down to the floor of the same courtyard.'),
 ('68.5', '66.4–70.6', 'THE LIGHT HOLDS BOTH', 'From above: the lotus jhoti lit by his two lamps; two hands, two enduri, one each. “Send this to the eldest of your home.” Loop: the floor tilts back up to the dawn window of frame 1.'),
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
        d.text((x, y + TH + 8), f'{k + 1 + n0:02d}  ·  {span} s', font=fT, fill='#e7b45a'); d.text((x, y + TH + 36), med, font=fT, fill='#b98f52')
        words, line, ly = txt.split(), '', y + TH + 70
        for w in words:
            if d.textlength(line + ' ' + w, font=fS) > TW and line: d.text((x, ly), line, font=fS, fill='#d9ccb4'); ly += 26; line = w
            else: line = (line + ' ' + w).strip()
        d.text((x, ly), line, font=fS, fill='#d9ccb4')
    im.save(out, quality=92); print(out, im.size)
sheet(B, OUT, 'PRATHAMASHTAMI  ·  “BHARA”  ·  STORYBOARD v1')
COLS = 3
sheet(B[:15], OUT.replace('.jpg', '_part1.jpg'), 'STORYBOARD v1  ·  1 / 2'); sheet(B[15:], OUT.replace('.jpg', '_part2.jpg'), 'STORYBOARD v1  ·  2 / 2', 15)
