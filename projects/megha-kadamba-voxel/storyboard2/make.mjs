import {createRequire} from 'module';import fs from 'fs';import path from 'path';import {fileURLToPath} from 'url';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const D=path.dirname(fileURLToPath(import.meta.url));
const img=t=>'data:image/jpeg;base64,'+fs.readFileSync(`${D}/frames/s_${t.toFixed(2).padStart(6,'0')}.jpg`).toString('base64');
const F=n=>'data:font/woff2;base64,'+fs.readFileSync(`${D}/../node_modules/@fontsource/${n}`).toString('base64');
const ALL=[.95,2.55,3.72,5.8,6.95,7.42,9.75,11.65,13.75,15.1,17.2,18.9,19.35,21.2,22.35,25.2,26.95,27.45,29.4,31.0];
const P=[
[2.55,'0:02','ଶୃଙ୍ଗାର','Your adornment','She gets ready with a mirror. Tikka, earrings, necklace, bangles and hair flowers appear on her one by one.','Close on her face'],
[3.72,'0:03','କରୁଛି ଅଧୀର','makes me restless','He can’t stand still. The boat rocks under him, then he leaps out and jumps stone to stone to reach her.','Swings back to show both'],
[6.95,'0:06','ମୁଁ ଜାଣିପାରେନା','I cannot tell','Inside Konark, five stone statues are all her: same face, same mirror, same pose. He looks from one to the next, confused.','Glides up behind him'],
[7.42,'0:07','(one comes alive)','…which one is you','One statue turns to real colour. It was her all along. She jumps down and runs out to the meadow.','Follows them out'],
[9.75,'0:09','ଅଳତା ତୁ ନାଇଲେ','When you wear alta','She steps through a brass plate of alta. Every step leaves a red footprint on the grass.','Low behind her steps'],
[11.65,'0:11','ପୃଥିବୀ ମନ୍ଦାର','the earth becomes a hibiscus','Red spreads from her last footprint until the whole meadow is one giant mandara flower.','Rises straight up'],
[13.75,'0:13','ତୁ କୋଉ ଫଗୁଣଟେ','Which Phagun are you?','Flame-red palasha trees, low sun, and only two soft clouds of Holi colour, pink and gold, opening on the word.','Runs out into the light with them'],
[15.1,'0:15','ବୁଝିହୁଏନା','I cannot understand','Everything goes quiet: only the two of them and the setting sun. She colours his cheek and he stands there, lost.','Almost still'],
[18.9,'0:18','ବଢ଼ାନି ମୋ ମନ…','Don’t raise my heart’s…','“Mana”: a dark, quiet cave with one thing in it, a heart of light. It beats, and its glow fills the walls.','Glides behind the boat'],
[19.35,'0:19','…ବେଗ','…speed','“Bega”: the beat gets faster and the heart rushes closer, until they sail through it into the sky.','Speeds up into the heart'],
[26.95,'0:26','ତୋ ସାଥେ ଯୋଡ଼ିଲି','With you I joined…','Hata ganthi: hands together over the kalash, tied with a red and gold thread. Above them, two stars come closer.','Moves in close and slows'],
[27.45,'0:27','ଭାଗ୍ୟ','…my fate','On “bhagya” the thread rises from their hands and the two stars become one.','Then pulls back over the whole world']];
const css=`@font-face{font-family:Od;font-weight:800;src:url(${F('noto-sans-oriya/files/noto-sans-oriya-oriya-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;src:url(${F('inter-tight/files/inter-tight-latin-500-normal.woff2')})}@font-face{font-family:It;font-weight:800;src:url(${F('inter-tight/files/inter-tight-latin-800-normal.woff2')})}@font-face{font-family:It;font-weight:500;unicode-range:U+0100-1EFF;src:url(${F('inter-tight/files/inter-tight-latin-ext-500-normal.woff2')})}
*{box-sizing:border-box;margin:0}body{width:1080px;background:#fbf4e8;color:#33201c;font:500 21px/1.4 It,Od;padding:44px 40px 40px}h1{font:800 44px/1.1 It}header{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:28px}header span{color:#8a6a55}
.g{display:grid;grid-template-columns:1fr 1fr;gap:36px 32px}.c img{width:100%;display:block;border-radius:14px}.m{display:flex;gap:12px;align-items:baseline;margin-top:14px;color:#8a6a55}.m b{font:800 26px It;color:#b3202f}.o{font:800 31px/1.35 Od,It;color:#b3202f}.e{font:800 22px/1.3 It;margin-bottom:6px}.n{margin-top:8px;color:#0f6f66;font-weight:800;font-size:19px}
.strip{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}.strip div{position:relative}.strip img{width:100%;display:block;border-radius:8px}.strip b{position:absolute;left:8px;top:8px;background:#fbf4e8;border-radius:6px;padding:1px 9px;font:800 20px It}`;
const b=await chromium.launch(),pg=await b.newPage({viewport:{width:1080,height:800},deviceScaleFactor:1.5});
const shot=async(n,h)=>{await pg.setContent(`<style>${css}</style>${h}`);await pg.evaluate(()=>document.fonts.ready);await pg.screenshot({path:`${D}/${n}.jpg`,quality:90,type:'jpeg',fullPage:true})};
await shot('00_whole_film',`<header><h1>Version 2: the whole flight</h1><span>31.8 s, one take</span></header><div class=strip>${ALL.map((t,i)=>`<div><img src="${img(t)}"><b>${i+1}</b></div>`).join('')}</div>`);
for(let k=0;k<3;k++)await shot(`0${k+1}_new_scenes`,`<header><h1>${['Beauty, restlessness, Konark','Alta, hibiscus, Phagun','Heart, speed, fate'][k]}</h1><span>Version 2 storyboard, ${k+1} of 3</span></header><div class=g>${P.slice(k*4,k*4+4).map(p=>`<div class=c><img src="${img(p[0])}"><div class=m><b>${p[1]}</b></div><div class=o>${p[2]}</div><div class=e>${p[3]}</div><div>${p[4]}</div><div class=n>Camera: ${p[5]}</div></div>`).join('')}</div>`);await b.close();
