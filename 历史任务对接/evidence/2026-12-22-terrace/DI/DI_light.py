"""Add an exposed abutment, soft shadows, atmosphere, SSGI and real clouds to the candidate level only."""
import unreal as u,json,math
from pathlib import Path
root=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()
assert root.name=='Dispatch' and (root/'Dispatch.uproject').is_file()
out=Path(__file__).resolve().parent
lib=u.get_editor_subsystem(u.EditorAssetSubsystem)
levels=u.get_editor_subsystem(u.LevelEditorSubsystem)
ed=u.get_editor_subsystem(u.UnrealEditorSubsystem)
actors=u.get_editor_subsystem(u.EditorActorSubsystem)
tools=u.AssetToolsHelpers.get_asset_tools()
folder='/Game/Gate/Exterior'
src=folder+'/L_Paving'
target=folder+'/L_CliffTown'
if not lib.does_asset_exist(target):assert lib.duplicate_asset(src,target)
assert levels.load_level(target)
world=ed.get_editor_world()
assert world.get_path_name()==target+'.L_CliffTown'
current={a.get_actor_label():a for a in actors.get_all_level_actors()}
def spawn(cls,name,pos):
 if name in current:return current[name]
 a=actors.spawn_actor_from_class(cls,u.Vector(*pos),u.Rotator())
 a.set_actor_label(name)
 return a
def load(p):
 a=lib.load_asset(p);assert a,p
 return a
def setv(c,**values):
 for k,v in values.items():
  try:c.set_editor_property(k,v)
  except Exception as ex:
   print('DI_SETTING',k,ex);raise
def screen(cls):
 return getattr(cls,next(x for x in dir(cls)if x.replace('_','')=='SCREENSPACE'))
def ppv(c,**values):
 s=c.get_editor_property('settings')
 for k,v in values.items():
  s.set_editor_property('override_'+k,True)
  s.set_editor_property(k,v)
 c.set_editor_property('settings',s)
u.SystemLibrary.execute_console_command(None,'Interchange.FeatureFlags.Import.FBX 0')
path=folder+'/Bridge/DIAbutment'
if not lib.does_asset_exist(path):
 o=u.FbxImportUI()
 setv(o,import_mesh=True,import_as_skeletal=False,import_materials=False,import_textures=False,automated_import_should_detect_type=False,mesh_type_to_import=u.FBXImportType.FBXIT_STATIC_MESH)
 setv(o.get_editor_property('static_mesh_import_data'),combine_meshes=True,auto_generate_collision=False,generate_lightmap_u_vs=False,convert_scene=True,convert_scene_unit=True,force_front_x_axis=False,transform_vertex_to_absolute=True,normal_import_method=u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS_AND_TANGENTS)
 t=u.AssetImportTask();t.filename=str(out.parent/'CD_Export/DI/Bridge/DIAbutment.fbx');t.destination_path=folder+'/Bridge'
 t.automated=True;t.save=True;t.factory=u.FbxFactory();t.options=o
 tools.import_asset_tasks([t]);assert len(t.get_objects())==1
mesh=load(path)
assert mesh.get_num_triangles(0)==12474
body=mesh.get_editor_property('body_setup')
setv(body,collision_trace_flag=u.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE,double_sided_geometry=True)
assert lib.save_loaded_asset(mesh,False)
base=spawn(u.StaticMeshActor,'DIAbutment',(0,0,0))
base.set_editor_property('tags',['DIAbutment'])
comp=base.static_mesh_component
comp.set_static_mesh(mesh)
comp.set_collision_profile_name('BlockAll')
for j,slot in enumerate(mesh.static_materials):
 key=str(slot.material_slot_name)
 if key=='Grass':mat='/Game/Gate/SliceAssets/Look_7369dd4c3d51/Materials/M_Grass'
 else:mat=folder+'/Materials/M_DI_'+key
 comp.set_material(j,load(mat))
