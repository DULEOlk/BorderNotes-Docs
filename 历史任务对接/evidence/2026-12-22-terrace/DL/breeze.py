"""Non-global map lighting only, reapplicable to the art sample via the local MaritimeNoon preset."""
from pathlib import Path
exec((Path(__file__).parent/'unreal_base.py').read_text(encoding='utf8'))
spec=json.loads((out/'breeze.json').read_text(encoding='utf-8-sig'))
base=target;sky=proj+'/'+spec['map']
assert sky in [proj+'/L_ClearDay',proj+'/L_HighSun']
if not lib.does_asset_exist(sky):assert lib.duplicate_asset(base,sky)
assert levels.load_level(sky)
assert ed.get_editor_world().get_path_name()==sky+'.'+spec['map']
obs={a.get_actor_label():a for a in actors.get_all_level_actors()}
pp=obs['Town | Exposure'].get_editor_property('settings')
assert abs(pp.get_editor_property('auto_exposure_bias')-spec['exposure_EV'])<.0001
dome=meshfile('Sky','DLSkyDome')
path=proj+'/Sky/'+spec['id']
if not lib.does_asset_exist(path):
 tex=create(files/'Sky'/(spec['id']+'.png'),'Sky')
 prop(tex,srgb=True,compression_settings=u.TextureCompressionSettings.TC_DEFAULT,address_x=u.TextureAddress.TA_WRAP,address_y=u.TextureAddress.TA_CLAMP)
 assert lib.save_loaded_asset(tex,False)
else:tex=load(path)
if graph('MaritimeSky'):
 prop(m,shading_model=u.MaterialShadingModel.MSM_UNLIT,two_sided=True,is_sky=True)
 tx=expr('TextureSampleParameter2D',parameter_name='Atmosphere',texture=tex,sampler_type=u.MaterialSamplerType.SAMPLERTYPE_COLOR)
 tint=expr('VectorParameter',parameter_name='SkyTint',default_value=u.LinearColor(1.,1.,1.,1.))
 gain=expr('ScalarParameter',parameter_name='Daylight',default_value=3.1)
 assign(mul(mul(tx,tint),gain),'EMISSIVE_COLOR')
 finish()
mp=proj+'/Sky/MI_MaritimeNoon'
if not lib.does_asset_exist(mp):
 mi=tools.create_asset('MI_MaritimeNoon',proj+'/Sky',u.MaterialInstanceConstant,u.MaterialInstanceConstantFactoryNew())
 M.set_material_instance_parent(mi,load(matpath('MaritimeSky')))
else:mi=load(mp)
M.set_material_instance_scalar_parameter_value(mi,'Daylight',float(spec['sky_gain']))
M.set_material_instance_texture_parameter_value(mi,'Atmosphere',tex)
M.update_material_instance(mi)
assert lib.save_loaded_asset(mi,False)
key='Clear | Maritime sky'
if key in obs:a=obs[key]
else:a=put(key,dome,{'SkyPaint':mp},(4200.,-7800.,7600.),spec['yaw'],(80.,80.,80.))
c=a.static_mesh_component
prop(c,cast_shadow=False,affect_distance_field_lighting=False)
a.set_actor_rotation(u.Rotator(yaw=spec['yaw']),False)
for key0,ob in obs.items():
 if isinstance(ob,u.VolumetricCloud):assert actors.destroy_actor(ob)
for k,n in [('sun','Sun'),('fill','CloudFill'),('bounce','ValleyBounce')]:
 p,y,power,r,g,b=spec[k];obj=obs[n]
 obj.set_actor_rotation(u.Rotator(pitch=p,yaw=y),False)
 prop(obj.light_component,intensity=power,light_color=u.Color(r=r,g=g,b=b,a=255))
sun=obs['Sun'].light_component
prop(sun,cast_cloud_shadows=False,light_source_angle=spec['source_angle'],contact_shadow_length=spec['contact_cm'],contact_shadow_casting_intensity=spec['contact_strength'])
sk=next(o.light_component for o in obs.values() if isinstance(o,u.SkyLight))
prop(sk,real_time_capture=True,intensity=spec['sky_intensity'],light_color=u.Color(r=232,g=244,b=255,a=255),lower_hemisphere_color=u.LinearColor(*spec['horizon'],1.))
fog=next(o for o in obs.values()if isinstance(o,u.ExponentialHeightFog)).get_component_by_class(u.ExponentialHeightFogComponent)
prop(fog,fog_density=spec['fog_density'],fog_height_falloff=spec['fog_falloff'],start_distance=spec['fog_start_cm'],fog_cutoff_distance=165000.,fog_inscattering_luminance=u.LinearColor(*spec['fog_color'],1.))
assert levels.save_current_level()
assert levels.load_level(sky)
print('DL_TRIAL',sky,spec['id'],len(actors.get_all_level_actors()))

