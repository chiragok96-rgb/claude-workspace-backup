// node tools/cost.mjs <t> : seconds per sample with parts of the scene switched off
import {createRequire} from 'module';import http from 'http';import fs from 'fs';import path from 'path';
const {chromium}=createRequire(import.meta.url)('/opt/node22/lib/node_modules/playwright');const root=process.cwd(),mt={'.js':'text/javascript','.html':'text/html','.jpg':'image/jpeg','.png':'image/png'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]));if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':mt[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)}).listen(0);
const T=process.argv[2]||'35';const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();await p.goto(`http://127.0.0.1:${srv.address().port}/one.html?f=paper&k=1&r=.8&an=4&ts=${T}&a=0&b=1`);await p.waitForFunction(()=>window.READY||window.ERR,null,{timeout:60000});
const go=(n,f)=>p.evaluate(async([t,f])=>{eval(f);const g=DBG.R.getContext(),px=new Uint8Array(4);await render(t,2);const a=performance.now();await render(t,2);return [((performance.now()-a)/1e3).toFixed(1),DBG.R.info.render.triangles]},[+T,f]).then(r=>console.log(n,...r));
p.on('console',m=>console.log('   ',m.text().slice(0,900)));await go('all','');
await go('shadow maps off','DBG.key.castShadow=DBG.dm.castShadow=false');
process.exit(0);
await go('+ no motes/garland small','window.S=[];DBG.world.traverse(o=>{if(o.isMesh&&o.visible&&o.geometry.parameters&&o.geometry.parameters.width<.35){o.visible=false;S.push(o)}});console.log("small",S.length)');
await go('+ ground,ribbons hidden','let n=0;DBG.world.traverse(o=>{if(o.isMesh&&o.visible&&!o.geometry.parameters){o.visible=false;n++}});console.log("other",n)');
await go('count','let L=[];const vis=o=>{while(o){if(!o.visible)return false;o=o.parent}return true};DBG.world.traverse(o=>{if(o.isMesh&&vis(o)){const q=o.geometry.parameters||{};L.push([(q.width||0)*(q.height||0),(q.width||0).toFixed(1)+"x"+(q.height||0).toFixed(1)])}});L.sort((a,b)=>b[0]-a[0]);console.log("left",L.length,L.slice(0,40).map(x=>x[1]).join(" "))');
process.exit(0);
