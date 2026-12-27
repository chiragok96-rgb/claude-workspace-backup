// The answering wall: a pin-art relief at the back of the empty heart. Pictures are painted once (colour + height) and pushed out of the wall.
import {THREE,rng,ss,clamp,lerp,col} from './vox.js';
export const NX=92,NY=134,C=.12,X0=-NX*C/2,Z0=-14;const Q=6;
const cv=()=>{const c=document.createElement('canvas');c.width=NX*Q;c.height=NY*Q;const g=c.getContext('2d',{willReadFrequently:true});g.scale(Q,Q);g.lineCap=g.lineJoin='round';return[c,g]};
const down=c=>{const d=document.createElement('canvas');d.width=NX;d.height=NY;const g=d.getContext('2d',{willReadFrequently:true});g.imageSmoothingQuality='high';g.drawImage(c,0,0,NX,NY);return g.getImageData(0,0,NX,NY).data};
const lin=v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4};
// pic: arrays r,g,b (linear), a (0..1), h (0..1), index i+j*NX with j counted from the floor up
function pic(paint,relief){const[c1,g1]=cv(),[c2,g2]=cv();paint(g1);g2.fillStyle='#000';g2.fillRect(0,0,NX,NY);relief(g2);const A=down(c1),B=down(c2),n=NX*NY,o={r:new Float32Array(n),g:new Float32Array(n),b:new Float32Array(n),a:new Float32Array(n),h:new Float32Array(n)};
  for(let j=0;j<NY;j++)for(let i=0;i<NX;i++){const s=((NY-1-j)*NX+i)*4,k=j*NX+i;o.r[k]=lin(A[s]);o.g[k]=lin(A[s+1]);o.b[k]=lin(A[s+2]);o.a[k]=A[s+3]/255;o.h[k]=B[s]/255}return o}
const el=(g,x,y,a,b,f,r=0)=>{g.fillStyle=f;g.beginPath();g.ellipse(x,y,a,b,r,0,7);g.fill()},ln=(g,w,c,...p)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};
const cu=(g,w,c,x0,y0,x1,y1,x2,y2)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x0,y0);g.quadraticCurveTo(x1,y1,x2,y2);g.stroke()};
const CX=46;
function headShape(g,cy,a,b,f){g.fillStyle=f;g.beginPath();g.moveTo(CX-a,cy-b*.25);g.bezierCurveTo(CX-a,cy-b*1.15,CX+a,cy-b*1.15,CX+a,cy-b*.25);g.bezierCurveTo(CX+a,cy+b*.45,CX+a*.45,cy+b,CX,cy+b);g.bezierCurveTo(CX-a*.45,cy+b,CX-a,cy+b*.45,CX-a,cy-b*.25);g.fill()}
function faceRelief(g,cy,a,b,open,girl){g.filter='blur(12px)';headShape(g,cy,a+(girl?7:4),b+(girl?7:4),'#4a4a4a');g.filter='blur(30px)';headShape(g,cy,a-3,b-4,'#8c8c8c');headShape(g,cy+1,a-9,b-11,'#a8a8a8');
  g.filter='blur(14px)';for(const s of[-1,1]){el(g,CX+s*11,cy-6,7.5,4.5,'#848484');el(g,CX+s*13.5,cy+9,6,6,'#b6b6b6')}el(g,CX,cy+22+open*2,8,5,'#bcbcbc');
  g.filter='blur(8px)';g.fillStyle='#d6d6d6';g.beginPath();g.moveTo(CX-1.6,cy-9);g.lineTo(CX+1.6,cy-9);g.lineTo(CX+4.8,cy+9.5);g.lineTo(CX-4.8,cy+9.5);g.fill();el(g,CX,cy+8.6,3.4,2.8,'#f4f4f4');
  g.filter='blur(5px)';for(const s of[-1,1])el(g,CX+s*11,cy-6,5.5,2.6,'#a2a2a2');el(g,CX,cy+16.5,8,1.9,'#d0d0d0');el(g,CX,cy+20+open*4,7,2,'#d0d0d0');if(open)el(g,CX,cy+18.3+open*1.6,5.5,open*2.7,'#3a3a3a');g.filter='none'}
