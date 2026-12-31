// version 5: version 3 with one straight fall to the two of them as its opening
// Titanic x Tu Dhire Dhire Chal Re Samaya: one flight, no cuts
import {studio} from './dolls.js';import {FX} from './flow.js';import {aer,bow,END,INTO,PB} from './w1.js';import {aer5,cabin5,INTO5} from './w0b.js';import {PG} from './cabin.js';import {ice,rain} from './w2.js';import {seaT,SU} from './w3.js';import {day as horse,room,FRZ} from './w4.js';import {danceT} from './dance.js';import {deep,wreck,hallT,XT,CROSS} from './w5.js';
const day=new URLSearchParams(location.search).get('day')==='horse'?horse:danceT(FRZ);            // ?day=horse gives the pier ride of version 2
export default{dur:40.18,fonts:[],after:studio,fx:FX,keep:{room:{id:'day',t:23.16}},order:['aer','cabin','bow','ice','rain','sea','day','room','deep','wreck','hall','aer2'],
 trans:[{a:.34,b:INTO5,host:0},{a:PG.a,b:PG.b,host:0},{a:PB.a,b:PB.b,host:0},{a:10.55,b:11.0,host:0},{a:13.28,b:13.84,fx:'ripple',at:()=>[.5,.24,0,0]},{a:SU.a,b:SU.b,host:0},{a:FRZ,b:FRZ},{a:26.32,b:26.88,host:0},{a:29.42,b:30.18,fx:'dark',at:()=>[.24,.24,0,0]},{a:32.74,b:XT,host:0},{a:CROSS,b:40.12,host:1}],
 takes:[aer5('aer',-.2,1.6),cabin5,bow,ice,rain,seaT,day,room,deep,wreck,hallT,aer5('aer2',38.6,40.9,t=>t-END)]};
