import json,urllib.request,urllib.parse,concurrent.futures as cf,re
from pyproj import Transformer
B='https://storage.googleapis.com/'
def ls(p):
    out=[];t=''
    while True:
        j=json.load(urllib.request.urlopen(B+'storage/v1/b/open-buildings-temporal-data/o?maxResults=1000&prefix='+p+'&fields=items(name,size),nextPageToken'+('&pageToken='+t if t else ''),timeout=60)); out+=[(i['name'],int(i['size'])) for i in j.get('items',[])]; t=j.get('nextPageToken')
        if not t: return out
m=[n for n,s in ls('v1/manifests/') if '32645' in n]; print(len(m),m[-3:])
x,y=Transformer.from_crs(4326,32645,always_xy=True).transform(85.836,20.249); print(x,y)
def chk(n):
    j=json.load(urllib.request.urlopen(B+'open-buildings-temporal-data/'+n,timeout=120)); hits=[]
    def walk(o):
        if isinstance(o,dict):
            if 'uris' in o and ('affineTransform' in o or 'pixelGrid' in str(o)[:0]): pass
            for v in o.values(): walk(v)
        elif isinstance(o,list):
            for v in o: walk(v)
    return n,j
n,j=chk([k for k in m if '2023' in k][0]); s=json.dumps(j); print(s[:1500]); json.dump(j,open('man.json','w')); print(len(s))
