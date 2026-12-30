// Titanic x Tu Dhire Dhire Chal Re Samaya: one flight, no cuts
import {studio} from './dolls.js';import {FX} from './flow.js';import {aer,bow,END} from './w1.js';import {ice,rain} from './w2.js';import {seaT,HERPX} from './w3.js';import {day,room,FRZ} from './w4.js';import {deep,wreck,hallT,XT,CROSS} from './w5.js';
export default{dur:40.18,fonts:[],after:studio,fx:FX,keep:{room:{id:'day',t:23.16}},order:['aer','bow','ice','rain','sea','day','room','deep','wreck','hall','aer2'],
 trans:[{a:2.02,b:2.26,fx:'mix'},{a:6.72,b:7.50,fx:'paint'},{a:10.55,b:11.0,host:0},{a:13.22,b:13.82,fx:'ripple',at:()=>[.5,.24,0,0]},{a:19.62,b:20.36,fx:'dawn',at:HERPX},{a:FRZ,b:FRZ},{a:26.32,b:26.88,host:0},{a:29.42,b:30.18,fx:'dark',at:()=>[.24,.24,0,0]},{a:32.74,b:XT,host:0},{a:CROSS,b:40.12,host:1}],
 takes:[aer('aer',-1.4,2.4),bow,ice,rain,seaT,day,room,deep,wreck,hallT,aer('aer2',38.6,41,t=>t-END)]};
