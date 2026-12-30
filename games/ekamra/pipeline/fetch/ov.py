import sys,re,json,concurrent.futures as cf, urllib.request, time
import fsspec, pyarrow.parquet as pq, pyarrow as pa, pyarrow.compute as pc
REL='2026-12-16.0'
B='https://overturemaps-us-west-2.s3.amazonaws.com/'
W,S,E,N=85.812,20.224,85.858,20.278
def ls(prefix):
    out=[];tok=None
    while True:
        u=B+'?list-type=2&prefix='+prefix+(('&continuation-token='+urllib.request.quote(tok,safe='')) if tok else '')
        x=urllib.request.urlopen(u,timeout=60).read().decode()
        out+=[(k,int(s)) for k,s in re.findall(r'<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>',x)]
        m=re.search(r'<NextContinuationToken>([^<]+)<',x)
        if not m: break
        tok=m.group(1)
    return out
fs=fsspec.filesystem('https',client_kwargs={'trust_env':True},block_size=2**20*4)
def rgs(key):
    for a in range(4):
        try:
            f=fs.open(B+key); p=pq.ParquetFile(f); md=p.metadata
            cols={md.schema.column(i).path:i for i in range(md.num_columns)}
            hit=[]
            for g in range(md.num_row_groups):
                r=md.row_group(g)
                def st(c): 
                    s=r.column(cols[c]).statistics; return (s.min,s.max)
                x0=st('bbox.xmin')[0];x1=st('bbox.xmax')[1];y0=st('bbox.ymin')[0];y1=st('bbox.ymax')[1]
                if x1>=W and x0<=E and y1>=S and y0<=N: hit.append(g)
            if not hit: return None
            t=p.read_row_groups(hit)
            b=t['bbox'].combine_chunks()
            m=pc.and_(pc.and_(pc.greater_equal(b.field('xmax'),W),pc.less_equal(b.field('xmin'),E)),pc.and_(pc.greater_equal(b.field('ymax'),S),pc.less_equal(b.field('ymin'),N)))
            t=t.filter(m); return t if t.num_rows else None
        except Exception as ex:
            err=ex; time.sleep(2*(a+1))
    print('FAIL',key,repr(err)[:200]); return None
for theme,typ in [a.split('/') for a in sys.argv[1:]]:
    t0=time.time(); keys=[k for k,s in ls(f'release/{REL}/theme={theme}/type={typ}/') if k.endswith('.parquet') or 'part-' in k]
    ts=[]
    with cf.ThreadPoolExecutor(24) as ex:
        for t in ex.map(rgs,keys):
            if t is not None: ts.append(t)
    if ts:
        t=pa.concat_tables(ts,promote_options='default'); pq.write_table(t,f'{typ}.parquet'); print(typ,len(keys),'files ->',t.num_rows,'rows',round(time.time()-t0),'s',flush=True)
    else: print(typ,len(keys),'none',flush=True)