function eye(g,x,y,s,look,lid,big){const w=8.6*big,h=4.1*big;g.save();g.beginPath();g.moveTo(x-s*-w*1.05,y-1.4);g.quadraticCurveTo(x+s*w*.1,y-h*1.45,x-s*w*.85,y+1);g.quadraticCurveTo(x+s*w*.15,y+h*1.05,x+s*w*1.05,y-1.4);g.closePath();g.fillStyle='#fff8ec';g.fill();g.clip();el(g,x+look[0],y+look[1],3.7*big,3.9*big,'#1a0b0c');el(g,x+look[0]-1,y+look[1]-1.4,1.05,1.05,'#ffffff');g.restore();
  cu(g,1.7,'#150809',x-s*w*.85,y+1,x+s*w*.1,y-h*1.45-lid,x+s*w*1.12,y-1.7);cu(g,.8,'#150809',x-s*w*.85,y+1,x+s*w*.15,y+h*1.05,x+s*w*1.05,y-1.4)}
const mouth=(g,cy,o,c,c2)=>{if(o){el(g,CX,cy+18+o*1.7,7.2-o*.6,1.6+o*3,'#2d060b');el(g,CX,cy+16.6,5,1.1,'#fff3e2')}g.fillStyle=c;g.beginPath();g.moveTo(CX-8.5,cy+17.4);g.quadraticCurveTo(CX-3,cy+13.3,CX,cy+15);g.quadraticCurveTo(CX+3,cy+13.3,CX+8.5,cy+17.4);g.quadraticCurveTo(CX,cy+16.6-o*.6,CX-8.5,cy+17.4);g.fill();g.fillStyle=c2;g.beginPath();g.moveTo(CX-8,cy+17.6);g.quadraticCurveTo(CX,cy+17.6+o*8.3,CX+8,cy+17.6);g.quadraticCurveTo(CX,cy+22.8+o*8.8,CX-8,cy+17.6);g.fill()};
export function herFace(open){const cy=62,a=25,b=33;return pic(g=>{
   headShape(g,cy-1,a+12,b+11,'#f6ead6');headShape(g,cy-1,a+8.6,b+7.8,'#c3142b');headShape(g,cy-1,a+7,b+6.2,'#f2c867');headShape(g,cy-1,a+5.8,b+5,'#1d0d10');
   headShape(g,cy+1,a,b,'#e7b98d');g.filter='blur(16px)';el(g,CX,cy-4,17,20,'#f2cda3');for(const s of[-1,1])el(g,CX+s*15,cy+9,6,5,'#e08f79');g.filter='none';
   g.fillStyle='#1d0d10';g.beginPath();g.moveTo(CX,cy-24);g.quadraticCurveTo(CX-20,cy-20,CX-a-1,cy+4);g.lineTo(CX-a-4,cy-20);g.quadraticCurveTo(CX,cy-46,CX+a+4,cy-20);g.lineTo(CX+a+1,cy+4);g.quadraticCurveTo(CX+20,cy-20,CX,cy-24);g.fill();
   ln(g,1.8,'#d3162e',CX,cy-34,CX,cy-25);el(g,CX,cy-22.4,2.2,2.6,'#f2c14e');
   for(const s of[-1,1]){cu(g,2,'#1d0d10',CX+s*4,cy-13,CX+s*12,cy-19.5,CX+s*21,cy-12);eye(g,CX+s*11.5,cy-6,s,[0,.4],0,1);el(g,CX+s*(a+.5),cy+13,2.6,3.6,'#f2c14e');el(g,CX+s*(a+.5),cy+18.5,1.7,1.9,'#f2c14e')}
   el(g,CX,cy-14.5,2.7,2.7,'#c3142b');cu(g,1,'#c98a63',CX-3.6,cy+9.6,CX,cy+12,CX+3.6,cy+9.6);cu(g,.9,'#cf9468',CX-2.2,cy-7,CX-3.2,cy+2,CX-4,cy+7);
   g.strokeStyle='#f2c14e';g.lineWidth=1.1;g.beginPath();g.arc(CX-6.4,cy+11.2,3.1,0,7);g.stroke();mouth(g,cy,open,'#b3142c','#cc2a3c')},g=>faceRelief(g,cy,a,b,open,1))}
