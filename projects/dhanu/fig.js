// ── The women of this film, drawn as one continuous profile contour.
// The dignity comes from the silhouette and the light, not from detail: a goddess is read at a
// distance, in profile, rim-lit on her front edge, with a gold selvedge and almost no face.
// Feet sit at (x,y); the figure is `h` tall; she faces +x unless flip is set.
import { W, H, clamp, lerp, hh, mk } from './common.js';

let BUF, BX, RIM, RX;
const S = 1400, OX = 700, OY = 1180;              // the figure layer, and where her feet land on it

// the outline of a draped woman in profile, in units where she is 1000 tall and her feet are at 0
function silhouette(f, o) {
  const kneel = o.kneel || 0, lean = o.lean || 0;
  const p = new Path2D();
  const hemF = 124 - kneel * 12, hemB = -142 - kneel * 60, base = -kneel * 150;
  p.moveTo(hemF, base);
  p.bezierCurveTo(112, -190, 94, -330, 80, -430);                // the saree, falling to her feet
  p.bezierCurveTo(70, -500, 66, -548, 68, -600);                 // her waist
  p.bezierCurveTo(70, -666, 76, -706, 72, -760);                 // her shoulder, in front
  // The profile, by its real landmarks. Without a brow ridge, a projecting nose, a philtrum,
  // two lips, a chin point and a jaw angle there is no structure, and no structure reads as
  // no face however carefully the rest is drawn.
  p.bezierCurveTo(68, -776, 56, -780, 48, -790);                 // the neck, in front
  p.bezierCurveTo(44, -800, 46, -807, 54, -811);                 // under the jaw
  p.bezierCurveTo(64, -815, 75, -816, 79, -822);                 // the chin, with a point to it
  p.bezierCurveTo(81, -827, 75, -830, 70, -833);                 // the crease under the lip
  p.bezierCurveTo(76, -836, 83, -838, 82, -842);                 // the lower lip
  p.bezierCurveTo(81, -845, 76, -847, 73, -848);                 // the mouth
  p.bezierCurveTo(77, -851, 82, -853, 81, -856);                 // the upper lip
  p.bezierCurveTo(79, -860, 73, -862, 71, -865);                 // the philtrum, to the nose base
  p.bezierCurveTo(81, -868, 92, -871, 95, -877);                 // the nose, properly projecting
  p.bezierCurveTo(91, -889, 68, -895, 58, -903);                 // the bridge, dipping in
  p.bezierCurveTo(61, -908, 64, -911, 65, -916);                 // the brow ridge
  p.bezierCurveTo(63, -927, 59, -935, 54, -945);                 // the forehead, near vertical
  p.bezierCurveTo(44, -961, 22, -975, -2, -973);                 // the crown of her head
  p.bezierCurveTo(-34, -958, -52, -928, -54, -892);              // the back of her head
  p.bezierCurveTo(-56, -858, -46, -838, -38, -824);              // her nape
  p.bezierCurveTo(-58, -802, -82, -792, -94, -768);              // the far shoulder
  p.bezierCurveTo(-112, -706, -124 - lean * 14, -580, -130 - lean * 18, -450);
  p.bezierCurveTo(-136, -310, -140, -160, hemB, base);           // the pallu down her back
  p.closePath();
  return p;
}

