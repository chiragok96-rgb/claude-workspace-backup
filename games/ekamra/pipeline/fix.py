"""Corrections checked by eye against satellite pictures (x east, z south, metres). Used by stages 1-4."""
import os,pickle,math,numpy as np
from shapely.geometry import Point,LineString,Polygon
from shapely.ops import unary_union
SC=os.environ.get('EKSAT','/tmp/ekamra')
RX0,RZ0,NX,NZ=-1100,-2020,2200,3960
# ---- roads: (line, reach, width, class)
WID=[([(61,858),(55,926),(40,992),(18,1057),(-6,1099),(-33,1173),(-38,1252)],3,10.2,'tertiary'),
 ([(-330,987),(-255,1034),(-206,1072),(-151,1116)],3,9.6,'tertiary'),([(-324,1100),(-340,1160),(-355,1205)],4,7.8,None),([(-368,1073),(-330,1090),(-324,1100)],5,6.5,None),
 ([(-414,1183),(-355,1205),(-254,1245),(-183,1272)],4,8.6,'unclassified'),([(-62,1246),(-38,1252),(16,1266),(70,1280)],3,8.6,'tertiary'),
 ([(-133,1051),(-64,1074),(-6,1099)],4,6.6,None),([(-137,1076),(-146,1096),(-151,1116)],3,6,None),([(-56,1247),(-88,1314)],3,4.6,None),([(-238,818),(-246,883)],3,3.2,None)]
WALK=[([(-151,1116),(-145,1164),(-144,1213)],3),([(-144,1213),(-64,1244)],3),([(-144,1213),(-183,1272)],3)]      # people only
MOVE=[((-106,1294),[(-160,1277),(-138,1282.5),(-118,1284.5),(-101,1281),(-86,1271),(-74,1259)],8.4)]              # the curved road with the parked cars
CUT=[]
END=[((-225.0,1100.4),(-221.3,1095.0))]                     # lane that ran into the north wall of Lingaraj: ends before it
TANK=[((481.3,696.6),(6.0,0.0))]                                # tanks moved off a temple wall: (middle, shift). Mukteswar: its railing stood in the water
ADD=[([(61,858),(68,822),(74,775),(84,735),(94,700),(100,660),(99,640),(94,600)],7,'unclassified')]                # broad earth road east of Bindu Sagara
ALL=lambda l:LineString(l)
def roads(E,NP):
    mid=lambda e,t:e['g'].interpolate(t,normalized=True); n=0
    for ln,r,w,c in WID:
        L=ALL(ln)
        for e in E:
            if e['c'] in('footway','path','steps') or e['br']: continue
            if all(L.distance(mid(e,t))<r for t in(.15,.5,.85)): e['w']=w; e['c']=c or e['c']; n+=1
    for ln,r in WALK:
        L=ALL(ln)
        for e in E:
            if all(L.distance(mid(e,t))<r for t in(.15,.5,.85)): e['c']='footway'; e['w']=5.2; n+=1
    for p,ln,w in MOVE:
        e=min((e for e in E if e['c'] not in('footway','path','steps')),key=lambda e:e['g'].distance(Point(p))+abs(mid(e,.5).x-p[0])*.02); a,b=NP[e['a']],NP[e['b']]
        if math.dist(a,ln[0])>math.dist(b,ln[0]): ln=ln[::-1]
        e['g']=LineString([a,*ln,b]); e['w']=w; n+=1
    for p,q in END:
        k=min(range(len(NP)),key=lambda i:math.dist(NP[i],p)); assert math.dist(NP[k],p)<2,'END point not found'; NP[k]=q; n+=1
        for e in E:
            if k in(e['a'],e['b']): l=list(e['g'].coords); l[0 if e['a']==k else -1]=q; e['g']=LineString(l)
    for ln,w,c in ADD:
        def nid(p):
            k=min(range(len(NP)),key=lambda i:math.dist(NP[i],p))
            if math.dist(NP[k],p)<5: return k
            NP.append(tuple(p)); return len(NP)-1
        a,b=nid(ln[0]),nid(ln[-1]); E.append(dict(a=a,b=b,g=LineString([NP[a],*ln[1:-1],NP[b]]),w=w,c=c,ow=0,br=False,n=-1,cov=False,earth=1)); n+=1
    # widths measured on the picture
    f=f'{SC}/sat/road_w.pkl'
    if os.path.exists(f):
        rd=pickle.load(open(f,'rb')); done=0; hand=unary_union([ALL(l).buffer(5) for l,*_ in WID]+[ALL(l).buffer(5) for l,_ in WALK]+[ALL(m[1]).buffer(5) for m in MOVE])
        for e in E:
            if e['c'] in('footway','path','steps') or e['br'] or e['g'].length<14 or hand.contains(mid(e,.5)): continue
            W=[]
            for t in np.linspace(.12,.88,max(4,int(e['g'].length/7))):
                p=mid(e,t); q=e['g'].interpolate(min(e['g'].length,e['g'].project(p)+.6)); dx,dz=q.x-p.x,q.y-p.y; l=math.hypot(dx,dz) or 1; s=np.arange(-9,9.1,.5); X=((p.x-dz/l*s-RX0)*2).astype(int); Z=((p.y+dx/l*s-RZ0)*2).astype(int)
                if X.min()<0 or Z.min()<0 or X.max()>=NX*2 or Z.max()>=NZ*2: continue
                v=rd[Z,X]; c=len(s)//2
                k=next((k for k in range(5) for k in(c-k,c+k) if v[k]),None)
                if k is None: W.append(0); continue
                a=b=k
                while a>0 and v[a-1]: a-=1
                while b<len(v)-1 and v[b+1]: b+=1
                W.append((b-a+1)*.5)
            W=np.array(W); ok=W>1.5
            if len(W)<3 or ok.mean()<.55: continue
            m=float(np.median(W[ok])); big=e['c'] in('primary','trunk','secondary','tertiary'); lo,hi=(6,12) if big else (3,8.5); m=min(hi,max(lo,m))
            if not big and m>e['w']+.6: e['w']=round(min(m,e['w']+3.2),2); done+=1
            elif e['c']=='tertiary' and not e['ow'] and m>e['w']+1: e['w']=round(min(m,10.5),2); done+=1
        print('widths from the picture',done)
    print('roads corrected',n); return E,NP
