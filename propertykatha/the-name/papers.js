// Canvas painters for every paper, screen and sign. All names and numbers are fictional samples.
import {rng,cnv,fitFont,spaced} from './lib.js';
export const INK='#33241a',BR='#6b4a30',GD='#9a7330',RED='#a32c1e';
const OD='NUM,NSO,CG';
let grainC=null;
function grain(){if(grainC)return grainC;grainC=cnv(512,512);const g=grainC.getContext('2d');const d=g.createImageData(512,512);const r=rng(5);for(let i=0;i<d.data.length;i+=4){const v=128+(r()-.5)*70;d.data[i]=v;d.data[i+1]=v*.97;d.data[i+2]=v*.9;d.data[i+3]=26}g.putImageData(d,0,0);
  const q=rng(9);g.lineWidth=.7;for(let i=0;i<420;i++){g.strokeStyle=`rgba(${q()>.5?'90,60,30':'255,250,235'},${.05+q()*.09})`;const x=q()*512,y=q()*512,a=q()*6.3,l=5+q()*16;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*l*.5+q()*4,y+Math.sin(a)*l*.5+q()*4,x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke()}return grainC}
export function base(w,h,{tint='#f3e9d2',edge='rgba(160,115,55,.38)',age=0,seed=1}={}){const c=cnv(w,h),g=c.getContext('2d');g.fillStyle=tint;g.fillRect(0,0,w,h);const r=rng(seed);
  for(let i=0;i<14+age*30;i++){const x=r()*w,y=r()*h,R=(.1+r()*.35)*w;const q=g.createRadialGradient(x,y,0,x,y,R);q.addColorStop(0,`rgba(${r()>.5?'255,250,236':'196,156,96'},${.05+age*.10*r()})`);q.addColorStop(1,'rgba(200,160,100,0)');g.fillStyle=q;g.fillRect(0,0,w,h)}
  for(const [x0,y0,x1,y1] of [[0,0,w*.09,0],[w,0,w*.91,0],[0,0,0,w*.09],[0,h,0,h-w*.09]]){const q=g.createLinearGradient(x0,y0,x1,y1);q.addColorStop(0,edge);q.addColorStop(1,'rgba(160,115,55,0)');g.fillStyle=q;g.fillRect(0,0,w,h)}
  g.fillStyle=g.createPattern(grain(),'repeat');g.fillRect(0,0,w,h);return c}
