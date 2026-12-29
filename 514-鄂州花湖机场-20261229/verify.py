from pathlib import Path
import numpy as np,rasterio,json
from datetime import date
r=Path(__file__).resolve().parent
rows=json.loads((r/'dates.json').read_text());assert len(rows)==9 and sum(len(row['dates']) for row in rows)==27
row=next(x for x in rows if x['year']==2021);assert (date(2021,12,29)-date.fromisoformat(max(row['dates']))).days==44
files=sorted((r/'tif').glob('*.tif'));assert len(files)==9
for f in files:
 with rasterio.open(f) as d:
  assert d.crs.to_epsg()==32650 and d.shape==(812,816) and d.dtypes==('uint8',)*3 and tuple(d.transform)[:6]==(10,0,307510,0,-10,3362150)
s=np.load(r/'sample.npz');a=s['a'][np.argsort(row['dates'])];mask=s['mask'];pixels=a[:,:,mask];mid=np.sort(pixels,axis=0)[1];assert np.array_equal(mid,s['mid'][:,mask]);same=np.zeros(mid.shape[1],bool)
for v in pixels:same|=np.all(v==mid,axis=0)
assert len(same)==662230 and (~same).sum()==401844
print('9 GeoTIFFs, 27 scenes, 44 days. RGB:',a[:,:,420,404],s['mid'][:,420,404]);print((~same).sum(),len(same),f'{(~same).mean():.1%}')
