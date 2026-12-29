from pathlib import Path
exec((Path(__file__).parent/'base.py').read_text(encoding='utf-8-sig'))
prior=target;target=proj+'/L_Harbour'
assert not (out/'FinalMap.json').exists()
if not lib.does_asset_exist(target):assert lib.duplicate_asset(prior,target)
assert levels.load_level(target) and ed.get_editor_world().get_path_name()==target+'.L_Harbour'
items={o.get_actor_label():o for o in actors.get_all_level_actors()if isinstance(o,u.StaticMeshActor)}
def mp(n):return matpath(n)
def assignSlots(c,table):
 for i,slot in enumerate(c.static_mesh.static_materials):
  n=str(slot.material_slot_name)
  c.set_material(i,load(table[n]))
def swap(tag,key,override=None):
 c=items[tag].static_mesh_component
 profile=str(c.get_collision_profile_name());s=c.static_mesh
 old={str(x.material_slot_name):c.get_material(i).get_path_name().split('.')[0]for i,x in enumerate(s.static_materials)}
 c.set_static_mesh(load(proj+'/'+key));c.set_collision_profile_name(profile)
 assignSlots(c,dict(old,**(override or {})))
 print('DO_REPLACE',tag,profile,key)
def place(tag,path,slots,loc=(0,0,0),yaw=0,scale=(1,1,1),shadow=True,solid=False):
 assert tag not in items
 a=put(tag,load(proj+'/'+path),slots,loc,yaw,scale)
 c=a.static_mesh_component;prop(c,cast_shadow=shadow)
 if solid:c.set_collision_profile_name('BlockAll')
 items[tag]=a
def retire(tag):
 a=items[tag];assert str(a.static_mesh_component.get_collision_profile_name())=='NoCollision'
 assert actors.destroy_actor(a)
 del items[tag]
def fromDN(name):return '/Game/AsterDN/Materials/M_DN_'+name
branch={k:mp(k)for k in ['Bark','Crown','Spray']}
stone={k:proj+'/Materials/MI_T_'+k for k in ['RockDark','RockWarm','RockLight','Crack']}
stone.update({k:mp(v)for k,v in dict(Rock='Weather',Moss='Lichen',Grass='Blade',LeafDeep='HeathDark',LeafMid='Heath',LeafLight='HeathGold',LeafSun='HeathEdge',Branch='Bough').items()})

meadow={'DNGrass':fromDN('DNGrass'),'DNStem':fromDN('DNStem'),'DNPetal':mp('DNPetal'),'DNRock':mp('DNRock')}
meshfile('Falls','Bankside')
meshfile('Falls','DOIslet')
hasFringe=(out/'Falls/DOFringe.fbx').is_file()
if hasFringe:meshfile('Falls','DOFringe')
swap('FoliageWild00','Falls/Bankside')
swap('DO | Wet shore','Falls/DOFallsRock',stone)
swap('DO | Strata','Rocks/DOWeathered',dict(Ledge=mp('Striated')))
place('DO | Islet','Falls/DOIslet',stone)
if hasFringe:place('DO | Fringe','Falls/DOFringe',stone)
place('DO | Pink drifts','Meadow/DOThrift',meadow)
place('DOFir_WestA','Trees/DOFir',branch,(-11399.9,-20401.,8029.2),41.,(.43,.43,.522))
place('DOFir_WestB','Trees/DOFir',branch,(-11699.9,-20501.4,7990.3),174.,(.52,.52,.73))
for tag in ['GroundLand00','GroundLand01','WaterStreams00','StoneGate00','StoneCliffs00','DICascade']:
 c=items[tag].static_mesh_component
 for j,slot in enumerate(c.static_mesh.static_materials):
  if str(slot.material_slot_name)=='Rock':c.set_material(j,load(mp('Striated')))
assert levels.save_current_level()
assert levels.load_level(target)
(out/'FinalMap.json').write_text(json.dumps({'level':target,'labels':list(items),'bushes':hasFringe}))
print('DO_TRIAL',target,len(items))
