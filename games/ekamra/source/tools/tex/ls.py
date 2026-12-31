import json,urllib.request,sys
def tree(repo,path='',rec=False):
    out=[];url=f'https://huggingface.co/api/datasets/{repo}/tree/main/{path}?recursive={"true" if rec else "false"}&limit=1000'
    while url:
        r=urllib.request.urlopen(url,timeout=40); out+=json.load(r); l=r.headers.get('Link'); url=l.split('<')[1].split('>')[0] if l and 'next' in l else None
    return out
for repo in ('hanshuo123i/polyhaven-textures-1k','felsager/polyhaven_1k','Azily/polyhaven_outdoor','leodriesch/open-hdri-1k'):
    try:
        t=tree(repo); print(repo,len(t),t[0]['path'],t[-1]['path']); open(repo.replace('/','_')+'.txt','w').write('\n'.join(x['path'] for x in t))
    except Exception as e: print(repo,'ERR',e)
