import {createRequire} from 'module';import path from 'path';import fs from 'fs';import {fileURLToPath,pathToFileURL} from 'url';const pw=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const D=path.dirname(fileURLToPath(import.meta.url));
const N=1,K=0,F=[['01','0:00','Pal bhar',N,'“For one moment…” Aerial start. The sea is a clock and the Titanic is its hand. The foam writes the words.'],
['02','0:02','The dive',N,'One fall from the sky, over the ship, to the two of them at the front. On “thahar” the birds stop in the air.'],
['03','0:02','Thahar jaao',N,'“…stop.” The splash hangs in the air and becomes the words. Only the camera still moves.'],
['04','0:04','Dil ye sambhal jaaye',K,'“Let this heart be calm.” Her heartbeat writes the line. We go into the blue diamond.'],
['05','0:08','Kaise tumhe roka karun',K,'“How do I stop you?” Rockets write the words. She jumps back from the lifeboat to him.'],
['06','0:16','Meri taraf aata har gham phisal jaaye',K,'“Every sorrow slides away.” The heavy words slide off while they dance. We go into her eye.'],
['07','0:24','Aankhon mein',N,'“In my eyes…” Her eye fills the whole screen, and Jack is inside it. One tear falls.'],
['08','0:26','tum ko bharun',N,'“…I fill you.” We fall with her tears. Every tear holds a moment with him.'],
['09','0:31','Bin bole baatein',N,'“Talking without a word…” The tear lands on the deck at night. Jack writes to her with a lamp.'],
['10','0:36','tumse karun',N,'“…with you.” Rose answers with her own light. Two lights talk, nobody speaks.'],
['11','0:39','Agar tum saath ho',K,'“If you are with me.” Their two lights become the golden staircase. She takes his hand.'],
['12','0:43','The loop',N,'We fly between them into the clock, and inside it is the aerial view. The film starts again.']];
const b=await pw.chromium.launch(),p=await b.newPage({viewport:{width:1500,height:100},deviceScaleFactor:1.5});
for(let k=0;k<2;k++){const h=`<meta charset=utf-8><style>@font-face{font-family:'IT';src:url(../node_modules/@fontsource/inter-tight/files/inter-tight-latin-800-normal.woff2);font-weight:800}@font-face{font-family:'IT';src:url(../node_modules/@fontsource/inter-tight/files/inter-tight-latin-500-normal.woff2);font-weight:500}
body{margin:0;background:#101722;color:#f4ecdf;font-family:'IT','DejaVu Sans',sans-serif;padding:44px 40px}.g{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 28px}.w{position:relative}img{width:100%;border-radius:12px;display:block}
.t{position:absolute;left:14px;top:14px;font:800 18px 'IT';letter-spacing:.06em;padding:7px 13px;border-radius:8px}.n{background:#f0c05a;color:#1a1206}.k{background:rgba(16,23,34,.78);color:#dfe6f0}
h2{font:800 27px/1.2 'IT';margin:16px 0 7px;display:flex;justify-content:space-between;gap:12px}i{font:800 20px/1.6 'IT';color:#f0c05a}p{font:500 21px/1.42 'IT','DejaVu Sans',sans-serif;margin:0;color:#c9d2df}</style><div class=g>${F.slice(k*6,k*6+6).map(([f,t,a,n,c],i)=>`<div><div class=w><img src="${f}.jpg"><span class="t ${n?'n':'k'}">${n?'NEW':'KEPT'}</span></div><h2><span>${k*6+i+1}. ${a}</span><i>${t}</i></h2><p>${c}</p></div>`).join('')}</div>`;const f=path.join(D,`_s${k}.html`);fs.writeFileSync(f,h);await p.goto(pathToFileURL(f).href);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(D,`storyboard-${k+1}.jpg`),type:'jpeg',quality:90,fullPage:true});fs.unlinkSync(f)}await b.close();
