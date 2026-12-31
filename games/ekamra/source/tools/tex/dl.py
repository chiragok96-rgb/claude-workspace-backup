import sys,os,urllib.request,concurrent.futures as cf
B='https://huggingface.co/datasets/hanshuo123i/polyhaven-textures-1k/resolve/main/'
def g(a):
    n,k=a; p=f'src/{n}_{k}.jpg'
    if os.path.exists(p) and os.path.getsize(p)>1000: return
    for t in range(4):
        try:
            d=urllib.request.urlopen(B+f'{n}/{n}_{k}_1k.jpg',timeout=60).read(); open(p,'wb').write(d); return
        except Exception as e: err=e
    print('FAIL',n,k,err)
if __name__=='__main__':
    os.makedirs('src',exist_ok=True); names=sys.argv[2].split(); ks=sys.argv[1].split(',')
    with cf.ThreadPoolExecutor(16) as ex: list(ex.map(g,[(n,k) for n in names for k in ks]))
