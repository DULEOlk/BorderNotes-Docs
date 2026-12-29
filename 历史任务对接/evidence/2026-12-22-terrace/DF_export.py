"""Independent full world assembly from DF1. World transforms resolve into UE cm via FBX unit metadata."""
import bpy as b, os,numpy as np,math,runpy,hashlib,sys,json,shutil,gc,re
from collections import defaultdict,Counter
from pathlib import Path
root=Path(__file__).resolve().parent;os.chdir(root)
assert Path(b.data.filepath).name.startswith('DF')
dst=root/'CD_Export'/'Slice';dst.mkdir(parents=True,exist_ok=True)
s=b.context.scene;s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
b.context.view_layer.update()
g=b.context.evaluated_depsgraph_get()
spec=json.loads(Path('CD_Export/Gate03/materials.json').read_text(encoding='utf-8-sig'))
for file in Path('CD_Export/Gate03').glob('*.png'):
 if not (dst/file.name).exists():shutil.copyfile(file,dst/file.name)
for k in ('West','East','NW','Shore'):
 key='Terrain'+k
 spec[key]=dict(base='#7c8946',albedo=key+'_BC.png',normal=key+'_N.png',rough=key+'_R.png',two_sided=True)
for k in ('NW','Shore'):
 for suf in ['BC','N','R']:
  orig=Path('CD_Export',k+'02','Terrain_'+suf+'.png');out=dst/('Terrain'+k+'_'+suf+'.png')
  if not out.exists():shutil.copyfile(orig,out)
spec['Terrain']['two_sided']=True
for key,hexcol in dict(Board='#643821',Ink='#19212b',Paper='#f4d499',Vellum='#fff1d0',Wax='#a52e25',Runner='#2c535c',Linen='#d6c7ab',Lichen='#556c3c',Honey='#e0b250',Sea='#12647b',River='#4ca7ae',Foam='#c5f4ef',Spray='#93d9e4',WaterEdge='#317e84',Planks='#916946',Iron='#443e38',Lime='#e0c99c',Window='#7ca8ba',Daylight='#ffdf9f').items():
 spec[key]=dict(base=hexcol,roughness=.74)
 if key in ('Sea','River','Foam','Spray','WaterEdge'):
  spec[key].update(two_sided=True,emissive=.23 if key in ('Sea','River')else .52,roughness=.36)
spec['Daylight']['emissive']=1.15
spec['Lantern']['emissive']=1.72
spec['Sea'].update(albedo='Ocean_BC.png',normal='Ocean_N.png',rough='Ocean_R.png')
spec['River'].update(albedo='Stream_BC.png',normal='Stream_N.png',rough='Stream_R.png')
spec['Planks'].update(albedo='Deck_BC.png',normal='Deck_N.png',rough='Deck_R.png')
spec['Leaves']['vertex_color']=True
(dst/'materials.json').write_text(json.dumps(spec,indent=2),encoding='utf-8')
pal=list(spec)
def mat(k):return pal.index(k)
def getname(m):
 if not m:return 'Cream'
 v=m.name.lower()
 for tests,k in [
 (['parchment'],'Paper'),(['paper cream'],'Vellum'),(['oxide red','wax','crimson'],'Wax'),(['woven navy','runner blue'],'Runner'),(['linen'],'Linen'),(['bound moss'],'Shutters'),(['daylight'],'Daylight'),
 (['brass','gold tip','metal trim'],'Honey'),(['lamp','lantern','honey glass','glow','amber','lit window'],'Lantern'),
 (['slate','shingle'],'SlateLight' if v.endswith(('1','3','7')) else 'Slate'),
 (['glass','lead pane'],'Window'),(['dark','shadow','joint','recess','reveal'],'Ink'),(['iron','metal'],'Iron'),
 (['shutter','evergreen','fir','juniper'],'Shutters'),(['oak','timber','wood','chestnut','walnut','leather','eaves','beam','bark','post','fence'],'Oak'if not v.endswith(('2','4','6')) else 'Eaves'),
 (['limewash','plaster','chalk'],'Limewash'),(['roof','clay','tile','brick','ceramic','copper'],'Terracotta' if not v.endswith(('1','5')) else 'Brick'),
 (['ashlar','course','plinth','masonry','bedding','wall','blocks'],'Ashlar' if not v.endswith(('2','4')) else 'Masonry'),
 (['paving','street stone','streetstone','flagstone','paver','gravel','road','landing','court','ramp','street','pavement','piazza'],'Paving'),
 (['cap','sill','cream','ivory','travertine','trim','coping','cornice','dress','granite','limestone'],'Coping'),
 (['rock','gneiss','boulder','flint','bedrock','talus','feldspar'],'Rock'),(['grass','ground cover','turf','moss','olive','meadow','fescue','green'],'Grass'),(['earth','soil','sand','straw'],'Dirt')]:
  if any(x in v for x in tests):return k
 return 'Cream'
