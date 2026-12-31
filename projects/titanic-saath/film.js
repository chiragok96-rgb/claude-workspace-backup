// Titanic x Agar Tum Saath Ho: one flight, no cuts
import {studio} from './dolls.js';import {FX} from './flow.js';import {bow,INTO} from './a1.js';import {night,INN} from './a2.js';import {party,EY} from './a3.js';import {eye,HI} from './a4.js';import {stairs,HO} from './a5.js';
// the hand-held sway of the camera rests before the two closest passages, so that the picture inside meets the next world exactly
export default{dur:44.46,steady:{bow:[INTO.a,INTO.b-.06],party:[EY.a,EY.b-.06]},fonts:[],after:studio,fx:FX,order:['bow','night','party','eye','stairs','bow2'],trans:[{a:INTO.a,b:INTO.b,host:0},{a:INN.a,b:INN.b,host:0},{a:EY.a,b:EY.b,host:0},{a:HI.a,b:HI.b,host:0},{a:HO.a,b:HO.b,host:0}],takes:[bow('bow',-1.5,9),night,party,eye,stairs,bow('bow2',42.9,44.6)]};
