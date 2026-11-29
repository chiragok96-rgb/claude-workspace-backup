// A proportioned mannequin for silhouettes and cast shadows (profile, facing +x, feet on y = 0, adult ≈ 1000 units).
// Body = union of tapered capsules on a jointed skeleton + garment shapes; filled in one colour, the union reads as a person.
const D = Math.PI / 180;
function cap(c, a, b, ra, rb) {   // a tapered capsule from a (radius ra) to b (radius rb)
  const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
  c.beginPath(); c.moveTo(a[0] + nx * ra, a[1] + ny * ra); c.lineTo(b[0] + nx * rb, b[1] + ny * rb); c.lineTo(b[0] - nx * rb, b[1] - ny * rb); c.lineTo(a[0] - nx * ra, a[1] - ny * ra); c.closePath(); c.fill();
  c.beginPath(); c.arc(a[0], a[1], ra, 0, 7); c.fill(); c.beginPath(); c.arc(b[0], b[1], rb, 0, 7); c.fill();
}
const pt = (p, ang, L) => [p[0] + Math.sin(ang) * L, p[1] + Math.cos(ang) * L];   // ang from straight down, + = forward (+x)
function smoothFill(c, P) { const n = P.length, g = i => P[(i + n) % n]; c.beginPath(); c.moveTo(P[0][0], P[0][1]);
  for (let i = 0; i < n; i++) { const p0 = g(i - 1), p1 = g(i), p2 = g(i + 1), p3 = g(i + 2); c.bezierCurveTo(p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6, p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6, p2[0], p2[1]); } c.closePath(); c.fill(); }
