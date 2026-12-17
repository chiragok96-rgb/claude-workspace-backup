// ── Pattachitra figures. Built the way the chitrakar builds: flat mineral colour laid first,
// the fine black line last, no shading anywhere. Feet at (0,0), crown near y = -1040.
import { PIG, paint, line, dots, rosette, petal, along, bez, face } from './patta.js';

// ── MA LAKSHMI. Standing, facing right, towards him. Red sari with a gold border, the pallu
// over her far shoulder, a lotus in her raised hand, the mukuta of a goddess.
export function lakshmi(c, x, y, s, o = {}) {
  const SK = o.skin || '#d9a05c', RED = PIG.red, YEL = PIG.yel;
  const hand = o.hand || [150, -560];                      // where her near hand is
  c.save(); c.translate(x, y); c.scale(s, s);

  // her feet, below the hem
  paint(c, k => { k.moveTo(-54, -14); k.quadraticCurveTo(-62, 2, -36, 4); k.lineTo(16, 4);
    k.quadraticCurveTo(26, -4, 2, -16); k.closePath(); }, SK, { lw: 1.8 });
  paint(c, k => { k.moveTo(10, -14); k.quadraticCurveTo(2, 2, 28, 4); k.lineTo(80, 4);
    k.quadraticCurveTo(90, -4, 66, -16); k.closePath(); }, SK, { lw: 1.8 });

  // the sari, falling straight with a slight flare, gold at the hem
  const sari = k => { k.moveTo(-96, -520);
    k.bezierCurveTo(-116, -400, -124, -220, -106, -26);
    k.quadraticCurveTo(0, -46, 108, -26);
    k.bezierCurveTo(124, -220, 116, -400, 96, -520); k.closePath(); };
  paint(c, sari, RED);
  for (let i = 0; i < 7; i++) line(c, k => { k.moveTo(-72 + i * 24, -506);
    k.bezierCurveTo(-80 + i * 26, -380, -88 + i * 28, -200, -90 + i * 30, -40); }, 1.5);
  paint(c, k => { k.moveTo(-106, -26); k.quadraticCurveTo(0, -46, 108, -26);
    k.lineTo(108, 2); k.quadraticCurveTo(0, -18, -106, 2); k.closePath(); }, YEL, { lw: 1.4 });
  dots(c, along([-92, -12], [94, -12], 11), 2.4, RED);

  // the torso and the choli
  paint(c, k => { k.moveTo(-82, -520); k.bezierCurveTo(-96, -600, -90, -676, -74, -726);
    k.quadraticCurveTo(-14, -762, 44, -734); k.bezierCurveTo(68, -682, 82, -600, 82, -520); k.closePath(); }, SK);
  paint(c, k => { k.moveTo(-80, -636); k.bezierCurveTo(-88, -680, -84, -708, -72, -726);
    k.quadraticCurveTo(-14, -762, 44, -734); k.bezierCurveTo(58, -704, 66, -672, 68, -636);
    k.quadraticCurveTo(0, -656, -80, -636); k.closePath(); }, RED, { lw: 1.8 });
  paint(c, k => { k.moveTo(-92, -540); k.quadraticCurveTo(0, -562, 92, -540);   // the waist band
    k.lineTo(94, -506); k.quadraticCurveTo(0, -528, -94, -506); k.closePath(); }, YEL, { lw: 1.6 });

  // the pallu, over the far shoulder and down her back — THE CARRIER HANGS ON THIS LINE
  paint(c, k => { k.moveTo(-70, -730); k.bezierCurveTo(-130, -690, -156, -540, -148, -330);
    k.bezierCurveTo(-146, -230, -132, -150, -116, -96);
    k.lineTo(-86, -112); k.bezierCurveTo(-102, -180, -112, -270, -112, -360);
    k.bezierCurveTo(-112, -520, -96, -660, -52, -700); k.closePath(); }, YEL, { lw: 1.8 });
  dots(c, bez([-132, -700], [-146, -540], [-136, -300], [-102, -104], 9), 2.6, RED);

  // the near arm, reaching down and forward — this is the hand that puts the ladle down
  {                                                        // upper arm, elbow, forearm
    const ex = (62 + hand[0]) / 2 + 34, ey = (-722 + hand[1]) / 2 - 18;
    paint(c, k => { k.moveTo(48, -736); k.quadraticCurveTo(ex + 20, ey - 20, hand[0] - 4, hand[1] - 16);
      k.quadraticCurveTo(hand[0] + 6, hand[1] + 6, hand[0] - 30, hand[1] + 10);
      k.quadraticCurveTo(ex - 16, ey + 18, 18, -700); k.closePath(); }, SK, { lw: 2 });
  }
  paint(c, k => k.ellipse(hand[0] - 16, hand[1] + 2, 17, 12, .4, 0, 7), SK, { lw: 1.6 });
  // the far arm, bent at the elbow and held OUT to the side, the lotus resting in the open
  // palm at waist height. It was up beside her crown before and read as a flower growing out
  // from behind her head, which is not what a hand holding a lotus looks like.
  paint(c, k => { k.moveTo(-72, -716); k.bezierCurveTo(-120, -704, -156, -666, -166, -606);
    k.lineTo(-128, -598); k.bezierCurveTo(-120, -646, -96, -680, -48, -692); k.closePath(); }, SK, { lw: 2 });
  paint(c, k => k.ellipse(-152, -592, 22, 15, -.25, 0, 7), SK, { lw: 1.6 });
  line(c, k => { k.moveTo(-160, -604); k.lineTo(-186, -642); }, 3.4, PIG.greenD || '#2f5d2a');
  rosette(c, -196, -664, 42, 8, PIG.white, RED, { lw: 1.6 });
  rosette(c, -196, -664, 22, 6, RED, YEL, { lw: 1.3 });
  dots(c, [[16, -700], [26, -694], [36, -690]], 2.6, YEL);
  dots(c, [[-48, -700], [-58, -694], [-68, -690]], 2.6, YEL);

  // necklaces
  line(c, k => { k.moveTo(-54, -724); k.quadraticCurveTo(-8, -686, 36, -726); }, 2);
  dots(c, bez([-54, -724], [-36, -696], [10, -692], [36, -726], 9), 3, YEL);
  line(c, k => { k.moveTo(-62, -716); k.quadraticCurveTo(-8, -652, 46, -720); }, 2);

  // neck, head in profile to the right, hair, crown
  paint(c, k => { k.moveTo(-24, -734); k.lineTo(-22, -792); k.lineTo(16, -792); k.lineTo(20, -734); k.closePath(); }, SK);
  paint(c, k => { k.moveTo(-58, -872); k.bezierCurveTo(-96, -828, -100, -762, -84, -716);
    k.lineTo(-58, -732); k.bezierCurveTo(-70, -776, -60, -828, -38, -858); k.closePath(); }, PIG.black, { lw: 1.4 });
  c.save(); c.translate(6, -836); c.scale(.94, .94); face(c, { skin: SK, tilak: RED }); c.restore();
  paint(c, k => k.arc(-32, -812, 10, 0, 7), YEL, { lw: 1.4 });
  // the mukuta
  paint(c, k => { k.moveTo(-56, -904); k.bezierCurveTo(-58, -946, -38, -998, -12, -1036);
    k.lineTo(6, -1036); k.bezierCurveTo(32, -998, 40, -946, 38, -904); k.closePath(); }, YEL);
  for (const yy of [-926, -954, -982]) line(c, k => { k.moveTo(-54, yy); k.quadraticCurveTo(-8, yy - 8, 36, yy); }, 1.6);
  dots(c, along([-48, -940], [30, -940], 6), 2.6, RED);
  dots(c, along([-38, -968], [22, -968], 5), 2.6, PIG.white);
  paint(c, k => { k.moveTo(-58, -902); k.quadraticCurveTo(-8, -920, 40, -902);
    k.lineTo(44, -884); k.quadraticCurveTo(-8, -902, -62, -884); k.closePath(); }, RED, { lw: 1.6 });
  petal(c, -3, -1052, 34, 16, -1.571, PIG.white, { lw: 1.4 });
  c.restore();
}