export function hisFace(open){const cy=62,a=25,b=33;return pic(g=>{
   headShape(g,cy-2,a+3.5,b+4,'#1c1110');headShape(g,cy+1,a,b,'#a5673e');g.filter='blur(16px)';el(g,CX,cy-4,16,18,'#bb7a4c');g.filter='none';
   g.save();g.beginPath();g.rect(0,cy+5,NX,60);g.clip();headShape(g,cy+1.5,a+1.2,b+1.5,'#22140f');g.filter='blur(3px)';el(g,CX,cy+3,20.5,13,'#a5673e');g.filter='none';el(g,CX,cy+18.8+open,10,4+open*3,'#a5673e');g.restore();
   g.fillStyle='#1c1110';g.beginPath();g.moveTo(CX-a-2,cy-4);g.lineTo(CX-a+2,cy-17);g.lineTo(CX-14,cy-20);g.lineTo(CX-6,cy-17);g.lineTo(CX+3,cy-21);g.lineTo(CX+13,cy-17);g.lineTo(CX+a-2,cy-18);g.lineTo(CX+a+2,cy-4);g.lineTo(CX+a+4,cy-28);g.quadraticCurveTo(CX,cy-52,CX-a-4,cy-28);g.fill();
   for(const s of[-1,1]){ln(g,2.8,'#1c1110',CX+s*4.5,cy-14.5,CX+s*12,cy-13.6,CX+s*20,cy-10);eye(g,CX+s*11.5,cy-5,s,[0,.9],-.8,.92);cu(g,1,'#8a5232',CX+s*5,cy+.5,CX+s*11,cy+3,CX+s*17,cy)}
   ln(g,2.8,'#22140f',CX-9,cy+13.8,CX-1,cy+12.2,CX+1,cy+12.2,CX+9,cy+13.8);cu(g,1.1,'#7d4a2d',CX-4,cy+9.2,CX,cy+11.4,CX+4,cy+9.2);cu(g,.9,'#8a5232',CX-2.2,cy-7,CX-3.2,cy+2,CX-4.2,cy+7);
   mouth(g,cy,open,'#8a3f34','#9c4a3d');ln(g,1.8,'#dff4ff',CX+13,cy-.5,CX+14,cy+7,CX+13.4,cy+15);el(g,CX+13.4,cy+16.5,1.7,2.3,'#eefaff')},g=>faceRelief(g,cy,a,b,open,0))}
// her hand, bangles and all, pointing straight down at him
export function hand(){const S='#e7b98d',D='#c98f63',P=(g,s,d,h)=>{g.translate(8.5,0);ln(g,25,s,48,-14,48,34);g.fillStyle=s;g.beginPath();g.roundRect(29,30,36,31,9);g.fill();if(h){g.fillStyle='#b4b4b4';g.beginPath();g.roundRect(33,33,28,24,8);g.fill()}
   ln(g,10,h?'#c8c8c8':s,33,42,24,53,25,64);for(const[x,y]of[[47,64],[55.5,62.5],[63,59]]){ln(g,8.6,h?'#d2d2d2':s,x,y-11,x,y);if(!h)ln(g,.9,d,x-4.6,y-12,x-4.6,y-1)}ln(g,10,h?'#ffffff':s,37.5,52,37.5,93)};
  return pic(g=>{P(g,S,D);for(const x of[42.8,51.2,59.4])ln(g,1.3,'#9c6744',x,52,x,66);ln(g,1.1,'#b57f58',30,58,33,47);el(g,37.5,94,3,4.4,'#c3142b');cu(g,.9,D,33.6,69,37.5,70.6,41.4,69);cu(g,.9,D,33.6,81,37.5,82.4,41.4,81);ln(g,2.6,'#f2c14e',32.8,74.5,42.2,74.5);ln(g,1,D,32,45,30,53);
    for(const[y,c]of[[3,'#c3142b'],[7,'#f2c867'],[11,'#c3142b'],[15,'#fff3dc'],[19,'#c3142b'],[23,'#f2c867']]){ln(g,3.3,c,35.5,y,60.5,y)}},
   g=>{g.filter='blur(9px)';P(g,'#8e8e8e','#555',1);g.filter='blur(4px)';for(const x of[42.8,51.2,59.4])ln(g,1.6,'#5a5a5a',x,50,x,68);for(let y=3;y<24;y+=4)ln(g,2.6,'#c4c4c4',35.5,y,60.5,y);g.filter='none'})}
