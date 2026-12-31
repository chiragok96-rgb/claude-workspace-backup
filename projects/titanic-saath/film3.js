// Titanic x Agar Tum Saath Ho, new version: it starts with the fall from the sky, has a new middle, and ends inside the clock where it began.
// Kept from film.js: heart, rockets, party (a1-a3) and the staircase (a5). New: b1 (the fall), b4 (eye, tears, lamps), b5 (through the clock).
import {studio} from './dolls.js';import {FX} from './flow.js';import {sky,front,FALL} from './b1.js';import {INTO} from './a1.js';import {night,INN} from './a2.js';import {partyB,eyeB,dropsB,deckB,him,SG,IN1,IN2,IN3,IN4} from './b4.js';import {stairsB,OUT} from './b5.js';
export default{dur:44.46,steady:{bow:[INTO.a,INTO.b-.06],party:[23.75,24.05]},fonts:[],after:studio,fx:FX,order:['sky','bow','night','party','eyeB','dropsB','deckB','stairs','sky2'],
 trans:[{...FALL,fx:'mix'},{a:INTO.a,b:INTO.b,host:0},{a:INN.a,b:INN.b,host:0},{...IN1,fx:'open',at:t=>[.465+.03*Math.min(1,Math.max(0,(t-24.14)/.28)),.487,0,0]},{...IN2,fx:'open',at:t=>{const q=SG(t);return[q[0]/1080,1-q[1]/1920,0,0]}},{...IN3,fx:'mix'},{...IN4,host:0},{...OUT,host:0}],
 takes:[sky('sky',-2,2.4),front,night,partyB,him,eyeB,dropsB,deckB,stairsB,sky('sky2',42.3,44.6)]};
