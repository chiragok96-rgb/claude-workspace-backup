# Downloads CC0 assets from Poly Haven (textures, models, HDRIs) into ./assets
import json,os,subprocess,concurrent.futures as cf
T={'wood_table_001':'2k','rosewood_veneer1':'2k','dark_wood':'2k','brown_leather':'1k','red_laterite_soil_stones':'2k','white_plaster_rough_01':'1k','grass_ground':'1k','farm_soil':'1k','red_oak_veneer':'2k','fine_grained_wood':'2k'}
M=['magnifying_glass_01','round_spectacles','vintage_oil_lamp','vintage_pocket_watch','brass_diya_lantern','brass_pot_01','island_tree_02','shrub_02','grass_medium_01','wooden_stool_01','chess_set','desk_lamp_arm_01']
H=['brown_photostudio_02','old_room','lythwood_room','kloofendal_43d_clear_puresky']
def get(u):
    return subprocess.run(['curl','-sfL',u],capture_output=True).stdout
def save(u,p):
    if os.path.exists(p) and os.path.getsize(p): return
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(get(u))
jobs=[]
for t,r in T.items():
    f=json.loads(get(f'https://api.polyhaven.com/files/{t}'))
    for k,n in (('Diffuse','d'),('nor_gl','n'),('Rough','r')):
        if k in f: jobs.append((f[k][r]['jpg']['url'],f'assets/tex/{t}_{n}.jpg'))
for m in M:
    f=json.loads(get(f'https://api.polyhaven.com/files/{m}'))['gltf']['1k']['gltf']
    jobs.append((f['url'],f'assets/mdl/{m}/m.gltf'))
    for k,v in f['include'].items(): jobs.append((v['url'],f'assets/mdl/{m}/{k}'))
for h in H:
    f=json.loads(get(f'https://api.polyhaven.com/files/{h}')); jobs.append((f['hdri']['1k']['hdr']['url'],f'assets/hdr/{h}.hdr'))
with cf.ThreadPoolExecutor(8) as x: list(x.map(lambda j:save(*j),jobs))
