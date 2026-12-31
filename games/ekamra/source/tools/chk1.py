import pickle,math,numpy as np
GEO='/tmp/ekamra/geo'
S1=pickle.load(open(f'{GEO}/stage1.pkl','rb')); E,NP,names,BR,rails=[S1[k] for k in('E','NP','names','BR','rails')]
for b in BR:
    if 'Raj' in (b['n'] or ''): c=b['g'].coords; print(b['n'],b['w'],'L',round(b['g'].length),[tuple(round(q) for q in p[:2]) for p in c])
adj={}
for i,e in enumerate(E): adj.setdefault(e['a'],[]).append(i); adj.setdefault(e['b'],[]).append(i)
import itertools
for n,(x,z) in enumerate(NP):
    if 200<x<560 and -1310<z<-1040 and n in adj:
        for i in adj[n]:
            e=E[i]
            if e['a']==n and e['c'] in('primary','secondary','tertiary','trunk'): print(i,e['c'],names[e['n']] if e['n']>=0 else '-', 'ow',e['ow'],'br',e['br'],'w',round(e['w'],1),'L',round(e['g'].length),[round(q) for q in e['g'].coords[0][:2]],'->',[round(q) for q in e['g'].coords[-1][:2]],'nodes',e['a'],e['b'])
for r in rails:
    cs=[(round(a),round(b)) for a,b in r.coords if 200<a<560 and -1350<b<-1000]
    if cs: print('rail',cs[:1],cs[-1:],len(cs))