// the head in profile (centre of skull at 0,0; ~ 128 tall): a real profile line — brow, nose, lips, chin
function headP(c, k = 'man', hair = {}) {
  smoothFill(c, [[-58, -10], [-50, -50], [-20, -70], [18, -66], [44, -46], [55, -18], [57, 2], [62, 12], [71, 26], [64, 31], [63, 37], [66, 42], [62, 47], [63, 52], [58, 58], [52, 70], [30, 76], [12, 78], [0, 70], [-30, 60], [-50, 34]]);
  if (k === 'girl') { c.save(); c.lineCap = 'round'; c.lineWidth = 22; c.beginPath(); c.moveTo(-50, 10); c.quadraticCurveTo(-74, 70, -66, 170); c.stroke(); c.beginPath(); c.arc(-64, 178, 13, 0, 7); c.fill(); for (let q = 0; q < 4; q++) { c.beginPath(); c.arc(-76 + q, 24 + q * 20, 9, 0, 7); c.fill(); } c.restore(); }
  if (k === 'man' || k === 'boy') smoothFill(c, [[-58, -6], [-52, -54], [-14, -76], [28, -72], [52, -50], [40, -44], [8, -56], [-34, -40], [-46, 16]]);
  if (hair.bun) { c.beginPath(); c.ellipse(-62, -4, 26, 24, 0, 0, 7); c.fill(); }
  if (hair.tuft) smoothFill(c, [[30, -62], [50, -54], [44, -66], [10, -78], [-30, -72]]);
}
// pose: { lean (torso, rad, + forward), bow (head), legs: [[thigh, knee], [thigh, knee]] (rad from down; knee bend is backward), arms: [[shoulder, elbow], ...] (rad from down; elbow bends forward) }
// kind: 'man' | 'boy' | 'girl' | 'woman' | 'aai'; garb drawn over the body
export function person(c, kind, pose = {}) {
  const sc = { man: 1, woman: .94, aai: .9, boy: .7, girl: .6 }[kind] || 1, child = kind === 'boy' || kind === 'girl';
  const { lean = 0, bow = 0, legs = [[.12, .1], [-.12, .05]], arms = [[.08, .25], [-.05, .2]], hold = null } = pose;
  c.save(); c.scale(sc, sc);
  // proportions (adult): leg 480, thigh 240, shin 225, torso hip→shoulder 330, upper arm 165, forearm 145, head 128 (child heads proportionally larger)
  const thigh = child ? 205 : 245, shin = child ? 195 : 230, foot = 6, hipY = -(thigh + shin + 40), torso = child ? 300 : 330, ua = child ? 150 : 165, fa = child ? 130 : 145, hs = child ? 1.32 : 1;
  const hip = [0, hipY], sh = pt(hip, Math.PI - lean, torso), neck = pt(sh, Math.PI - lean * 1.2, 34);
  const w = child ? .82 : kind === 'man' ? 1.05 : .9;
  // legs (far leg first is the same colour: the union is what matters)
  for (const [tA, kB] of legs) { const kn = pt(hip, tA, thigh), an = pt(kn, tA - kB, shin), mc = pt(kn, tA - kB, shin * .35);
    cap(c, hip, kn, 50 * w, 34 * w); cap(c, kn, mc, 34 * w, 37 * w); cap(c, mc, an, 37 * w, 20 * w);
    c.beginPath(); c.moveTo(an[0] - 24 * w, an[1] - 4); c.quadraticCurveTo(an[0] - 30 * w, an[1] + 34, an[0] - 18 * w, an[1] + 42); c.lineTo(an[0] + 70 * w, an[1] + 42); c.quadraticCurveTo(an[0] + 60 * w, an[1] + 18, an[0] + 16 * w, an[1] + 2); c.fill(); }
  // torso: chest and back curves, pelvis
  c.save(); c.translate(hip[0], hip[1]); c.rotate(lean);
  const T = kind === 'woman' || kind === 'aai' ? [[-58, 40], [-70, 0], [-62, -110], [-60, -230], [-48, -330], [10, -344], [52, -300], [70, -230], [56, -150], [50, -60], [60, 20]] : [[-62, 40], [-70, 0], [-60, -120], [-66, -230], [-52, -330], [12, -344], [58, -300], [74, -220], [62, -140], [56, -60], [60, 20]];
  smoothFill(c, T.map(([x, y]) => [x * w, y * torso / 330]));
  c.restore();
  cap(c, sh, neck, 26 * w, 22 * w);
  // head
  c.save(); const hc = pt(neck, Math.PI - lean - bow * .3, 70 * hs); c.translate(hc[0], hc[1]); c.rotate(bow); c.scale(hs, hs); headP(c, kind, { bun: kind === 'woman', tuft: kind === 'boy' }); c.restore();
  // arms
  for (const [sA, eB] of arms) { const el = pt(sh, sA + lean, ua), wr = pt(el, sA + lean + eB, fa), hd = pt(wr, sA + lean + eB, 52);
    cap(c, sh, el, 30 * w, 23 * w); cap(c, el, wr, 22 * w, 16 * w); cap(c, wr, hd, 18 * w, 13 * w); }
  // garments
  const kn0 = pt(hip, legs[0][0], thigh), kn1 = pt(hip, legs[1][0], thigh), an0 = pt(kn0, legs[0][0] - legs[0][1], shin), an1 = pt(kn1, legs[1][0] - legs[1][1], shin);
  const fx = Math.max(an0[0], an1[0]), bx = Math.min(an0[0], an1[0]);
  if (kind === 'man') {   // dhoti to mid-calf, falling in folds between the legs; kurta to mid-thigh
    const hemY = hipY + thigh + shin * .55; smoothFill(c, [[-66, hipY - 20], [70, hipY - 20], [Math.max(kn0[0], kn1[0]) + 40, hipY + thigh * .7], [fx * .7 + 46, hemY], [(fx + bx) / 2, hemY + 14], [bx * .7 - 40, hemY], [Math.min(kn0[0], kn1[0]) - 50, hipY + thigh * .7]]);
    c.save(); c.translate(hip[0], hip[1]); c.rotate(lean); smoothFill(c, [[-74, 20], [-70, -140], [-64, -260], [60, -260], [76, -150], [80, 20], [84, 130], [-84, 130]]); c.restore(); }
  if (kind === 'boy') { c.save(); c.translate(hip[0], hip[1]); c.rotate(lean); smoothFill(c, [[-60, 20], [-58, -150], [-50, -250], [52, -250], [64, -150], [70, 20], [78, 120], [-74, 120]]); c.restore(); }
  if (kind === 'girl') { c.save(); c.translate(hip[0], hip[1]); c.rotate(lean); smoothFill(c, [[-50, -250], [52, -250], [60, -120], [96, 150], [0, 166], [-94, 150], [-58, -120]]); c.restore(); }
  if (kind === 'woman' || kind === 'aai') {   // sari to the ankles; pallu over the shoulder (or the head, for Aai)
    smoothFill(c, [[-70, hipY - 40], [72, hipY - 40], [86, hipY + 200], [fx + 70, -10], [fx + 60, 4], [bx - 60, 4], [bx - 70, -10], [-90, hipY + 200]]);
    c.save(); c.translate(sh[0], sh[1]); smoothFill(c, kind === 'aai' ? [[60, -150], [0, -190], [-70, -160], [-96, -40], [-110, 160], [-90, 330], [-50, 300], [-40, 100], [0, -40]] : [[10, -10], [-50, -20], [-96, 120], [-104, 330], [-60, 320], [-40, 120]]); c.restore(); }
  c.restore();
  return { hand: (() => { const [sA, eB] = arms[0], el = pt(sh, sA + lean, ua), wr = pt(el, sA + lean + eB, fa); return [wr[0] * sc, wr[1] * sc]; })(), shoulder: [sh[0] * sc, sh[1] * sc], head: [neck[0] * sc, (neck[1] - 120) * sc] };
}
// a walk cycle pose for the man under the pole: legs swing, the near arm up on the pole
export const walk = (ph, lean = .08, bow = .16) => ({ lean, bow, legs: [[.3 * Math.sin(ph) + .02, .1 + .35 * Math.max(0, Math.cos(ph))], [-.3 * Math.sin(ph) + .02, .1 + .35 * Math.max(0, -Math.cos(ph))]], arms: [[.9, 1.94], [.15 * Math.sin(ph + Math.PI), .25]] });
export function pole(c, o = {}) {   // the bhara pole across the shoulder and its two baskets; returns basket rims for the caller's items
  const { x = 0, y = -870, L = 480, sag = 1, drop = 400, lw = 18 } = o, P = u => [x - L + 2 * L * u, y + 50 * sag * Math.pow(2 * u - 1, 2)];
  c.save(); c.lineCap = 'round'; c.lineWidth = lw; c.beginPath(); for (let i = 0; i <= 24; i++) { const [px, py] = P(i / 24); i ? c.lineTo(px, py) : c.moveTo(px, py); } c.stroke();
  const rims = []; for (const [ex, ey] of [P(0), P(1)]) { const by = ey + drop; c.lineWidth = 5; c.beginPath(); c.moveTo(ex, ey); c.lineTo(ex - 86, by); c.moveTo(ex, ey); c.lineTo(ex + 86, by); c.moveTo(ex, ey); c.lineTo(ex, by); c.stroke();
    c.beginPath(); c.moveTo(ex - 100, by); c.quadraticCurveTo(ex, by + 14, ex + 100, by); c.quadraticCurveTo(ex + 92, by + 80, ex + 56, by + 96); c.quadraticCurveTo(ex, by + 108, ex - 56, by + 96); c.quadraticCurveTo(ex - 92, by + 80, ex - 100, by); c.fill(); rims.push([ex, by]); }
  c.restore(); return { back: rims[0], front: rims[1] };
}