def category(n):
 if n.startswith('DF Office | '):
  t=n.split('| ')[1]
  if t.startswith(('Lamps','Detail')):return 'DecoOffice'
  return 'OfficeEntrance' if t.startswith('Facade') else 'OfficeMain' if t in ('Floor','Structure') else 'OfficeProps'
 if n=='Coast':return 'GroundLand'
 if n=='Plane':return 'WaterSea'
 if n.startswith('03   Switchback'):return 'RailsPerimeter'
 if n.startswith(('09  Catchment','CA Water | Glints','CA Water | Mill head','17  Field')):return 'WaterStreams'
 if n.startswith(('12  Deck','11  Stream','18  Road','21  Mill')):return 'BridgeEntry'
 if n.startswith(('B | Streets','B | Thresholds','B | Gate threshold','J | Workshop','J | Continuous','Upper |','C | Chapel gallery','BW Terraces | 01','BW Terraces | 08')):return 'GroundTown'
 if n.startswith(('BW | Twin','BV Bridge','Chapel | Bridge')):return 'BridgeChapel'
 if n.startswith(('BN |','D1 |','D2 |','D3 |','D4 |','D5 |','D6 |','B2 |','B1 | Structural','B3 | Structural','A1 | Structural','C1 | Structural','C2 | Structural','C3 | Structural')):return 'GroundAbbey'
 if n.startswith(('BX | South portal','BX | Blue slate','BX | Key stones')):return 'GateEntry'
 if n.startswith(('DE Verge | Gate Stone','CD Gate |','CC Gate |','BZ Gate | Stone','BZ | Gate | Scattered')):return 'StoneGate'
 if n.startswith(('DE NW | Rock','DE Shore | Stone','DE Shore | Foundation','CD Cliff | NW Stone','CD Cliff | Shore Stone','CC Crag','CA Coast | Bedrock','CA Water | Wet','CA Ridge | North','CA Ridge | Saddle','CA Lane | Switchback','BZ Crag | Fractured','BZ Crag | Bank','BZ Crag | Source','CB Ledge |','CB Forms | East','01 |','02 |','03 |','C | Exposed','BS |','BW | Rock','AT ','AU ','BD ','BE ','BF ','BG ','BH ','AO |')) and 'vegetation' not in n and ' | turf' not in n:return 'StoneCliffs'
 if n.startswith(('BZ Crag | Cascade','09  ')):return 'WaterStreams'
 if n.startswith(('BX Houses |',)):
  if n.endswith('Woodwork and gardens'):return 'DecoHouses'
  if n.endswith('Roof'):return 'DecoRoof'
  return 'WallsHouses'
 if n.startswith(('BV Church','BV | Slate roof','BV | Tree well','BV | Border stone')):return 'WallsChurch'
 if n.startswith(('A1 |','B1 |','B3 |','E1 |','C1 |','C2 |','C3 |')):return 'WallsAbbey'
 if n.startswith(('BW |','BW Terraces','B |','C |','J |','Tavern |')):return 'WallsTown'
 if n.startswith(('15  ','19  ','22  ','23  ','25  ','26  ','27  ','BX Outskirts')):return 'WallsFarm'
 if n.startswith(('BX | Tree well','BX | Trestle','BX | Outside table','BX | Town notice','BX | Cedar bench','BX | Square planter','BV | Cedar bench','BV | Square planter','BX | Loggia')):return 'PropsTown'
 if n.startswith(('BV | ','BX | ')):return 'DecoCourts'
 if n.startswith(('BX Flora','BV Flora')):return 'FoliageGardens'
 if n.startswith(('CA Lane |','CC Herb | Gate','BZ Gate |','CD Herb |','DE Verge | Gate')):return 'FoliageRoad'
 if n.startswith(('CD Tree','DE Shore','DE NW','06   ','08   ','CD Cliff |','CA Crown')):return 'FoliageTree'
 if n.startswith(('CD Petal','BZ Meadow','DE Verge | Valley','CC Herb | Valley')):return 'FoliageMeadow'
 return 'FoliageWild'
