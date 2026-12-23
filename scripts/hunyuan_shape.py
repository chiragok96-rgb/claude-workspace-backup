import sys,time,shutil,os
from gradio_client import Client,handle_file
img,name=sys.argv[1:3];c=Client("https://tencent-hunyuan3d-2-1.hf.space",verbose=False,download_files="dl")
for api in ("/generation_all","/shape_generation"):
    t=time.time()
    try:
        r=c.predict(image=handle_file(img),steps=30,octree_resolution=256,randomize_seed=False,api_name=api)
        print(api,"ok",int(time.time()-t),"s")
        for k,x in enumerate(r):
            p=x.get("value") if isinstance(x,dict) else x
            if isinstance(p,str) and os.path.isfile(p): shutil.copy(p,f"{name}_{k}{os.path.splitext(p)[1]}");print(p,os.path.getsize(p))
        break
    except Exception as e: print(api,"FAIL",int(time.time()-t),"s",str(e)[:400])