const T=(g,s,x,y,px,{f=OD,w=700,c=INK,a='left',max=0,it=''}={})=>{g.fillStyle=c;g.textAlign=a;g.textBaseline='alphabetic';let z=px;g.font=`${it} ${w} ${z}px ${f}`;if(max)while(g.measureText(s).width>max&&z>8){z-=1;g.font=`${it} ${w} ${z}px ${f}`}g.fillText(s,x,y);return g.measureText(s).width};
const line=(g,x0,y0,x1,y1,w=2,c='rgba(107,74,48,.45)')=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(x0,y0);g.lineTo(x1,y1);g.stroke()};
export function faux(g,x,y0,y1,w,step,seed,col='rgba(60,42,28,.34)',th=8){const r=rng(seed);g.fillStyle=col;let k=0;for(let y=y0;y<y1;y+=step,k++){const L=(k%6===5)?w*(.3+r()*.3):w*(.9+r()*.1);let cx=x;while(cx<x+L){const e=Math.min(cx+24+r()*80,x+L);g.beginPath();g.roundRect(cx,y,Math.max(4,e-cx),th,th/2);g.fill();cx=e+12}}}
export function sign(g,x,y,s=1,seed=1,c='rgba(28,30,70,.85)'){const r=rng(seed);g.save();g.translate(x,y);g.scale(s,s);g.strokeStyle=c;g.lineWidth=4;g.lineCap='round';g.beginPath();g.moveTo(0,0);for(let i=0;i<7;i++)g.bezierCurveTo(i*30+8,-55*r()-12,i*30+30,28*r(),(i+1)*30,-10*r());g.stroke();g.beginPath();g.moveTo(-8,22);g.quadraticCurveTo(120,2,250,14);g.stroke();g.restore()}
function guilloche(g,x,y,w,h,col='88,112,84'){g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.fillStyle=`rgba(${col},.12)`;g.fillRect(x,y,w,h);g.strokeStyle=`rgba(${col},.5)`;g.lineWidth=1.3;for(let k=0;k<16;k++){g.beginPath();for(let i=0;i<=w;i+=3){const Y=y+h/2+Math.sin(i/36+k*.42)*h*.42*Math.cos(i/160+k*.2);i?g.lineTo(x+i,Y):g.moveTo(x+i,Y)}g.stroke()}g.restore();g.strokeStyle=`rgba(${col},.85)`;g.lineWidth=4;g.strokeRect(x,y,w,h)}
function rosette(g,x,y,r,col='138,107,51'){g.save();g.translate(x,y);g.strokeStyle=`rgba(${col},.5)`;g.lineWidth=1.8;for(let i=0;i<30;i++){g.rotate(Math.PI/15);g.beginPath();g.ellipse(0,0,r,r*.32,0,0,7);g.stroke()}g.restore()}
// rubber-stamp impressions, drawn on their own canvas so ink can be speckled
export function inkStamp(kind,{od='',en='',col=RED,seed=3}={}){const W=900,H=kind==='rect'?430:900,c=cnv(W,H),g=c.getContext('2d');g.strokeStyle=g.fillStyle=col;
  if(kind==='rect'){g.lineWidth=16;g.beginPath();g.roundRect(20,20,W-40,H-40,26);g.stroke();g.lineWidth=5;g.beginPath();g.roundRect(46,46,W-92,H-92,14);g.stroke();T(g,od,W/2,238,165,{c:col,a:'center',max:W-150});g.fillStyle=col;let z=54;g.font=`600 ${z}px IT`;g.textAlign='center';spaced(g,en,W/2,344,en.length>13?9:16)}
  else{g.translate(450,450);for(const [r,w] of [[425,15],[395,5],[262,6]]){g.lineWidth=w;g.beginPath();g.arc(0,0,r,0,7);g.stroke()}
    g.font='600 74px IT';g.textAlign='center';const ch=[...en];ch.forEach((q,i)=>{g.save();g.rotate(i/ch.length*Math.PI*2);g.fillText(q,0,-302);g.restore()});T(g,od,0,42,130,{c:col,a:'center',max:470});g.setTransform(1,0,0,1,0,0)}
  g.globalCompositeOperation='destination-out';const r=rng(seed);for(let i=0;i<900;i++){g.globalAlpha=.55*r();g.beginPath();g.arc(r()*W,r()*H,r()*r()*8,0,7);g.fill()}return c}
export function put(c,st,x,y,w,rot=-.14,al=.9){const g=c.getContext('2d');g.save();g.translate(x,y);g.rotate(rot);g.globalAlpha=al;g.globalCompositeOperation='multiply';const h=w*st.height/st.width;g.drawImage(st,-w/2,-h/2,w,h);g.restore();return c}
export const maskOf=c=>{const m=cnv(c.width,c.height),g=m.getContext('2d');g.fillStyle='rgb(0,225,0)';g.fillRect(0,0,m.width,m.height);return m};
// gold-ink text on both the colour canvas and the metal mask
export function goldText(c,m,s,x,y,px,{a='left',al=1,max=0}={}){const g=c.getContext('2d');g.save();g.globalAlpha=al;g.shadowColor='rgba(90,55,10,.55)';g.shadowBlur=5;g.shadowOffsetY=3;const w=T(g,s,x,y,px,{c:'#d39a34',a,max});g.restore();const q=m.getContext('2d');q.save();q.globalAlpha=al;T(q,s,x,y,px,{c:'rgb(0,88,150)',a,max});q.restore();return w}