groups=defaultdict(list)
for o in list(s.objects):
 if o.type!='MESH' or o.hide_render or not o.visible_get():continue
 groups[category(o.name)].append(o)
# Names in the exported files match material slots exactly. Original datablocks are not saved.
for k in pal:
 if b.data.materials.get(k):b.data.materials[k].name='Source '+k
outm=[b.data.materials.new(k) for k in pal]
def gather(o,role):
 obj=o.evaluated_get(g);me=obj.data
 M=np.asarray(obj.matrix_world);v=np.empty((len(me.vertices),3),'f');me.vertices.foreach_get('co',v.ravel())
 v=(v@M[:3,:3].T+M[:3,3]).astype('f')
 tt=me.loop_triangles
 t=np.empty((len(tt),3),'i');tt.foreach_get('vertices',t.ravel())
 if not len(t):return
 mi=np.empty(len(t),'i');tt.foreach_get('material_index',mi)
 m=[a.material for a in obj.material_slots] or [None]
 mi=np.minimum(mi,len(m)-1)
 p=v[t];f=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);length=np.linalg.norm(f,axis=1)
 keep=np.flatnonzero(length>1.e-8)
 if not len(keep):return
 t=t[keep];p=p[keep];f=f[keep]/length[keep,None];mi=mi[keep];c=p.mean(1);x,y,z=c.T
 n=o.name
 layer=np.asarray([mat(getname(q))for q in m],'i')[mi]
 names=[q.name.lower() if q else '' for q in m]
 col=None
 if role=='GroundLand':
  layer[:]=mat('Rock');upper=f[:,2]>.40
  layer[upper&(y<80)]=mat('TerrainWest');layer[upper&(y>=80)]=mat('TerrainEast')
  for key,x0,y0,w,h in [('TerrainNW',-78,-181,88,88),('TerrainShore',78,-12,100,100),('Terrain',70,155,32,32)]:
   layer[upper&(x>x0+.3)&(x<x0+w-.3)&(y>y0+.3)&(y<y0+h-.3)]=mat(key)
 if role=='GroundTown'and n.startswith(('B | Streets','B | Thresholds','BW Terraces | 01','C | Chapel','Upper |','J | Continuous')):
  layer[(f[:,2]>.91)&(n!='B | Thresholds')]=mat('Paving')
 if role in ('GroundAbbey','BridgeChapel','WallsAbbey','WallsTown') and any(a in n for a in ['Paving','tread','Paved','landing','Stair','Streets','Piers','steps','Steps','Cross-laid','Street']):
  layer[f[:,2]>.92]=mat('Paving')
 if role=='GateEntry':
  q=(np.abs(x-87)<2.91)&(y>151.65)&(y<157.63)&(z>74.1)&(z<81.72)&(abs(f[:,1])<.47)&(f[:,2]<.39)
  layer[q&np.isin(layer,[mat('Ashlar'),mat('Coping'),mat('Masonry')])]=mat('Vault')
 if role=='BridgeEntry'and n.startswith('12  Deck'):layer[:]=mat('Planks')
 if role=='WaterSea':layer[:]=mat('Sea')
 if role=='WaterStreams':
  if n.startswith('09  '):layer[:]=mat('River');layer[mi==1]=mat('Spray')
  elif n.startswith('17  '):layer[np.array([any(a in q for a in ('water','channel','irrigat','flow','foam')) for q in names],bool)[mi]]=mat('River')
  else:layer[:]=mat('Foam')
 if role.startswith('Stone'):
  layer[:]=mat('Rock')
  if 'earth pocket' in n:layer[:]=mat('Terrain')
  if n.startswith(('CD Cliff','DE NW','CB Forms','CA Coast')):layer[np.array([any(a in q for a in ('turf','thrift','grass','moss')) for q in names],bool)[mi]]=mat('Grass')
 if role=='RailsPerimeter':layer[mi==5]=mat('Oak');layer[mi==10]=mat('Wax')
 if role.startswith('Foliage'):
  layer[:]=mat('Leaves')
  colors=me.color_attributes.get('Col')
  if colors:
   cols=np.empty((len(colors.data),4),'f');colors.data.foreach_get('color',cols.ravel())
   if colors.domain=='CORNER':
    idx=np.empty((len(tt),3),'i');tt.foreach_get('loops',idx.ravel());col=cols[idx[keep]]
   else:col=cols[t]
  else:
   shade=np.array([q.diffuse_color[:] if q else (.22,.29,.1,1.) for q in m],'f')
   col=np.repeat(shade[mi,None,:],3,axis=1)
  col[:,:,3]=1
 if role.startswith('Office') and 'Floor' in n:layer[f[:,2]>.93]=mat('Paving')
 if role=='OfficeProps':
  for ix,title in enumerate(names):
   if 'parchment' in title or 'paper' in title:layer[mi==ix]=mat('Paper')
 # metric charts per dominant plane, eliminating gradients across orthogonal limestone corners
 a=np.abs(f).argmax(1)
 uv=np.empty((len(t),3,2),'f')
 uv[:,:,0]=np.where((a==0)[:,None],p[:,:,1],p[:,:,0])*np.where(a==0,np.sign(f[:,0]),np.where(a==1,-np.sign(f[:,1]),1.))[:,None]
 uv[:,:,1]=np.where((a==2)[:,None],p[:,:,1],p[:,:,2])*np.where((a==2)&(f[:,2]<0.),-1.,1.)[:,None]
 uv/=3.8
 if n=='Coast' or (role=='StoneCliffs' and 'Scree' not in n and 'talus' not in n):
  uv[layer==mat('Rock')]*=.29
 for key,x0,y0,w,h in [('TerrainWest',-260,-256,560,336),('TerrainEast',-260,80,560,336),('TerrainNW',-78,-181,88,88),('TerrainShore',78,-12,100,100),('Terrain',70,155,32,32)]:
  q=layer==mat(key)
  if q.any():uv[q]=(p[q,:,:2]-[x0,y0])/[w,h]
 q=(layer==mat('Paving'))&(a==2)
 if q.any():
  uv[q,:,0]=(p[q,:,0]-84.35)/5.1;v0=p[q,:,1]-156;uv[q,:,1]=(v0+np.clip(v0,0.,13.)*.03325)/5.1
 q=layer==mat('Vault')
 if q.any():
  uv[q,:,0]=np.arctan2(p[q,:,0]-87.,np.maximum(p[q,:,2]-78.58,.001))*1.28
  uv[q,:,1]=(p[q,:,1]-151.55)*.373;rev=q&(c[:,2]<78.65)
  uv[rev,:,0]=p[rev,:,2]*.395;uv[rev,:,1]=p[rev,:,1]*.395
 if n.startswith('12  Deck'):
  uv[:,:,0]=(.932*p[:,:,0]-.363*p[:,:,1])/3.6;uv[:,:,1]=(.363*p[:,:,0]+.932*p[:,:,1])/3.6
 if role=='WaterSea':uv=p[:,:,:2]/83.
 if role=='WaterStreams':uv*=.39
 h0=uv[:,1]-uv[:,0];h1=uv[:,2]-uv[:,0]
 tiny=abs(h0[:,0]*h1[:,1]-h0[:,1]*h1[:,0])<1.2e-9
 uv[tiny]=np.asarray([[.35,.35],[.36,.35],[.35,.36]],'f')
 # Keep custom normals out of limestone face corners. Leaf orientation is resolved by the engine.
 ns=np.repeat(f[:,None,:],3,axis=1)
 if role in ('GroundLand','StoneCliffs'):
  vn=np.empty_like(v);me.vertices.foreach_get('normal',vn.ravel())
  vn=vn[t];fac=np.where((vn*ns).sum(2)>.61,.38 if role=='StoneCliffs' else .65,0.)[:,:,None]
  ns=ns*(1.-fac)+vn*fac;ns/=np.maximum(np.linalg.norm(ns,axis=2)[:,:,None],.00001)
 if col is not None:
  ns[:,:,2]=abs(ns[:,:,2])*.33+.73;ns[:,:,:2]*=.51;ns/=np.maximum(np.linalg.norm(ns,axis=2)[:,:,None],.00001)
 return v,t,layer,uv,col,ns
