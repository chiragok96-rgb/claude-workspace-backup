// Film helpers: takes, poses, portals (picture of the next set's first frame), lens wipes made of real things.
import {THREE,Bag,word,swarm,lamp,hang,ss,lerp,clamp,rng,glow,col,mat,toy,blend,GOLD,CREAM,RED,SHE,HE,YSHE,E0,W,PL,obj,P,hold,disc,tuft,bird,pipili,CH,floor,sparks,mount} from './bc.js';
import {portal,portalD,zoom,lens} from './props.js';
export * from './bc.js';export {portal,portalD,zoom,lens};
export const K=(from,to,env,keys,build,x={})=>({from,to,ao:1.0,...E0,...env,...x,keys:keys.map(([t,p,l,fov,roll])=>({t,p,l,fov:fov||43,roll:roll||0})),build});
export const seq=(t,L,d=.18)=>{let o=L[0][1];for(let i=1;i<L.length;i++)if(t>=L[i][0])o=blend(o,L[i][1],ss(L[i][0],L[i][0]+(L[i][2]||d),t));return o};
export const hop=u=>u<=0||u>=1?0:Math.sin(u*Math.PI);
export const wpos=(o,p=[0,0,0])=>{let r=o;while(r.parent)r=r.parent;r.updateMatrixWorld(true);return o.localToWorld(new THREE.Vector3(...p))};
export const V3=(...a)=>new THREE.Vector3(...a);
const tex=async f=>{const t=await new THREE.TextureLoader().loadAsync('px/'+f+'.jpg').catch(()=>new THREE.Texture());t.colorSpace=THREE.NoColorSpace;t.anisotropy=8;return t};
export const PX=Object.fromEntries(await Promise.all(['a','b','c','d','e','f','g'].map(async k=>[k,await tex(k)])));
// board environment -> time keyed light
export const EN=(t,e)=>{const q={...E0,...e},l={bloom:.45,exposure:1.02,sat:1.14,...q.look};return{t,top:q.sky.top,mid:q.sky.mid,low:q.sky.low,midAt:q.sky.midAt,stars:q.sky.stars||0,fog:q.fog[0],near:q.fog[1],far:q.fog[2],sun:q.sun.color,sunP:q.sun.power,amb:q.ambient[0],ground:q.ambient[1],ambP:q.ambient[2],dir:q.sun.dir,size:q.sun.size,bloom:l.bloom,exp:l.exposure,sat:l.sat}};
// moving straight cord between two points
export const cord=(s,c='#ffe7a0',w=.016,g=1.2)=>{const k=new THREE.Mesh(new THREE.BoxGeometry(1,1,1),glow());k.material.color=col(c,0,null,g);k.frustumCulled=false;s.add(k);const d=V3(),U=V3(0,1,0);return(a,b)=>{if(!a){k.visible=false;return}k.visible=true;d.copy(b).sub(a);k.position.copy(a).add(b).multiplyScalar(.5);k.scale.set(w,d.length(),w);k.quaternion.setFromUnitVectors(U,d.normalize())}};
// brass box whose lid holds a mirror (mirror = portal). lid(1) stands exactly upright. mirror centre: y+.48k, z-.19k, width .225k
export function mbox(k=1,tx,ex=1){const g=new THREE.Group(),G='#d9962e',H='#ffd05a',D='#8a4a1a';g.add(obj(b=>{for(const q of[-1,1]){b.add(q*.24,.13,0,.05,.26,.4,G);b.add(0,.13,q*.18,.5,.26,.05,G);b.add(q*.25,.03,.19,.07,.06,.07,D);b.add(q*.25,.03,-.19,.07,.06,.07,D)}b.add(0,.03,0,.5,.05,.4,D);for(let i=-3;i<=3;i++){b.add(i*.07,.17,.21,.04,.04,.02,i%2?RED:H,{rz:.78});b.add(i*.07,.08,.21,.03,.03,.02,H)}b.add(0,.25,.2,.52,.03,.05,H)}));
 const L=new THREE.Group();L.position.set(0,.26,-.2);L.add(obj(b=>{b.add(0,.04,.22,.54,.06,.46,G);b.add(0,.08,.22,.4,.06,.34,H);b.add(0,.13,.22,.2,.05,.16,G);b.add(0,.18,.22,.07,.07,.07,RED);b.add(0,.0,.45,.54,.03,.03,H);b.add(0,.0,.005,.54,.03,.03,H);for(const q of[-1,1])b.add(q*.255,.0,.22,.03,.03,.46,H);for(const q of[-1,1])for(let i=0;i<4;i++)b.add(q*.175,.003,.08+i*.095,.05,.02,.05,i%2?RED:'#1f8f8a',{ry:.78})}));
 if(tx){const p=portal(tx,.225,ex);p.rotation.x=Math.PI/2;p.position.set(0,-.008,.22);L.add(p)}else L.add(obj(b=>b.add(0,.0,.22,.24,.02,.4,'#fff0c0',{g:1.1,j:0}),2,glow()));g.add(L);const gl=obj(b=>b.add(0,.2,0,.42,.05,.32,'#ffe08a',{g:1.35,j:0}),2,glow());g.add(gl);g.scale.setScalar(k);g.userData.lid=u=>{L.rotation.x=-u*Math.PI/2;gl.visible=u>.05};g.userData.lid(1);return g}