base.set_actor_location(u.Vector(0,0,0),False,True)
print('DI_PIER',mesh.get_bounding_box(),len(mesh.static_materials))
# Independent over-world light actors. WorldSettings, floor, and all interior lights untouched.
sun=current['Sun']
sun.set_actor_rotation(u.Rotator(pitch=-39.5,yaw=108,roll=0),False)
setv(sun.light_component,intensity=4.35,light_color=u.Color(r=255,g=234,b=207,a=255),light_source_angle=4.15,
 dynamic_shadow_distance_movable_light=31500.,shadow_bias=.46,shadow_slope_bias=.47,
 contact_shadow_length_in_ws=True,contact_shadow_length=16.,contact_shadow_casting_intensity=.76,
 cast_cloud_shadows=True,cloud_shadow_strength=.48,cloud_shadow_extent=3.,cloud_shadow_map_resolution_scale=.5,cloud_shadow_ray_sample_count_scale=.4)
for n,angle,pitch,intensity,col in [('CloudFill',-59,-26,.39,(220,234,255)),('ValleyBounce',151,28,.23,(255,222,191))]:
 actor=current[n];actor.set_actor_rotation(u.Rotator(pitch=pitch,yaw=angle,roll=0),False)
 setv(actor.light_component,intensity=intensity,light_color=u.Color(r=col[0],g=col[1],b=col[2],a=255))
sky=next(a for a in current.values()if isinstance(a,u.SkyLight))
setv(sky.light_component,real_time_capture=True,intensity=.71,lower_hemisphere_is_black=True,lower_hemisphere_color=u.LinearColor(.105,.085,.059,1.))
skyair=next(a for a in current.values()if isinstance(a,u.SkyAtmosphere)).get_component_by_class(u.SkyAtmosphereComponent)
setv(skyair,sky_luminance_factor=u.LinearColor(4.22,4.73,5.62,1.),multi_scattering_factor=1.38,mie_scattering_scale=.0045)
haze=next(a for a in current.values()if isinstance(a,u.ExponentialHeightFog)).get_component_by_class(u.ExponentialHeightFogComponent)
setv(haze,fog_inscattering_luminance=u.LinearColor(.30,.46,.60,1.),fog_density=.0054,fog_height_falloff=.21,start_distance=4900.)
cloud=spawn(u.VolumetricCloud,'Town | Soft cumulus',(0,0,0))
cc=cloud.get_component_by_class(u.VolumetricCloudComponent)
cloudmat=load('/Engine/EngineSky/VolumetricClouds/m_SimpleVolumetricCloud_Inst')
setv(cc,material=cloudmat,layer_bottom_altitude=2.35,layer_height=3.2,view_sample_count_scale=.45,reflection_view_sample_count_scale_value=.30,
 shadow_view_sample_count_scale=.34,shadow_reflection_view_sample_count_scale_value=.25,tracing_max_distance=42.)
ppv(current['Town | Exposure'],auto_exposure_method=u.AutoExposureMethod.AEM_MANUAL,auto_exposure_bias=.17,
 auto_exposure_apply_physical_camera_exposure=False,dynamic_global_illumination_method=screen(u.DynamicGlobalIlluminationMethod),
 reflection_method=screen(u.ReflectionMethod),screen_space_reflection_intensity=42.,screen_space_reflection_quality=50.,
 screen_space_reflection_max_roughness=.44,ambient_occlusion_intensity=.68,ambient_occlusion_power=1.4,ambient_occlusion_radius=64.,
 ambient_occlusion_quality=64.,ambient_occlusion_bias=2.6,ambient_occlusion_radius_in_ws=True,bloom_intensity=.19)
assert levels.save_current_level()
assert levels.load_level(target)
world=ed.get_editor_world()
assert len([o for o in actors.get_all_level_actors()if isinstance(o,u.StaticMeshActor)])==53
assert not any(o.get_class().get_path_name().startswith('/Script/GateLab') for o in actors.get_all_level_actors())
print('DI_LIGHT_OK',world.get_path_name())

