import pickle
GEO='/tmp/ekamra/geo'
S1=pickle.load(open(f'{GEO}/stage1.pkl','rb')); E,NP,names=[S1[k] for k in('E','NP','names')]
for i,e in enumerate(E):
    for n in (2398,2406,2631,2652,2387,2593):
        if n in(e['a'],e['b']): print(n,i,e['c'],names[e['n']] if e['n']>=0 else '-','ow',e['ow'],'br',e['br'],'L',round(e['g'].length),[round(q) for q in e['g'].coords[0][:2]],'->',[round(q) for q in e['g'].coords[-1][:2]],e['a'],e['b'])
S=pickle.load(open(f'{GEO}/stage2.pkl','rb')); print([ (t['n'],round(t['x']),round(t['z']),t['t']) for t in S['TP'] if S['waterU'].distance(__import__('shapely').Point(t['x'],t['z']))<=2])
b=S['bindu']; print('islands',[(round(__import__('shapely').Polygon(r).area),[round(q) for q in __import__('shapely').Polygon(r).centroid.coords[0]],[round(q) for q in r.bounds]) for r in b['g'].interiors], [round(q) for q in b['g'].bounds])
