// The opening of version 6: version 5's fall, but from behind and above (60 degrees) instead of straight overhead: a glide, not a dip. From above the clouds we look at the two of them and never look away: the distance shrinks
// in one breath, ship, deck, skylight, room, and just after one second we stand by his shoulder. No sinking and climbing on the way.
import {THREE,V3,rng,lerp,clamp,ss} from './kit.js';import {E1} from './common.js';import {GOLDEN} from './board.js';import {pchip} from './vox.js';import {words,drawW} from './flow.js';
import {aer,RISE,SC,DZ,CC,CE,S2} from './w1.js';import {mkCabin} from './cabin.js';
const D=Math.PI/180,L=Math.log,T=CC.l,v1=CC.p.map((v,i)=>v-T[i]),dc=Math.hypot(...v1),ec=Math.asin(v1[1]/dc)/D,ac=Math.atan2(v1[0],v1[2])/D;
const E0=60,T0=-.20,T1=1.35,TE=2.66,q5=u=>{u=clamp(u);return u*u*u*(u*(u*6-15)+10)},cv=L=>{const g=pchip(L.map(q=>q[0]),L.map(q=>q[1]));return t=>g(clamp(t,L[0][0],L.at(-1)[0]))};
// in the room's metres
export const fall=t=>{const e=soft((t-T0)/(T1-T0)),d=Math.exp(lerp(L(1500),L(dc),e))*(1+.075*clamp((TE-t)/(TE-1))),w=q5((t-.75)/(1.68-.75)),E=lerp(E0,ec,w)*D,a=ac*w*D;return{p:[T[0]+d*Math.cos(E)*Math.sin(a),T[1]+d*Math.sin(E),T[2]+d*Math.cos(E)*Math.cos(a)],l:T,f:lerp(49,CC.f,e)}};
const soft=u=>{u=clamp(u);return .4*u*u*(3-2*u)+.6*q5(u)};
const range=(a,b,f)=>[...Array(Math.round((b-a)*60)+1)].map((_,i)=>{const t=a+i/60,c=f(t);return[t,c.p,c.l,c.f]});
const ship=t=>{const c=fall(t);return{p:S2(c.p),l:S2(c.l),f:c.f}};
export const INTO6=(()=>{for(let t=.5;t<1.4;t+=.002)if(fall(t).p[1]<CE+1.7)return t})();
// ---- the way up at the end: the old rise out of the dome, which goes on to the place where the fall begins
const A=[0,0,DZ],pol=([t,p,l,f])=>{const v=p.map((x,i)=>x-A[i]),d=Math.hypot(...v);return{t,d:L(d),e:Math.asin(v[1]/d)/D,a:Math.atan2(v[0],-v[2])/D,x:l[0],y:l[1],z:l[2],f}};
const K=[...RISE.filter(k=>k[0]<-.40).map(pol),{t:-.30,d:L(820),e:70,a:.6,x:0,y:0,z:36,f:48.6},{t:-.22,d:L(1200),e:62.5,a:.2,x:0,y:0,z:58,f:49},...[-.12,-.06,0,.06].map(t=>{const c=ship(t);return pol([t,c.p,c.l,c.f])})],C=Object.fromEntries('deaxyzf'.split('').map(n=>[n,cv(K.map(k=>[k.t,k[n]]))]));
const rise=t=>{const d=Math.exp(C.d(t)),e=C.e(t)*D,a=C.a(t)*D;return{p:[A[0]+Math.sin(a)*Math.cos(e)*d,A[1]+Math.sin(e)*d,A[2]-Math.cos(a)*Math.cos(e)*d],l:[C.x(t),C.y(t),C.z(t)],f:C.f(t)}};
// ---- soft clouds with real depth
const puffTex=()=>{const N=192,R=rng(77),P=new Float32Array(65536),dt=new Uint8Array(N*N*4);for(let i=0;i<65536;i++)P[i]=R();const ns=(x,y)=>{const a=Math.floor(x),b=Math.floor(y),q=(i,j)=>P[((a+i)&255)+(((b+j)&255)<<8)];let u=x-a,v=y-b;u=u*u*(3-2*u);v=v*v*(3-2*v);return lerp(lerp(q(0,0),q(1,0),u),lerp(q(0,1),q(1,1),u),v)};const fb=(x,y)=>{let s=0,a=.5;for(let i=0;i<5;i++){s+=a*ns(x+i*17,y+i*9);a*=.5;const X=(x*.8-y*.6)*2.03;y=(x*.6+y*.8)*2.03;x=X}return s/.97};
 for(let y=0;y<N;y++)for(let x=0;x<N;x++){const u=x/N*2-1,v=y/N*2-1,r=Math.hypot(u,v),n=fb(u*2.3+9,v*2.3+9),a=ss(.0,.62,(1-r)*1.15+(n-.5)*1.05-.06)*ss(1,.80,r),i=(y*N+x)*4;dt[i]=255*n;dt[i+1]=dt[i+2]=0;dt[i+3]=255*a}const t=new THREE.DataTexture(dt,N,N);t.magFilter=t.minFilter=THREE.LinearFilter;t.needsUpdate=true;return t};