export const P={W:1200,H:1680,vx:400,oy:800}; // patta geometry; owner row baseline = oy
export function patta(o={}){const {W,H,vx,oy}=P;const c=base(W,H,{tint:o.fresh?'#f8f0dd':'#f0e4c8',age:o.fresh?0:.5,seed:5});const g=c.getContext('2d');const m=maskOf(c);
  g.strokeStyle=GD;g.lineWidth=6;g.strokeRect(44,44,W-88,H-88);g.lineWidth=2;g.strokeRect(62,62,W-124,H-124);
  T(g,'ପଟ୍ଟା',W/2,205,118,{a:'center'});g.font='600 30px IT';g.fillStyle=GD;g.textAlign='center';spaced(g,'RECORD OF RIGHTS',W/2,270,11);line(g,130,305,W-130,305,3,GD);line(g,130,315,W-130,315,1.5,GD);
  const row=(en,od,y0,y1,yb)=>{g.font='600 24px IT';g.fillStyle=GD;g.textAlign='left';spaced(g,en,104,yb-46,5,'left');T(g,od,104,yb+10,46,{w:500,c:'#5a4632'});if(y1)line(g,90,y1,W-90,y1)};
  row('PLOT NO.','ପ୍ଲଟ ନଂ',0,520,440);row('KHATA NO.','ଖାତା ନଂ',0,660,590);row('OWNER','ମାଲିକ',0,900,oy-10);row('KISAM','କିସମ',0,1060,990);row('AREA','ରକବା',0,1220,1150);line(g,360,330,360,1220);
  T(g,o.plot||'412',vx,440,72,{f:'NSL'});T(g,'127',vx,590,72,{f:'NSL'});T(g,'ଘରବାରି',vx,990,60,{w:500});T(g,'0.062',vx,1150,60,{f:'NSL',w:500});T(g,'acre',vx+190,1150,44,{f:'CGI',w:500});
  if(o.rowTint){g.fillStyle=o.rowTint;g.fillRect(362,662,W-90-362,237)}
  if(o.old)T(g,'ହରି ବାବୁ',vx,oy,128,{c:`rgba(51,36,26,${o.old})`});
  if(o.strike){line(g,vx-14,oy-42,vx+520,oy-50,9,RED)}
  if(o.empty){g.save();g.setLineDash([26,18]);g.strokeStyle=o.empty;g.lineWidth=7;g.beginPath();g.roundRect(vx-14,oy-124,700,186,14);g.stroke();g.restore()}
  if(o.gold){g.save();if(o.goldClip){g.beginPath();g.rect(0,0,vx+o.goldClip,H);g.clip();const q=m.getContext('2d');q.beginPath();q.rect(0,0,vx+o.goldClip,H);q.clip()}goldText(c,m,'ରାମ ବାବୁ',vx,oy,140,{al:o.gold});g.restore()}
  rosette(g,W-250,1430,115);line(g,130,1500,480,1500,2,'rgba(51,36,26,.6)');sign(g,150,1475,.95,11);g.font='600 22px IT';g.fillStyle=GD;g.textAlign='left';spaced(g,'TAHASILDAR',130,1540,5,'left');
  return {c,m}}
export function deed(o={}){const W=1200,H=1680,c=base(W,H,{tint:o.copy?'#dedfdd':'#f3e8cd',edge:o.copy?'rgba(60,60,60,.25)':undefined,age:.3,seed:9}),g=c.getContext('2d');const m=maskOf(c);const k=o.copy?'90,92,94':'88,112,84';
  guilloche(g,60,60,W-120,330,k);g.fillStyle=o.copy?'#dedfdd':'#f3ecd6';g.strokeStyle=`rgba(${k},.9)`;g.lineWidth=4;g.beginPath();g.arc(W/2,225,116,0,7);g.fill();g.stroke();T(g,'₹100',W/2,247,64,{f:'NSL',c:o.copy?'#444':'#4a6446',a:'center'});
  T(g,'ବିକ୍ରୟ କବଲା',W/2,520,92,{a:'center'});g.font='600 34px IT';g.fillStyle=o.copy?'#555':GD;g.textAlign='center';spaced(g,'SALE DEED',W/2,580,16);line(g,150,610,W-150,610,2.5,GD);
  const f=(en,od,v,y)=>{g.font='600 22px IT';g.fillStyle=o.copy?'#666':GD;g.textAlign='left';spaced(g,en,100,y-48,5,'left');T(g,od,100,y+4,44,{w:500,c:'#5a4632'});T(g,v,430,y+4,66);line(g,90,y+42,W-90,y+42)};
  f('SELLER','ବିକ୍ରେତା','ହରି ବାବୁ',710);f('BUYER','କ୍ରେତା','ରାମ ବାବୁ',850);g.save();f('PLOT NO.','ପ୍ଲଟ ନଂ','',990);T(g,o.plot||'412',430,994,72,{f:'NSL'});g.restore();
  faux(g,100,1090,1390,W-200,46,21);sign(g,130,1530,1,2);sign(g,560,1536,1,7);
  if(o.seal)put(c,inkStamp('round',{od:'ପଞ୍ଜୀକୃତ',en:'REGISTERED · REGISTERED · ',col:o.copy?'#555':'#7a2430'}),905,1370,400,-.16,.92);
  if(o.copy){put(c,inkStamp('rect',{od:'ନକଲ',en:'COPY',col:'#2f3f7a'}),870,720,330,.12,.8)}
  return {c,m}}
