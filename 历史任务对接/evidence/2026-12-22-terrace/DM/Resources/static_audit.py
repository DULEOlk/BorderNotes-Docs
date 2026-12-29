"""Read-only metadata audit for L_HighSun. Only report files next to this script are written."""
from pathlib import Path
from collections import Counter, defaultdict
from math import cos,sin,radians,tan,ceil,sqrt
import csv,json,re,statistics,hashlib
folder=Path(__file__).resolve().parent
base=folder.parents[1]
project=base.parents[3]
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def pack(n):
 assert n.startswith('/Game/')
 return project/'Content'/(n[6:].split('.')[0]+'.uasset')
def asset(n):return n.rsplit('/',1)[-1].split('.')[0]
def write(name,rows):
 with (folder/name).open('w',encoding='utf-8-sig',newline='')as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def csvrows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
def short(n):return round(n,3)
def bound(b):return [(v-z*.01,v+z*.01)for v,z in zip([t*.01 for t in b['center_cm']],b['extent_cm'])]
def lengths(b):return [v*.02 for v in b['extent_cm']]
meshes=read(folder/'DL_Meshes.json')
materials=read(folder/'DL_Materials.json')
bounds=read(folder/'Bounds.json')
boxes={q['label']:q for q in bounds['boxes']}
rows={q['label']:q for q in meshes}
assert len(rows)==len(boxes)==len(meshes)==len(bounds['boxes']) and rows.keys()==boxes.keys()
previous=read(base/'DL/FinalAudit.json')
raw=previous['levels']['/Game/FacetStudyDL/L_HighSun']
assert raw['total']==len(rows) and raw['faces']==sum(x['triangles'][0]for x in meshes)
assert all(rows[k]['mesh']==q['mesh']and rows[k]['cast_shadow']==q['cast_shadow']for k,q in boxes.items())
def X(group):
 s=list(group)
 return dict(count=len(s),assets=len(set(a['mesh']for a in s)),near=sum(a['triangles'][0]for a in s),
    last=sum(a['triangles'][-1]for a in s),slots=sum(a['slots']for a in s),
    pct=round(sum(a['triangles'][0]for a in s)*100/raw['faces'],3))
def group(prefix):return X(x for x in meshes if x['label'].startswith(prefix))
def ids(predicate):return X(x for x in meshes if predicate(x))
attributed={n:group(n) for n in ['Foliage','FoliageRoad','FoliageGardens','FoliageTree','FoliageWild','FoliageMeadow','DecoGrove','DecoHouses','DecoRoof','WallsAbbey','GroundLand','StoneCliffs','DICanopy','DKPlants','DKHeadland']}
attributed.update(all=X(meshes),mono=ids(lambda a:len(a['triangles'])==1),multi=ids(lambda a:len(a['triangles'])>1),
   shadow=ids(lambda a:a['cast_shadow']),block=ids(lambda a:a['collision']=='BlockAll'),
   repeated=group(('DJCypress','DJBox','DJLinden')),classics=group(('DecoHouses','DecoRoof')),
   otherPlants=group(('DecoGrove','DICanopy','DKPlants','DJLinden','DJCypress','DJBox')),
   allPlants=group(('Foliage','DecoGrove','DICanopy','DKPlants','DJLinden','DJCypress','DJBox')),
   bothGardens=group(('FoliageGardens','DecoGrove')))
# UE metadata string scan is limited to material packages and the first 128 KiB per texture.
def metadata(p):
 with p.open('rb')as f: raw=f.read(131072)
 return [s.decode('ascii')for s in re.findall(rb'[ -~]{3,}',raw)if len(s)<200]
def tag(words,key,prefix=''):
 for i,w in enumerate(words[:-1]):
  if w==key and words[i+1].startswith(prefix):return words[i+1]
 return ''
bindings=Counter(x for q in meshes for x in q['materials'])
assert set(bindings)==set(materials)
matlist=[]
texrefs=defaultdict(list)
for path,refs in bindings.most_common():
 f=pack(path);w=metadata(f)
 named=sorted({q for q in w if q.startswith('/Game/')and q!=path.split('.')[0] and q.count('.')==0 and pack(q).is_file()})
 tex=[q for q in named if q.rsplit('/',2)[1] in ('Texture','Textures','Surfaces') or q.endswith('/CoastalBreeze')]
 for q in tex:texrefs[q].append(asset(path))
 matlist.append(dict(name=asset(path),bound_slots=refs,bound_actors=sum(path in x['materials']for x in meshes),
   kind=materials[path]['kind'],blend=tag(w,'BlendMode','BLEND_'),shading=tag(w,'ShadingModel','MSM_'),
   vertexColour=int('MaterialExpressionVertexColor'in w),mask=int('OpacityMask'in w),
   texture_assets=len(tex),texture_names='|'.join(asset(q) for q in tex),path=path))
texlist=[]
for p in texrefs:
 f=pack(p);w=metadata(f);dims=tag(w,'Dimensions')
 assert 'Texture2D'in w,(p,dims)
 texlist.append(dict(asset=asset(p),dimensions=dims,bytes=f.stat().st_size,materials='|'.join(texrefs[p]),path=p))
texlist.sort(key=lambda a:-a['bytes'])
write('DL_TextureRefs.csv',texlist);write('DL_MaterialRefs.csv',matlist)
matByName={a['name']:a for a in matlist}
catalog=dict(packages=len(texlist),kinds=Counter(q['kind']for q in matlist),
 blends=Counter(q['blend']for q in matlist),texDimensions=Counter(q['dimensions']for q in texlist),
 texDiskBytes=sum(q['bytes']for q in texlist),
 meshDiskBytes=sum(pack(n).stat().st_size for n in set(x['mesh']for x in meshes)),
 shadowTypes=Counter(x['kind']for x in bounds['lights']if x.get('cast_shadows')=='True'),
 componentTypes=Counter(x['kind']for x in boxes.values()),instances=sum(x['instances']or 0 for x in boxes.values()))
