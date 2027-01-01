// RMS Titanic in blocks, 1 unit = 1 metre, bow at +z, waterline y=0. Real layout: 269 m long, 28 m wide, four raked buff funnels with black tops,
// raised forecastle and poop, two well decks, A deck glazed forward and open aft, 16 boats in two groups a side, two raked masts.
import {THREE,Bag,rng,lerp,clamp,ss,glow,mat} from './vox.js';import {paint} from './inlay.js';
export const L2=134.5,hb=(z,k=1)=>{ // half width at z; k 1 = deck, 0 = waterline
  if(z>48){const u=clamp((z-48)/(L2-48));return 14.1*lerp(Math.pow(1-Math.pow(u,1.75),1.12),Math.pow(1-Math.pow(u,2.5),.86),k)}
  if(z<-70){const u=clamp((-z-70)/(L2-70));return 14.1*lerp(Math.pow(1-Math.pow(u,1.5),1.25),Math.sqrt(Math.max(0,1-Math.pow(u,2.7))),k)}return 14.1};
export const sheer=z=>z>0?2.9*Math.pow(z/L2,2.3):1.7*Math.pow(-z/L2,2.2);
const top=z=>10.2+sheer(z)+(z>92?2.3:z<-96?2.3:0),FO=12.5; // top of the black hull
export const deckY=z=>top(z);
export function titanic({night=0,wreck=0,from=-L2,to=L2,lit=.8,bow=0,name=1,seed=3,clear=0,dome=1,stay=1,mast=1}={}){const g=new THREE.Group(),R=rng(seed),b=new Bag(5,mat({roughness:.7})),w=new Bag(6,glow()),W=wreck;
  const C=W?{blk:'#3f342b',blk2:'#4d3d2e',wht:'#6b5a45',red:'#4a3226',buf:'#6e5436',dk:'#5a4a38',gold:'#7a6040',met:'#4a4036'}:{blk:'#16181f',blk2:'#1c1f28',wht:'#f4f0e6',red:'#8e2f24',buf:'#f2bd66',dk:'#d6c3a2',gold:'#e8b84a',met:'#3a3d46'};
  const add=(x,y,z,a,h,d,c,o)=>{if(z<from||z>to)return;b.add(x,y,z,a,h,d,c,o)},lamp=(x,y,z,a,h,d,o={})=>{if(z<from||z>to||W)return;if(R()<lit)w.add(x,y,z,a,h,d,R()<.7?'#ffcf86':'#ffe2ae',{j:.15,g:night?2.0:1.35,...o});else b.add(x,y,z,a,h,d,'#2a3040',o)};
  // ---- hull plates that follow the lines
  const dz=1.75,rh=bow?.61:1.22;for(const s of[-1,1])for(let z=-L2;z<L2-.1;z+=dz){const T=top(z+dz/2),n=Math.ceil((T+3.2)/rh);for(let j=0;j<n;j++){const y=T-(j+.5)*rh,k=clamp(y/T),x0=hb(z,k),x1=hb(Math.min(L2,z+dz),k),a=Math.atan2(x1-x0,dz),off=(j&1)*.5;add(s*(x0+x1)/2,y,z+dz/2,.42,rh*1.03,Math.hypot(dz,x1-x0)*1.04,y<.55?C.red:(j<1&&(z>92||z<-96))?C.wht:(j+Math.floor(z/dz/2))%2?C.blk:C.blk2,{ry:s*a,j:W?.28:.10});
      if(j===1&&Math.abs(z)<200)add(s*((x0+x1)/2+.24),T-(z>92||z<-96?rh:.04),z+dz/2,.1,.22,Math.hypot(dz,x1-x0)*1.04,C.gold,{ry:s*a,j:.03})}
    // portholes, three rows
    for(const[yy,q]of[[3.1,.7],[5.5,.9],[7.9,1]]){const y=yy+sheer(z)*.9,k=clamp(y/T),x0=hb(z,k),x1=hb(Math.min(L2,z+dz),k);if(Math.abs(z)<(bow?112:118)&&R()<q)(W?(...p)=>add(...p.slice(0,6),'#1c1612',p[6]):lamp)(s*((x0+x1)/2+.2),y,z+dz/2,.12,.5,.5,{ry:s*Math.atan2(x1-x0,dz)})}}
  // stem post
  for(let y=-3;y<top(L2)-.2;y+=1)add(0,y,L2-.1-Math.pow(clamp((6-y)/9),2)*1.2,.7,1.05,.8,y<.4?C.red:C.blk);
  // ---- decks: planks
  const deck=(z0,z1,y,ins=.5,c=C.dk,pw=.9,pl=7)=>{for(let z=z0;z<z1;z+=pl)for(let x=-14;x<=14;x+=pw){const zz=z+((Math.round(x/pw)*3)%4)*pl/4,za=Math.max(z0,zz),zb=Math.min(zz+pl,z1),zc=(za+zb)/2;if(zb-za<.2||Math.abs(x)>Math.min(hb(za,1),hb(zb,1))-ins)continue;add(x,(typeof y==='function'?y(zc):y),zc,pw*.95,.24,(zb-za)*.99,c,{j:W?.3:.09})}};
  deck(92,L2-1.2,z=>top(z)-.55,.35,C.dk,bow?.3:.9,bow?1.5:7);deck(78,92,z=>9.2+sheer(z)-.6);deck(-96,-84,8.6);deck(-L2+1,-96,z=>top(z)-.55);
  if(!bow||from<60)for(let z=-100;z<100;z+=4)add(0,8.3+sheer(z)*.8,z,Math.min(hb(z,1),hb(z+4,1))*2-1.2,.3,4.05,C.dk,{j:.05});
  for(const s of[-1,1])for(let z=78;z<92;z+=2)add(s*(hb(z,1)-.2),top(z)-.3,z,.3,1.2,2,C.wht);
  // ---- rails: rods and posts round forecastle and poop
  const rail=(z0,z1,y,n=3,st=1.6,h=1.25)=>{for(const s of[-1,1])for(let z=z0;z<z1-.01;z+=st){const zb=Math.min(z1,z+st),x0=hb(z,1)-.16,x1=hb(zb,1)-.16,Y=typeof y==='function'?y(z):y,a=Math.atan2(x1-x0,zb-z);add(s*x0,Y+h/2,z,.07,h,.07,C.wht,{j:.02});for(let i=0;i<n;i++)add(s*(x0+x1)/2,Y+h*(i+1)/n-.02,(z+zb)/2,i===n-1?.1:.05,i===n-1?.09:.05,Math.hypot(zb-z,x1-x0)*1.02,C.wht,{ry:s*a,j:.02})}};
  rail(92,L2-.25,z=>top(z)-.42,bow?4:3,bow?1.1:1.8);rail(-L2+.3,-96,z=>top(z)-.42);
  // ---- forecastle gear
  if(to>100){for(const s of[-1,1]){for(const[x,z]of[[2.6,121],[3.4,113],[4.6,104]]){add(s*x,FO+1.1,z,.75,1.0,.75,C.met);add(s*x,FO+1.65,z,1.05,.24,1.05,C.met);add(s*x,FO+.62,z,1.2,.2,1.2,C.met)}for(let i=0;i<26;i++)add(s*1.35,top(126-i*.62)-.32,126-i*.62,.34,.2,.44,i%2?'#4a4d56':C.met,{ry:i%2?.5:0});for(const z of[124,116,107,99]){for(const q of[-.4,.4])add(s*(hb(z,1)-1.1),top(z)-.05,z+q,.34,.8,.34,C.met)}
      for(let i=0;i<9;i++)add(s*(1.2+i*.82),top(110)-.1,109.6-i*.62,.86,1.0,.14,C.wht,{ry:s*.65})}
    if(!bow){add(0,top(128)+.4,127.6,.5,2.0,.5,C.wht)}for(let i=0;!bow&&i<9;i++)add(0,top(128)+1.3+i*.24,127.4+i*.62,.3,.3,.7,C.wht,{rx:-.38});add(0,top(100)-.0,101,4.6,.9,5,C.wht);add(0,top(100)+.5,101,4.9,.16,5.3,'#8a7a62');
    for(const s of[-1,1]){const z=121,y=9.4,x=hb(z,.7);add(s*(x+.35),y,z,.5,2.6,.5,C.met);add(s*(x+.45),y-1.2,z,.5,.5,2.6,C.met);for(const q of[-1,1])add(s*(x+.45),y-.8,z+q*1.2,.5,1,.45,C.met)}}
  // ---- superstructure: B, A, boat deck
  const wall=(z0,z1,x,y0,h,fn)=>{for(const s of[-1,1])for(let z=z0;z<z1;z+=2){const X=Math.min(x,hb(z+1,1)-.05);add(s*X,y0+h/2,z+1,.4,h,2.02,C.wht,{j:W?.25:.035});fn&&fn(s,X,z+1)}};
  const win=(s,x,y,z,h=1.1,d=.95)=>W?add(s*(x+.16),y,z,.14,h,d,'#1a1511'):lamp(s*(x+.16),y,z,.14,h,d);
  wall(-78,77,14,10.2,2.8,(s,x,z)=>{if((z*.5|0)%5)win(s,x,11.75,z,1.05,.95)});
  wall(6,75,14,13,2.8,(s,x,z)=>{win(s,x,14.55,z-.48,1.35,.8);win(s,x,14.55,z+.48,1.35,.8)});
  for(const s of[-1,1])for(let z=-72;z<6;z+=2){add(s*13.95,13.55,z+1,.3,1.05,2.02,C.wht,{j:.03});if((z/2|0)%2===0)add(s*13.95,14.6,z+1,.26,2.4,.26,C.wht);add(s*13.95,15.62,z+1,.3,.36,2.02,C.wht);add(s*10,14.4,z+1,.3,2.8,2.02,W?C.wht:'#c9bda6');if((z/2|0)%2)win(s,9.98,14.5,z+1,1.2,1.1)}
  for(let x=-13;x<=13;x+=2)for(const[y,z,h]of[[11.6,77,2.8],[14.4,75,2.8]]){add(x,y,z,2.02,h,.4,C.wht,{j:.03});W?add(x,y+.2,z+.16,.8,1,.14,'#1a1511'):lamp(x,y+.2,z+.16,.8,1.0,.14)}
  deck(-72,75,15.9,-.2,C.dk,1.4,8);deck(-78,78,12.95,.3,C.dk,2,10);
  for(const s of[-1,1])for(let z=-72;z<75;z+=2.4)add(s*13.9,16.75,z,.06,1.3,.06,C.wht),add(s*13.9,17.35,z+1.2,.07,.07,2.4,C.wht),add(s*13.9,16.85,z+1.2,.05,.05,2.4,C.wht);
  // houses along the boat deck
  const house=(z0,z1,x,h,y=16)=>{for(let z=z0;z<z1;z+=2){for(const s of[-1,1]){add(s*x,y+h/2,z+1,.4,h,2.02,C.wht,{j:.03});if((z/2|0)%2)win(s,x,y+h*.55,z+1,1.05,1.0)}}for(const z of[z0,z1]){for(let q=-x+1;q<x;q+=2){add(q,y+h/2,z,2.02,h,.4,C.wht,{j:.03});z===z1&&(W||lamp(q,y+h*.55,z+.18,.9,1,.12))}}add(0,y+h+.12,(z0+z1)/2,x*2+.9,.26,z1-z0+.9,W?C.wht:'#e2d6c0',{j:.03})};
  house(26,64,6.4,2.7);house(2,24,6.0,2.7);house(-30,-2,5.6,2.7);house(-58,-34,5.2,2.7);house(64,73,7.4,3.2);
  // bridge with its wing cabs
  for(let x=-12;x<=12;x+=1.5)add(x,17.0,74.4,1.5,2,.3,C.wht);for(const s of[-1,1]){add(s*13,17.6,73.4,2.2,3.2,2.2,C.wht);W||w.add(s*13,18.2,74.55,1.4,.8,.1,'#ffdca0',{g:1.4});add(s*13,19.4,73.4,2.7,.3,2.7,C.wht)}for(let x=-6;x<=6;x+=1.5)W||w.add(x,17.9,73.3,1.05,1.05,.12,'#ffd694',{g:1.5});add(0,19.6,69,17,.3,10.5,C.wht);
  // glass dome of the staircase between funnels 1 and 2
  if(!W&&dome)for(let i=-3;i<=3;i++)for(let j=-3;j<=3;j++){const h=Math.sqrt(Math.max(0,12.5-i*i-j*j))*.38;if(h)w.add(i*.95,18.75+h,31+j*.95,.86,.35,.86,'#fff0c4',{g:night?1.9:1.2})}
  // ---- funnels
  const FZ=[45,18,-9.5,-37.5];FZ.forEach((z,f)=>{if(z<from||z>to||(W&&f<9))return;const H=19.5,n=24,m=15;for(let j=0;j<m;j++){const y=18.6+(j+.5)*H/m,zz=z-(y-18.6)*.165;for(let i=0;i<n;i++){const a=i/n*6.28319,x=Math.cos(a)*3.0,q=Math.sin(a)*3.85;add(x,y,zz+q,.42,H/m*1.03,1.02,j>m-4.1?'#15161a':C.buf,{ry:Math.PI/2-a+(Math.PI/2)*1+0,j:.05})}add(0,y,zz,4.9,H/m,6.4,j>m-4.1?'#101114':C.buf,{j:.03})}add(0,18.9,z,7,.8,8.6,C.wht);for(const s of[-1,1]){add(s*1.1,26,z+2.9-1.2,.3,14,.3,'#c9a46a',{rx:-.163})}});
  // ventilators
  for(const[x,z]of[[4.4,56],[4.4,36],[3.8,27],[4.4,9],[3.8,0],[4.2,-19],[4,-27],[3.8,-47],[4,-54]])for(const s of[-1,1]){add(s*x,20.2,z,.9,3,.9,C.wht);add(s*x,21.8,z+.35,1.3,1.3,1.5,C.wht);W||add(s*x,21.8,z+1.12,.95,.95,.1,'#a8482e')}
  // ---- lifeboats, 4 + 4 a side
  if(!W)for(const s of[-1,1])for(const z0 of[42,-66])for(let i=0;i<4;i++){const z=z0+i*9.6+4;for(let k=-4;k<=4;k++){const q=1-Math.pow(Math.abs(k)/4.7,2.2);add(s*12.6,17.7,z+k*.98,2.5*q,1.1,1,'#fbf7ec',{j:.02});add(s*12.6,17.0,z+k*.98,1.6*q,.6,1,'#e8e0cf',{j:.02});add(s*12.6,18.3,z+k*.98,2.3*q,.16,1,'#d8c7a4',{j:.04})}for(const q of[-3.6,3.6]){add(s*11.6,18.6,z+q,.22,3.8,.22,C.wht);add(s*12.2,20.4,z+q,1.4,.22,.22,C.wht)}}
  // ---- masts, crow's nest, stays, well-deck cranes
  const bar=(a,c,r,k)=>{if(!mast&&Math.max(a[1],c[1])>35)return;const A=new THREE.Vector3(...a),D=new THREE.Vector3(...c),m=A.clone().add(D).multiplyScalar(.5),d=D.clone().sub(A),l=d.length();if(m.z<from||m.z>to)return;const q=new THREE.Mesh(BX,k);q.position.copy(m);q.quaternion.setFromUnitVectors(UP,d.divideScalar(l));q.scale.set(r,l,r);q.castShadow=r>.2;g.add(q)};const mm=mat({color:W?'#5a4632':'#b98a54'}),ln=mat({color:W?'#3a3028':'#2a2622'});
  if(!W||1){if(!W){bar([0,9,97],[0,48,90.5],.75,mm);bar([0,9,-101],[0,47,-107],.7,mm);mast&&add(0,27.5,94.4,2,1.7,1.6,'#d8c49a');if(stay){bar([0,47.5,90.6],[0,46.5,-106.8],.09,ln);bar([0,47,90.6],[0,38,42],.07,ln)}bow||bar([0,47.5,90.6],[0,FO+1.5,131],.1,ln);for(const s of[-1,1]){for(let i=0;i<4;i++)bar([s*(hb(94-i*2.4,1)-.4),10,94-i*2.4],[0,40,91.8],.08,ln);for(let i=0;i<3;i++)bar([s*13,10,-102-i*2.4],[0,40,-105.9],.08,ln);FZ.forEach(z=>{for(const q of[-1,1])bar([s*3,36,z-2.9],[s*12,16.4,z+q*9],.06,ln)})}}
    for(const z of[86,-90])for(const s of[-1,1]){add(s*8,11.5,z,1,4.4,1,C.wht);for(let i=0;i<7;i++)add(s*(8-i*.85),13.6+i*.55,z,1,.4,.4,C.wht,{rz:-s*.57})}}
  for(let i=0;i<3;i++)add(0,9.3,88-i*4.6,5.4,1.1,3.6,W?C.wht:'#e6dcc8');
  if(W){const rb=rng(9);for(let i=0;i<900;i++){const s=rb()<.5?-1:1,z=60+rb()*74,T=top(z),y=T-rb()*rb()*T*.9,k=clamp(y/T),h=.5+rb()*2.6;if(clear&&s<0&&z>clear[0]&&z<clear[1]&&y-h<clear[3]&&y>clear[2])continue;add(s*(hb(z,k)+.35),y-h/2,z,.16+rb()*.22,h,.16+rb()*.22,['#a4602c','#8a4a22','#c07a3a','#6e3a1e'][i%4],{j:.2})}for(let i=0;i<300;i++){const s=rb()<.5?-1:1,z=94+rb()*40,h=.3+rb()*1.1;add(s*(hb(z,1)-.16),top(z)+.8-h/2,z,.12,h,.12,['#a4602c','#c07a3a'][i%2],{j:.2})}}
  g.add(b.build());if(w.a.length)g.add(w.build(false));
  if(name&&to>120)for(const s of[-1,1]){const z=bow?125.6:117.5,qq=bow?.62:1,k=paint(g,8.6*qq,1.35*qq,[['TITANIC',.92*qq,0,0,8*qq,W?'#8a6a48':'#f3d9a0']],{font:'Cinz',wear:W?.6:.05,lit:.35,n:[24,2],fn:(x,y)=>{const Z=z-s*x*1,Y=top(Z)-(bow?1.32:2.45)+y;return[s*(hb(Z,clamp(Y/top(Z)))+.3),Y,Z]}});k.renderOrder=2}
  g.userData.top=top;return g}
const BX=new THREE.BoxGeometry(1,1,1),UP=new THREE.Vector3(0,1,0);
