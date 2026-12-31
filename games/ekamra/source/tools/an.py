import pickle,sys
P=pickle.load(open('/tmp/ekamra/geo/places.pkl','rb')); print(type(P),len(P)); 
n=0
for p in (P if isinstance(P,list) else P.items()):
    s=str(p)
    if any(k in s for k in('nanta','asudev','asudeb')): print(s[:300])