export function loan(o={}){const W=1200,H=1680,c=base(W,H,{tint:'#f5efe0',seed:14}),g=c.getContext('2d');
  g.fillStyle='#243a35';g.fillRect(60,60,W-120,190);T(g,'BANK',110,190,96,{f:'CG',c:'#eadfbf'});g.font='600 28px IT';g.fillStyle='#cdb271';spaced(g,'HOME · LAND · LOANS',W-110,172,6,'right');
  T(g,'ଋଣ ଆବେଦନ',W/2,385,88,{a:'center'});g.font='600 32px IT';g.fillStyle='#4a6a60';g.textAlign='center';spaced(g,'LOAN APPLICATION',W/2,445,12);line(g,130,480,W-130,480,2.5,'#4a6a60');
  [['APPLICANT','ଆବେଦନକାରୀ','ରାମ ବାବୁ',600],['FOR','ଉଦ୍ଦେଶ୍ୟ','ଜମି',740],].forEach(([en,od,v,y])=>{g.font='600 22px IT';g.fillStyle='#4a6a60';g.textAlign='left';spaced(g,en,100,y-48,5,'left');T(g,od,100,y+4,42,{w:500,c:'#4c4a40'});T(g,v,470,y+4,66);line(g,90,y+42,W-90,y+42)});
  faux(g,100,850,1420,W-200,50,33);sign(g,760,1540,1.1,4);if(o.stamp)put(c,inkStamp('rect',{od:'ନାମଞ୍ଜୁର',en:'LOAN REFUSED'}),W/2,1010,940,-.15,.95);return {c}}
export function form3(){const W=1000,H=1300,c=base(W,H,{tint:'#f4ead0',seed:21}),g=c.getContext('2d');g.strokeStyle=BR;g.lineWidth=5;g.strokeRect(50,50,W-100,H-100);T(g,'FORM 3',W/2,250,170,{f:'NUM,CG',a:'center'});T(g,'ଫର୍ମ ନଂ ୩',W/2,360,72,{a:'center',c:BR});line(g,120,400,W-120,400,3,BR);
  g.font='600 26px IT';g.fillStyle=GD;spaced(g,'FROM',120,480,6,'left');T(g,'Sub-Registrar',120,545,64,{f:'CG',w:600});g.font='600 26px IT';g.fillStyle=GD;spaced(g,'TO',120,640,6,'left');T(g,'Tahasil',120,705,64,{f:'CG',w:600});faux(g,120,800,1080,W-240,46,8);put(c,inkStamp('round',{od:'ପ୍ରେରିତ',en:'SUB-REGISTRAR · OFFICE · '}),740,620,290,.1,.85);return {c}}
export function fileCover(o={}){const W=1300,H=1740,c=base(W,H,{tint:'#b98a55',edge:'rgba(70,35,10,.5)',age:1,seed:31}),g=c.getContext('2d');g.fillStyle='rgba(120,70,30,.18)';g.fillRect(0,0,W,H);g.fillStyle='rgba(243,233,210,.97)';g.fillRect(170,240,W-340,560);g.strokeStyle='#5d2a1c';g.lineWidth=6;g.strokeRect(194,264,W-388,512);
  T(g,'Mutation Case',W/2,440,128,{f:'CG',a:'center',max:840});T(g,'ପଟ୍ଟାରେ ନାଁ ବଦଳ',W/2,555,72,{a:'center',c:'#5d2a1c'});line(g,260,600,W-260,600,2);T(g,'No. 1184 / 2026',W/2,700,64,{f:'NSL',w:500,a:'center'});
  if(o.stamp)put(c,inkStamp('rect',{od:o.stamp[0],en:o.stamp[1],col:o.col||RED}),W/2,1160,1010,-.16,.95);return {c}}
