// Instanced models (vehicles, props): one draw per type and LOD, wheels turn and steer in the vertex shader.
import { THREE, U, Q, mat, depthFS, gunzip, fetchBuf, loadArray } from './engine.js';
const u = v => ({ value: v });
export async function loadPack(url, prog) {
  const raw = await gunzip(await fetchBuf(url, prog)), dv = new DataView(raw), jl = dv.getUint32(4, true), js = JSON.parse(new TextDecoder().decode(new Uint8Array(raw, 8, jl)).trim()), b = 8 + jl; js.raw = raw;
  for (const t of Object.values(js.types)) for (const l of t.lods) { l.P = new Int16Array(raw, b + l.p, l.nv * 4); l.N = new Int8Array(raw, b + l.n, l.nv * 4); l.T = new Uint16Array(raw, b + l.t, l.nv * 2); l.F = new Uint8Array(raw, b + l.f, l.nv * 4); l.I = l.w == 2 ? new Uint16Array(raw, b + l.i, l.ni) : new Uint32Array(raw, b + l.i, l.ni); } return js;
}
const VS = sc => `in vec4 aPos,aNrm; in vec2 aUv; in vec4 aFl; in vec4 i0,i1,i2; uniform vec4 uWh[8]; out vec3 vP,vN; out vec2 vUv; out float vL; flat out vec4 vF; flat out vec4 vT;
mat3 rY(float a){float c=cos(a),s=sin(a);return mat3(c,0.,-s,0.,1.,0.,s,0.,c);} mat3 rX(float a){float c=cos(a),s=sin(a);return mat3(1.,0.,0.,0.,c,s,0.,-s,c);} mat3 rZ(float a){float c=cos(a),s=sin(a);return mat3(c,s,0.,-s,c,0.,0.,0.,1.);}
void main(){ vec3 p=aPos.xyz/${sc.toFixed(1)},n=aNrm.xyz/127.; int w=int(aPos.w+.5),fl=int(aFl.x+.5),st=int(i2.w+.5); if((fl==3&&(st&1)==0)||(fl==4&&(st&3)==0)) p=vec3(0.,.5,0.); if(w>0){ vec4 h=uWh[w-1]; p-=h.xyz; mat3 m=rZ(-i1.w); if(h.x>0.) m=rY(i1.z)*m; p=m*p+h.xyz; n=m*n; } vL=p.y; mat3 M=rY(i0.w)*rZ(i1.x)*rX(i1.y); p=M*p+i0.xyz; vP=p; vN=M*n; vUv=aUv/65535.; vF=vec4(aFl.x,aNrm.w/127.,aFl.z/255.,aFl.w); vT=i2; vF.w=aFl.w; vT.w=i2.w; gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const FS = `in vec3 vP,vN; in vec2 vUv; in float vL; flat in vec4 vF; flat in vec4 vT; uniform sampler2DArray uV; vec3 dec(vec3 c){return c*(c*(c*.305306011+.682171111)+.012522878);}
void main(){ vec4 t=texture(uV,vec3(vUv,vF.w)); vec3 N=normalize(vN),V=normalize(uCam-vP); if(dot(N,V)<0.&&!gl_FrontFacing) N=-N; vec3 a=dec(t.rgb),em=vec3(0); float r=vF.y,sv; vec3 F0=vec3(.04); int f=int(vF.x+.5),s=int(vT.w+.5);
  float pm=smoothstep(.35,.65,t.a); a=mix(a,a*vT.rgb*1.55,pm); r=mix(r,.24,pm*.85); float dirt=smoothstep(.75,.05,vL)*(.35+.65*vn(vP.xz*3.+vP.y*4.))*.55+.10; a=mix(a,vec3(.20,.145,.10),dirt*(f==0?1.:.25)*.55);
  if(f==1){ a=vec3(.012,.015,.016)+vec3(.02,.014,.009)*dirt; r=.05; F0=vec3(.07); if(uNight>.3) em=vec3(.012,.010,.007); }
  if(f==3){ a=vec3(.75); em=vec3(1.,.95,.82)*((s&1)==1?14.:.12); } if(f==4){ a=vec3(.30,.01,.01); em=vec3(1.,.035,.02)*((s&2)==2?7.:(s&1)==1?1.4:.03); }
  if(f==6){ a=vec3(.2); float ph=step(.5,fract(uTime*2.2)); em=((s&4)==4)?mix(vec3(9.,.2,.1),vec3(.1,.5,10.),ph):vec3(.05); }
  vec3 c=lit(vP,N,V,a,r,F0,vF.z,0.,sv)+em/uExp*1.1; emit(c,vP); }`;
export class Inst {
  // pack: from loadPack, tex: array texture, cap: max instances per type and LOD
  constructor(pack, tex, cap = 64, o = {}) {
    this.pack = pack; this.g = new THREE.Group(); this.sg = new THREE.Group(); this.t = {}; const un = { uV: u(tex), ...(o.uniforms || {}) }; const vs = VS(pack.scale);
    for (const [n, T] of Object.entries(pack.types)) { const wh = [...Array(8)].map((_, i) => new THREE.Vector4(...(T.wheels?.[i] || [0, 0, 0, 0]))), uu = { ...un, uWh: u(wh) }, m = mat({ vs, fs: FS, uniforms: uu, side: THREE.DoubleSide }), d = mat({ raw: 1, vs, fs: depthFS, uniforms: uu, side: THREE.DoubleSide, poly: [1.2, 2] }); this.t[n] = { T, L: T.lods.map((l, k) => { const F = l.F; for (let i = 3; i < F.length; i += 4) F[i] = T.layer; const mk = c => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('aPos', new THREE.BufferAttribute(l.P, 4)); g.setAttribute('aNrm', new THREE.BufferAttribute(l.N, 4)); g.setAttribute('aUv', new THREE.BufferAttribute(l.T, 2)); g.setAttribute('aFl', new THREE.BufferAttribute(F, 4)); g.setIndex(new THREE.BufferAttribute(l.I, 1)); for (const q of ['i0', 'i1', 'i2']) { const a = new THREE.InstancedBufferAttribute(new Float32Array(c * 4), 4); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(q, a); } g.instanceCount = 0; return g; }; const g = mk(cap), me = new THREE.Mesh(g, m); me.frustumCulled = false; me.visible = false; me.renderOrder = 2; this.g.add(me); let sm = null; if (k == T.lods.length - 1) { const sg = mk(cap); sm = new THREE.Mesh(sg, d); sm.frustumCulled = false; sm.visible = false; this.sg.add(sm); } return { g, me, sm, n: 0, sn: 0 }; }) }; }
    this.cap = cap;
  }
  begin() { for (const k in this.t) for (const l of this.t[k].L) l.n = l.sn = 0; }
  put(g, k, x, y, z, yaw, pitch, roll, steer, spin, c, st) { const a = g.attributes.i0.array, b = g.attributes.i1.array, d = g.attributes.i2.array, i = k * 4; a[i] = x; a[i + 1] = y; a[i + 2] = z; a[i + 3] = yaw; b[i] = pitch; b[i + 1] = roll; b[i + 2] = steer; b[i + 3] = spin; d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = st; }
  add(type, lod, x, y, z, yaw, pitch = 0, roll = 0, steer = 0, spin = 0, col = [1, 1, 1], st = 0, shadow = true) { const t = this.t[type]; if (!t) return; const L = t.L[Math.min(lod, t.L.length - 1)]; if (L.n < this.cap) this.put(L.g, L.n++, x, y, z, yaw, pitch, roll, steer, spin, col, st); if (shadow) { const S = t.L[t.L.length - 1]; if (S.sn < this.cap) this.put(S.sm.geometry, S.sn++, x, y, z, yaw, pitch, roll, steer, spin, col, st); } }
  end() { const up = (g, n) => { g.instanceCount = n; for (const q of ['i0', 'i1', 'i2']) { const a = g.attributes[q]; a.clearUpdateRanges(); a.addUpdateRange(0, n * 4); a.needsUpdate = true; } }; for (const k in this.t) for (const l of this.t[k].L) { l.me.visible = l.n > 0; if (l.n) up(l.g, l.n); if (l.sm) { l.sm.visible = l.sn > 0; if (l.sn) up(l.sm.geometry, l.sn); } } }
}