export function question(){const cy=109;const P=(g,c)=>{g.save();g.translate(CX,cy);g.scale(.54,.54);g.translate(-CX,-cy);g.strokeStyle=c;g.lineWidth=11;g.beginPath();g.moveTo(CX-17,cy-20);g.bezierCurveTo(CX-17,cy-46,CX+20,cy-46,CX+19,cy-21);g.bezierCurveTo(CX+18,cy-6,CX,cy-6,CX,cy+13);g.stroke();el(g,CX,cy+29,6.4,6.4,c);g.restore()};
  return pic(g=>P(g,'#ffd98a'),g=>{g.filter='blur(5px)';P(g,'#d0d0d0');g.filter='none'})}
// the days he has counted, five to a bunch; the newest mark is today
export function days(today){const L=[];for(let r=0;r<2;r++)for(let k=0;k<3;k++){const x=23+k*16.5,y=68+r*17;for(let i=0;i<5;i++)L.push(i<4?[x+i*3.5,y+(i*7%3)-1,x+i*3.5+.5,y+12+(i*5%3)-1]:[x-2.5,y+11,x+13,y+1.5])}L.length=28;const f=today?L.slice(27):L.slice(0,27);
  if(today){f[0]=[f[0][0],f[0][1]-1,f[0][2],f[0][3]+1]}return pic(g=>{if(today){g.filter='blur(14px)';ln(g,6,'rgba(255,170,60,.55)',...f[0]);g.filter='none'}f.forEach(q=>ln(g,today?2.6:1.7,today?'#ffd257':'#d9b7a0',...q))},g=>f.forEach(q=>ln(g,today?2.8:1.9,'#cfcfcf',...q)))}
// live shadows of the two of them, and of the one thing between them. rose:0..1 -> 1 = dagger, ang = where its point is (0 = down, +90 = him/left)
export function shadows(){const[c,g]=cv();return({a,dag,ang,drop,apart,crack})=>{g.clearRect(0,0,NX,NY);g.globalAlpha=1;g.save();g.translate(CX,NY);g.scale(.76,.76);g.translate(-CX,-NY);const K='#000',R=(x,y,w,h)=>{g.fillStyle=K;g.fillRect(x,y,w,h)};const F=NY;
   if(a>0){for(const s of[-1,1]){const x=CX+s*(29+apart*8);R(x-7.5,F-73,15,15.5);if(s<0){R(x-8.5,F-76,16,6);R(x-9.5,F-74,4,11);R(x+4,F-60,5,5)}else{R(x-7,F-75.5,16,5);R(x+4,F-74,6,30);R(x+9,F-68,5,9)}R(x-2.5,F-58,5,4);R(x-5,F-55,10,23);
      if(s<0){R(x-5,F-34,10,34);R(x-2,F-4,9,4)}else for(let q=0;q<8;q++)R(x-6-q*.9,F-34+q*4.3,12+q*1.8,4.6);
      ln(g,5,K,x,F-50,x-s*6,F-37,x-s*(20-apart*6),F-31)}
    const y=F-53+drop*30;g.save();g.translate(CX,y);g.rotate(ang);g.scale(.92,.92);if(dag<1){g.globalAlpha=1-dag;g.save();g.scale(1.25,1.25);ln(g,1.7,K,0,-4,0,20);g.fillStyle=K;g.beginPath();g.moveTo(-6.5,-15);g.quadraticCurveTo(-4.6,-13.4,-3.4,-17.5);g.quadraticCurveTo(-1.5,-15,0,-18.6);g.quadraticCurveTo(1.5,-15,3.4,-17.5);g.quadraticCurveTo(4.6,-13.4,6.5,-15);g.quadraticCurveTo(7.6,-5,0,-3.4);g.quadraticCurveTo(-7.6,-5,-6.5,-15);g.fill();el(g,-4,-2.6,3.4,1,K,.5);el(g,4,-2.6,3.4,1,K,-.5);el(g,4.6,7,4.6,2,K,-.55);el(g,-4.6,11,4.6,2,K,.55);g.restore();g.globalAlpha=1}
    if(dag>0){g.globalAlpha=dag;ln(g,4,K,0,-15,0,-6);el(g,0,-16.5,2.9,2.9,K);R(-7.5,-7,15,3.4);g.fillStyle=K;g.beginPath();g.moveTo(-3.6,-4);g.lineTo(3.6,-4);g.lineTo(2.9,15);g.lineTo(0,24);g.lineTo(-2.9,15);g.fill();g.globalAlpha=1}g.restore()}g.restore();
   const D=down(c),o=new Float32Array(NX*NY);for(let j=0;j<NY;j++)for(let i=0;i<NX;i++)o[j*NX+i]=D[((NY-1-j)*NX+i)*4+3]/255*a;return o}}