export function figure(c, x, y, h, o = {}) {
  const a = o.a == null ? 1 : o.a;
  if (a <= .005) return;
  const s = h / 1000, flip = o.flip ? -1 : 1;
  const saree = o.saree || ['#b02018', '#6f110d'], gold = o.gold || '#e3b451';
  const skin = o.skin || '#c08458';
  if (!BUF) { BUF = mk(S, S); BX = BUF.getContext('2d'); RIM = mk(S, S); RX = RIM.getContext('2d'); }
  BX.setTransform(1, 0, 0, 1, 0, 0); BX.globalCompositeOperation = 'source-over';
  BX.globalAlpha = 1; BX.clearRect(0, 0, S, S);
  BX.translate(OX, OY); BX.scale(s, s);

  const sil = silhouette(BX, o);
  // the cloth: a weave that darkens toward her back, so she has a front and a back
  const cg = BX.createLinearGradient(-110, 0, 100, 0);
  cg.addColorStop(0, saree[1]); cg.addColorStop(.62, saree[0]); cg.addColorStop(1, saree[0]);
  BX.fillStyle = cg; BX.fill(sil);
  BX.save(); BX.clip(sil);
  BX.globalAlpha = .20; BX.strokeStyle = 'rgba(48,6,4,.9)'; BX.lineWidth = 3;
  for (let k = 0; k < 9; k++) { BX.beginPath();                     // the pleats
    BX.moveTo(-74 + k * 20, -470); BX.bezierCurveTo(-78 + k * 22, -300, -86 + k * 25, -150, -92 + k * 27, -4);
    BX.stroke(); }
  BX.globalAlpha = 1;
  BX.fillStyle = gold; BX.fillRect(-160, -48, 300, 28);             // the gold border at the hem
  BX.fillStyle = 'rgba(96,14,10,.9)'; BX.fillRect(-160, -20, 300, 8);
  BX.restore();

  // her face, in the small amount it needs
  BX.save(); BX.beginPath();
  BX.moveTo(46, -792); BX.bezierCurveTo(40, -806, 52, -820, 62, -828);
  BX.bezierCurveTo(70, -838, 70, -842, 74, -850);
  BX.bezierCurveTo(78, -858, 88, -864, 84, -874);
  BX.bezierCurveTo(80, -886, 68, -888, 64, -896);
  BX.bezierCurveTo(62, -906, 58, -916, 50, -928);
  BX.bezierCurveTo(18, -938, -4, -910, -2, -860);
  BX.bezierCurveTo(0, -818, 24, -788, 46, -792);
  BX.closePath();
  const fgd = BX.createLinearGradient(-10, 0, 84, 0);
  fgd.addColorStop(0, '#8d5733'); fgd.addColorStop(.7, skin); fgd.addColorStop(1, '#e0ad7c');
  BX.fillStyle = fgd; BX.fill();
  // the socket: a soft shadow so the eye sits IN the head rather than on it
  BX.save(); BX.globalAlpha *= .4; BX.fillStyle = '#6b3d22';
  BX.beginPath(); BX.ellipse(41, -898, 20, 11, -.12, 0, 7); BX.fill(); BX.restore();
  BX.fillStyle = '#f4e6d2';                                                    // the white of it
  BX.beginPath(); BX.ellipse(43, -897, 13.5, 7.4, -.13, 0, 7); BX.fill();
  BX.fillStyle = '#2a1a0e';                                                    // iris, set forward
  BX.beginPath(); BX.ellipse(48, -897, 5.9, 6.1, 0, 0, 7); BX.fill();
  BX.fillStyle = '#0d0805';
  BX.beginPath(); BX.ellipse(49, -897, 2.8, 2.9, 0, 0, 7); BX.fill();
  BX.fillStyle = 'rgba(255,246,228,.85)';
  BX.beginPath(); BX.ellipse(46, -900, 1.6, 1.6, 0, 0, 7); BX.fill();          // a catchlight
  BX.strokeStyle = 'rgba(26,14,6,.92)'; BX.lineWidth = 3.0; BX.lineCap = 'round';
  BX.beginPath(); BX.moveTo(30, -899);                                         // the upper lid
  BX.quadraticCurveTo(43, -907, 56, -896); BX.stroke();
  BX.strokeStyle = 'rgba(26,14,6,.45)'; BX.lineWidth = 1.8;
  BX.beginPath(); BX.moveTo(32, -893);                                         // the lower lid
  BX.quadraticCurveTo(43, -888, 55, -895); BX.stroke();
  BX.strokeStyle = 'rgba(30,18,8,.8)'; BX.lineWidth = 4.2;                     // the brow
  BX.beginPath(); BX.moveTo(19, -911); BX.quadraticCurveTo(39, -921, 56, -913); BX.stroke();
  BX.strokeStyle = 'rgba(96,44,26,.55)'; BX.lineWidth = 2.2;                   // the mouth line
  BX.beginPath(); BX.moveTo(74, -848); BX.quadraticCurveTo(62, -846, 52, -849); BX.stroke();
  BX.save(); BX.globalAlpha *= .5; BX.strokeStyle = '#6b3d22'; BX.lineWidth = 2;
  BX.beginPath(); BX.moveTo(66, -864);                                         // the nostril
  BX.quadraticCurveTo(74, -861, 78, -866); BX.stroke();
  BX.restore();
  BX.fillStyle = '#c4201a';
  BX.beginPath(); BX.ellipse(34, -946, 6, 6, 0, 0, 7); BX.fill();              // sindoor, at the parting
  BX.strokeStyle = gold; BX.lineWidth = 2.4;
  BX.beginPath(); BX.arc(88, -869, 8, -1.4, 2.2); BX.stroke();                 // the nose ring
  BX.restore();

  // the pallu drawn over her crown and down behind her — one gold edge frames the face
  BX.save();
  const pv = new Path2D();
  pv.moveTo(50, -928);
  pv.bezierCurveTo(38, -956, 14, -972, -10, -968);
  pv.bezierCurveTo(-46, -962, -70, -926, -74, -874);
  pv.bezierCurveTo(-82, -806, -98, -706, -106, -600);
  pv.lineTo(-62, -592);
  pv.bezierCurveTo(-54, -700, -42, -800, -30, -850);
  pv.bezierCurveTo(-18, -900, 18, -920, 50, -928);
  pv.closePath();
  BX.fillStyle = saree[0]; BX.fill(pv);
  BX.strokeStyle = gold; BX.lineWidth = 7;
  BX.beginPath();
  BX.moveTo(48, -926); BX.bezierCurveTo(16, -918, -20, -898, -30, -848);
  BX.bezierCurveTo(-42, -798, -54, -696, -62, -592); BX.stroke();
  BX.restore();

  // her arm: short, bent, the hand resting at her waist. A long arm makes her a puppet.
  if (o.arm !== 0) {
    // Shorter, with a real elbow, the hand at her waist — not a tube down to the hip.
    // Upper arm and forearm are drawn separately so the limb TAPERS to the wrist.
    // She faces +x. A resting arm hangs with the elbow slightly BEHIND the shoulder line and
    // the forearm angling FORWARD to the hand at her waist. Putting the elbow in front and
    // bringing the hand back bends the joint backwards - that is the inverted hand.
    const sh = [34, -754], el = o.elbow || [26, -636], hd = o.hand || [84, -556];
    BX.lineCap = 'round'; BX.lineJoin = 'round';
    BX.strokeStyle = skin; BX.lineWidth = 32;                        // upper arm
    BX.beginPath(); BX.moveTo(sh[0], sh[1]); BX.lineTo(el[0], el[1]); BX.stroke();
    BX.lineWidth = 25;                                               // forearm, slimmer
    BX.beginPath(); BX.moveTo(el[0], el[1]); BX.lineTo(hd[0], hd[1]); BX.stroke();
    BX.strokeStyle = saree[1]; BX.lineWidth = 38;                    // the sleeve of her blouse
    BX.beginPath(); BX.moveTo(sh[0], sh[1]);
    BX.lineTo(lerp(sh[0], el[0], .50), lerp(sh[1], el[1], .50)); BX.stroke();
    BX.fillStyle = skin;                                             // the hand itself, at rest
    BX.beginPath(); BX.ellipse(hd[0] - 2, hd[1] - 12, 15, 20, -.26, 0, 7); BX.fill();
    for (let i = 0; i < 3; i++) { BX.strokeStyle = [gold, '#f2e7d2', '#c0281c'][i]; BX.lineWidth = 4;
      BX.beginPath(); BX.arc(hd[0], hd[1] + 12 - i * 9, 14, -.9, 3.1); BX.stroke(); }   // her bangles
  }
  // No crown. Every shape tried here - spikes, then a dome - read at this size as a piece of
  // metal set on her head. A married Odia woman is shown by the pallu over her hair, a gold
  // edge to it, and sindoor at the parting. That is dignity without an object.
  if (o.crown) {
    BX.save();
    const vg = BX.createLinearGradient(-60, -1010, 40, -930);
    vg.addColorStop(0, '#8d1a14'); vg.addColorStop(.45, '#c0291f'); vg.addColorStop(1, '#75120d');
    BX.fillStyle = vg; BX.beginPath();
    BX.moveTo(-56, -938);
    BX.bezierCurveTo(-62, -982, -44, -1012, -4, -1020);
    BX.bezierCurveTo(32, -1014, 48, -984, 44, -940);
    BX.bezierCurveTo(6, -952, -28, -950, -56, -938); BX.closePath(); BX.fill();
    BX.strokeStyle = '#d9b05a'; BX.lineWidth = 3.4;    // the pallu's gold edge
    BX.beginPath(); BX.moveTo(-56, -938);
    BX.bezierCurveTo(-62, -982, -44, -1012, -4, -1020);
    BX.bezierCurveTo(32, -1014, 48, -984, 44, -940); BX.stroke();
    BX.strokeStyle = '#b4151a'; BX.lineWidth = 5;       // sindoor at the parting
    BX.beginPath(); BX.moveTo(2, -1012); BX.lineTo(14, -968); BX.stroke();
    BX.restore();
  }

  // shade her from behind, then rim-light her front edge with whatever is in front of her
  BX.setTransform(1, 0, 0, 1, 0, 0);
  BX.globalCompositeOperation = 'source-atop';
  const sg = BX.createLinearGradient(OX - 130 * s, 0, OX + 110 * s, 0);
  const sh2 = o.shade == null ? .5 : o.shade;
  sg.addColorStop(0, `rgba(10,5,6,${sh2})`); sg.addColorStop(1, `rgba(10,5,6,${sh2 * .28})`);
  BX.fillStyle = sg; BX.fillRect(0, 0, S, S);
  const vg = BX.createLinearGradient(0, OY - 980 * s, 0, OY);
  vg.addColorStop(0, 'rgba(10,5,6,0)'); vg.addColorStop(1, `rgba(10,5,6,${sh2 * .55})`);
  BX.fillStyle = vg; BX.fillRect(0, 0, S, S);
  if (o.glow) {                                                     // a lamp held in front of her
    const gx = OX + (o.glowAt ? o.glowAt[0] : 180) * s, gy = OY + (o.glowAt ? o.glowAt[1] : -400) * s;
    const gg = BX.createRadialGradient(gx, gy, 0, gx, gy, 460 * s);
    gg.addColorStop(0, `rgba(${o.glowCol || '255,176,92'},${.6 * o.glow})`);
    gg.addColorStop(.5, `rgba(${o.glowCol || '255,176,92'},${.2 * o.glow})`);
    gg.addColorStop(1, `rgba(${o.glowCol || '255,176,92'},0)`);
    BX.fillStyle = gg; BX.fillRect(0, 0, S, S);
  }
  BX.globalCompositeOperation = 'source-over';

  c.save(); c.globalAlpha *= a; c.translate(x, y); c.scale(flip, 1);
  c.drawImage(BUF, -OX, -OY);
  const rim = o.rim == null ? .9 : o.rim;
  if (rim > 0) {
    const rw = (o.rimW || 5);
    RX.setTransform(1, 0, 0, 1, 0, 0); RX.globalCompositeOperation = 'source-over';
    RX.globalAlpha = 1; RX.clearRect(0, 0, S, S); RX.drawImage(BUF, 0, 0);
    RX.globalCompositeOperation = 'source-in';
    RX.fillStyle = `rgba(${o.rimCol || '255,214,164'},1)`; RX.fillRect(0, 0, S, S);
    RX.globalCompositeOperation = 'destination-out'; RX.drawImage(BUF, -rw, rw * .3);
    c.globalCompositeOperation = 'lighter'; c.globalAlpha *= rim;
    c.drawImage(RIM, -OX, -OY);
  }
  c.restore();
}
export const goddess = (c, x, y, h, o = {}) => figure(c, x, y, h, { crown: 1, ...o });