// ── MAHAPRABHU on the ratnavedi. Flat, frontal, arms short and thick so the silhouette stays
// one mass. This is the figure that worked; it is reused here, not redrawn.
export function jagannath(c, x, y, s) {
  c.save(); c.translate(x, y); c.scale(s, s);
  // the trunk — ONE broad column standing on the vedi, not a ball on a small body. It reaches
  // y = 480 in these coords, so place him with y = (top of the vedi) - 480 * s and he stands
  // on it instead of floating above it.
  paint(c, p => { p.moveTo(-150, 120);
    p.bezierCurveTo(-170, 250, -178, 380, -174, 480);
    p.lineTo(174, 480);
    p.bezierCurveTo(178, 380, 170, 250, 150, 120); p.closePath(); }, PIG.black);
  // the arms: short blunt stumps straight out at shoulder height. This is the deity's own form.
  for (const d of [-1, 1]) paint(c, p => { p.moveTo(d * 128, 134);
    p.lineTo(d * 214, 124); p.lineTo(d * 218, 188); p.lineTo(d * 128, 200); p.closePath(); }, PIG.black);
  // the pitambara
  paint(c, p => { p.moveTo(-168, 316); p.bezierCurveTo(-80, 346, 80, 346, 168, 316);
    p.lineTo(174, 480); p.lineTo(-174, 480); p.closePath(); }, PIG.red);
  for (let k = 0; k < 11; k++) line(c, p => { p.moveTo(-150 + k * 30, 340); p.lineTo(-154 + k * 30, 478); }, 1.8, 'rgba(26,20,14,.5)');
  line(c, p => { p.moveTo(-170, 330); p.bezierCurveTo(-80, 360, 80, 360, 170, 330); }, 5, PIG.yel);
  // the head, sitting straight on the trunk
  paint(c, p => { p.ellipse(0, 0, 150, 158, 0, 0, 7); }, PIG.black);
  for (const d of [-1, 1]) {
    paint(c, p => { p.ellipse(d * 62, -18, 54, 54, 0, 0, 7); }, PIG.white);
    paint(c, p => { p.ellipse(d * 62, -18, 27, 27, 0, 0, 7); }, PIG.black);
    line(c, p => { p.ellipse(d * 62, -18, 56, 56, 0, 0, 7); }, 4, PIG.red);
  }
  paint(c, p => { p.moveTo(0, -102); p.lineTo(14, -16); p.lineTo(-14, -16); p.closePath(); }, PIG.white);
  line(c, p => { p.moveTo(-52, 64); p.bezierCurveTo(-18, 86, 18, 86, 52, 64); }, 6, PIG.red);
  line(c, p => { p.ellipse(0, 0, 150, 158, 0, 0, 7); }, 4);
  // the chita on the brow
  paint(c, p => { p.moveTo(-30, -112); p.bezierCurveTo(-22, -74, 22, -74, 30, -112);
    p.bezierCurveTo(16, -92, -16, -92, -30, -112); p.closePath(); }, PIG.white, { lw: 1.4 });
  // gold palms at the ends of the arms
  for (const d of [-1, 1]) {
    paint(c, p => { p.ellipse(d * 222, 156, 30, 34, 0, 0, 7); }, PIG.yel, { lw: 2.2 });
    line(c, p => { p.moveTo(d * 222, 136); p.lineTo(d * 222, 176); }, 1.6);
  }
  // the mukuta
  paint(c, p => { p.moveTo(-132, -92); p.bezierCurveTo(-120, -168, -70, -222, 0, -240);
    p.bezierCurveTo(70, -222, 120, -168, 132, -92);
    p.bezierCurveTo(70, -126, -70, -126, -132, -92); p.closePath(); }, PIG.yel, { lw: 2.2 });
  for (const dx of [-74, 0, 74]) petal(c, dx, -206, 20, 12, -1.571, PIG.red, { lw: 1.4 });
  dots(c, [[-96, -150], [-48, -176], [0, -186], [48, -176], [96, -150]], 4, PIG.red);
  // the garland, hanging from both shoulders down over the trunk
  for (const r of [0, 1]) {
    const yy = 160 + r * 34, dp = 300 + r * 46;
    line(c, p => { p.moveTo(-122, yy); p.bezierCurveTo(-70, dp, 70, dp, 122, yy); }, 2.4);
    dots(c, bez([-122, yy], [-70, dp], [70, dp], [122, yy], 13), 8, r ? PIG.white : PIG.yel);
  }
  c.restore();
}
