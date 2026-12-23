# keeps the shared helpers and the end-card painter from video 1, replaces the shots
s=open('../the-name/panels.js').read();h=s[:s.index('export const PANELS')].split('\n',1)[1]
i=s.index(' over:g=>');over=s[i:s.index('\n build:',i)]
h=h.replace("import * as K from './kit.js';","import * as K from './kit.js';import * as W0 from './world.js';",1);assert 'W0' in h
open('panels.js','w').write('// 36 storyboard shots for "Ten years, one missing paper". t=[in,out] seconds in the voiceover; vo=the spoken phrase.\n'+h+open('shots.src.js').read().replace(' @OVER@',over))