# ---- open ground: (kind, outline)   lot = tarmac, pave = stone paving, lawn
LOT=[[(-42,1086),(-14,1096),(-20,1126),(-40,1122),(-50,1118),(-47,1108)],[(-146,1120),(-138,1120),(-134,1140),(-135,1182),(-144.5,1186)]]
WALLS=[([(-55.5,924.5),(-55,931),(-50,932.5),(-14,947),(0,920.5),(-38,899.5),(-55,914.5),(-55.5,917.5)],2.7)]   # laterite walls: (line, height). Ananta Basudeva's yard, its gate open to the lake
PAVE=[[(-54,915),(-38,901),(-1.6,921),(-14.6,945),(-50,931),(-54.5,929)],   # Ananta Basudeva's stone yard
 [(-167,1152),(-152,1147),(-150,1165),(-151,1211),(-186,1208),(-181,1192)],   # court before the lion gate
 [(-133,1056),(-100,1066),(-72,1078),(-76,1090),(-85,1122),(-117,1113),(-120,1120),(-128,1145),(-134,1150),(-138,1118),(-141,1100),(-133,1078)],
 [(-132,1181),(-114,1181),(-60,1188),(-42,1192),(-58,1232),(-62,1243),(-72,1255),(-114,1277),(-168,1272),(-174,1266),(-143,1214),(-138,1211)]]