def emit(tag,ls):
 final=dst/(tag+'.fbx')
 if final.exists() and tag+'.fbx' in (dst/'Ready.txt').read_text().splitlines():return
 co=[];fs=[];ms=[];uv=[];cols=[];ns=[];n=0
 for (v,t,l,u,c,nn),start,end in ls:
  unique,rel=np.unique(t[start:end].ravel(),return_inverse=True);co.append(v[unique]);fs.append(rel.reshape(-1,3)+n);n+=len(unique)
  ms.append(l[start:end]);uv.append(u[start:end]);ns.append(nn[start:end])
  if c is not None:cols.append(c[start:end])
 XYZ=np.concatenate(co);faces=np.asarray(np.concatenate(fs),dtype='i');layers=np.concatenate(ms)
 me=b.data.meshes.new(tag);me.vertices.add(len(XYZ));me.vertices.foreach_set('co',XYZ.ravel())
 me.loops.add(faces.size);me.loops.foreach_set('vertex_index',faces.ravel())
 me.polygons.add(len(faces));me.polygons.foreach_set('loop_start',np.arange(0,faces.size,3,dtype='i'))
 used,local=np.unique(layers,return_inverse=True)
 for k in used:me.materials.append(outm[k])
 me.polygons.foreach_set('material_index',local.astype('i').ravel())
 me.polygons.foreach_set('use_smooth',np.ones(len(faces),bool))
 me.update(calc_edges=True)
 me.normals_split_custom_set(np.asarray(np.concatenate(ns).reshape(-1,3),'f'))
 tx=me.uv_layers.new(name='Base');tx.data.foreach_set('uv',np.asarray(np.concatenate(uv),'f').ravel())
 if cols:
  attr=me.color_attributes.new(name='Col',type='BYTE_COLOR',domain='CORNER');attr.data.foreach_set('color',np.asarray(np.concatenate(cols),'f').ravel())
  me.color_attributes.active_color=attr;me.color_attributes.render_color_index=0
 assert not me.validate(verbose=False,clean_customdata=False),tag
 ob=b.data.objects.new(tag,me);s.collection.objects.link(ob);b.context.view_layer.objects.active=ob;ob.select_set(True);b.context.view_layer.update()
 assert len(b.context.selected_objects)==1
 tmp=root/('DF_tmp_'+tag+'.fbx')
 assert 'FINISHED' in b.ops.export_scene.fbx(filepath=str(tmp),use_selection=True,axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',bake_anim=False,object_types={'MESH'},use_triangles=True,mesh_smooth_type='FACE',use_tspace=True,colors_type='SRGB',prioritize_active_color=True)
 assert tmp.stat().st_size>600 and not final.exists()
 tmp.rename(final)
 with (dst/'Ready.txt').open('a')as fd:fd.write(final.name+'\n')
 print('DF_FILE',tag,len(faces),'triangles',final.stat().st_size,'bytes',' '.join(pal[k]for k in used),flush=True)
 b.data.objects.remove(ob,do_unlink=True);b.data.meshes.remove(me);gc.collect()
for old in list(b.context.selected_objects):old.select_set(False)
priority='OfficeMain OfficeEntrance OfficeProps DecoOffice GateEntry GroundTown BridgeChapel GroundAbbey BridgeEntry RailsPerimeter GroundLand StoneGate PropsTown WallsTown WallsHouses WallsChurch WallsAbbey WallsFarm StoneCliffs WaterSea WaterStreams DecoCourts DecoRoof DecoHouses FoliageRoad FoliageMeadow FoliageTree FoliageWild FoliageGardens'.split()
print('DF_SEGMENTS',list(groups),flush=True)
assert not set(groups)-set(priority)
limit=360000
for role in priority:
 if '--' in sys.argv and role not in sys.argv[sys.argv.index('--')+1:]:continue
 if not groups[role]:continue
 chunk=[];serial=0;count=0
 for o in groups[role]:
  g=b.context.evaluated_depsgraph_get()
  data=gather(o,role)
  if not data:continue
  length=len(data[1]);i=0
  while i<length:
   n=min(limit-count,length-i);chunk.append((data,i,i+n));count+=n;i+=n
   if count==limit:
    emit(role+('%02d'%serial),chunk);serial+=1;chunk=[];count=0
 if chunk:emit(role+('%02d'%serial),chunk)
 print('DF_GROUP_DONE',role,flush=True)
print('DF_EXPORT_PASS',flush=True)

