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
  paint(c, k => { k.moveTo(62, -722);
    k.bezierCurveTo(112, -706, hand[0] - 30, hand[1] - 62, hand[0] - 2, hand[1] - 22);
    k.bezierCurveTo(hand[0] + 16, hand[1] + 2, hand[0] - 8, hand[1] + 28, hand[0] - 34, hand[1] + 14);
    k.bezierCurveTo(hand[0] - 62, hand[1] - 2, 86, -656, 22, -674); k.closePath(); }, SK, { lw: 2 });
  paint(c, k => k.ellipse(hand[0] - 16, hand[1] + 2, 22, 15, .4, 0, 7), SK, { lw: 1.6 });
  // the far arm, raised, with the lotus
  paint(c, k => { k.moveTo(-62, -714); k.bezierCurveTo(-118, -726, -168, -762, -186, -806);
    k.lineTo(-158, -824); k.bezierCurveTo(-138, -786, -96, -754, -40, -742); k.closePath(); }, SK, { lw: 2 });
  paint(c, k => k.ellipse(-176, -818, 22, 16, -.5, 0, 7), SK, { lw: 1.6 });
  line(c, k => { k.moveTo(-180, -828); k.lineTo(-196, -872); }, 3, PIG.greenD || '#2f5d2a');
  rosette(c, -202, -900, 34, 8, PIG.white, RED, { lw: 1.4 });
  rosette(c, -202, -900, 18, 6, RED, YEL, { lw: 1.2 });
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
  paint(c, p => { p.moveTo(-130, 128); p.bezierCurveTo(-146, 250, -138, 350, -118, 416);
    p.lineTo(118, 416); p.bezierCurveTo(138, 350, 146, 250, 130, 128); p.closePath(); }, PIG.black);
  for (const d of [-1, 1]) paint(c, p => { p.moveTo(d * 112, 148);
    p.bezierCurveTo(d * 164, 128, d * 196, 108, d * 218, 84);
    p.bezierCurveTo(d * 238, 116, d * 230, 152, d * 206, 164);
    p.bezierCurveTo(d * 176, 182, d * 142, 200, d * 102, 214); p.closePath(); }, PIG.black);
  paint(c, p => { p.moveTo(-124, 268); p.bezierCurveTo(-62, 296, 62, 296, 124, 268);
    p.lineTo(130, 416); p.lineTo(-130, 416); p.closePath(); }, PIG.red);
  for (let k = 0; k < 9; k++) line(c, p => { p.moveTo(-112 + k * 28, 292); p.lineTo(-116 + k * 28, 414); }, 1.8, 'rgba(26,20,14,.5)');
  paint(c, p => { p.ellipse(0, 0, 152, 162, 0, 0, 7); }, PIG.black);
  for (const d of [-1, 1]) {
    paint(c, p => { p.ellipse(d * 64, -16, 55, 55, 0, 0, 7); }, PIG.white);
    paint(c, p => { p.ellipse(d * 64, -16, 28, 28, 0, 0, 7); }, PIG.black);
    line(c, p => { p.ellipse(d * 64, -16, 57, 57, 0, 0, 7); }, 4, PIG.red);
  }
  paint(c, p => { p.moveTo(0, -104); p.lineTo(15, -14); p.lineTo(-15, -14); p.closePath(); }, PIG.white);
  line(c, p => { p.moveTo(-66, 70); p.bezierCurveTo(-22, 98, 22, 98, 66, 70); }, 6, PIG.red);
  line(c, p => { p.ellipse(0, 0, 152, 162, 0, 0, 7); }, 4);
  c.restore();
}
