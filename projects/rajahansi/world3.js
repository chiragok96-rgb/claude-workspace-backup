// THE ISLAND: one huge connected block world. A lake shaped like an eye in the middle, a ring road with nine places, a town, orchards, mustard fields, hills, sea.
import {THREE,CTX,Bag,mat,glow,rng,clamp,lerp} from './vox.js';import {lake} from './water.js';import {TEXTS} from './letters.js';
export const PI=Math.PI,TAU=PI*2;
export const P={A:{x:0,z:80,ry:0},B:{x:66,z:64,ry:-.5},C:{x:104,z:2,ry:.3},D:{x:76,z:-60,ry:1.05},E:{x:22,z:-86,ry:1.57},F:{x:-48,z:-68,ry:2.0},G:{x:-94,z:-18,ry:PI},H:{x:-108,z:44,ry:3.55,y:26},I:{x:-54,z:98,ry:4.71}};
export const at=(p,[x,y,z])=>{const k=P[p],c=Math.cos(k.ry),s=Math.sin(k.ry);return[k.x+x*c+z*s,(k.y||0)+y,k.z-x*s+z*c]};
export const dirOf=(p,[x,y,z])=>{const c=Math.cos(P[p].ry),s=Math.sin(P[p].ry);return[x*c+z*s,y,-x*s+z*c]};
// Minecraft-like pixel grain, fixed to the world, so every block looks textured
export const blk=(o={})=>{const m=mat({roughness:.9,...o});m.onBeforeCompile=s=>{
  s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;varying vec3 vWN;').replace('#include <begin_vertex>',`#include <begin_vertex>
   vec4 wq=vec4(position,1.);vec3 nq=normal;
   #ifdef USE_INSTANCING
   wq=instanceMatrix*wq;nq=mat3(instanceMatrix)*nq;
   #endif
   vWP=(modelMatrix*wq).xyz;vWN=normalize(mat3(modelMatrix)*nq);`);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vWP;varying vec3 vWN;float hq(vec3 p){p=fract(p*.3183+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}').replace('#include <color_fragment>',`#include <color_fragment>
   {float D=length(vViewPosition);const float S=1.;vec3 q=vWP*S-vWN*.03,a=floor(q),b=floor(vWP-vWN*.03);float n=(hq(a)-.5)*.16*(1.-smoothstep(18.,52.,D))+(hq(b)-.5)*.17*(1.-smoothstep(90.,240.,D));
    vec3 f=abs(fract(q)-.5),aw=abs(vWN);float px=length(fwidth(q));float e=max(max(aw.x>.6?0.:f.x,aw.y>.6?0.:f.y),aw.z>.6?0.:f.z);float g=smoothstep(.478-px*.6,.49,e)*(1.-smoothstep(.25,.7,px));diffuseColor.rgb*=(1.+n)*(1.-.34*g);}`)};return m};
const seg=(x,z,a,b)=>{const dx=b[0]-a[0],dz=b[1]-a[1],u=clamp(((x-a[0])*dx+(z-a[1])*dz)/(dx*dx+dz*dz));return Math.hypot(x-a[0]-dx*u,z-a[1]-dz*u)};
const poly=(x,z,Q,cl)=>{let m=1e9;for(let i=0;i<Q.length-(cl?0:1);i++)m=Math.min(m,seg(x,z,Q[i],Q[(i+1)%Q.length]));return m};
const ROAD=['A','B','C','D','E','F','G','H','I'].map(k=>[P[k].x,P[k].z]);export const road=(x,z)=>poly(x,z,ROAD,1);
export const EW=50,EH=25;export const almond=(x,z)=>Math.abs(z)-EH*(1-(x/EW)**2);           // <0 inside the eye
const CAN=[[-46,0],[-74,-10],[-94,-18]],RIV=[[46,0],[70,20],[88,32],[190,40]];
export const water=(x,z)=>Math.min(almond(x,z),Math.hypot(x-P.G.x,z-P.G.z)-17,poly(x,z,CAN)-3.4,poly(x,z,RIV)-4.5);
const near=(x,z)=>Math.min(...Object.values(P).map(p=>Math.hypot(x-p.x,z-p.z)));
export const height=(x,z)=>{const r=Math.hypot(x,z),a=Math.atan2(z,x);let y=0;const hd=Math.hypot(x-P.H.x,z-P.H.z);
  const flat=clamp((Math.min(near(x,z)-20,road(x,z)-5,water(x,z)-6))/16);
  y+=flat*(1.2+1.2*Math.sin(x*.07)*Math.cos(z*.06));const out=clamp((r-118)/34),north=clamp((-z+40)/90);y+=flat*out*(6+34*north)*(.62+.38*Math.sin(a*9)+.2*Math.sin(a*23+r*.1));
  const c=[[-24,-126,30],[34,-134,36],[96,-112,26],[142,-38,24],[-108,-92,24]];for(const[q,w,h]of c){const d=Math.hypot(x-q,z-w);y=Math.max(y,h*(1-d/34))}
  if(hd<32)y=Math.max(y,hd<8?26:Math.floor((26-(hd-8)*1.12)/2)*2);
  return Math.max(0,Math.round(y))};
const shore=a=>158+9*Math.sin(a*3+1)+5*Math.sin(a*7);
export const land=(x,z)=>Math.hypot(x,z)<shore(Math.atan2(z,x));
export const mustard=(x,z)=>x<4&&z>62&&Math.hypot(x,z)<150&&x>-104;
export function tree(b,R,x,y,z,h,r,c,q=1){for(let i=0;i<Math.ceil(h);i++)b.add(x,y+i+.5,z,q*.8,1,q*.8,'#6b4a30');const n=Math.ceil(r/q);for(let i=-n;i<=n;i++)for(let j=-1;j<=n;j++)for(let k=-n;k<=n;k++){const d=Math.hypot(i,j*1.25,k)*q;if(d>r+.2||d<r-1.5*q||R()<.12)continue;b.add(x+i*q,y+h+j*q,z+k*q,q,q,q,c[(R()*c.length)|0],{j:.08})}}
export function house(b,g,R,x,y,z,w,d,h,o={}){const ry=o.ry||0,c=Math.cos(ry),s=Math.sin(ry),A=(X,Y,Z,W,H,D,cl,to=b,k={})=>to.add(x+X*c+Z*s,y+Y,z-X*s+Z*c,W,H,D,cl,{ry,j:.05,...k});
  const wall=o.wall||['#f1dfba','#e8a77f','#8fc1b8','#f0c56c','#d9705a','#f6ead2'][(R()*6)|0],roof=o.roof||['#a8412f','#b5533a','#7c3a34','#2f6f74'][(R()*4)|0],wd='#5b3a26';
  A(0,.3,0,w+.6,.6,d+.6,'#9b8a78');A(0,h/2+.5,0,w,h,d,wall);for(const X of[-1,1])for(const Z of[-1,1])A(X*w/2,h/2+.5,Z*d/2,.5,h,.5,wd);const fl=Math.max(1,Math.round(h/3.2));
  for(let f=0;f<fl;f++){const yy=.6+f*(h/fl);if(f)A(0,yy,0,w+.35,.35,d+.35,wd);for(const sd of[1,-1])for(let i=0;i<Math.floor(w/2);i++){const X=(i-(Math.floor(w/2)-1)/2)*2;if(!f&&Math.abs(X)<.8&&sd>0){A(X,1.5,d/2+.06,1.1,2,.14,'#4a2c1c');continue}A(X,yy+h/fl*.55,sd*(d/2+.05),1.15,1.35,.12,wd);A(X,yy+h/fl*.55,sd*(d/2+.09),.85,1.05,.12,R()<.8?'#ffc35c':'#ff9a4a',g,{g:o.lit??1.15});if(R()<.5)A(X,yy+h/fl*.55-.85,sd*(d/2+.25),1.2,.3,.4,['#e23a5a','#f2b632','#4f9a48'][(R()*3)|0])}
    for(const sd of[1,-1])for(let i=0;i<Math.floor(d/2.4);i++){const Z=(i-(Math.floor(d/2.4)-1)/2)*2.2;A(sd*(w/2+.06),yy+h/fl*.55,Z,.12,1.05,.85,'#ffc35c',g,{g:o.lit??1.15})}}
  const T=h+.5;if(o.flat){A(0,T+.25,0,w+1,.5,d+1,roof);for(let i=0;i<w;i+=1.4)for(const Z of[-1,1])A(-w/2+.7+i,T+.8,Z*(d/2+.2),.7,.7,.4,roof)}else{const n=Math.ceil((d+1.4)/1.6);for(let i=0;i<n;i++)A(0,T+.3+i*.6,0,w+1.2-i*(o.hip===0?0:.7),.62,Math.max(.8,d+1.4-i*1.6),roof,b,{j:.1})}}
export const WAVE={r:{value:0},a:{value:0}};
const wavy=m=>{const f=m.onBeforeCompile;m.onBeforeCompile=(s,r)=>{if(f)f.call(m,s,r);s.uniforms.uWr=WAVE.r;s.uniforms.uWa=WAVE.a;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float uWr,uWa;').replace('#include <project_vertex>','vec4 mvPosition=instanceMatrix*vec4(transformed,1.);{float wd=length(instanceMatrix[3].xz)-uWr;mvPosition.y+=uWa*exp(-wd*wd/70.)*step(-2.2,instanceMatrix[3].y);}mvPosition=modelViewMatrix*mvPosition;gl_Position=projectionMatrix*mvPosition;')};m.customProgramCacheKey=()=>'wavy';return m};
const wavyG=m=>{wavy(m);m.customProgramCacheKey=()=>'wavyG';return m};
export function buildWorld(s){const R=rng(77),B=blk(),G=new Bag(1,wavy(blk())),GL=new Bag(9,wavyG(glow()));
  const gr=['#6fae45','#7cbb4e','#64a03e'],dg=['#4f8c3c','#5a9942'],st=['#8d8c88','#9b9a94','#7f7f7d'],sn=['#dcc69a','#d3bb8c','#e5d2aa'],pv=['#c9a783','#bd9873','#d6b793'],ye=['#f5c62e','#eeb91f','#fbd548'],pick=c=>c[(R()*c.length)|0];
  for(let x=-172;x<=172;x+=2)for(let z=-172;z<=172;z+=2){if(!land(x,z))continue;const w=water(x,z);if(w<0){G.add(x,-2.6,z,2,1,2,'#2c8f94');continue}const y=height(x,z),r=Math.hypot(x,z),e=shore(Math.atan2(z,x))-r,rd=road(x,z);
    const c=e<6&&y<3?sn:rd<3.2?pv:w<2.4?sn:mustard(x,z)?((Math.floor(z/9)+Math.floor(x/22))%5===0?gr:ye):y>24?['#f4f4f0','#e8eef0']:y>11&&!(Math.hypot(x-P.H.x,z-P.H.z)<34)?st:(Math.sin(x*.09)+Math.cos(z*.08)>.7?dg:gr);
    const D=Math.max(3,Math.min(y+3,9));G.add(x,y-D/2,z,2,D,2,pick(c),{j:.05});if(c===gr&&R()<.05)G.add(x+R()-.5,y+.25,z+R()-.5,.4,.5,.4,pick(['#f25c7a','#fff4dc','#ffc531','#f08a3c']))}
  s.add(G.tiles());
  const sea=lake(620,s),rf=sea.onBeforeRender;sea.onBeforeRender=(...a)=>{if(CTX.sub)return;const v=TEXTS.map(o=>o.visible);TEXTS.forEach(o=>o.visible=false);rf(...a);TEXTS.forEach((o,i)=>o.visible=v[i])};sea.position.y=-.55;s.add(sea);
  // town, trees, fields, bridges, boats
  const TR=new Bag(3,blk()),lawn=(x,z)=>Math.abs(x)<39&&z>26&&z<56,H=new Bag(3,wavy(blk())),HI=new Bag(6,blk()),pts=[],ok=(x,z,d)=>pts.every(q=>Math.hypot(q[0]-x,q[1]-z)>d);let n=0;
  for(let i=0;i<4200&&n<250;i++){const x=(R()-.5)*300,z=(R()-.5)*300,r=Math.hypot(x,z);if(r>146||water(x,z)<7||road(x,z)<9||near(x,z)<(Math.hypot(x-P.H.x,z-P.H.z)<40?34:25)||height(x,z)>7||!ok(x,z,10.5))continue;if(mustard(x,z)&&R()<.93)continue;if(z<20&&x>84&&R()<.6)continue;pts.push([x,z]);n++;
    const tall=R()<.22;house(lawn(x,z)?TR:H,lawn(x,z)?TR:GL,R,x,height(x,z)-.4,z,5+((R()*3)|0),5+((R()*2)|0),tall?9:4+((R()*2)|0)*2.6,{ry:(R()*4|0)*PI/2,flat:R()<.2})}
  const LV=[['#4f9a3e','#5aa847','#438a36'],['#4f9a3e','#5aa847','#438a36'],['#f39ab4','#f8b9c9','#ea7f9f'],['#f29a35','#f6b04c','#e6842a'],['#d8443a','#e8584a']];n=0;
  for(let i=0;i<4000&&n<330;i++){const x=(R()-.5)*306,z=(R()-.5)*306;if(!land(x*1.05,z*1.05)||water(x,z)<4||road(x,z)<8||near(x,z)<24||height(x,z)>14||!ok(x,z,6.4)||mustard(x,z)&&R()<.88)continue;pts.push([x,z]);n++;const f=[-48,-68],gro=Math.hypot(x-f[0],z-f[1])<48;tree(lawn(x,z)?TR:H,R,x,height(x,z)-.3,z,3+R()*2,2+R()*1.2,LV[gro?(R()*2|0):(R()*5)|0],1)}
  // lamp posts along the ring road
  for(let i=0;i<ROAD.length;i++){const a=ROAD[i],b=ROAD[(i+1)%ROAD.length],L=Math.hypot(b[0]-a[0],b[1]-a[1]),dx=(b[0]-a[0])/L,dz=(b[1]-a[1])/L;for(let q=20;q<L-18;q+=9)for(const sd of[-1,1]){const x=a[0]+dx*q-dz*4.4*sd,z=a[1]+dz*q+dx*4.4*sd;if(water(x,z)<1)continue;const y=height(x,z);H.add(x,y+1.4,z,.25,2.8,.25,'#4a3326');GL.add(x,y+3,z,.6,.6,.6,'#ffbe58',{g:1.5});H.add(x,y+3.4,z,.8,.2,.8,'#4a3326')}}
  const bridge=(x,z,ry,w,len)=>{const c=Math.cos(ry),sn2=Math.sin(ry);for(let i=-len;i<=len;i++){const u=i/len,y=(1-u*u)*3.2;H.add(x+i*sn2,y+.1,z+i*c,w,.5,1.05,i%2?'#a56b43':'#b97b4e',{ry});for(const sd of[-1,1]){H.add(x+i*sn2+sd*w/2*c,y+.9,z+i*c-sd*w/2*sn2,.3,1.2,.3,'#6b4027',{ry});H.add(x+i*sn2+sd*w/2*c,y+1.5,z+i*c-sd*w/2*sn2,.35,.22,1.05,'#d8a050',{ry});if(i%4===0)GL.add(x+i*sn2+sd*w/2*c,y+1.9,z+i*c-sd*w/2*sn2,.4,.5,.4,'#ffbe58',{g:1.5})}}};
  bridge(84,29,-.55,6,9);bridge(-101,16,PI+.15,5,0.001+4);bridge(-70,-9,.35,4,7);
  for(let i=0;i<16;i++){const a=i/16*TAU,x=i<7?Math.cos(a)*30+(i-3)*2:Math.cos(a)*188,z=i<7?(i%2?1:-1)*(8+R()*6)*(1-(x/60)**2):Math.sin(a)*188,ry=R()*3,c=Math.cos(ry),q=Math.sin(ry),k=i<7?1:2.6;if(i<7&&Math.hypot(x,z)<18)continue;const A=(X,Y,Z,w,h,d,cl,to=H,o={})=>to.add(x+(X*c+Z*q)*k,-.5+Y*k,z+(-X*q+Z*c)*k,w*k,h*k,d*k,cl,{ry,...o});A(0,.25,0,1.3,.5,3.6,'#7a4a2e');A(0,.45,2,1,.7,.7,'#7a4a2e');A(0,.45,-2,1,.7,.7,'#7a4a2e');A(0,1.9,0,.14,3,.14,'#5a3824');for(let j=0;j<5;j++)A(.05,1.3+j*.45,.1,.08,.44,2.3-j*.38,j%2?'#fff1d6':'#e2574a');A(0,.9,1.6,.3,.3,.3,'#ffbe58',GL,{g:1.5})}
  // windmills in the mustard, haystacks
  const mills=[];for(const[x,z]of[[-30,124],[-86,112],[-72,130]]){for(let i=0;i<8;i++)H.add(x,1+i*1.4,z,4.6-i*.32,1.45,4.6-i*.32,i%2?'#f6e8cc':'#ecd9b4');for(let i=0;i<4;i++)H.add(x,12+i*.6,z,3.6-i*.9,.6,3.6-i*.9,'#a8412f');const m=new THREE.Group(),b=new Bag(4,blk());for(let k=0;k<4;k++)for(let i=1;i<8;i++){const a=k*PI/2;b.add(Math.cos(a)*i*.8,Math.sin(a)*i*.8,0,.8,.8,.16,'#7a4a2e',{rz:a});b.add(Math.cos(a)*i*.8-Math.sin(a)*.6,Math.sin(a)*i*.8+Math.cos(a)*.6,.05,.78,.9,.1,i%2?'#fff3dc':'#e2574a',{rz:a})}m.add(b.build());m.position.set(x+2,11.4,z);m.rotation.y=PI/2;s.add(m);mills.push(m)}
  // the iris: a round garden island in the lake with a dark pool, so the lake is an eye seen from the sky
  for(let x=-17;x<=17;x++)for(let z=-17;z<=17;z++){const r=Math.hypot(x,z);if(r>16.6)continue;const hl=Math.hypot(x-5,z-5.5)<3.4||Math.hypot(x+5,z+6)<1.7;const c=hl?'#fffaf0':r<7.4?'#0d0a10':r<9?'#5a2a12':r<15?(Math.sin(Math.atan2(z,x)*22)>0?'#b8661f':'#e29a34'):'#3a1a10';H.add(x,-.4+(r<7.4?-.1:0),z,1.01,1,1.01,hl?(r<7.4?'#0d0a10':r<9?'#5a2a12':'#b8661f'):c,{j:.05});if(hl)HI.add(x,-.3,z,1.03,1.1,1.03,'#fffaf0',{j:.02})}
  const glint=HI.build(false);s.add(glint);
  s.add(H.tiles(),GL.tiles(40,false));
  // clouds
  const cb=new Bag(5,mat({roughness:1,emissive:'#fff2ea',emissiveIntensity:.15}));for(let i=0;i<34;i++){const a=R()*TAU,r=170+R()*170,x=Math.cos(a)*r,z=Math.sin(a)*r,y=34+R()*34;for(let k=0;k<12;k++){const u=(R()-.5)*2;cb.add(x+u*13,y+Math.round(R()*2)*1.6,z+(R()-.5)*8,7+R()*5,2.4,5+R()*4,'#fff6ec',{j:.02})}}s.add(cb.build(false));
  return{sea,glint,up:t=>mills.forEach((m,i)=>m.rotation.z=t*Math.PI/2*25/43.886+i),R,B}}
