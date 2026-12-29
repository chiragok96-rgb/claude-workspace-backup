// Lyric words as real objects. Every style is a material of its scene: flags in the breeze, satin ribbon, jasmine, jewellery, drawer plates,
// foil balloons on strings, star studs, rope, piped cream, ice, dew. Same timing options as word() in vox.js (t, inDur, out, outDur, exit, size).
import {THREE,ss,lerp,clamp,rng,glow} from './vox.js';
import {phys,gold,Tubes} from './dolls.js';
import {TTFLoader} from '/node_modules/three/examples/jsm/loaders/TTFLoader.js';
import {Font} from '/node_modules/three/examples/jsm/loaders/FontLoader.js';
const V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),F={};
await Promise.all([['s','Caprasimo-Regular'],['r','PaytoneOne-Regular']].map(async([k,f])=>{const n=new Font(await new TTFLoader().loadAsync(`fonts/${f}.ttf`)),g=new THREE.ShapeGeometry(n.generateShapes('H',100));g.computeBoundingBox();F[k]={f:n,cap:g.boundingBox.max.y,adv:c=>(n.data.glyphs[c]||n.data.glyphs['?']).ha*(100/n.data.resolution),shapes:{}}}));
const shapes=(k,c)=>F[k].shapes[c]??=(()=>{const L=F[k].f.generateShapes(c,100),q=1/F[k].cap,b=new THREE.ShapeGeometry(L);b.computeBoundingBox();const cx=(b.boundingBox.max.x+b.boundingBox.min.x)/2;
  // plain polygons, cap height 1, centred on x: bevels stay clean and there is nothing to rescale later
  const fix=P=>{const o=[];for(const p of P){const v=new THREE.Vector2((p.x-cx)*q,p.y*q);if(!o.length||v.distanceTo(o.at(-1))>.004)o.push(v)}if(o.length>1&&o[0].distanceTo(o.at(-1))<.004)o.pop();return o};
  return{w:(b.boundingBox.max.x-b.boundingBox.min.x)*q,S:L.map(s=>{const e=s.extractPoints(7),r=new THREE.Shape(fix(e.shape));r.holes=e.holes.map(h=>new THREE.Path(fix(h)));return r})}})();
export const GE={},geo=(k,c,d,b,grow=0)=>GE[[k,c,d,b,grow]]??=(()=>{const g=new THREE.ExtrudeGeometry(shapes(k,c).S,{depth:d,bevelEnabled:true,bevelThickness:b,bevelSize:b,bevelOffset:grow-b*(grow?1:.62),bevelSegments:5,curveSegments:7});return g})();
// points inside a letter, centre lines first, `sp` apart
const PT={},points=(k,c,sp,min=.035)=>PT[[k,c,sp,min]]??=(()=>{const N=110,W=170,cv=document.createElement('canvas');cv.width=W;cv.height=N+20;const g=cv.getContext('2d');g.fillStyle='#fff';for(const s of shapes(k,c).S){g.beginPath();for(const P of[s.getPoints(),...s.holes.map(h=>h.getPoints())]){P.forEach((p,i)=>g[i?'lineTo':'moveTo'](W/2+p.x*N,N+8-p.y*N));g.closePath()}g.fill('evenodd')}
  const D=g.getImageData(0,0,W,N+20).data,on=(x,y)=>x>=0&&y>=0&&x<W&&y<N+20&&D[(y*W+x)*4+3]>127,q=[];for(let y=0;y<N+20;y+=2)for(let x=0;x<W;x+=2){if(!on(x,y))continue;let r=1;o:for(;r<22;r++)for(let a=0;a<16;a++)if(!on(Math.round(x+Math.cos(a*.3927)*r),Math.round(y+Math.sin(a*.3927)*r)))break o;if(r/N>=min)q.push([(x-W/2)/N,(N+8-y)/N,r/N])}
  q.sort((a,b)=>b[2]-a[2]||a[1]-b[1]);const o=[];for(const p of q)if(o.every(e=>Math.hypot(e[0]-p[0],e[1]-p[1])>=sp))o.push(p);return o})();
