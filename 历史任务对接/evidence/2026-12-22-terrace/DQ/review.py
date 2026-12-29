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
ordinary('Ref','L_Bay',38)
ordinary('Only','L_FaultTest',5)
ordinary('Test','L_Highlands',5)
ordinary('Delivered','L_Highlands',38)
study={}
for f,l in [('InspectDP','L_Bay'),('InspectOnly','L_FaultTest'),('InspectCurrent','L_Highlands')]:
 engine(f,l,18);r=table(f,'Study.csv');assert len(r)==18
 for row in r:
  name=row['view'];mode=row['mode'];at(name,row);png(f,name+'_'+mode)
  assert not (mode=='Wireframe'and row['wireframe']!='1')
  if mode in ('BaseColor','WorldNormal'):assert row['buffer']==mode and row['buffer_active']=='1'
  if mode=='NoShadow':assert all(row[k]=='0'for k in ['dynamic_shadows','contact_shadows','distance_shadows','capsule_shadows'])
  if mode=='Unlit':assert row['lighting']=='0'
  info=[row[x]for x in ('view_index','buffer','lighting','wireframe','dynamic_shadows','contact_shadows','distance_shadows','capsule_shadows','buffer_active')]
  assert study.setdefault(mode,info)==info
assert len(study)==6
# Each of the six art checks has an actual DO counterpart, previously captured from the DO map during DP review.
refs=load('../DP/Regions.json')['prior']
locks=['DO_Pool','29_Meadow','03_ShoreRoad','01_Gate','FarmBack','MillWheel']
for k in locks:
 d='../DP/'+refs[k];row=next(r for r in table(d,'ViewsMeasured.csv')if r['view']==k)
 at(k,row);png(d,k)
 assert 'TC_WORLD map=L_Harbour' in (p/d/'Runtime.log').read_text(encoding='utf8',errors='replace')
 assert '/Game/MarinaDP/L_Bay'in load('../DP/Audit.json')['levels']
bench=load('../DP/Audit.json')['levels']
assert bench['/Game/CypressDO/L_Harbour']['lighting']==bench['/Game/MarinaDP/L_Bay']['lighting']
data={'quality':quality,'fps':meta,'poses':poses,'hashes':hashes,'modes':study}
(p/'Proof.json').write_text(json.dumps(data,indent=2))
print('DQ_VALID',len(hashes),len(poses),len(study),meta)

