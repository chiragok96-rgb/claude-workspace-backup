// node merge.mjs <partsDir> <out.bin> name1 name2 ...   (layer = order)
import fs from 'fs'; import {deserialize} from 'v8'; import * as G from './glb.mjs';
const [,,PD,OUT,...names]=process.argv,T={}; for(const f of fs.readdirSync(PD)) if(f.endsWith('.v8')) Object.assign(T,deserialize(fs.readFileSync(`${PD}/${f}`))); const O={}; names.forEach((n,i)=>{ if(!T[n]) throw new Error('missing '+n); T[n].info.layer=i; O[n]=T[n]; }); console.log(names.length,'types raw',G.writePack(OUT,O,{scale:+(process.env.SCALE||2048)},fs),'gz',fs.statSync(OUT).size);
