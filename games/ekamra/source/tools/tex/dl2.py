import sys,os,urllib.request,concurrent.futures as cf,json
B='https://huggingface.co/datasets/hanshuo123i/polyhaven-textures-1k/resolve/main/'
def g(n):
    out=[]
    for k,e in(('disp','png'),('ao','jpg'),('rough','jpg')):
        p=f'src/{n}_{k}.{e}'
        if os.path.exists(p) and os.path.getsize(p)>1000: continue
        for t in range(3):
            try: d=urllib.request.urlopen(B+f'{n}/{n}_{k}_1k.{e}',timeout=60).read(); open(p,'wb').write(d); break
            except Exception as er: err=er
        else: out.append((n,k,str(err)))
    return out
with cf.ThreadPoolExecutor(16) as ex:
    for r in ex.map(g,sys.argv[1].split()): r and print(r)
