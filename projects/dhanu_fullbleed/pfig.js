// ── Pattachitra figures. Built the way the chitrakar builds: flat mineral colour laid first,
// the fine black line last, no shading anywhere. Feet at (0,0), crown near y = -1040.
import { PIG, paint, line, dots, rosette, petal, along, bez, face } from './patta.js';

// ── MA LAKSHMI. Standing, facing right, towards him. Red sari with a gold border, the pallu
// over her far shoulder, a lotus in her raised hand, the mukuta of a goddess.
export function lakshmi(c, x, y, s, o = {}) {
  const SK = o.skin || '#d9a05c', RED = o.cloth || PIG.red, YEL = PIG.yel;
  const crown = o.crown !== false, lotus = o.lotus !== false;
  const hand = o.hand || [150, -560];                      // where her near hand is
  // o.flip draws her facing left instead of right — the same woman, turned round
  c.save(); c.translate(x, y); c.scale(o.flip ? -s : s, s);

  // her legs and feet, below the hem. The hem is cut high enough that the step is actually seen —
  // a sari that reaches the floor hides the walk and she only looks like she is sliding.
  {
    const ph = o.step || 0, sw = Math.sin(ph) * 30, li = Math.max(0, Math.sin(ph)) * 13;
    c.save(); c.translate(sw, -li);
    paint(c, k => { k.moveTo(-46, -74); k.lineTo(-18, -74); k.lineTo(-12, -16);
      k.quadraticCurveTo(26, -6, 16, 4); k.lineTo(-36, 4);
      k.quadraticCurveTo(-62, 2, -54, -16); k.closePath(); }, SK, { lw: 1.8 });
    c.restore();
    const li2 = Math.max(0, -Math.sin(ph)) * 13;
    c.save(); c.translate(-sw, -li2);
    paint(c, k => { k.moveTo(30, -74); k.lineTo(58, -74); k.lineTo(66, -16);
      k.quadraticCurveTo(90, -6, 80, 4); k.lineTo(28, 4);
      k.quadraticCurveTo(2, 2, 10, -16); k.closePath(); }, SK, { lw: 1.8 });
    c.restore();
  }

  // the sari, falling straight with a slight flare, gold at the hem
  const sw2 = Math.sin((o.step || 0)) * 13;
  const sari = k => { k.moveTo(-96, -520);
    k.bezierCurveTo(-116 + sw2, -400, -124 + sw2 * 1.6, -230, -106 + sw2 * 2, -88);
    k.quadraticCurveTo(sw2 * 2, -108, 108 + sw2 * 2, -88);
    k.bezierCurveTo(124 + sw2 * 1.6, -230, 116 + sw2, -400, 96, -520); k.closePath(); };
  paint(c, sari, RED);
  for (let i = 0; i < 7; i++) line(c, k => { k.moveTo(-72 + i * 24, -506);
    k.bezierCurveTo(-80 + i * 26, -380, -88 + i * 28, -220, -90 + i * 30, -100); }, 1.5);
  paint(c, k => { k.moveTo(-106, -88); k.quadraticCurveTo(0, -108, 108, -88);
    k.lineTo(108, -60); k.quadraticCurveTo(0, -80, -106, -60); k.closePath(); }, YEL, { lw: 1.4 });
  dots(c, along([-92, -74], [94, -74], 11), 2.4, RED);

  // the torso and the choli
  paint(c, k => { k.moveTo(-82, -520); k.bezierCurveTo(-96, -600, -90, -676, -74, -726);
    k.quadraticCurveTo(-14, -762, 44, -734); k.bezierCurveTo(68, -682, 82, -600, 82, -520); k.closePath(); }, SK);
  // the choli, reaching the waistband — no bare midriff on any woman in this film
  paint(c, k => { k.moveTo(-82, -548); k.bezierCurveTo(-92, -640, -84, -708, -72, -726);
    k.quadraticCurveTo(-14, -762, 44, -734); k.bezierCurveTo(60, -700, 70, -640, 72, -548);
    k.quadraticCurveTo(0, -568, -82, -548); k.closePath(); }, RED, { lw: 1.8 });
  // the pallu drawn across the chest and over the near shoulder
  paint(c, k => { k.moveTo(-84, -560); k.bezierCurveTo(-72, -640, -30, -712, 46, -744);
    k.lineTo(62, -700); k.bezierCurveTo(-4, -670, -38, -616, -46, -552); k.closePath(); }, YEL, { lw: 1.6 });
  dots(c, bez([-70, -566], [-50, -634], [-6, -690], [54, -722], 8), 2.4, RED);
  paint(c, k => { k.moveTo(-92, -540); k.quadraticCurveTo(0, -562, 92, -540);   // the waist band
    k.lineTo(94, -506); k.quadraticCurveTo(0, -528, -94, -506); k.closePath(); }, YEL, { lw: 1.6 });

  // the pallu, over the far shoulder and down her back — THE CARRIER HANGS ON THIS LINE
  paint(c, k => { k.moveTo(-70, -730); k.bezierCurveTo(-130, -690, -156, -540, -148, -330);
    k.bezierCurveTo(-146, -230, -132, -150, -116, -96);
    k.lineTo(-86, -112); k.bezierCurveTo(-102, -180, -112, -270, -112, -360);
    k.bezierCurveTo(-112, -520, -96, -660, -52, -700); k.closePath(); }, YEL, { lw: 1.8 });
  dots(c, bez([-132, -700], [-146, -540], [-136, -300], [-102, -104], 9), 2.6, RED);

  // ── the near arm. It is two bones, not a rubber band. Earlier the shape simply ran from the
  // shoulder to wherever o.hand pointed, so a far target stretched the arm to half again its
  // length and a near one folded it to a stub — on a goddess that reads as a drawing error, not
  // as a style. Now the reach is clamped to what an arm of this body can do and the elbow is
  // solved, so every pose in the film gets the same arm.
  const WR = armAt(hand);
  {
    const [S, E, H] = WR;
    const n = (a, b) => { const dx = b[0]-a[0], dy = b[1]-a[1], d = Math.hypot(dx,dy) || 1;
      return [-dy/d, dx/d]; };
    const n1 = n(S, E), n2 = n(E, H);
    const o = (p, nn, w) => [p[0] + nn[0]*w, p[1] + nn[1]*w];
    const A = o(S,n1,30), B = o(E,n1,23), C = o(E,n2,23), D = o(H,n2,16);
    const A2 = o(S,n1,-26), B2 = o(E,n1,-21), C2 = o(E,n2,-21), D2 = o(H,n2,-15);
    paint(c, k => {
      k.moveTo(A[0], A[1]);
      k.quadraticCurveTo((A[0]+B[0])/2 + n1[0]*4, (A[1]+B[1])/2 + n1[1]*4, B[0], B[1]);
      k.quadraticCurveTo(E[0] + (n1[0]+n2[0])*15, E[1] + (n1[1]+n2[1])*15, C[0], C[1]);
      k.lineTo(D[0], D[1]);
      k.quadraticCurveTo(H[0] + n2[0]*2, H[1] + n2[1]*2, D2[0], D2[1]);
      k.lineTo(C2[0], C2[1]);
      k.quadraticCurveTo(E[0] - (n1[0]+n2[0])*9, E[1] - (n1[1]+n2[1])*9, B2[0], B2[1]);
      k.quadraticCurveTo((A2[0]+B2[0])/2 - n1[0]*3, (A2[1]+B2[1])/2 - n1[1]*3, A2[0], A2[1]);
      k.closePath(); }, SK, { lw: 2 });
    const ang = Math.atan2(H[1]-E[1], H[0]-E[0]);
    paint(c, k => k.ellipse(H[0], H[1], 18, 13, ang, 0, 7), SK, { lw: 1.6 });
  }
  if (lotus) {
  // the far arm, bent at the elbow and held OUT to the side, the lotus resting in the open
  // palm at waist height. It was up beside her crown before and read as a flower growing out
  // from behind her head, which is not what a hand holding a lotus looks like.
  paint(c, k => { k.moveTo(-72, -716); k.bezierCurveTo(-120, -704, -156, -666, -166, -606);
    k.lineTo(-128, -598); k.bezierCurveTo(-120, -646, -96, -680, -48, -692); k.closePath(); }, SK, { lw: 2 });
  paint(c, k => k.ellipse(-152, -592, 22, 15, -.25, 0, 7), SK, { lw: 1.6 });
  line(c, k => { k.moveTo(-160, -604); k.lineTo(-186, -642); }, 3.4, PIG.greenD || '#2f5d2a');
  rosette(c, -196, -664, 42, 8, PIG.white, RED, { lw: 1.6 });
  rosette(c, -196, -664, 22, 6, RED, YEL, { lw: 1.3 });
  } else {                                                 // the arm simply down at her side
    paint(c, k => { k.moveTo(-72, -716); k.bezierCurveTo(-116, -680, -130, -576, -126, -466);
      k.lineTo(-94, -464); k.bezierCurveTo(-98, -570, -82, -668, -44, -694); k.closePath(); }, SK, { lw: 2 });
    paint(c, k => k.ellipse(-110, -442, 18, 13, .1, 0, 7), SK, { lw: 1.6 });
  }
  dots(c, [[16, -700], [26, -694], [36, -690]], 2.6, YEL);
  dots(c, [[-48, -700], [-58, -694], [-68, -690]], 2.6, YEL);

  // necklaces
  line(c, k => { k.moveTo(-54, -724); k.quadraticCurveTo(-8, -686, 36, -726); }, 2);
  dots(c, bez([-54, -724], [-36, -696], [10, -692], [36, -726], 9), 3, YEL);
  line(c, k => { k.moveTo(-62, -716); k.quadraticCurveTo(-8, -652, 46, -720); }, 2);

  // neck, head in profile to the right, hair, crown
  paint(c, k => { k.moveTo(-24, -734); k.lineTo(-22, -792); k.lineTo(16, -792); k.lineTo(20, -734); k.closePath(); }, SK);
  // the head group turns on the neck: o.bow lowers her face a few degrees. A bow is the only
  // movement of the head this figure is allowed — she is a goddess, not a puppet.
  c.save(); c.translate(0, -782); c.rotate(o.bow || 0); c.translate(0, 782);
  paint(c, k => { k.moveTo(-58, -872); k.bezierCurveTo(-96, -828, -100, -762, -84, -716);
    k.lineTo(-58, -732); k.bezierCurveTo(-70, -776, -60, -828, -38, -858); k.closePath(); }, PIG.black, { lw: 1.4 });
  c.save(); c.translate(6, -836); c.scale(.94, .94); face(c, { skin: SK, tilak: RED }); c.restore();
  paint(c, k => k.arc(-32, -812, 10, 0, 7), YEL, { lw: 1.4 });
  if (!crown) {                                            // a married woman's bun, not a mukuta
    paint(c, k => { k.moveTo(-60, -846);                   // hair over the crown of the head
      k.bezierCurveTo(-58, -896, -22, -920, 12, -914);
      k.bezierCurveTo(34, -910, 44, -884, 42, -856);
      k.quadraticCurveTo(-8, -874, -60, -846); k.closePath(); }, PIG.black, { lw: 1.6 });
    paint(c, k => { k.ellipse(-84, -860, 40, 36, -.3, 0, 7); }, PIG.black, { lw: 1.6 });
    dots(c, [[-84, -860], [-102, -838], [-66, -836]], 3.4, PIG.red);
    c.restore(); c.restore(); return;
  }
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

// ── the child, reaching. Dark blue, a yellow dhoti, a small mukuta with one peacock feather.
export function child(c, x, y, s, o = {}) {
  // o.skin / o.cloth recolour him, o.plain drops the mukuta and the peacock feather:
  // the same drawing serves a village boy as well as it serves the child it was made for.
  const SK = o.skin || '#3b4a7a', YEL = o.cloth || PIG.yel;
  c.save(); c.translate(x, y); c.scale(s, s);
  paint(c, k => { k.moveTo(-46, -12); k.quadraticCurveTo(-54, 4, -30, 6); k.lineTo(14, 6);
    k.quadraticCurveTo(22, -2, 2, -14); k.closePath(); }, SK, { lw: 1.8 });
  paint(c, k => { k.moveTo(8, -12); k.quadraticCurveTo(0, 4, 24, 6); k.lineTo(68, 6);
    k.quadraticCurveTo(76, -2, 56, -14); k.closePath(); }, SK, { lw: 1.8 });
  paint(c, k => { k.moveTo(-74, -300); k.bezierCurveTo(-92, -200, -94, -96, -82, -18);
    k.quadraticCurveTo(0, -36, 84, -18); k.bezierCurveTo(94, -96, 92, -200, 74, -300); k.closePath(); }, YEL, { lw: 2 });
  for (let i = 0; i < 5; i++) line(c, k => { k.moveTo(-50 + i * 26, -288); k.lineTo(-58 + i * 30, -34); }, 1.5);
  paint(c, k => { k.moveTo(-66, -300); k.bezierCurveTo(-78, -372, -70, -432, -54, -468);
    k.quadraticCurveTo(0, -494, 48, -470); k.bezierCurveTo(64, -432, 70, -372, 62, -300); k.closePath(); }, SK, { lw: 2 });
  paint(c, k => { k.moveTo(-60, -332); k.quadraticCurveTo(0, -352, 58, -332);
    k.lineTo(60, -300); k.quadraticCurveTo(0, -320, -62, -300); k.closePath(); }, YEL, { lw: 1.6 });
  // the raised arm — up for the butter, or bent in to his own mouth
  const h2 = o.hand2 || [132, -614];
  paint(c, k => { k.moveTo(44, -462);
    k.bezierCurveTo(96, -486, h2[0] - 10, h2[1] + 60, h2[0], h2[1]);
    k.lineTo(h2[0] - 36, h2[1] - 10);
    k.bezierCurveTo(h2[0] - 44, h2[1] + 46, 64, -516, 22, -492); k.closePath(); }, SK, { lw: 2 });
  paint(c, k => k.ellipse(h2[0] - 16, h2[1] - 24, 22, 18, -.3, 0, 7), SK, { lw: 1.6 });
  if (o.butter !== false) paint(c, k => k.ellipse(h2[0] - 6, h2[1] - 50, 21, 18, 0, 0, 7), PIG.white, { lw: 1.8 });
  paint(c, k => { k.moveTo(-50, -458); k.bezierCurveTo(-86, -430, -98, -378, -96, -330);
    k.lineTo(-64, -326); k.bezierCurveTo(-68, -374, -58, -416, -26, -436); k.closePath(); }, SK, { lw: 2 });
  paint(c, k => k.ellipse(-80, -310, 18, 14, .1, 0, 7), SK, { lw: 1.6 });
  // head, in profile to the right
  paint(c, k => { k.moveTo(-18, -468); k.lineTo(-16, -508); k.lineTo(14, -508); k.lineTo(16, -468); k.closePath(); }, SK);
  paint(c, k => { k.moveTo(-46, -578); k.bezierCurveTo(-76, -542, -78, -500, -64, -470);
    k.lineTo(-44, -482); k.bezierCurveTo(-54, -512, -46, -546, -30, -568); k.closePath(); }, PIG.black, { lw: 1.4 });
  c.save(); c.translate(4, -548); c.scale(.74, .74); face(c, { skin: SK, tilak: o.plain ? SK : PIG.yel }); c.restore();
  if (!o.plain) {
    paint(c, k => { k.moveTo(-42, -598); k.quadraticCurveTo(-4, -624, 34, -598);
      k.quadraticCurveTo(-4, -608, -42, -586); k.closePath(); }, YEL, { lw: 1.6 });
    line(c, k => { k.moveTo(-2, -612); k.quadraticCurveTo(24, -676, 10, -722); }, 3.4, '#2f5d2a');
    paint(c, k => { k.ellipse(8, -736, 15, 24, .2, 0, 7); }, '#2f7d8a', { lw: 1.6 });
    paint(c, k => { k.ellipse(8, -738, 7, 11, .2, 0, 7); }, PIG.yel, { lw: 1.2 });
  }
  c.restore();
}

// ── Two-bone arm. Shoulder is fixed; the upper arm and forearm have fixed lengths; the target
// is pulled onto the annulus the arm can actually reach, and the elbow is the circle
// intersection. Returns [shoulder, elbow, wrist] in figure coordinates.
const SHOULDER = [48, -736], UPPER = 228, FORE = 206;
export function armAt(hand) {
  const S = SHOULDER;
  let dx = hand[0] - S[0], dy = hand[1] - S[1];
  let d = Math.hypot(dx, dy) || 1;
  // Pulling this cap in made the elbow fold, and the fold is worse than the length. Left exactly
  // as it was in the cut that worked: the arm reaches, it does not bend to meet a short leash.
  const dmin = 196, dmax = UPPER + FORE - 14;            // never straight, never folded to a stub
  const dd = Math.max(dmin, Math.min(dmax, d));
  if (dd !== d) { dx *= dd / d; dy *= dd / d; d = dd; }
  const H = [S[0] + dx, S[1] + dy];
  const a = (UPPER * UPPER - FORE * FORE + d * d) / (2 * d);
  const h = Math.sqrt(Math.max(0, UPPER * UPPER - a * a));
  const ux = dx / d, uy = dy / d;
  // the elbow falls on the body side of the line, so the arm bends the way an arm bends
  const E = [S[0] + a * ux + h * uy, S[1] + a * uy - h * ux];
  return [S, E, H];
}