LAWN=[[(-115,1184),(-106,1194),(-100,1206),(-114,1215),(-128,1203),(-123,1191)],[(-92,1188),(-72,1184),(-55,1195),(-68,1205),(-66,1225),(-75,1234),(-89,1223),(-92,1206)],
 [(-139,1223),(-112,1229),(-109,1246),(-120,1245),(-139,1237)],[(-101.5,1246),(-81.5,1247),(-86,1257),(-106,1265),(-109,1261.5)],[(-161.5,1246),(-149,1248),(-138.5,1261),(-117,1263),(-118.5,1276),(-135,1277),(-167,1270),(-167,1258)],
 [(-52,1121),(-39,1124),(-41,1136),(-50,1133)]]
STRIP=[([(-148.5,1136),(-147,1164),(-148.5,1199)],5),([(-146,1211),(-164,1242),(-180,1267)],6),([(-142,1214),(-104,1229),(-66,1243)],6)]   # pink stone walkways
POND=[[(-9,1148),(-3,1148),(-11,1172),(-17,1180),(-27,1180),(-21.5,1160),(-15,1157)]]
# ---- buildings
CLEAR=[[(426,722),(472,722),(472,784),(426,784)],[(-214,922),(-126,984),(-120,1010),(-142,1046),(-182,1046),(-236,1046),(-222,1012),(-218,970),(-238,940)],[(-256,772),(-236,772),(-233,812),(-243,868),(-239,905),(-216,932),(-236,934),(-261,902),(-256,832)],
 [(-140,1050),(-16,1090),(-22,1130),(-34,1175),(-38,1246),(-62,1240),(-120,1290),(-182,1268),(-152,1214),(-152,1120)],     # tent square, tank, park
 [(-215,935),(-138,945),(-125,1000),(-150,1040),(-205,1012)],[(-34,1100),(-6,1106),(-4,1146),(-28,1182),(-33,1172)],[(44,900),(112,930),(112,950),(82,1000),(66,1024),(50,1020),(44,990)]]
BLD=[([(-100,1291),(-84,1284),(-73,1287),(-77,1301),(-94,1299),(-108,1306)],4.6,8,'orange'),([(-324,1136),(-324,1100),(-380,1086),(-380,1138)],4.4,8,'hospital')]
TENT=[[(-106.5,1080.5),(-79,1089),(-87,1119),(-115.4,1110.5)]]
UMB=[(-132.7,1105.0),(-130.7,1107.1),(-134.1,1109.2),(-132.2,1111.4),(-135.6,1113.5),(-133.6,1115.6),(-137.0,1117.8),(-135.0,1119.9),(-138.4,1122.0),(-136.5,1124.1),(-139.9,1126.2),(-137.9,1128.4),(-141.3,1130.5),(-139.3,1132.6),(-142.8,1134.8),(-140.8,1136.9),(-144.2,1139.0),(-160,1118),(-157,1122.5),(-153.5,1126),(-172,1089),(-168.5,1092),(-162,1098),(-158,1100),(-65,1237),(-68,1239),(-72,1249),(-175,1262),(-173,1268),(-172,1258),(-45,1230),(-8,1116),(-186,1081)]   # the double row of flower and lamp sellers before the lion gate
CARS=[((-117,1289),(-73,1267),2.75,1),((-46,1121),(-41,1104),2.6,1),((-37,1119),(-31,1093),2.6,1),((-27,1121),(-20,1097),2.6,1),((-134,1084),(-139,1098),3.2,1),((-346,1214),(-287,1236),6.5,0),((-257,1250),(-232,1259),5.2,1),((-196,1073),(-181,1086),3,1),((-31,1143),(-36,1172),5.6,0),((-43,1190),(-44,1215),5.4,0),((-140,1155),(-140,1178),1.0,2),((-139,1186),(-137,1205),1.0,2)]
BUS=[((66,934),(100,944),5.2),((62,962),(96,974),3.6),((52,1000),(74,1008),3.6)]
U=lambda L:unary_union([Polygon(p).buffer(0) for p in L])
def cover():
    "land cover read from the picture: dict of 1 m float grids, or None"
    f=f'{SC}/sat/cover.npz'; return dict(np.load(f)) if os.path.exists(f) else None
