// Shared pieces for Jadu Guni: cast, brass box, birds, Pipili canopy, sky presets.
import {THREE,Bag,word,swarm,lamp,hang,ss,lerp,clamp,rng,glow,col,mat} from './vox.js';import {toy,HER,HIM,blend} from './people.js';import {doll,LOOK} from './dolls.js';import {lett} from './letters.js';
const TXT=new URLSearchParams(location.search).get('txt')!=='0'; // ?txt=0 = the earlier cube lettering

export {THREE,Bag,word,swarm,lamp,hang,ss,lerp,clamp,rng,glow,col,mat,toy,blend};
export const GOLD='#f0b43c',CREAM='#fff0d2',RED='#e0283c';
export const SHE={...HER,skin:'#f8cfae',top:'#0f9a94',sleeve:'#0f9a94',skirt:'#b01a5e',trim:'#f0b43c',veil:'#ee3a78',bangle:'#f0b43c',seed:5};
export const HE={...HIM,skin:'#e2ab80',top:'#fff8ea',sleeve:'#fff8ea',vest:'#3b46b0',low:'#f4ead4',seed:7};
export const YSHE={...SHE,top:'#1c1a22',sleeve:'#ffd21f',skirt:'#ffc814',trim:'#1c1a22',veil:'#ffde4a',bangle:'#e0283c'};
export const E0={sky:{top:'#120a3a',mid:'#4a2a86',low:'#ff8a6a',midAt:.32,stars:1},fog:['#6a3a78',22,90],sun:{dir:[-.45,.8,.7],color:'#ffd0a8',power:1.1,size:12},ambient:['#8a7ae0','#5a2c40',1.0],look:{bloom:.55,exposure:1.1,sat:1.12,contrast:.26}};
export const T=(from,to,env,p,l,fov,build,x={})=>({from,to,ao:1.1,...E0,...env,...x,keys:[{t:from,p,l,fov,roll:x.roll||0},{t:to,p:p.map((v,i)=>lerp(v,l[i],.045)),l,fov,roll:x.roll||0}],build});
export const W=(s,x,o,X,Y,Z,ry=0,rx=0,rz=0)=>{const w=TXT&&o.st?lett(x,(({color,lit,rows,depth,c,...q})=>({...q,...(c?{color:c}:{})}))(o)):word(x,{rows:18,depth:3,lit:.4,color:CREAM,...o});w.position.set(X,Y,Z);w.rotation.set(rx,ry,rz);s.add(w);return w};
export const PL=(s,c,p,d,x,y,z)=>{const l=new THREE.PointLight(c,p,d,1.6);l.position.set(x,y,z);s.add(l);return l};
export const obj=(fn,seed=4,m)=>{const b=new Bag(seed,m);fn(b);return b.build()};
export const P=(s,o,x,y,z,ry=0,k=1)=>{const m=LOOK?doll(o):toy(o);m.position.set(x,y,z);m.rotation.y=ry;m.scale.setScalar(k);s.add(m);return m};
export const hold=(p,i,o,pos=[0,0,0],rot=[0,0,0])=>{const g=new THREE.Group();g.scale.set(1/.115,1/.11,1/.13);const q=new THREE.Group();q.position.set(...pos);q.rotation.set(...rot);q.add(o);g.add(q);p.userData.hand[i].add(g);return q};
export const disc=(s,x,y,z,r,c,g=1.1,n=11,spots=1)=>{const b=new Bag(3,glow());for(let j=-n;j<=n;j++)for(let i=-n;i<=n;i++)if(Math.hypot(i,j)<n+.3)b.add(x+i*r/n,y+j*r/n,z,r/n,r/n,.1,c,{j:.03,g:g*(spots&&(Math.hypot(i-3,j-3)<2.6||Math.hypot(i+4,j+2)<3)?.86:1)});const k=b.build(false);s.add(k);return k};
// tuft of small cubes
export const tuft=(b,x,y,z,n,cs,R,r=.5,k=.13,f=.7)=>{for(let i=0;i<n;i++){const a=R()*6.283,e=Math.acos(2*R()-1),q=r*Math.cbrt(R());b.add(x+Math.cos(a)*Math.sin(e)*q,y+Math.cos(e)*q*f,z+Math.sin(a)*Math.sin(e)*q,k,k,k,cs[(R()*cs.length)|0],{rx:R()*3,ry:R()*3,j:.12})}};
// the magician's brass box. lid opens by u. origin: base centre
export function box(k=1){const g=new THREE.Group(),G='#d9962e',H='#ffd05a',D='#8a4a1a';g.add(obj(b=>{for(const q of[-1,1]){b.add(q*.24,.13,0,.05,.26,.4,G);b.add(0,.13,q*.18,.5,.26,.05,G);b.add(q*.25,.03,.19,.07,.06,.07,D);b.add(q*.25,.03,-.19,.07,.06,.07,D)}b.add(0,.03,0,.5,.05,.4,D);for(let i=-3;i<=3;i++){b.add(i*.07,.17,.21,.04,.04,.02,i%2?RED:H,{rz:.78});b.add(i*.07,.08,.21,.03,.03,.02,H)}b.add(0,.25,.2,.52,.03,.05,H)}));
  const L=new THREE.Group();L.position.set(0,.26,-.2);L.add(obj(b=>{b.add(0,.03,.2,.54,.06,.44,G);b.add(0,.08,.2,.4,.06,.32,H);b.add(0,.13,.2,.2,.05,.16,G);b.add(0,.18,.2,.07,.07,.07,RED);b.add(0,.03,.43,.1,.1,.03,H)}));g.add(L);const gl=obj(b=>b.add(0,.2,0,.42,.05,.32,'#ffe08a',{g:1.8,j:0}),2,glow());g.add(gl);g.scale.setScalar(k);g.userData.lid=u=>{L.rotation.x=-u*1.9;gl.visible=u>.05};g.userData.lid(1);return g}
