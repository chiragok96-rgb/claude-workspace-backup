import json,numpy as np,math
W='/home/user/claude-workspace-backup/games/ekamra/web/data/world'
j=json.load(open(W+'.json')); print(j.keys()); print({k:(v if len(str(v))<300 else '...') for k,v in j.items() if k in('b','types','idx','ling')})