# ---- the Bindu Sagara and Kedar Gauri surroundings, placed by eye from a satellite picture of 13 January 2026 and visitors' photographs of 2024 to 2026
GROVE=[([(-255,772),(-237,772),(-234,812),(-244,868),(-240,905),(-214,934),(-236,936),(-262,902),(-257,832)],6.5,'mmmpmb'),   # west bank: (outline, spacing, kinds) m mango/neem, p palm, b banyan, s small
 ([(-216,690),(-197,652),(-184,650),(-192,684),(-207,716),(-228,716)],6.5,'mmpm'),([(-190,618),(-168,628),(-180,646),(-200,642)],7,'mms'),
 ([(-104,532),(-62,512),(-10,520),(38,546),(38,564),(10,580),(-2,584),(-30,564),(-58,541),(-76,537)],6.5,'mmmmpb'),
 ([(-212,924),(-190,940),(-160,960),(-131,980),(-137,992),(-166,976),(-196,956),(-215,938)],6.5,'mmsm'),([(-160,1000),(-137,990),(-124,1008),(-142,1044),(-180,1046),(-172,1020)],6.5,'mmbm'),([(-236,974),(-216,974),(-219,1014),(-233,1018)],6.5,'mm'),
 ([(5,868),(20,866),(30,884),(28,897),(6,893),(-5,880)],7,'mm'),([(10,846),(24,838),(46,846),(44,858),(26,862)],7,'mms'),([(-52,884),(-36,880),(-30,892),(-44,900)],6,'ms'),
 ([(50,640),(60,640),(52,700),(43,738),(33,775),(20,806),(12,806),(26,774),(38,735),(46,700)],8.5,'smsp'),
 ([(382,736),(428,744),(430,776),(396,778)],6.5,'mmmpb'),([(452,722),(480,726),(478,782),(462,784),(456,752)],6.5,'mmpm'),([(432,774),(470,776),(446,792),(398,788)],6.5,'mmp'),([(368,682),(394,690),(416,692),(410,714),(386,712)],7,'mm'),([(398,650),(440,652),(488,664),(440,667),(404,664)],6.5,'mpm'),([(444,700),(458,700),(458,716),(444,716)],9,'b'),
 ([(-292,1020),(-268,1018),(-262,1035),(-276,1050),(-296,1045)],6.5,'mm'),([(-262,1070),(-242,1073),(-248,1090),(-266,1088)],6.5,'mp'),([(-216,1086),(-192,1080),(-176,1100),(-192,1118),(-210,1116)],7,'bmm'),([(-82,1106),(-56,1090),(-50,1128),(-74,1130)],7,'mm')]
EARTH=[[(-212,934),(-196,936),(-180,948),(-150,966),(-138,988),(-158,1006),(-168,1012),(-190,1010),(-193,1030),(-236,1044),(-222,1012),(-212,975)],[(-2,934),(18,938),(24,960),(6,976),(-6,1000),(-16,1040),(-34,1036),(-22,990),(-16,958)]]   # red earth, cleared ground
SHRINE=[('',-154.6,1127.6,'corner',4.2,1.8,None),('Gouri Temple',450,762,'gouri',8.4,5,None),('',-180,939,'lime',5.6,2.4,None),('',-140,973,'yellow',3.4,1.2,None)]     # small shrines the map data does not have: name, x, z, kind, height, radius, facing
def grove(ok,seed=5):
    "trees for GROVE: list of (x, z, height, kind)"
    import random; r=random.Random(seed); out=[]
    for P,d,k in GROVE:
        g=Polygon(P).buffer(0); x0,z0,x1,z1=g.bounds
        for _ in range(int(g.area*1.2)):
            x,z=r.uniform(x0,x1),r.uniform(z0,z1); q=r.choice(k)
            if g.contains(Point(x,z)) and all(math.hypot(x-t[0],z-t[1])>d for t in out) and ok(x,z): out.append((round(x,1),round(z,1),*{'m':(r.uniform(7.5,12),1),'p':(r.uniform(11,17),0),'b':(r.uniform(12,15),2),'s':(r.uniform(3.6,5),4)}[q]))
    return out
