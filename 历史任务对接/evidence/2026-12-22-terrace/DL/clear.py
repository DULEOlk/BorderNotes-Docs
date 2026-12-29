"""Same daytime sky, rotated with its light. The static skylight samples the scene on load."""
from pathlib import Path
exec((Path(__file__).parent/'unreal_base.py').read_text(encoding='utf8'))
spec=json.loads((out/'clear.json').read_text(encoding='utf-8-sig'))
scope=proj+'/L_HighSun'
assert spec['map']=='L_HighSun'
if not lib.does_asset_exist(scope):assert lib.duplicate_asset(proj+'/L_ClearDay',scope)
assert levels.load_level(scope)
assert ed.get_editor_world().get_path_name()==scope+'.L_HighSun'
obs={a.get_actor_label():a for a in actors.get_all_level_actors()}
obs['Clear | Maritime sky'].set_actor_rotation(u.Rotator(yaw=spec['yaw']),False)
p,y=spec['sun'][:2];obs['Sun'].set_actor_rotation(u.Rotator(pitch=p,yaw=y),False)
sk=next(o.light_component for o in obs.values()if isinstance(o,u.SkyLight))
prop(sk,real_time_capture=spec['real_time_capture'])
assert levels.save_current_level()
assert levels.load_level(scope)
print('DL_TRIAL',scope,spec['sun'],spec['real_time_capture'])