export function crackLine(){const R=rng(77),p=[];let x=0;for(let y=0;y<=NY+6;y+=5){x=clamp(x+(R()-.5)*13,-9,9);p.push([CX+x*(y>5?1:.4),y])}return p}
export function wall(inside){const m=new THREE.MeshStandardMaterial({roughness:.72}),box=new THREE.BoxGeometry(1,1,1),id=[],R=rng(4);for(let j=0;j<NY;j++)for(let i=0;i<NX;i++)if(inside(X0+(i+.5)*C,(j+.5)*C,Z0))id.push([i,j,R(),R()]);
  const k=new THREE.InstancedMesh(box,m,id.length),M=new THREE.Matrix4(),c=new THREE.Color();k.frustumCulled=false;k.receiveShadow=true;k.setColorAt(0,c);const cr=crackLine();
  const base=[col('#6b2430'),col('#571a28'),col('#7a2d35')];
  // S={pics:[[pic,amount,height]], shade:Float32Array|null, rings:[[radius,strength]], ring centre y, crack:0..1}
  k.userData.set=S=>{id.forEach(([i,j,r1,r2],n)=>{const q=j*NX+i,b=base[(r1*3)|0];let r=b.r*(.8+.4*r2),g=b.g*(.8+.4*r2),bl=b.b*(.8+.4*r2),h=r1*.07;const x=(i+.5-CX),y=j+.5,d=Math.hypot(x,y-S.cy);let cover=0;
     for(const[P,a,H,dl]of S.pics){const u=ss(0,1,clamp(a*(1+dl)-dl*Math.min(1,d/75+r1*.12)))*P.a[q],w=.93+.14*r2;cover=Math.max(cover,u);h=lerp(h,P.h[q]*H+r1*.02,u);r=lerp(r,P.r[q]*w,u);g=lerp(g,P.g[q]*w,u);bl=lerp(bl,P.b[q]*w,u)}
     if(S.shade){const s=S.shade[q]*.96;r*=1-s;g*=1-s;bl*=1-s;h*=1-s}
     for(const[rad,st]of S.rings){const e=(d-rad)/2.6,w=Math.exp(-e*e)*st;h+=w*.55;r+=w*1.25;g+=w*.98;bl+=w*.66}
     if(S.crack>0){const v=y/5,z=Math.min(cr.length-2,v|0),cx=lerp(cr[z][0],cr[z+1][0],v-z)-CX,e=Math.abs(x-cx);if(y<S.crack*(NY+4)&&e<2.3){const w=(1-e/2.3)*(1-cover);h-=w*.5;const f=S.cg,m=(w>.45?1:.35*f)*(1-cover);r=lerp(r,3.2*f,m);g=lerp(g,1.05*f,m);bl=lerp(bl,.42*f,m)}}
     M.makeScale(C*.96,C*.96,1.6);M.setPosition(X0+(i+.5)*C,(j+.5)*C,Z0-.8+h);k.setMatrixAt(n,M);c.setRGB(r,g,bl);k.setColorAt(n,c)});k.instanceMatrix.needsUpdate=k.instanceColor.needsUpdate=true};return k}
