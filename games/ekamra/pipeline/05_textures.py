"""Ground (1K) and wall (512) texture arrays from CC0 Poly Haven scans. usage: 05_textures.py SRC OUT [preview]"""
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from texlib import *
SRC,OUT=sys.argv[1:3]
def L(n,size,mean,sat=1.,con=1.,flat=0.,rot=0,crop=None,mix=None,inv=False,hs=1.):
    a=load(f'{SRC}/{n}_diff.jpg',size); h=load(f'{SRC}/{n}_disp.png',size,'H')
    try: ao=load(f'{SRC}/{n}_ao.jpg',size,'L')
    except Exception: ao=None
    o=grade(a,mean,sat,con,ao,flat); h=1-h if inv else h
    if rot: o,h=np.rot90(o,rot).copy(),np.rot90(h,rot).copy()
    return o.astype('f4'),np.clip(.5+(h-h.mean())*hs,0,1).astype('f4')
G=[L('asphalt_04',1024,(.115,.112,.108),.5,1.15),L('asphalt_02',1024,(.082,.081,.08),.3,1.),L('brushed_concrete',1024,(.30,.285,.255),.5,1.25),L('brown_mud_dry',1024,(.305,.205,.135),.75,.9),
   L('brown_mud_leaves_01',1024,(.20,.165,.095),1.,1.),L('grass_ground',1024,(.125,.142,.052),1.1,1.2),L('red_sandstone_pavement',1024,(.235,.205,.17),.6,1.1),L('concrete_pavers',1024,(.27,.245,.215),.6,1.),
   L('pavement_03',1024,(.30,.245,.20),.9,1.),L('red_laterite_soil_stones',1024,(.30,.135,.075),.8,1.1)]
W=[('plaster','painted_plaster_wall',(.72,.72,.72),.25,1.25,.3),('plaster_dirty','plastered_wall_03',(.60,.59,.57),.35,1.0,.2),('plaster_algae','plaster_grey_04',(.52,.525,.50),.5,1.35,0),('peeling','peeling_painted_wall',(.62,.61,.60),.25,1.1,.2),
   ('mould','concrete_wall_003',(.60,.585,.55),.45,1.,0),('concrete_drip','concrete_wall_006',(.22,.205,.185),.5,1.,0),('cement','rough_plaster_brick_04',(.33,.315,.29),.45,1.,0),('brick','red_brick',(.36,.155,.085),.9,1.,0),
   ('laterite','seaworn_sandstone_brick',(.30,.135,.075),1.,1.35,0),('mud','clay_plaster',(.36,.255,.165),.9,1.6,0),('tile_roof','clay_roof_tiles',(.24,.105,.055),.95,.95,0),('thatch','thatch_roof_angled',(.235,.195,.14),.5,1.,0),
   ('tin_rust','rusty_corrugated_iron',(.25,.125,.075),.9,1.,0),('tin','corrugated_iron_02',(.42,.42,.41),.3,1.1,0),('roof','concrete_floor_damaged_01',(.26,.245,.215),.6,.85,0),('wood','old_planks_02',(.34,.31,.28),.5,1.15,0),
   ('shutter','painted_metal_shutter',(.55,.55,.55),.3,1.,0),('gate','rusty_painted_metal',(.42,.40,.38),.8,.8,0),('sandstone','old_sandstone_02',(.30,.215,.135),.7,1.1,0),('darkstone','large_sandstone_blocks',(.115,.11,.10),.55,.95,0),
   ('tiles','square_tiles',(.42,.41,.40),.4,1.,0),('bark','bark_brown_02',(.17,.13,.095),.6,1.,0),('palmbark','palm_tree_bark',(.34,.29,.235),.5,1.,0),('smoothbark','japanese_camphor_bark',(.30,.25,.195),.5,1.1,0),
   ('stone_plain','sandstone_cracks',(.27,.225,.18),.5,1.1,0),('greenmetal','green_metal_rust',(.30,.30,.30),.3,1.,0),('stain','dirty_concrete',(.45,.44,.42),.4,1.,0),('brickpatch','red_brick_plaster_patch_02',(.34,.23,.165),.7,1.,0)]
WL=[L(n,512,m,s,c,f) for _,n,m,s,c,f in W]
if len(sys.argv)>3:
    c=10; s=190; rows=(len(G)+len(WL)+c-1)//c; M=Image.new('RGB',(c*s,rows*s))
    for i,(o,h) in enumerate(G+WL): M.paste(Image.fromarray((srgb(o)*255).astype('u1')).resize((s,s),Image.LANCZOS),(i%c*s,i//c*s))
    M.save(sys.argv[3]); 
else:
    print('ground',pack(G,f'{OUT}/ground.bin',alpha=False)>>10,'walls',pack(WL,f'{OUT}/walls.bin',alpha=False)>>10,'KB raw')
