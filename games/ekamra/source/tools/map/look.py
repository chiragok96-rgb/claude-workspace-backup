import geopandas as gpd, pandas as pd, pyarrow.parquet as pq, shapely, json
from shapely import wkb
def load(t):
    d=pq.read_table(t+'.parquet').to_pandas(); d['geometry']=[wkb.loads(bytes(g)) for g in d.geometry]; return gpd.GeoDataFrame(d,crs=4326)
nm=lambda n: (n or {}).get('primary') if isinstance(n,dict) else None
p=load('place'); p['name']=p.names.map(nm)
q=p[p.name.fillna('').str.contains('lingaraj|rajmahal|raj mahal|kalpana|bindu|mausi|ananta|mukteswar|rajarani|parsuram|vaital|baital|kedar|state museum|ravi talkies|badu|rameswar|haat|market building|ram mandir|capital hosp',case=False)]
for _,r in q.iterrows(): print(round(r.geometry.y,5),round(r.geometry.x,5),r['name'][:60],'|',(r.categories or {}).get('primary') if isinstance(r.get('categories'),dict) else '')