// single-line alphabet for ribbon, rope and cream: [width, strokes]; a stroke starting with 1 is curved
const AB={A:[.76,[0,0,0,.38,1,.76,0],[0,.15,.33,.61,.33]],B:[.64,[0,0,0,0,1],[1,0,1,.4,.97,.54,.76,.4,.55,0,.52],[1,0,.52,.46,.49,.64,.26,.46,.02,0,0]],C:[.7,[1,.7,.8,.42,1,.1,.82,0,.5,.1,.18,.42,0,.7,.2]],D:[.7,[0,0,0,0,1],[1,0,1,.38,.95,.66,.72,.7,.5,.66,.28,.38,.05,0,0]],E:[.58,[0,.58,1,0,1,0,0,.58,0],[0,0,.52,.48,.52]],G:[.74,[1,.7,.82,.42,1,.1,.82,0,.5,.1,.18,.42,0,.7,.16,.72,.46],[0,.72,.46,.44,.46]],H:[.68,[0,0,0,0,1],[0,.68,0,.68,1],[0,0,.5,.68,.5]],I:[0,[0,0,0,0,1]],J:[.46,[1,.46,1,.46,.6,.45,.24,.28,.01,.07,.04,0,.24]],K:[.64,[0,0,0,0,1],[0,.62,1,.02,.42],[0,.2,.59,.66,0]],L:[.54,[0,0,1,0,0,.54,0]],M:[.86,[0,0,0,.06,1,.43,.28,.8,1,.86,0]],N:[.68,[0,0,0,0,1,.68,0,.68,1]],O:[.78,[1,.39,1,.08,.82,0,.5,.08,.18,.39,0,.7,.18,.78,.5,.7,.82,.39,1]],R:[.64,[0,0,0,0,1],[1,0,1,.42,.97,.59,.74,.42,.5,0,.48],[0,.3,.48,.64,0]],S:[.6,[1,.58,.86,.32,1,.06,.8,.14,.58,.46,.44,.58,.22,.3,0,0,.13]],P:[.6,[0,0,0,0,1],[1,0,1,.42,.97,.59,.74,.42,.5,0,.46]],T:[.7,[0,0,1,.7,1],[0,.35,1,.35,0]],U:[.68,[1,0,1,0,.62,.03,.25,.34,0,.65,.25,.68,.62,.68,1]]};
export const NS=30,strokes=str=>{const o=[],bx=[];let x=0;for(const c of str){const[w,...S]=AB[c];bx.push(x+w/2);for(const s of S){const P=[];for(let i=1;i<s.length;i+=2)P.push(V(x+s[i],s[i+1],0));let Q;if(s[0])Q=new THREE.CatmullRomCurve3(P,false,'centripetal').getSpacedPoints(NS);else{const L=new THREE.CurvePath();for(let i=1;i<P.length;i++)L.add(new THREE.LineCurve3(P[i-1],P[i]));Q=L.getSpacedPoints(NS);if(P.length>2)for(let k=0;k<2;k++)Q=Q.map((p,i)=>i&&i<NS?p.clone().multiplyScalar(2).add(Q[i-1]).add(Q[i+1]).multiplyScalar(.25):p)}o.push({Q,x})}x+=w+.4}const w=x-.4;for(const s of o)for(const p of s.Q)p.x-=w/2;return{w:w+.22,S:o,n:o.length}};
const back=u=>{u=clamp(u);const c=1.9;return 1+(c+1)*(u-1)**3+c*(u-1)**2};
const cv=document.createElement('canvas').getContext('2d'),oldW=(s,z)=>{cv.font="800 100px 'Inter Tight'";return cv.measureText(s).width*z/100};
const IV='#fff1da',RD='#d4122e',BL='#1c4fd8',GD='#ffc04a';
const goldM=(e=.35)=>{const m=gold();m.color.set('#ffcf5e');m.emissive.set('#b06a08');m.emissiveIntensity=e;m.roughness=.2;m.envMapIntensity=1.7;return m};
const en=(c,e=.22,o={})=>phys({color:c,emissive:c,emissiveIntensity:e,roughness:.3,clearcoat:1,clearcoatRoughness:.1,envMapIntensity:.5,rim:.12,...o});
const line=(m)=>{const k=new THREE.Mesh(new THREE.CylinderGeometry(1,1,1,5),m);k.castShadow=true;return k},UP=V(0,1,0),span=(k,a,b,r)=>{const d=b.clone().sub(a),l=d.length();k.position.copy(a).addScaledVector(d,.5);k.quaternion.setFromUnitVectors(UP,d.divideScalar(l||1));k.scale.set(r,Math.max(.001,l),r)};
// st: 'enamel' (gold bezel) 'gold' 'flag' 'jas' 'mari' 'plate' 'foil' 'star' 'moon' 'ice' 'ribbon' 'rope' 'cream'
export function lett(str,{st='enamel',t=0,out=1e9,size=1,color=RD,edge,inDur=.26,outDur=.5,exit='burst',glowE,shadow=true,hang=0,tie=null,fromP=null,cols,k:kk=1,pitch=0,seed=5}={}){
  const g=new THREE.Group(),R=rng(seed+str.length*7+str.charCodeAt(0)),n=str.length,ud=g.userData,ST=['ribbon','rope','cream'].includes(st),maxW=oldW(str,size)*1.07*kk;ud.t=t;
  const vis=T=>g.visible=T>=t-.02&&T<out+outDur+.02;
  if(ST){const A=strokes(str),H=Math.min(size*.76*kk,maxW/A.w),w=A.w*H,SO=st==='ribbon',TW=[...(SO?[[.115,.024,0,.0]]:st==='rope'?[0,1,2].map(i=>[.062,.062,.062,i*2.094]):[0,1,2,3].map(i=>[.085,.085,.06,i*1.571])),[SO?.15:st==='rope'?.155:.18,.014,0,SO?-.03:-.1]],ED=TW.length-1;
    cols=[...(cols||[color])];while(cols.length<ED)cols.push(cols[cols.length%2]);cols.push(edge||GD);const Ms=TW.map((_,i)=>i===ED?(edge?en('#ffffff',.25,{emissive:edge}):goldM()):SO?en('#ffffff',.34,{emissive:cols[0],roughness:.38,clearcoat:.5}):en('#ffffff',.2,{emissive:cols[i%cols.length],emissiveIntensity:st==='cream'?.42:.28,roughness:st==='cream'?.45:.6,clearcoat:st==='cream'?.4:.05,rim:.2}));
    const TB=TW.map((_,i)=>{const b=new Tubes(A.n,NS,Ms[i],{sides:10,cols:[cols[i%cols.length]]});{const ix=b.g.index.array;for(let e=0;e<ix.length;e+=3){const q=ix[e+1];ix[e+1]=ix[e+2];ix[e+2]=q}}b.mesh.castShadow=shadow;g.add(b.mesh);return b}),P=Array.from({length:NS+1},()=>V()),Z=V(0,0,1),tmp=V(),r=A.S.map(()=>[R()-.5,R()-.5,R()]);
    ud.w=w;ud.probe={str,a:t+inDur,b:out,h:H};ud.up=T=>{if(!vis(T))return;const N=A.n;
      A.S.forEach((s,q)=>{const a=ss(0,1,(T-t-q/N*inDur*.72)/(inDur*.36)),b=Math.max(0,T-out-(q/N)*outDur*.25),p=clamp(b/(outDur*.75)),f=Math.max(.0001,1-p);
        TW.forEach(([hw,th,off,ph],e)=>{for(let j=0;j<=NS;j++){const u=j/NS*Math.max(.02,a)*(st==='ribbon'?1:1),x=u*NS,i=Math.min(NS-1,x|0),c=P[j].lerpVectors(s.Q[i],s.Q[i+1],x-i);
            const tx=s.Q[i+1].x-s.Q[i].x,ty=s.Q[i+1].y-s.Q[i].y,l=Math.hypot(tx,ty)||1,an=ph+(c.x*0+u)*s.Q.length*(st==='rope'?.62:.34)*(l*NS)*1.0;
            if(off){const o1=Math.cos(an)*off;c.x+=-ty/l*o1;c.y+=tx/l*o1;c.z=Math.sin(an)*off}else c.z=ph;
            const wv=Math.sin(T*4.2-c.x*1.5+c.y)*.028;c.y+=wv;c.z+=Math.cos(T*3.6-c.x*1.2)*.05*(st==='ribbon'?1:.3);
            if(p){const v=exit==='wind'?[b*b*16+u*b*3,(r[q][0]+.35)*b*3+Math.sin(u*7+b*14)*b*1.1,r[q][1]*b*3]:exit==='rise'?[Math.sin(b*7+u*3)*.4*b,b*b*7+b*.8,r[q][1]*b]:[(c.x*.9+r[q][0]*2)*(1-Math.exp(-b*6)),(r[q][1]*2.4)*(1-Math.exp(-b*6))-b*b*2,r[q][2]*b*3];c.x+=v[0];c.y+=v[1];c.z+=v[2]}
            c.multiplyScalar(H)}
          const on=a>.001?H*f:.0001;TB[e].set(q,P,v=>hw*on*(SO||e===ED?1:(.6+.4*Math.min(1,Math.min(v,1-v)*7))),()=>th*on,SO||e===ED?(p0,j)=>tmp.set(Math.sin(T*2.6+j*.12)*(SO?.16:0),0,1):()=>Z)})});TB.forEach(b=>b.done())};
    return g}
  // ---- solid letters
  const fk=st==='foil'||st==='cut'?'r':'s',sh=[...str].map(c=>shapes(fk,c)),pad=st==='flag'?.42:st==='plate'?0:.13,ps=[];let x=0;sh.forEach((s,i)=>{const w=pitch?pitch/(size*.7*kk):s.w+pad;ps.push(x+w/2);x+=w});
  const H=pitch?size*.7*kk:Math.min(size*.79*kk,(st==='flag'?1.32:1)*maxW/x),w=x*H;ud.w=w;ud.probe={str,a:t+inDur,b:out,h:H*(st==='flag'?1.4:1)};
  let face,plate,dep=.16,bev=.055,grow=.062;const E=glowE;
  if(st==='cut'){face=en(color,E??.3,{roughness:.5,clearcoat:.35});plate=en(edge,.12,{roughness:.6,clearcoat:.2});dep=.26;bev=.07;grow=.075}
  else if(st==='enamel'){face=en(color,E??.24);plate=edge?en(edge,.2):goldM()}
  else if(st==='gold'){face=goldM(E??.6);plate=en(edge||'#8f0d24',.2)}
  else if(st==='foil'){face=en(color,E??.2,{metalness:.35,roughness:.16,envMapIntensity:1.15,rim:.3});plate=null;dep=.1;bev=.1}
  else if(st==='flag'){face=en(IV,.42);dep=.03;bev=.02}
  else if(st==='jas'||st==='mari'){face=en(st==='jas'?'#176a35':'#a31a12',.12,{clearcoat:.2,roughness:.6});plate=goldM();dep=.08}
  else if(st==='plate'){face=en(RD,.3);dep=.04;bev=.03}
  else if(st==='star'){face=en(color===RD?'#fff0b4':color,E??.34);plate=goldM(.5)}
  else if(st==='moon'){face=en('#fff3d0',E??.5,{clearcoat:.2,roughness:.7});plate=en('#e8b45a',.5)}
  else if(st==='ice'){face=en(color===RD?'#a9dcff':color,E??.4,{roughness:.08,envMapIntensity:1.5,rim:.7,rimC:'#ffffff',transparent:true,opacity:.9});plate=en('#ffffff',.55,{clearcoat:.4});grow=.045}
  const PC=[[RD,IV],[BL,IV],['#ffc22e',RD]],SM=st==='star'||st==='moon'?new THREE.MeshBasicMaterial({color:new THREE.Color('#fff8dc').multiplyScalar(st==='star'?2.1:1),fog:false}):null,
    TH=(hang||tie||st==='flag')?goldM(.5):null,LS=[],dm=new THREE.Object3D();
  if(st==='moon')SM.color.set('#d9b678');
  sh.forEach((s,i)=>{const c=str[i],G=new THREE.Group(),I=new THREE.Group();G.add(I);g.add(G);I.position.y=-.5;const add=(q,m,z=0)=>{const k=new THREE.Mesh(q,m);k.position.z=z;k.castShadow=shadow;k.receiveShadow=true;I.add(k);return k};
    const L={G,I,x:ps[i]-x/2,r:[R()-.5,R()-.5,R()-.5,R()]};LS.push(L);let fm=face;
    if(st==='flag'){const[fc,lc]=PC[(i+(seed%3))%3],fw=s.w+.36,hh=.8,q=new THREE.Shape([[-fw/2,1.3],[fw/2,1.3],[fw/2,-.2],[0,-.42],[-fw/2,-.2]].map(p=>new THREE.Vector2(...p))),tr=.045,q2=new THREE.Shape([[-fw/2-tr,1.32],[fw/2+tr,1.32],[fw/2+tr,-.23],[0,-.48],[-fw/2-tr,-.23]].map(p=>new THREE.Vector2(...p)));
      add(new THREE.ExtrudeGeometry(q,{depth:.03,bevelEnabled:false}),en(fc,.26,{clearcoat:.15,roughness:.7}),-.02);add(new THREE.ExtrudeGeometry(q2,{depth:.02,bevelEnabled:false}),goldM(.4),-.045);fm=en(lc,.36)}
    if(st==='plate'){const pw=pitch/H*.94,q=(a,b,r)=>{const e=new THREE.Shape();e.moveTo(-a+r,-b);e.lineTo(a-r,-b);e.quadraticCurveTo(a,-b,a,-b+r);e.lineTo(a,b-r);e.quadraticCurveTo(a,b,a-r,b);e.lineTo(-a+r,b);e.quadraticCurveTo(-a,b,-a,b-r);e.lineTo(-a,-b+r);e.quadraticCurveTo(-a,-b,-a+r,-b);return e},hh=pitch/H*.47;const A=add(new THREE.ExtrudeGeometry(q(pw/2,hh,.12),{depth:.08,bevelSize:.02,bevelThickness:.03,bevelSegments:3}),goldM(.55),-.16),B=add(new THREE.ExtrudeGeometry(q(pw/2-.09,hh-.09,.09),{depth:.06,bevelEnabled:false}),en(IV,.5,{clearcoat:.5}),-.09);A.position.y=B.position.y=.5}
    add(geo(fk,c,dep,bev),fm);if(plate)add(geo(fk,c,dep*.7,.03,grow),plate,-.07);
    const zf=dep+bev;
    if(st==='jas'||st==='mari'){const P=points(fk,c,st==='jas'?.125:.11,.012),m=st==='jas'?5:3,A=new THREE.InstancedMesh(new THREE.SphereGeometry(1,10,8),en('#ffffff',st==='jas'?.45:.02,{clearcoat:.15,roughness:.55}),P.length*m),C=new THREE.InstancedMesh(new THREE.SphereGeometry(1,8,6),en('#ffa51e',.5),P.length);const cc=new THREE.Color();
      P.forEach((p,a)=>{const ro=a*1.7;for(let e=0;e<m;e++){if(st==='jas'){const th=ro+e*1.2566;dm.position.set(p[0]+Math.cos(th)*.05,p[1]+Math.sin(th)*.05,zf+.012);dm.rotation.set(0,0,th);dm.scale.set(.05,.033,.018)}else{const q=[.074,.056,.034][e];dm.position.set(p[0],p[1],zf-.01+e*.028);dm.rotation.set(0,0,ro+e);dm.scale.set(q,q,q*.62)}dm.updateMatrix();A.setMatrixAt(a*m+e,dm.matrix);A.setColorAt(a*m+e,cc.set(st==='jas'?(a%5?'#ffffff':'#fff6ea'):['#ff8a12','#ffa41c','#ffc838'][e]))}dm.position.set(p[0],p[1],zf+.03);dm.scale.setScalar(st==='jas'?.02:.0001);dm.updateMatrix();C.setMatrixAt(a,dm.matrix)});A.frustumCulled=C.frustumCulled=false;A.castShadow=true;I.add(A,C)}
    if(st==='star'){const P=points(fk,c,.17,.05),A=new THREE.InstancedMesh(new THREE.OctahedronGeometry(1,0),SM,P.length*2);A.frustumCulled=false;I.add(A);L.tw=T=>{P.forEach((p,a)=>{const z=.045*(.35+1.1*Math.pow(.5+.5*Math.sin(T*(5+a%3)+a*2.4+i),3));for(const e of[0,1]){dm.position.set(p[0],p[1],zf+.01);dm.rotation.set(0,0,0);dm.scale.set(e?z*1.7:z*.45,e?z*.45:z*1.7,.02);dm.updateMatrix();A.setMatrixAt(a*2+e,dm.matrix)}});A.instanceMatrix.needsUpdate=true}}
    if(st==='moon'){const P=points(fk,c,.24,.06),A=new THREE.InstancedMesh(new THREE.SphereGeometry(1,12,8),SM,P.length);P.forEach((p,a)=>{const z=.022+.022*((a*37%10)/10);dm.position.set(p[0]+.02*Math.sin(a*9),p[1],zf);dm.scale.set(z,z*.9,.006);dm.rotation.set(0,0,0);dm.updateMatrix();A.setMatrixAt(a,dm.matrix)});I.add(A)}
    if(hang||tie){L.ln=line(TH);L.ln.castShadow=false;g.add(L.ln)}});
  let rope;if(st==='flag'){rope=LS.map(()=>{const k=line(TH);g.add(k);return k})}
  const a0=V(),b0=V(),TI=tie&&V(...tie),FP=fromP&&V(...fromP).divideScalar(H);ud.H=H;ud.TI=TI;
  ud.up=T=>{if(!vis(T))return;LS.forEach((L,i)=>{const{G,r}=L,d=Math.max(.15,inDur*.55),a=clamp((T-t-(n>1?i/(n-1):0)*Math.max(0,inDur-d*.55))/d),e=back(a),b=Math.max(0,T-out-i/n*outDur*.3),p=clamp(b/(outDur*.7));G.visible=a>0&&p<1;if(L.ln)L.ln.visible=G.visible;
      const sw=Math.exp(-Math.max(0,T-t-i*.03)*2.6);let X=L.x,Y=.5,Z=0,rx=0,ry=0,rz=0,sc=lerp(.15,1,Math.min(1.12,e));
      if(st==='flag'){const bl=Math.sin(T*6.2-i*.75);rx=-.16-.2*bl-1.5*(1-Math.min(1,e));ry=.16*Math.sin(T*4.1-i*.6);rz=.05*Math.sin(T*5-i*.6);sc=Math.min(1,.4+.6*e);Y+=-Math.sin((i+.5)/n*3.1416)*.16+.08;Z=Math.sin(-rx)*.75;Y+=(1-Math.cos(rx))*.8}
      else if(hang){rz=(Math.sin(T*3.1+i*.5)*.035+Math.sin((T-t)*11+i)*.22*sw);X+=Math.sin(rz)*.5;Y+=(1-e)*.9;sc=lerp(.6,1,Math.min(1,a*2))}
      else if(st==='foil'||tie){Y+=Math.sin(T*2.6+i*1.1)*.045-(1-e)*1.3;rz=Math.sin(T*2.1+i*1.7)*.05;ry=Math.sin(T*1.7+i)*.12}
      else if(st==='plate'){rx=(1-e)*1.6;sc=1}
      else{Y+=(1-e)*.45+Math.sin(T*2.2+i*.8)*.014;rz=(1-e)*(r[0]>0?.7:-.7)+Math.sin(T*2.4+i*.9)*.018;ry=Math.sin(T*1.9+i*.5)*.07}
      if(FP&&a<1){const u=1-Math.pow(1-a,2.4);X=lerp(FP.x,X,u);Y=lerp(FP.y,Y,u)+Math.sin(u*3.1416)*.9;Z=lerp(FP.z,Z,u);sc=lerp(.1,1,Math.min(1,u*1.2));rz=(1-u)*r[0]*8}
      if(p){const k=1-Math.pow(p,2.2);sc*=k;if(exit==='wind'){X+=b*b*15+b*1.2;Y+=(r[1]+.35)*b*3.2;Z+=r[2]*b*3;rz+=-b*(3+r[3]*5);rx+=b*5*r[0]}else if(exit==='rise'){Y+=b*b*7+b*.8;X+=Math.sin(b*6+i)*.35*b*3;rz+=r[0]*b*2.4}else if(exit==='fall'){Y-=b*b*13-b*1.2;rz+=r[0]*b*7;Z+=b*.8}else{const v=1-Math.exp(-b*8);X+=(L.x*.35+r[0]*1.3)*v;Y+=(r[1]*2+.3)*v-b*b*3;Z+=(.6+r[3])*v;rz+=r[0]*b*14;ry+=r[2]*b*12}}
      G.position.set(X*H,Y*H,Z*H);G.rotation.set(rx,ry,rz);G.scale.setScalar(Math.max(.0001,sc*H));L.tw?.(T);
      if(L.ln&&G.visible){if(hang){a0.set((L.x)*H,(Y+.5)*H,0);b0.set(L.x*H,(Y+.5)*H+hang*(1-p),0);span(L.ln,a0,b0,.0055)}else{a0.set(X*H,(Y-.5)*H,Z*H);b0.copy(TI).lerp(V(X*H,(Y-1.5)*H,Z*H),ss(0,.3,p));span(L.ln,a0,b0,.0065)}}
      if(rope){const y=q=>(1.29-Math.sin(clamp((q+.5)/n)*3.1416)*.16+.08)*H,xa=i?(LS[i-1].x+L.x)/2:-x/2-.25,xb=i<n-1?(L.x+LS[i+1].x)/2:x/2+.25;a0.set(xa*H,y(i-.5),0);b0.set(xb*H,y(i+.5),0);rope[i].visible=a>0&&!p;span(rope[i],a0,b0,.012)}})};
  return g}
