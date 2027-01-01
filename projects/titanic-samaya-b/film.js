// Tu Dhire Dhire Chal Re Samaya, second version: his drawing and the clock. One flight, no cuts. dur = 1205 frames
import {studio} from './dolls.js';import {FX} from './base.js';import {aerial,page,paintT,tear,J1,J2,J3,J4,END} from './s1.js';import {rain,ring,lights,beach,J5,J6,J7,J8} from './s2.js';import {tree,ink,iron,clock,dial,J9,J10,J11,J12,J13} from './s3.js';
export default{dur:40.1667,fonts:[],after:studio,fx:FX,order:['air','page','hull','tear','rain','ring','ship','beach','tree','ink','iron','clock','dial','air2'],
 trans:[{...J1,host:0},{...J2,fx:'brush'},{...J3,host:0},{...J4,host:0},{...J5,fx:'ripple',at:()=>[.5,.36,0,0]},{...J6,fx:'tilt'},{...J7,host:0},{...J8,fx:'wave'},{...J9,fx:'ink'},{...J10,fx:'deep'},{...J11,host:0},{...J12,host:0},{...J13,fx:'mix'}],
 takes:[aerial('air',-.2,2.3),page,paintT,tear,rain,ring,lights,beach,tree,ink,iron,clock,dial,aerial('air2',39.7,40.3,t=>t-END)]};
