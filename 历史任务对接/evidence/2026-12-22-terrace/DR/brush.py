from pathlib import Path
src=(Path(__file__).parent.parent/'DO/revise.py').read_text(encoding="utf-8-sig")
exec(src[:src.index('def flint(')])
assert levels.load_level(target) and ed.get_editor_world().get_path_name()==target+'.L_Reach'
items={o.get_actor_label():o for o in actors.get_all_level_actors()if isinstance(o,u.StaticMeshActor)}
def custom(hint):
 start=[M.get_material_property_input_node(m,k)for k in (u.MaterialProperty.MP_BASE_COLOR,u.MaterialProperty.MP_EMISSIVE_COLOR)]
 seen=set()
 while start:
  a=start.pop()
  if not a or a.get_path_name()in seen:continue
  seen.add(a.get_path_name())
  if isinstance(a,u.MaterialExpressionCustom) and hint in a.get_editor_property('code'):return a
  start.extend(M.get_inputs_for_material_expression(m,a))
 raise AssertionError(hint)

q=out.parent/'DQ'
s=(q/'quarry.py').read_text(encoding='utf-8-sig')
exec(s[s.index('def basis('):s.index('def stone(')])
for key in ['Soil_TerrainWest','Soil_TerrainEast','Gneiss','Ledge','Moss']:
 m=load(matpath(key));node=custom('float cover=')
 wp=expr('WorldPosition')
 x,y,z=[ch(wp,f)for f in 'rgb']
 fields={'Facing':normalV()}
 for j,(a,b,tag)in enumerate([(y,z,'Xsample'),(z,x,'Ysample'),(x,y,'Zsample')]):
  theta=[-.761,1.245,.625][j]
  uv=basis(a,b,1.28*(1.+j*.19),math.cos(theta),math.sin(theta),.144+j*.37,.64-j*.198)
  g=sample(load('/Game/SlateDQ/Art/SlateChip'),uv)
  prop(g,sampler_source=u.SamplerSourceMode.SSM_WRAP_WORLD_GROUP_SETTINGS)
  fields[tag]=g
 fine=fn('float3 v=Facing*Facing;v*=v;return (v.x*Xsample+v.y*Ysample+v.z*Zsample)/max(.001,v.x+v.y+v.z);',fields,'Terrain brush on three axes')
 link(fine,node,'Brush')
 prop(node,code=(out/'slope.hlsl').read_text(encoding='utf-8-sig'))
 finish()
assert levels.save_current_level()
print('DR_MIXED_OK')
