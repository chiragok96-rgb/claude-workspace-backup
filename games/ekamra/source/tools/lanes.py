import json,math,sys
W=json.load(open('/home/user/claude-workspace-backup/games/ekamra/web/data/world.json')); N=W['nodes']; cl=['primary','trunk','secondary','tertiary','unclassified','residential','living_street','service','unknown','pedestrian','footway']
def near(x,z,c=None,k=4):
    o=[]
    for e in W['edges']:
        a,b=N[e[0]],N[e[1]]; mx,mz=(a[0]+b[0])/2,(a[1]+b[1])/2; L=math.dist(a,b)
        if L>18 and (c is None or e[3] in c): o.append((math.hypot(mx-x,mz-z),round(mx,1),round(mz,1),round(math.degrees(math.atan2(-(b[0]-a[0]),-(b[1]-a[1])))),e[2],W['names'][e[5]] if e[5]>=0 else '-',cl[min(e[3],10)]))
    return sorted(o)[:k]
for n,x,z,c in (('rath',-120,1100,None),('lane',-60,1000,[5,6]),('lane2',60,900,[5]),('janpath',60,-1300,[0]),('raj',85,-1420,[0]),('unit',300,-800,None),('oldlane',-300,1000,[5])): print(n,near(x,z,c,3))