// birds, about .5 long, facing +z. koel: black, red eye. oriole (haladi basanta): yellow, black hood, red beak
export function bird(kind='oriole',k=1,op=0){const g=new THREE.Group(),Y=kind==='koel',A=Y?'#1b1d2e':'#ffcf1a',B=Y?'#2b3050':'#ffe25a',K=Y?'#1b1d2e':'#18161c',N=Y?'#d8e0a0':'#ff5a4a';const bd=new THREE.Group();g.add(bd);bd.add(obj(b=>{b.add(0,.2,0,.2,.2,.32,A);b.add(0,.17,.05,.17,.17,.28,B);b.add(0,.2,-.22,.14,.08,.16,A);b.add(0,.2,-.36,.13,.05,.2,Y?A:'#18161c');for(const q of[-1,1]){b.add(q*.05,.05,.03,.025,.12,.025,'#7a4a34');b.add(q*.05,.0,.05,.05,.02,.08,'#7a4a34')}}));
  const h=new THREE.Group();h.position.set(0,.32,.14);h.add(obj(b=>{b.add(0,.06,0,.21,.2,.2,K);b.add(0,.06,-.0,.18,.215,.17,K);b.add(0,.07+op*.03,.15,.06,.035,.12,N);b.add(0,.035-op*.04,.14,.05,.03,.1,N);for(const q of[-1,1]){b.add(q*.107,.08,.04,.01,.07,.07,Y?'#ff2f3a':'#fff');b.add(q*.113,.08,.045,.01,.04,.04,'#120c10');b.add(q*.06,.1,.102,.05,.05,.01,Y?'#ff2f3a':'#fff');b.add(q*.06,.1,.108,.025,.03,.01,'#120c10')}}));bd.add(h);
  const w=[-1,1].map(q=>{const e=new THREE.Group();e.position.set(q*.1,.26,0);e.add(obj(b=>{b.add(q*.12,0,0,.24,.04,.24,A);b.add(q*.3,0,-.03,.16,.035,.18,Y?B:'#18161c');b.add(q*.42,0,-.05,.1,.03,.12,Y?A:'#18161c')}));bd.add(e);return e});
  g.scale.setScalar(k);g.userData.fly=ph=>w.forEach((e,i)=>e.rotation.z=(i?1:-1)*(.25+Math.sin(ph)*.75));g.userData.sit=()=>w.forEach((e,i)=>{e.rotation.z=(i?-1:1)*1.35;e.position.y=.28});g.userData.head=h;return g}
// Pipili applique cloth strip: scallops, mirrors, colour blocks. centred x, top at y
export const CH=['#e0283c','#ffc42e','#1f8f8a','#f06a1f','#3b46b0','#e83a86'];
export function pipili(b,x,y,z,w,rows=1,o={}){const n=Math.round(w/.36),c=w/n;b.add(x,y,z,w+.1,.14,.14,'#ffc42e',{j:.03});b.add(x,y-.12,z+.01,w+.06,.12,.1,'#e0283c',{j:.03});for(let i=0;i<n;i++){const X=x+(i+.5-n/2)*c,k=CH[(i+(o.s||0))%6];b.add(X,y-.36,z,c*.96,.38,.05,k);b.add(X,y-.58,z,c*.66,.12,.05,k);b.add(X,y-.67,z,c*.34,.08,.05,k);b.add(X,y-.36,z+.035,.15,.15,.03,CREAM,{rz:.785});b.add(X,y-.36,z+.055,.075,.075,.02,CH[(i+3)%6],{rz:.785});b.add(X,y-.76,z,.05,.1,.05,'#ffc42e')}}
export const floor=(b,c,o={})=>{const u=o.u||.6;for(let x=o.x0??-9;x<=(o.x1??9);x++)for(let z=o.z0??-24;z<(o.z1??12);z++)b.add(x*u+((z&1)*u/2),(o.y||0)-.1,z*u,u*.965,.2,u*.965,Array.isArray(c)?c[(x*7+z*3+700)%c.length]:c,{j:o.j??.14});b.add(0,(o.y||0)-.16,((o.z0??-24)+(o.z1??12))/2*u,(o.x1??9)*2*u+u,.2,((o.z1??12)-(o.z0??-24))*u,o.under||'#2a1c2c',{j:0})};
export const sparks=(n,cs,fn,g=1.6)=>swarm(n,cs,fn,{m:glow(),gain:g});
export const mount=(b,z,h,c,seed,w=26,st=1.1)=>{const R=rng(seed);for(let x=-w;x<=w;x+=st){const H=h*(.45+.55*Math.abs(Math.sin(x*.21+seed)*Math.cos(x*.09+seed*2)))+R()*h*.14;b.add(x,H/2-.4,z,st*1.02,H,2.2,c,{j:.05})}};
