from pathlib import Path
import numpy as np,json,sys
from earthlapse import timelapse as t,cli
root=Path(__file__).resolve().parent/'rerun'
root.mkdir(exist_ok=True)
orig=t.median_composite
blend=t._blend
results=[]
def probe(pics,masks):
 c=orig(pics,masks);a=np.stack(pics);mask=(np.stack(masks)&(a.max(axis=1)>0)).all(axis=0)
 different=(a!=c.image).any(axis=1).all(axis=0)&mask
 results.append(dict(total=int(mask.sum()),different=int(different.sum())))
 if len(results)==4:
  np.savez_compressed(root/'sample.npz',a=a,mask=mask,mid=c.image)
 return c
def audit(chosen,jobs,picture):
 out=blend(chosen,jobs,picture)
 for row,(year,(passes,_)) in zip(results,out.items()):
  row.update(year=year,dates=[p.date for p in passes],scenes=[s.id for p in passes for s in p.scenes]);print(row)
 (root/'dates.json').write_text(json.dumps(results,indent=2),'utf8');return out
t.median_composite=probe;t._blend=audit
sys.argv=['earthlapse','timelapse','--center','30.34,115.04','--size','8km','--from','2018','--to','2026','--months','9-11','--max-passes','3','--out',str(root/'replay.gif'),'--seconds','1']
cli.main()