# Compare the same camera, including repeated poses. Frame times must reproduce the aggregates.
def aggregate(raw):
 n=len(raw);q=sorted(float(x)for x in raw)
 return dict(frames=n,fps=short(n*1000/sum(q)),mean_ms=short(sum(q)/n),median_ms=short(statistics.median(q)),p95_ms=short(q[ceil(.95*n)-1]),
             over25ms=sum(x>25 for x in q),over33ms=sum(x>1000/30 for x in q))
def view(q):
 return tuple(q[x] for x in ('projection','eye_x_cm','eye_y_cm','eye_z_cm','pitch_deg','yaw_deg','fov_deg','pixels_x','pixels_y'))
master=csvrows(base/'DL/Zenith/ViewsMeasured.csv')
shore=next(view(q)for q in master if q['view']=='03_ShoreRoad')
terrace=next(view(q)for q in master if q['view']=='DL_Sea')
meas=[]
for name in ['DayBase','RecheckBase','Day','RecheckDay','High','HighRecheck','Zenith','ZenithRecheck','ShadowProbe','Regions']:
 f=base/'DL'/name
 if not (f/'Frames.csv').exists():continue
 ft=csvrows(f/'Frames.csv')
 for q in csvrows(f/'ViewsMeasured.csv'):
  times=[row['wall_ms']for row in ft if row['view']==q['view']]
  assert len(times)==int(q['samples'])and int(q['warm_frames'])>=35
  stats=aggregate(times)
  assert abs(stats['fps']-float(q['fps']))<.015
  subject='shore'if view(q)==shore else 'terrace'if view(q)==terrace else ''
  meas.append(dict(run=name,view=q['view'],match=subject,**stats))
write('DL_MatchedFrames.csv',meas)
# Conservative AABB corner test only. No occlusion, shadow, instance, max-distance or LOD model.
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def frustum(cam,box):
 eye=[float(cam['eye_'+c+'_cm'])*.01 for c in 'xyz']
 pitch,yaw=[radians(float(cam[k+'_deg']))for k in ['pitch','yaw']]
 d=[cos(pitch)*cos(yaw),cos(pitch)*sin(yaw),sin(pitch)]
 r=[-sin(yaw),cos(yaw),0];u=[-sin(pitch)*cos(yaw),-sin(pitch)*sin(yaw),cos(pitch)]
 c=[a/100-b for a,b in zip(box['center_cm'],eye)]
 e=[q/100 for q in box['extent_cm']]
 def intersects(n,b=0):return dot(n,c)+sum(abs(v)*q for v,q in zip(n,e))+b>=0.
 if not intersects(d):return False
 for v,scale in ((r,1),(u,int(cam['pixels_y'])/int(cam['pixels_x']))):
  if cam['projection']=='perspective':
   f=tan(radians(float(cam['fov_deg']))*.5)*scale
   for sign in (1,-1):
    if not intersects([t*f+sign*q for t,q in zip(d,v)]):return False
  else:
   for sign in (1,-1):
    if not intersects([sign*q for q in v],float(cam['ortho_width_cm'])*.005*scale):return False
 return True
camTable=[];candidates=defaultdict(set)
for q in master:
 active=[k for k,box in boxes.items()if frustum(q,box)]
 for k in active:candidates[k].add(q['view'])
 green=[k for k in active if k.startswith('Foliage')]
 camTable.append(dict(view=q['view'],fps=q['fps'],candidate_count=len(active),candidate_triangles=sum(rows[k]['triangles'][0]for k in active),
    foliage_candidates=len(green),foliage_triangles=sum(rows[k]['triangles'][0]for k in green),foliage='|'.join(green)))
write('DL_BoundsOnly.csv',camTable)
data=[]
for a in sorted(meshes,key=lambda q:-q['triangles'][0]):
 k=a['label'];c=boxes[k]
 mats=[asset(p)for p in a['materials']]
 data.append(dict(label=k,mesh=a['mesh'],LOD0=a['triangles'][0],LODlast=a['triangles'][-1],lods=len(a['triangles']),
    cast_shadow=int(a['cast_shadow']),collision=a['collision'],slots=a['slots'],assets_reused=sum(t['mesh']==a['mesh']for t in meshes),
    size_x_m=short(lengths(c)[0]),size_y_m=short(lengths(c)[1]),size_z_m=short(lengths(c)[2]),bound_candidates=len(candidates[k]),
    shore_candidate=int('03_ShoreRoad'in candidates[k]),shore_far_candidate=int('04_ShoreFar'in candidates[k]),materials='|'.join(mats)))
write('DL_Groups.csv',data)
report=dict(level='/Game/FacetStudyDL/L_HighSun',categories=attributed,catalog=catalog,
 measured_shore=[q for q in meas if q['match']=='shore'],measured_terrace=[q for q in meas if q['match']=='terrace'],
 inputHashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest()for p in (folder/'DL_Meshes.json',folder/'DL_Materials.json',folder/'Bounds.json',base/'DL/FinalAudit.json')})
(folder/'DL_StaticAudit.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(catalog)
print('FOCUS',attributed['allPlants'],attributed['repeated'])
print('SHORE',[(q['run'],q['fps'],q['mean_ms'],q['p95_ms'],q['over25ms'])for q in meas if q['match']=='shore'])
for a in camTable:
 if a['view']in ['03_ShoreRoad','04_ShoreFar','09_ShoreNear','DL_Sea']:print(a)