# ---- inside the Lingaraj compound: small shrines (x, z, base m2), trees (x, z, height, kind), gardens left as earth and grass
SHR=[(-279,1120,30),(-274,1128,14),(-240,1116,26),(-221,1130,18),(-210,1135,16),(-244,1134,12),(-320,1181,16),(-305,1196,18),(-292,1191,12),(-286,1191,10),(-300,1184,8),(-282,1181,12),(-250,1204,22),(-306,1203,8),(-251,1222,16),(-306,1121,20),(-314,1146,16),(-294,1126,10),(-189,1195,22),(-194,1146,18),(-229,1190,20),(-212,1146,24),(-262,1118,20),(-238,1144,12),(-201,1176,10),(-330,1197,8),(-206,1163,14),(-196,1200,10),(-266,1196,9),(-243,1209,12)]
CTREE=[(-282,1088,11,1),(-287,1097,10,1),(-289,1107,9,1),(-276,1094,9,3),(-249,1106,5,4),(-313,1131,9,1),(-309,1137,8,1),(-270,1183,12,2),(-264,1179,10,1),(-268,1207,11,1),(-262,1214,10,1),(-274,1214,9,1),(-225,1213,9,1),(-219,1221,10,1),(-205,1206,11,1),(-198,1213,12,2),(-192,1206,10,1),(-206,1222,9,1),(-196,1226,10,1),(-213,1233,9,3),(-203,1238,8,1),(-190,1217,9,1),(-195,1188,6,4),(-312,1120,7,0),(-327,1143,10,0),(-196,1118,9,1),(-204,1123,8,1),(-278,1226,8,1)]
GARD=[[(-304,1086),(-292,1084),(-282,1118),(-300,1122),(-312,1118)],[(-268,1094),(-236,1106),(-240,1122),(-268,1112)],[(-318,1144),(-301,1160),(-307,1180),(-326,1170),(-340,1196),(-345,1193),(-334,1160)],[(-283,1196),(-262,1190),(-256,1232),(-284,1222)],[(-230,1206),(-186,1200),(-178,1215),(-196,1252),(-226,1240)],[(-206,1112),(-172,1126),(-176,1134),(-210,1126)]]
HALL=[(-240,1224,24,21,4.6),(-221,1112,10,8,3.6)]          # flat stone halls: x, z, length, width, height
KEEPZ=[[(-114,1002),(-66,1002),(-76,1046),(-120,1038)]]     # dark old roofs the picture reader takes for ground
# temples as they stand on the satellite picture: name -> x, z, facing (angle of the hall from the tower, or None), clear radius; None = not there or drowned in a tank
TEMPLES={'Ananta':(-35.0,924.8,3.54,11.5),'Rajarani':(787.5,615.5,.25,None),'Mukteswar':(467.5,701.5,None,None),'Siddheswara':(441,674,None,None),'Kedar Gouri':(442.5,747.4,None,9),'Vaital':(-383,721,0,None),
 'Chitrakarini':(-272,1062,None,None),'Yameshwar':(-484,950,.35,None),'Brahma Temple, B':(122,410,None,None),'Rameshwar':(-4,-502,.3,None),'Sukasari':(-178.5,1000.5,None,None),'Bhabani':(-126,990,None,2.6),
 'Byamokesvara':(-136.5,1201.5,None,2.6),'Manibhadresvara':(63.5,908.5,None,2.6),'Nilkantheswar':(-240,716.5,None,None),'Duara Basini':(35,804,None,2.4),'Kotitirth':(207,846,None,None),
 'Patalesvara':None,'Akhadachandi':None,'Bramha Temple':None,'Ganga Jamuna':None,'Ramayani':None,'Mahakaleshwar':None,'Dolagovinda':None,'Tirthesvara':None,'Ladu Baba':None}
