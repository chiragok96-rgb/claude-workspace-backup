import {createRequire} from 'module';import path from 'path';import fs from 'fs';import {fileURLToPath,pathToFileURL} from 'url';const pw=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const D=path.dirname(fileURLToPath(import.meta.url));
const F=[['01','0:00','1. Ankichi mun','“I drew…” From the sky: the ship writes the words on the sea with her own wake. We dive to the bow.'],
['02','0:01','2. Chhabi tara','“…her picture.” Jack draws Rose at the rail. The words are his handwriting on the page.'],
['03','0:04','3. Hate ranga tuli dhari','“Colour and brush in hand.” The famous pose. The brush in their hands paints the sky.'],
['04','0:07','4. Kemiti chiribi taku','“How could I tear it?” The iceberg cracks and tears the word. He holds her picture tight.'],
['05','0:11','5. Barasare oda kari','“Or wet it in the rain?” Rain makes the ink run down the wall. His coat keeps her dry.'],
['06','0:13','6. Mana kuhe debi taku','“My heart says, give her…” He holds his heart out to her. The words are stars.'],
['07','0:16','7. Mora baki ayusa','“…the rest of my life.” Ten hearts of life. His bar empties, heart by heart, into her.'],
['08','0:20','8. Ta sathire gote dina','“One day with her.” One heart becomes the sun. The pier and horse ride he promised her.'],
['09','0:23','9. Mora sahe barasa','“Is my hundred years.” Old Rose, 100. Words stitched on a quilt of 100 hearts.'],
['10','0:26','10. Andhara taku daba luchei','“Darkness will hide her.” The blue diamond sinks. The dark climbs over her picture.'],
['11','0:30','11. Lage bhari bhaya','“I am so afraid.” Down to the wreck. The words are rusted letters on the bow.'],
['12','0:33','12. Tu dhire dhire chala re samaya','“O time, go slowly.” The wreck turns new. They walk down step by step. The clock says 2:20.'],
['13','0:37','13. Dhire dhire chala re samaya','“Slowly, slowly, O time.” Hand in hand. We rise through the glass dome into the sky of frame 1.'],
['ship','','The ship','Four funnels, two masts, bridge, lifeboats, name on the bow. We fly past her here on the way down.'],
['jack','','Jack','Long fair hair, centre parting, blue eyes, shirt, braces, corduroy.'],['rose-1','','Rose at the bow','Copper curls, blue velvet, cream lace, red sash, the diamond.'],['rose-2','','Rose, the last night','Pale layered dress, blue sash.'],['rose-3','','Rose on the staircase','Ivory lace.']];
const sets=[F.slice(0,6),F.slice(6,12),F.slice(12)];const b=await pw.chromium.launch(),p=await b.newPage({viewport:{width:1500,height:100},deviceScaleFactor:1.5});
for(let k=0;k<3;k++){const h=`<style>body{margin:0;background:#101722;color:#f4ecdf;font-family:'IT';padding:44px 40px}@font-face{font-family:'IT';src:url(../node_modules/@fontsource/inter-tight/files/inter-tight-latin-800-normal.woff2);font-weight:800}
.g{display:grid;grid-template-columns:repeat(3,1fr);gap:38px 28px}img{width:100%;border-radius:12px;display:block}h2{font:800 27px 'IT';margin:16px 0 6px}p{font:400 20px/1.42 'DejaVu Sans',Arial,sans-serif;margin:0;color:#c9d2df}i{font:800 20px 'IT';color:#f0c05a;float:right;padding-top:5px}</style><div class=g>${sets[k].map(([f,t,a,c])=>`<div><img src="${f}.jpg"><h2><i>${t}</i>${a}</h2><p>${c}</p></div>`).join('')}</div>`;const f=path.join(D,`_s${k}.html`);fs.writeFileSync(f,h);await p.goto(pathToFileURL(f).href);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:path.join(D,`storyboard-${k+1}.jpg`),type:'jpeg',quality:90,fullPage:true});fs.unlinkSync(f)}await b.close();