// every cloud is a heap of soft puffs with real depth, lit from the upper right, lilac underneath
const cloudField=(s,L)=>{const R=rng(8),Q=[];L.forEach(([x,y,z,r,o])=>{const n=20,a0=(R()-.5)*.7;for(let i=0;i<n;i++){const a=R()*6.283,q=Math.sqrt(R()),X=Math.cos(a)*q*1.25,Z=Math.sin(a)*q*.62,u=X*Math.cos(a0)-Z*Math.sin(a0),w=X*Math.sin(a0)+Z*Math.cos(a0),h=(1-q*q)*.55*R();Q.push([x+u*r,y+h*r,z+w*r,r*(.34+.40*R())*(1.12-.55*q),clamp(.50+.36*u-.46*w+.50*(h-.12)+.16*(R()-.5)),R()*6.283,o])}});Q.sort((a,b)=>a[1]-b[1]);
 const G=new THREE.InstancedBufferGeometry(),pl=new THREE.PlaneGeometry(2,2);G.index=pl.index;G.setAttribute('position',pl.attributes.position);G.setAttribute('uv',pl.attributes.uv);G.setAttribute('c',new THREE.InstancedBufferAttribute(new Float32Array(Q.flatMap(q=>q.slice(0,4))),4));G.setAttribute('k',new THREE.InstancedBufferAttribute(new Float32Array(Q.flatMap(q=>q.slice(4))),3));G.instanceCount=Q.length;
 const m=new THREE.Mesh(G,new THREE.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{m:{value:puffTex()}},vertexShader:'attribute vec4 c;attribute vec3 k;varying vec2 v,p;varying vec2 q;void main(){float C=cos(k.y),S=sin(k.y);p=position.xy;v=mat2(C,-S,S,C)*position.xy*.5+.5;vec4 w=viewMatrix*vec4(c.xyz,1.);float d=-w.z;q=vec2(k.x,k.z*smoothstep(c.w*.4,c.w*3.2,d));w.xy+=position.xy*c.w;gl_Position=projectionMatrix*w;}',fragmentShader:'uniform sampler2D m;varying vec2 v,p,q;void main(){vec4 t=texture2D(m,v);float l=clamp(q.x+.20*dot(p,vec2(.55,.75))+.34*(t.r-.5),0.,1.);vec3 k=mix(vec3(.54,.44,.68),vec3(.98,.68,.58),smoothstep(.06,.42,l));k=mix(k,vec3(1.02,.93,.82),smoothstep(.42,.80,l));gl_FragColor=vec4(k,t.a*.80*q.y);}'}));m.frustumCulled=false;m.renderOrder=20;s.add(m);return()=>{}};
// heaps of cloud round the way down: we fall past them, the ship is always in the gap
// nothing white between the camera and the ship on the way up
const LN=[-.32,-.27,-.22,-.18,-.14,-.10,-.05].map(t=>{const c=rise(t);return[c.p,c.l].map(v=>V3(...v).multiplyScalar(SC))}),clear=([x,y,z,r])=>LN.every(([p,l])=>{const v=V3(x,y,z).sub(p),d=l.clone().sub(p).normalize(),k=v.dot(d);return k<-r*2||v.addScaledVector(d,-Math.max(0,k)).length()>Math.max(r*2.1,k*.11+r*.9)});
const more=s=>{const Q=rng(23),c0=ship(0).p.map(v=>v*SC),t0=ship(0).l.map(v=>v*SC),H=c0[1],P=[];
 for(let i=0;i<40;i++){const y=lerp(.17,.80,Math.pow(Q(),.9))*H,a=i*2.39996+Q()*.7,h=H-y,q=lerp(.30,.60,Q()),k=y/H,r=h*lerp(.06,.115,Q()),o=[lerp(t0[0],c0[0],k)+Math.cos(a)*h*q*.68,y,lerp(t0[2]-9,c0[2],k)+Math.sin(a)*h*q*1.05,r];if(clear(o))P.push([...o,1])}
 cloudField(s,P);
 return(t,cam,S,cl)=>{S.userData.U.ld.value=lerp(520,200,ss(.05,.4,t));cl.visible=false}};
const HIGH=E1({top:'#5a6cb8',mid:'#f0a07c',low:'#ffd9a0',midAt:.22,gain:1.05},['#ffc592',900,1900],{dir:[-.75,.62,.42],color:'#ffe0b8',power:2.7,size:62},['#fff0e4','#8a7aa0',1.15],{bloom:.6});
const O={more,rad:900,rv:[[0,.05],[1,.05]]};
export const aer6=(id,from,to,tm)=>aer(id,from,to,tm,tm?{...O,envs:[[-1.6,GOLDEN],[-.72,GOLDEN],[-.44,HIGH],[.7,HIGH]],keys:range(K[0].t,.05,rise)}:{...O,envs:[[from,HIGH],[.28,HIGH],[.52,GOLDEN],[to,GOLDEN]],keys:range(-.2,1.6,ship)});
// ---- the room: we are there for the words, and he draws while they are sung
export const cabin6=mkCabin({from:.2,drop:range(.2,TE,fall),dr:[[.80,.05],[1.9,.72],[2.7,1]],
 more:s=>{words(s,CC,5.2,[{w:[['Ankichi',.74],['mun',1.33]],y:424,size:196,font:'Hotel',max:860}],(g,o)=>{drawW(g,o,'#fff3dc','#6a1f34',20);drawW(g,o,'#fff6e6')},{dur:.42,out:3.12,outDur:.3})}});
