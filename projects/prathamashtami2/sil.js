// Silhouettes in profile (facing +x, feet at 0,0, adult ≈ 1000 units tall), drawn as smooth closed paths.
// Used for real cast shadows (3D cut-outs) and for the sunset walk. No faces to draw: the profile line carries the person.
export function smooth(c, P, closed = true) {   // Catmull-Rom through the points (a point with a 3rd value 1 is a corner)
  const n = P.length, g = i => P[(i + n) % n];
  c.moveTo(P[0][0], P[0][1]);
  for (let i = 0; i < (closed ? n : n - 1); i++) { const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2);
    if (p1[2] || p2[2]) { c.lineTo(p2[0], p2[1]); continue; }
    c.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]); }
  if (closed) c.closePath();
}
const fillP = (c, P) => { c.beginPath(); smooth(c, P); c.fill(); };
const limb = (c, pts, w) => { c.save(); c.lineCap = 'round'; c.lineJoin = 'round'; c.lineWidth = w; c.beginPath(); smooth(c, pts, false); c.stroke(); c.restore(); };
// a head in profile: skull, forehead, brow, nose, lips, chin; s = size, bow = tilt (radians, + looks down)
export function head(c, x, y, s = 1, bow = 0, o = {}) {
  c.save(); c.translate(x, y); c.rotate(bow); c.scale(s, s);
  const P = [[-46, -40], [-20, -66], [22, -64], [46, -40], [52, -14], [55, -2], [68, 12, 1], [56, 20], [58, 26], [54, 32], [57, 38], [50, 52], [34, 60], [14, 62], [6, 90], [-26, 92], [-30, 60], [-50, 30], [-56, 0]];
  fillP(c, P);
  if (o.bun) { c.beginPath(); c.ellipse(-52, -6, 26, 24, 0, 0, 7); c.fill(); }
  if (o.braid) { limb(c, [[-44, 0], [-58, 40], [-60, 100], [-56, 170], [-50, 230]], 20); c.beginPath(); c.arc(-50, 236, 12, 0, 7); c.fill(); for (let k = 0; k < 4; k++) { c.beginPath(); c.arc(-66 + k * 2, 20 + k * 18, 8, 0, 7); c.fill(); } }   // a braid with jasmine
  if (o.pallu) fillP(c, [[56, -30], [40, -66], [0, -80], [-46, -64], [-70, -20], [-84, 60], [-96, 160], [-70, 170], [-46, 100], [-34, 40], [-10, -40], [30, -50]]);
  if (o.cloth) fillP(c, [[50, -34], [30, -70], [-20, -80], [-60, -54], [-66, -10], [-90, 10, 1], [-78, 30, 1], [-54, 14], [-40, -20], [0, -46]]);   // a gamchha tied round the head
  c.restore();
}
// the eldest as a man, walking, the bhara pole on his shoulder. ph: walk phase; o.items drawn by the caller at returned basket points
export function manPole(c, o = {}) {
  const { ph = 0, sag = 1, bow = .18 } = o, sw = Math.sin(ph), lift = Math.max(0, Math.cos(ph));
  // legs below the dhoti
  const fA = [70 + 70 * sw, 0], fB = [-40 - 70 * sw, 0];
  for (const [f, k] of [[fB, -1], [fA, 1]]) { limb(c, [[k * 8, -330], [f[0] * .55 + k * 10, -170], [f[0] - 8, -30]], 46); c.beginPath(); c.moveTo(f[0] - 28, -6); c.quadraticCurveTo(f[0] - 30, -46, f[0] - 6, -48); c.quadraticCurveTo(f[0] + 30, -26, f[0] + 58, -4); c.lineTo(f[0] + 56, 2); c.lineTo(f[0] - 28, 2); c.fill(); }
  // dhoti (to mid-calf) and kurta, leaning a little into the load
  fillP(c, [[-70, -560], [70, -560], [92, -420], [Math.max(fA[0], fB[0]) * .45 + 70, -230], [Math.max(fA[0], fB[0]) * .45 + 40, -214], [Math.min(fA[0], fB[0]) * .45 - 30, -214], [Math.min(fA[0], fB[0]) * .45 - 64, -236], [-96, -420]]);
  fillP(c, [[-58, -836], [-10, -856], [40, -846], [74, -800], [88, -720], [92, -600], [100, -520], [-96, -520], [-90, -620], [-82, -740], [-80, -800]]);
  head(c, 10, -920, 1, bow, { cloth: o.cloth });
  c.fillRect(-8, -870, 40, 40);   // the neck
  // the near arm up to the pole, the far arm behind
  limb(c, [[20, -800], [62, -700], [128, -836]], 44); c.beginPath(); c.ellipse(134, -842, 22, 28, .5, 0, 7); c.fill();
  // the pole, sagging under the load, and the two baskets on ropes
  const L = 470, y0 = -850, d = 52 * sag, P = u => [-L + 2 * L * u, y0 + d * Math.pow(2 * u - 1, 2) - 10 * Math.sin(Math.PI * u)];
  c.save(); c.lineCap = 'round'; c.lineWidth = 20; c.beginPath(); for (let i = 0; i <= 20; i++) { const [x, y] = P(i / 20); i ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke(); c.restore();
  const ends = [P(0), P(1)], baskets = [];
  for (const [ex, ey] of ends) { const by = ey + 380; c.save(); c.lineWidth = 6; c.beginPath(); c.moveTo(ex, ey); c.lineTo(ex - 80, by - 70); c.moveTo(ex, ey); c.lineTo(ex + 80, by - 70); c.stroke(); c.restore();
    c.beginPath(); c.moveTo(ex - 96, by - 76); c.quadraticCurveTo(ex, by - 60, ex + 96, by - 76); c.quadraticCurveTo(ex + 88, by + 10, ex + 54, by + 20); c.quadraticCurveTo(ex, by + 30, ex - 54, by + 20); c.quadraticCurveTo(ex - 88, by + 10, ex - 96, by - 76); c.fill(); baskets.push([ex, by - 76]); }
  return { back: baskets[0], front: baskets[1], hand: [134, -842] };
}
export function boy(c, o = {}) {   // the eldest at ten: short hair, a kurta to the knee, bare legs, standing straight
  const { bow = -.04 } = o;
  limb(c, [[-14, -330], [-16, -170], [-18, -24]], 40); limb(c, [[20, -330], [22, -170], [26, -24]], 42);
  for (const fx of [-18, 26]) { c.beginPath(); c.moveTo(fx - 24, 0); c.quadraticCurveTo(fx - 26, -40, fx - 4, -40); c.quadraticCurveTo(fx + 30, -22, fx + 52, -2); c.lineTo(fx - 24, 2); c.fill(); }
  fillP(c, [[-48, -620], [-6, -640], [36, -630], [58, -590], [64, -500], [72, -330], [-68, -326], [-62, -480], [-58, -580]]);
  limb(c, [[22, -596], [40, -480], [58, -360]], 34);
  c.fillRect(-6, -660, 34, 40); head(c, 6, -720, .86, bow);
  c.beginPath(); c.moveTo(-40, -770); c.quadraticCurveTo(10, -806, 52, -772); c.quadraticCurveTo(26, -786, -38, -760); c.fill();   // a tuft of hair
}
export function girl(c, o = {}) {   // the younger at seven: braid with jasmine, a frock, hands clasped, looking up a little
  const { bow = -.12 } = o;
  limb(c, [[-10, -250], [-12, -130], [-14, -22]], 34); limb(c, [[18, -250], [20, -130], [22, -22]], 34);
  for (const fx of [-14, 22]) { c.beginPath(); c.moveTo(fx - 20, 0); c.quadraticCurveTo(fx - 22, -32, fx - 2, -34); c.quadraticCurveTo(fx + 24, -18, fx + 42, -2); c.lineTo(fx - 20, 2); c.fill(); }
  fillP(c, [[-38, -500], [0, -516], [34, -504], [52, -470], [58, -400], [92, -250], [-86, -244], [-56, -390], [-48, -460]]);
  limb(c, [[16, -476], [36, -400], [62, -380]], 28);
  c.fillRect(-4, -536, 28, 40); head(c, 4, -590, .74, bow, { braid: true });
}
export function aai(c, o = {}) {   // the grandmother: a little stooped, her pallu over her head, one hand reaching forward (to the boy's head)
  const { reach = [210, -600] } = o;
  c.save(); c.rotate(.06);
  fillP(c, [[-70, -780], [-20, -820], [30, -800], [60, -740], [70, -600], [84, -300], [96, 0], [-90, 0], [-84, -300], [-96, -560], [-92, -700]]);
  head(c, 18, -880, .95, .3, { pallu: true });
  limb(c, [[30, -760], [110, -690], reach], 38); c.beginPath(); c.ellipse(reach[0] + 10, reach[1] - 6, 26, 18, -.3, 0, 7); c.fill();
  c.restore();
}
export function woman(c, o = {}) {   // the younger, grown: a sari, pallu over the shoulder, a bun, standing still
  fillP(c, [[-50, -800], [-4, -830], [40, -812], [64, -760], [70, -640], [62, -520], [80, -300], [104, 0], [-84, 0], [-70, -300], [-74, -560], [-70, -700]]);
  fillP(c, [[-50, -800], [-96, -620], [-110, -420], [-80, -400], [-60, -600]]);   // the pallu falling behind
  limb(c, [[24, -780], [44, -640], [72, -540]], 32);
  c.fillRect(-6, -860, 32, 50); head(c, 8, -920, .9, -.06, { bun: true });
}
