import json,urllib.request,urllib.parse,sys,os
UA={'User-Agent':'reference-viewer/1.0'}
def api(q):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(action='query',format='json',generator='search',gsrsearch='filetype:bitmap '+q,gsrnamespace=6,gsrlimit=4,prop='imageinfo',iiprop='url|size')); return json.loads(get(u))
import time,urllib.error
def get(u):
    for k in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read()
        except urllib.error.HTTPError as e:
            if e.code!=429: raise
            w=int(e.headers.get('Retry-After') or 8); print('wait',w,flush=True); time.sleep(min(w,40))
    raise SystemExit('still limited')
n=0
for q in sys.argv[2:]:
    for p in api(q).get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0]
        try: d=(b'' if i['size']>7e6 else get(i['url'])); time.sleep(1.2)
        except (urllib.error.URLError,OSError) as e: print('fail',p['title'],e); continue
        if not d: continue
        open(os.path.join(sys.argv[1],'%02d.jpg'%n),'wb').write(d); print(n,q,'|',p['title'][:90]); n+=1