export function objection(){const W=1000,H=1300,c=base(W,H,{tint:'#efe0be',age:.8,seed:41}),g=c.getContext('2d');T(g,'ଆପତ୍ତି',W/2,270,190,{a:'center',c:'#7d2318'});g.font='600 40px IT';g.fillStyle='#7d2318';g.textAlign='center';spaced(g,'OBJECTION',W/2,350,18);line(g,140,395,W-140,395,4,'#7d2318');faux(g,110,470,1000,W-220,52,18,'rgba(40,30,60,.42)',7);sign(g,560,1150,1.3,15);return {c}}
export function leaf(mo,n){const W=560,H=640,c=base(W,H,{tint:'#f6eedb',seed:50+n}),g=c.getContext('2d');g.fillStyle='#8f3524';g.fillRect(0,0,W,120);T(g,mo,W/2,84,68,{a:'center',c:'#f6ead0',max:480});T(g,String(n),W/2,440,280,{f:'NSL',a:'center'});g.font='600 34px IT';g.fillStyle=GD;g.textAlign='center';spaced(g,n>1?'MONTHS':'MONTH',W/2,545,12);return {c}}
export function plate(t,sub,{W=1400,H=360,bg='#2a1c14',fg='#e9d9b2'}={}){const c=cnv(W,H),g=c.getContext('2d');g.fillStyle=bg;g.fillRect(0,0,W,H);g.strokeStyle=fg;g.lineWidth=7;g.strokeRect(20,20,W-40,H-40);T(g,t,W/2,sub?190:H/2+(H<300?46:55),sub?124:(H<300?130:160),{c:fg,a:'center',max:W-120});if(sub){g.font='600 58px IT';g.fillStyle=fg;g.textAlign='center';spaced(g,sub,W/2,298,10)}return {c}}
export function slip(name,gold){const W=1000,H=300,c=base(W,H,{tint:gold?'#fbf3de':'#e2d0a6',age:gold?0:1,seed:gold?61:62}),m=maskOf(c),g=c.getContext('2d');g.strokeStyle=gold?GD:'rgba(51,36,26,.5)';g.lineWidth=6;g.strokeRect(24,24,W-48,H-48);gold?goldText(c,m,name,W/2,205,165,{a:'center'}):T(g,name,W/2,200,150,{a:'center',c:'#4a372a'});return {c,m}}
// phone screens: a generic land-record page, not a copy of the government site
export function phoneScreen(kind){const W=900,H=1900,c=cnv(W,H),g=c.getContext('2d');g.fillStyle='#f6f0e2';g.fillRect(0,0,W,H);g.fillStyle='#5d2a1c';g.fillRect(0,0,W,330);T(g,'9:41',60,82,40,{f:'IT',w:600,c:'#f3e6c8'});T(g,'Bhulekh',60,235,112,{f:'CG',c:'#f8ecd0'});T(g,'ଓଡ଼ିଶା ଜମି ରେକର୍ଡ',62,296,40,{w:500,c:'#dcbf86'});
  const card=(y,h,hot)=>{g.save();g.shadowColor='rgba(70,40,15,.28)';g.shadowBlur=hot?50:18;g.shadowOffsetY=10;g.fillStyle=hot?'#fffaf0':'#fbf6ea';g.beginPath();g.roundRect(50,y,W-100,h,30);g.fill();g.restore();if(hot){g.strokeStyle='#b98a35';g.lineWidth=8;g.beginPath();g.roundRect(50,y,W-100,h,30);g.stroke()}};
  if(kind==='menu'){[['RoR','ପଟ୍ଟା ଦେଖନ୍ତୁ'],['Plot Map','ଜମିର ନକ୍ସା'],['Mutation Case Status','ନିଜ Case ଦେଖନ୍ତୁ'],['Tahasil','ତହସିଲ']].forEach(([a,b],i)=>{const y=[400,650,900,1240][i],hot=i===2,h=hot?290:200;card(y,h,hot);T(g,a,105,y+(hot?130:88),hot?82:62,{f:'IT',w:600,c:hot?'#5d2a1c':'#6b5a48',max:680});T(g,b,105,y+(hot?218:154),hot?56:44,{w:500,c:hot?'#8a5a1c':'#96836a'})})}
  else{const pend=kind==='pending';card(400,1010,false);g.font='600 34px IT';g.fillStyle=GD;spaced(g,'MUTATION CASE',110,490,6,'left');T(g,'1184 / 2026',110,590,92,{f:'NSL'});line(g,110,640,W-110,640);[['Applicant','ରାମ ବାବୁ'],['Plot','412'],['Tahasil','ତହସିଲ']].forEach(([a,b],i)=>{T(g,a,110,730+i*105,42,{f:'IT',w:500,c:'#96836a'});T(g,b,W-110,732+i*105,54,{a:'right',f:'NSO,NSL'})});line(g,110,1000,W-110,1000);
    g.fillStyle=pend?'#b4531f':'#8a6a24';g.beginPath();g.roundRect(110,1060,W-220,290,34);g.fill();g.font='600 34px IT';g.fillStyle='rgba(255,245,220,.85)';g.textAlign='center';spaced(g,'STATUS',W/2,1130,12);T(g,pend?'ଅଟକିଛି':'ଚାଲୁଅଛି',W/2,1235,100,{c:'#fff6df',a:'center'});g.font='600 38px IT';g.fillStyle='#fff0cc';spaced(g,pend?'PENDING':'IN PROCESS',W/2,1308,12)}
  g.fillStyle='rgba(60,40,20,.5)';g.beginPath();g.roundRect(W/2-150,H-46,300,12,6);g.fill();return {c}}
