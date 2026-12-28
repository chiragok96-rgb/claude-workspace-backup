# CC0 scanned props, skies and ground from Poly Haven -> assets/ph/<id>/ , assets/tex, assets/hdr
import json,os,sys,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as P
H=os.path.dirname(os.path.abspath(__file__))+'/assets';hd={'User-Agent':'asset-fetch/1.0'}
def get(u,f):
    if os.path.exists(f):return
    os.makedirs(os.path.dirname(f),exist_ok=True)
    for i in range(3):
        try:
            d=U.urlopen(U.Request(u,headers=hd),timeout=90).read();open(f+'.p','wb').write(d);os.rename(f+'.p',f);return
        except Exception as e:er=e
    print('FAIL',u,er)
api=lambda i:json.load(U.urlopen(U.Request('https://api.polyhaven.com/files/'+i,headers=hd),timeout=60))
M=dict(large_iron_gate='2k',brass_pot_01='1k',brass_pot_02='1k',book_encyclopedia_set_01='1k',wooden_table_02='2k',island_tree_01='1k',island_tree_02='1k',island_tree_03='1k',tree_small_02='1k',jacaranda_tree='1k',grass_medium_01='1k',grass_medium_02='1k',grass_bermuda_01='1k',shrub_02='1k',shrub_03='1k',shrub_04='1k',namaqualand_boulder_02='1k',namaqualand_boulder_05='1k',rock_moss_set_01='1k',clipboard='1k',magnifying_glass_01='1k',round_spectacles='1k',painted_wooden_bench='1k',wooden_bookshelf_worn='1k',wicker_basket_01='1k',wooden_bowl_01='1k',WoodenChair_01='1k',vintage_oil_lamp='1k',brass_diya_lantern='1k',weed_plant_02='1k',dandelion_01='1k',periwinkle_plant='1k',stationery_supplies='1k',decorative_book_set_01='1k',modular_wooden_pier='1k',street_lamp_01='1k')
T=dict(red_laterite_soil_stones='2k',brown_mud_03='2k',aerial_grass_rock='2k',forrest_ground_01='2k',sparse_grass='2k',red_mud_stones='2k',dry_ground_01='2k',rocky_terrain_02='2k',plastered_wall_04='2k',beige_wall_001='1k',clay_roof_tiles_02='2k',dark_wood='2k',wood_table_001='2k',brown_leather='1k',fabric_pattern_07='1k',hessian_230='1k',red_dirt_mud_01='2k',cliff_side='2k')
HD=['qwantani_sunset_puresky','qwantani_late_afternoon_puresky','kloofendal_43d_clear_puresky','golden_bay','farm_field_puresky','syferfontein_1d_clear_puresky']
def model(i):
    try:f=api(i)['blend'];r=M[i] if M[i] in f else list(f)[0];b=f[r]['blend']
    except Exception as e:return print('no model',i,e)
    get(b['url'],f'{H}/ph/{i}/{i}.blend')
    for k,v in b.get('include',{}).items():get(v['url'],f'{H}/ph/{i}/{k}')
def tex(i):
    try:f=api(i)
    except Exception as e:return print('no tex',i,e)
    for k,n in(('Diffuse','diff'),('nor_gl','nor'),('Rough','rough'),('Displacement','disp')):
        if k in f and T[i] in f[k]:get(f[k][T[i]]['jpg']['url'],f'{H}/tex/{i}_{n}.jpg')
def hdr(i):
    try:get(api(i)['hdri']['2k']['hdr']['url'],f'{H}/hdr/{i}.hdr')
    except Exception as e:print('no hdr',i,e)
with P(12) as p:list(p.map(lambda a:a[0](a[1]),[(model,i) for i in M]+[(tex,i) for i in T]+[(hdr,i) for i in HD]))