export const MP=(x,y,z,k)=>[x,y+.48*k,z-.19*k];
// lens walls (about 1.3 wide, 1.5 high): patterned, never a flat colour
const wall=(fn,seed)=>()=>obj(b=>fn(b,rng(seed)),seed,glow());
export const syrupW=wall((b,R)=>{for(let i=0;i<22;i++){const x=(i-10.5)*.06,L=1.1+.35*Math.abs(Math.sin(i*1.7))+R()*.12;for(let j=0;j<14;j++)b.add(x,.72-(j+.5)*L/14,(i%3)*.01,.061,L/14*1.02,.05,['#ffb52e','#ff9a1e','#ffc85a','#f0821a'][(i+(j>>2))%4],{j:.06,g:.8});b.add(x,.72-L,.01,.085,.09,.06,'#ffd27a',{g:.9})}},3);
export const petalW=wall((b,R)=>{b.add(0,0,-.05,1.1,1.5,.02,'#b88a2a',{g:.6,j:0});for(let i=0;i<900;i++)b.add((R()-.5)*1.45,(R()-.5)*1.5,R()*.06,.07,.05,.05,['#ffe88a','#ffd24a','#fff4c0','#ffb02e','#7ab04a','#ff9a3a'][i%6],{rx:R()*3,ry:R()*3,rz:R()*3,g:.8})},5);
const feather=(cs,seed)=>wall((b,R)=>{for(let i=0;i<13;i++){const y=(i-6)*.125;for(let j=0;j<16;j++){const x=(j-7.5)*.1-(i%2)*.05;b.add(x,y-Math.abs(j-7.5)*.018,(i%2)*.015,.099,.13,.04,cs[(i*2+(j>>1))%cs.length],{j:.12,g:.85,rz:-.12});b.add(x,y-.06-Math.abs(j-7.5)*.018,(i%2)*.015+.02,.02,.1,.02,cs[(i+1)%cs.length],{g:1,rz:-.12})}}},seed);
export const blackW=feather(['#1b1d2e','#2b3050','#1b1d2e','#3a4270'],6),goldW=feather(['#ffcf1a','#ffe25a','#ffc400','#ffd83a','#18161c'],7);
// wipe(t0 centre, d length): x from one side to the other
export const swipe=(cam,place,t,c,d=.26,dir=1,ax='x')=>{const u=(t-c)/d+.5;if(u<=0||u>=1){place(cam,null);return}const v=lerp(-1.25,1.25,u)*dir;ax==='x'?place(cam,v,0,.12*dir):place(cam,0,-v*1.15,0)};
// the morning star, centre at origin, radius about 1.3
export const starO=()=>{const g=new Bag(3,glow());for(let i=-14;i<=14;i++)for(let j=-14;j<=14;j++){const p=Math.abs(i+j)*.707/10.5,q0=Math.abs(i-j)*.707/10.5,e=Math.min(Math.pow(Math.abs(i)/14,.62)+Math.pow(Math.abs(j)/14,.62),Math.pow(p,.62)+Math.pow(q0,.62),Math.hypot(i,j)/6.5);if(e<1.02)g.add(i*.095,j*.095,0,.095,.095,.2,e<.62?'#fffbe8':'#ffe28a',{g:e<.62?1.2:1.12,j:.03})}for(const q of[[1,0],[0,1]])for(let k=16;k<22;k+=2)for(const e of[-1,1])g.add(q[0]*k*.095*e,q[1]*k*.095*e,0,.06,.06,.06,'#fff0b0',{g:1.2});return g.build(false)};
