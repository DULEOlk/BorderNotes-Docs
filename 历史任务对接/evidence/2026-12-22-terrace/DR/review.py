"""Paired engine screenshots. Original PNGs left untouched. Distinguish the old approved shots, the control and the candidate."""
import json,csv,hashlib,math,struct
from pathlib import Path
p=Path(__file__).resolve().parent
load=lambda k:json.loads((p/k).read_text(encoding="utf-8-sig"))
poses={};hashes={};quality={};meta={}
def png(root,k):
 f=p/root/(k+'.png');b=f.read_bytes()
 assert b[:8]==b'\x89PNG\r\n\x1a\n'and struct.unpack('>II',b[16:24])==(1600,900)
 hashes[root+'/'+k+'.png']=hashlib.sha256(b).hexdigest()
def at(k,v):
 fields='eye_x_cm eye_y_cm eye_z_cm pitch_deg yaw_deg roll_deg fov_deg ortho_width_cm'.split()
 a=[float(v[x])for x in fields];old=poses.setdefault(k,a)
 assert max(abs(x-y)for x,y in zip(old,a))<.003,(k,old,a)
def table(k,t):return list(csv.DictReader((p/k/t).read_text(encoding='utf-8-sig').splitlines()))
def engine(k,l,n):
 log=(p/k/'Runtime.log').read_text(encoding='utf8',errors='replace')
 assert f'TC_END status=PASS shots={n}/{n}'in log and f'TC_WORLD map={l} mode=TownPhotoMode pawn=none hud=none exposure=map' in log,k
 assert not any(b in log for b in ['Failed to compile Material','TC_POSE_MISMATCH','Fatal error:','Missing or incompatible module','LogMaterial: Warning:']),k
 assert 'LogRHI:             Name: NVIDIA GeForce RTX 4050 Laptop GPU' in log
 import re
 q=re.findall(r'Applying CVar settings from Section \[(\w+Quality@\d+)\] File \[Scalability\]',log)
 assert len(q)==11 and all(c.endswith('@3')for c in q)
 quality[k]=q
def ordinary(k,l,n):
 engine(k,l,n)
 f=table(k,'Frames.csv');views=table(k,'ViewsMeasured.csv')
 assert len(views)==n and len(f)==46*n
 for v in views:
  name=v['view']
  at(name,v);png(k,name)
  assert int(v['warm_frames'])==58 and int(v['samples'])==46
  t=[float(x['wall_ms'])for x in f if x['view']==name]
  assert len(t)==46 and abs(46000/sum(t)-float(v['fps']))<.002
 meta[k]={'fps':round(1000*len(f)/sum(float(i['wall_ms'])for i in f),2),'n':len(f)}
ordinary('Before','L_Highlands',23)
ordinary('Final','L_Reach',23)
assert len(poses)==23
assert (p/'Before/Views.csv').read_bytes()==(p/'Final/Views.csv').read_bytes()
a=load('Audit.json')
assert len(a['added'])==3 and not any(a[key]for key in a if key.startswith('added_'))
assert all(not any(v.values())for v in a['lane_delta'].values())
assert len(a['changes'])==7
proof={'quality':quality,'fps':meta,'poses':poses,'hashes':hashes}
(p/'Proof.json').write_text(json.dumps(proof,indent=2))
print('DR_VERIFIED',len(hashes),len(poses),meta,'bound',sum(len(x) for x in a['changes'].values()))
