"""Final, strictly exterior additions in the new Dispatch candidate only."""
from pathlib import Path
import unreal as u,json
raw=(Path(__file__).parent/'DI_light.py').read_text(encoding='utf-8-sig')
exec(compile(raw[:raw.index("path=folder+'/Bridge/DIAbutment'")],'DI_light_setup','exec'))
assert world.get_path_name()=='/Game/Gate/Exterior/L_CliffTown.L_CliffTown'
M=u.MaterialEditingLibrary
colours=dict(LeafDeep='375C37',LeafMid='647F39',LeafLight='96A747',LeafSun='C2C659',Branch='75472E')
def pigment(n):
 name='M_DI_'+n
 path=folder+'/Materials/'+name
 if lib.does_asset_exist(path):return load(path)
 t=tools.create_asset(name,folder+'/Materials',u.Material,u.MaterialFactoryNew())
 rgb=[((int(colours[n][i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4)]
 for i,(key,v) in enumerate([('BASE_COLOR',rgb),('SPECULAR',.21),('ROUGHNESS',.84),('EMISSIVE_COLOR',[q*(.108 if n!='Branch' else .02)for q in rgb])]):
  vec=type(v)==list
  a=M.create_material_expression(t,u.MaterialExpressionConstant3Vector if vec else u.MaterialExpressionConstant,-360,140*i-150)
  a.set_editor_property('constant'if vec else 'r',u.LinearColor(*v,1.) if vec else v)
  assert M.connect_material_property(a,'',getattr(u.MaterialProperty,'MP_'+key))
 M.recompile_material(t);assert lib.save_loaded_asset(t,False)
 return t
def add_mesh(subdir,tag):
 path=folder+'/Outdoors/'+tag
 if not lib.does_asset_exist(path):
  o=u.FbxImportUI()
  setv(o,import_mesh=True,import_as_skeletal=False,import_materials=False,import_textures=False,automated_import_should_detect_type=False,mesh_type_to_import=u.FBXImportType.FBXIT_STATIC_MESH)
  setv(o.get_editor_property('static_mesh_import_data'),combine_meshes=True,auto_generate_collision=False,generate_lightmap_u_vs=False,convert_scene=True,convert_scene_unit=True,force_front_x_axis=False,transform_vertex_to_absolute=True,normal_import_method=u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS_AND_TANGENTS)
  t=u.AssetImportTask();t.filename=str(out.parent/'CD_Export'/'DI'/subdir/(tag+'.fbx'));t.destination_path=folder+'/Outdoors';t.automated=True;t.save=True;t.factory=u.FbxFactory();t.options=o
  tools.import_asset_tasks([t]);assert len(t.get_objects())==1
 mesh=load(path)
 ob=spawn(u.StaticMeshActor,tag,(0.,0.,0.))
 ob.set_editor_property('tags',[tag])
 c=ob.static_mesh_component;c.set_static_mesh(mesh);c.set_collision_profile_name('NoCollision')
 v={}
 for k,slot in enumerate(mesh.static_materials):
  key=str(slot.material_slot_name)
  if key in colours:mat=pigment(key)
  elif key in ('Grass','River'):mat=load('/Game/Gate/SliceAssets/Look_7369dd4c3d51/Materials/M_'+key)
  elif key in ('Spray','Foam'):mat=load('/Game/Gate/ArtAssets/Look_126a2b4166bc/Materials/M_'+key)
  elif key=='Rock':mat=load(folder+'/Materials/M_DI_Finish_Rock')
  else:mat=load(folder+'/Materials/M_DI_'+key)
  c.set_material(k,mat)
  v[key]=mat.get_path_name()
 ob.set_actor_location(u.Vector(),False,True)
 print('DI_DRESS',tag,mesh.get_num_triangles(0),v)
 return dict(triangles=mesh.get_num_triangles(0),slots=v)
result={t:add_mesh(a,t)for a,t in [('Bank','DICascade'),('Green','DICanopy')]}
# Broad skylight and warm upward bounce keep the foot of the pier legible in the gorge.
sun=current['Sun']
sun.set_actor_rotation(u.Rotator(pitch=-41.,yaw=98.,roll=0),False)
setv(current['CloudFill'].light_component,intensity=.53)
setv(current['ValleyBounce'].light_component,intensity=.35)
sky=next(a for a in current.values()if isinstance(a,u.SkyLight))
setv(sky.light_component,intensity=.74)
assert levels.save_current_level()
assert levels.load_level(target)
(out/'Extras.json').write_text(json.dumps(result,indent=2),encoding='utf8')
print('DI_EXTERIOR_OK',ed.get_editor_world().get_path_name())

