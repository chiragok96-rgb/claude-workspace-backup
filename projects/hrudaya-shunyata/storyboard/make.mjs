import {createRequire} from 'module';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const D=path.dirname(fileURLToPath(import.meta.url));
const img=t=>'data:image/jpeg;base64,'+fs.readFileSync(`${D}/frames/s_${t.toFixed(2).padStart(6,'0')}.jpg`).toString('base64');
const F=n=>'data:font/woff2;base64,'+fs.readFileSync(`${D}/../node_modules/@fontsource/${n}`).toString('base64');
const A='this emptiness of my heart',B='today, when I ask it',C='and listen',D1='betrayal',D2='who gave it to whom?',E='the echo says',Y='you';
// time, words, romanised, meaning, picture, camera, small English line, its height in the frame (%)
const P=[
[1.0,'ହୃଦୟର','Hrudayara','of my heart','A stepwell shaped like a heart glows with hundreds of diyas in a sleeping town. It is hollow in the middle.','Hangs high above',A,24.8],
[1.78,'ହୃଦୟର ଏଇ','Hrudayara ei','this heart','We fall into the heart.','Dives down in one move','',0],
[2.95,'ଶୂନ୍ୟତାକୁ','Śūnyatāku','(to) emptiness','At the bottom, by the water: the two of them, together.','Lands close to them',A,35.5],
[3.62,'ଶୂନ୍ୟତାକୁ','Śūnyatāku','emptiness','She breaks into marigold petals.','Holds',A,35.5],
[4.42,'ଶୂନ୍ୟତାକୁ','Śūnyatāku','emptiness','The lamps die one by one around him. The heart is empty.','Pulls back, he gets smaller',A,44.5],
[7.2,'ଆଜି ପଚାରି','Āji pachāri','today, I ask','He calls into the empty well. As his voice travels, the lamps wake up again.','Swings to his side',B,25],
[9.7,'ମୁଁ ଯେବେ ଶୁଣେ','Mu\u0303 jebe śuṇe','when I listen','Eyes closed, hand to his ear, waiting for the answer.','Leans in slowly',C,26],
[11.5,'ପ୍ରତାରଣା','Pratāraṇā','betrayal','A memory: both smile and offer a flower. Their shadows do the same.','Glides back to the fire',D1,35.5],
[12.9,'କିଏ','Kie','who','His shadow pulls out a dagger from behind its back.','Almost still',D2,35.5],
[14.3,'କିଏ କାହାକୁ','Kie kāhāku','who, to whom','Hers has one too. Both gave flowers, both hid a knife.','Almost still',D2,35.5],
[15.2,'କିଏ କାହାକୁ ଦେଇଛି','Kie kāhāku deichi','who gave it to whom','The flowers bend. The fire starts to die.','Slow push in',D2,35.5],
[18.22,'ପ୍ରତିଧ୍ୱନି କହେ','Pratidhwani kahe','the echo says','The echo runs through the lamps, and the word itself echoes down the wall.','Drifts back to him',E,48.6],
[19.7,'ତୁମେ','Tume','you (1)','He looks into the water. It does not show him. It shows her.','Down to the water',Y,24.5],
[20.9,'ତୁମେ','Tume','you (2)','The water ripples. Now she points at him.','Slowly closer',Y,24.2],
[22.25,'ତୁମେ','Tume','you (3)','It ripples again. Now it is his own face, pointing at himself. That is the answer.','Slowly closer',Y,23.6],
[23.5,'','','(music)','We rise out of the heart, back to the first picture. The reel loops.','Flies up to frame 1','',0]];
const css=`@font-face{font-family:Od;font-weight:800;src:url(${F('noto-sans-oriya/files/noto-sans-oriya-oriya-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;src:url(${F('inter-tight/files/inter-tight-latin-500-normal.woff2')})}@font-face{font-family:It;font-weight:800;src:url(${F('inter-tight/files/inter-tight-latin-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;unicode-range:U+0100-1EFF;src:url(${F('inter-tight/files/inter-tight-latin-ext-500-normal.woff2')})}@font-face{font-family:Co;font-style:italic;font-weight:500;src:url(${F('cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2')})}
*{box-sizing:border-box;margin:0}body{width:1080px;background:#f7efe6;color:#2b1518;font:500 21px/1.42 It,Od;padding:44px 40px 40px}h1{font:800 42px/1.1 It}header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:28px}header span{color:#80594f}
.f{position:relative;container-type:inline-size}.f img{width:100%;display:block;border-radius:14px}.en{position:absolute;left:0;right:0;text-align:center;color:#fff6ec;font:italic 500 4.5cqw/1 Co;letter-spacing:.02em}
.g{display:grid;grid-template-columns:1fr 1fr;gap:36px 32px}.m{display:flex;gap:12px;align-items:baseline;margin-top:14px;color:#80594f}.m b{font:800 26px It;color:#a5122a}.o{font:800 30px/1.35 Od,It;color:#a5122a}.o span{font:500 21px It;color:#80594f}.e{font:800 22px/1.3 It;margin-bottom:6px}.n{margin-top:8px;color:#1f4a52;font-weight:800;font-size:19px}
.strip{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.strip .f img{border-radius:8px}.strip b{position:absolute;left:8px;top:8px;background:#f7efe6;border-radius:6px;padding:1px 9px;font:800 20px It}`;
const fr=(p,b='')=>`<div class=f><img src="${img(p[0])}">${p[6]?`<div class="en" style="top:${p[7]}%">${p[6]}</div>`:''}${b}</div>`;
const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1080,height:800},deviceScaleFactor:1.5});
const shot=async(n,h)=>{await pg.setContent(`<style>${css}</style>${h}`);await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:`${D}/${n}.jpg`,quality:90,type:'jpeg',fullPage:true})};
await shot('00_whole_film',`<header><h1>Hrudayara Ei Shunyata: the whole film</h1><span>23.9 s, one take</span></header><div class=strip>${P.map((p,i)=>fr(p,`<b>${i+1}</b>`)).join('')}</div>`);
for(let k=0;k<4;k++)await shot(`0${k+1}_scenes_${k*4+1}-${k*4+4}`,`<header><h1>Scenes ${k*4+1}–${k*4+4}</h1><span>Hrudayara Ei Shunyata, page ${k+1} of 4</span></header><div class=g>${P.slice(k*4,k*4+4).map((p,i)=>`<div>${fr(p)}<div class=m><b>${k*4+i+1}</b><span>${p[0].toFixed(1)} s</span></div><div class=o>${p[1]} <span>${p[2]}</span></div><div class=e>${p[3]}</div><div>${p[4]}</div><div class=n>Camera: ${p[5]}</div></div>`).join('')}</div>`);await b.close();
