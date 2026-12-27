import {createRequire} from 'module';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const D=path.dirname(fileURLToPath(import.meta.url));
const img=t=>'data:image/jpeg;base64,'+fs.readFileSync(`${D}/frames/s_${t.toFixed(2).padStart(6,'0')}.jpg`).toString('base64');
const F=n=>'data:font/woff2;base64,'+fs.readFileSync(`${D}/../node_modules/@fontsource/${n}`).toString('base64');
const A='this emptiness of my heart',B='today, when I ask it',C='and listen',D1='who betrayed whom?',E='the echo says',Y='you';
// time, words, romanised, meaning, picture, camera, small English line
const P=[
[.95,'ହୃଦୟର','Hrudayara','of my heart','A heart stands in a still sea and beats, with one gold crack.','Slow drift in',A],
[1.95,'ହୃଦୟର ଏଇ','Hrudayara ei','this heart','The heart opens and we float inside.','Flies in through the opening',''],
[2.86,'ଶୂନ୍ୟତାକୁ','Śūnyatāku','(to) emptiness','Inside: the two of them, smiling, on a swing made for two.','Comes close',A],
[3.62,'ଶୂନ୍ୟତାକୁ','Śūnyatāku','emptiness','She turns into petals, still smiling at him.','Holds',A],
[4.45,'ଶୂନ୍ୟତାକୁ','Śūnyatāku','emptiness','Her side of the swing is empty, in a room far too big for one.','Pulls back so the emptiness grows',A],
[7.15,'ଆଜି ପଚାରି','Āji pachāri','today, I ask','He calls into the empty heart. His voice crosses the water and the little lamps begin to light.','Beside him',B],
[9.7,'ମୁଁ ଯେବେ ଶୁଣେ','Mu\u0303 jebe śuṇe','when I listen','Eyes closed, hand to his ear. The sound comes back to him.','Leans in, very slow',C],
[11.55,'ପ୍ରତାରଣା','Pratāraṇā','betrayal','A memory: one rose between them. Its shadow on the wall is a rose too…','Glides back',D1],
[12.02,'ପ୍ରତାରଣା','Pratāraṇā','betrayal','…until the shadow becomes a dagger. The rose in front is still a rose.','Holds still',D1],
[14.2,'କିଏ କାହାକୁ','Kie kāhāku','who, to whom','The dagger points at him, then turns to her. Nobody knows who hurt whom.','Almost still',D1],
[15.35,'କିଏ କାହାକୁ ଦେଇଛି','Kie kāhāku deichi','who gave it to whom','The rose falls apart and the heart cracks behind them.','Slow push in',D1],
[18.35,'ପ୍ରତିଧ୍ୱନି କହେ','Pratidhwani kahe','the echo says','He is alone again. The echo spreads in rings over the wall and the water.','Behind him',E],
[19.5,'ତୁମେ','Tume','you (1)','Petals gather far away on the water. The echo is her.','Slowly closer',Y],
[20.85,'ତୁମେ','Tume','you (2)','Nearer. The water mirrors the lamps, but not her: she is only an echo.','Slowly closer',Y],
[22.3,'ତୁମେ','Tume','you (3)','Face to face. He touches her cheek…','Turns to see both faces',Y],
[22.78,'ତୁମେ','Tume','you','…and she is petals again. We fly back out and the heart closes, ready to loop.','Flies back out to frame 1','']];
const css=`@font-face{font-family:Od;font-weight:800;src:url(${F('noto-sans-oriya/files/noto-sans-oriya-oriya-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;src:url(${F('inter-tight/files/inter-tight-latin-500-normal.woff2')})}@font-face{font-family:It;font-weight:800;src:url(${F('inter-tight/files/inter-tight-latin-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;unicode-range:U+0100-1EFF;src:url(${F('inter-tight/files/inter-tight-latin-ext-500-normal.woff2')})}@font-face{font-family:Co;font-style:italic;font-weight:500;src:url(${F('cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2')})}
*{box-sizing:border-box;margin:0}body{width:1080px;background:#f7efe6;color:#2b1518;font:500 21px/1.42 It,Od;padding:44px 40px 40px}h1{font:800 42px/1.1 It}header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:28px}header span{color:#80594f}
.f{position:relative;container-type:inline-size}.f img{width:100%;display:block;border-radius:14px}.en{position:absolute;left:0;right:0;top:28.3%;text-align:center;color:#fff6ec;font:italic 500 4.5cqw/1 Co;letter-spacing:.02em}
.g{display:grid;grid-template-columns:1fr 1fr;gap:36px 32px}.m{display:flex;gap:12px;align-items:baseline;margin-top:14px;color:#80594f}.m b{font:800 26px It;color:#a5122a}.o{font:800 30px/1.35 Od,It;color:#a5122a}.o span{font:500 21px It;color:#80594f}.e{font:800 22px/1.3 It;margin-bottom:6px}.n{margin-top:8px;color:#1f4a52;font-weight:800;font-size:19px}
.strip{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.strip .f img{border-radius:8px}.strip b{position:absolute;left:8px;top:8px;background:#f7efe6;border-radius:6px;padding:1px 9px;font:800 20px It}`;
const fr=(p,b='')=>`<div class=f><img src="${img(p[0])}">${p[6]?`<div class="en ">${p[6]}</div>`:''}${b}</div>`;
const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1080,height:800},deviceScaleFactor:1.5});
const shot=async(n,h)=>{await pg.setContent(`<style>${css}</style>${h}`);await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:`${D}/${n}.jpg`,quality:90,type:'jpeg',fullPage:true})};
await shot('00_whole_film',`<header><h1>Hrudayara Ei Shunyata: the whole film</h1><span>23.9 s, one take</span></header><div class=strip>${P.map((p,i)=>fr(p,`<b>${i+1}</b>`)).join('')}</div>`);
for(let k=0;k<4;k++)await shot(`0${k+1}_scenes_${k*4+1}-${k*4+4}`,`<header><h1>Scenes ${k*4+1}–${k*4+4}</h1><span>Hrudayara Ei Shunyata, page ${k+1} of 4</span></header><div class=g>${P.slice(k*4,k*4+4).map((p,i)=>`<div>${fr(p)}<div class=m><b>${k*4+i+1}</b><span>${p[0].toFixed(1)} s</span></div><div class=o>${p[1]} <span>${p[2]}</span></div><div class=e>${p[3]}</div><div>${p[4]}</div><div class=n>Camera: ${p[5]}</div></div>`).join('')}</div>`);await b.close();
