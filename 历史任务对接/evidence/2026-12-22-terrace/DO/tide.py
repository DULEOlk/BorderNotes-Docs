from pathlib import Path
src=(Path(__file__).parent/'palette.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('def flint(')])
path=proj+'/Falls/Bathymetry'
if lib.does_asset_exist(path):t=load(path)
else:
 t=create(out/'Falls/Bathymetry.png','Falls')
 prop(t,srgb=False,compression_settings=u.TextureCompressionSettings.TC_MASKS,address_x=u.TextureAddress.TA_CLAMP,address_y=u.TextureAddress.TA_CLAMP)
 assert lib.save_loaded_asset(t,False)
def wave(name):
 if not graph(name):return
 prop(m,two_sided=True)
 wp=expr('WorldPosition');xy=ch(wp,'rg');clock=expr('Time')
 bath=sample(t,add(mul(xy,num(1./6700.)),v2(133/67.,247/67.)),'R')
 pigment=fn("""float2 p=Point.xy*.01;
   float x=p.x+.13*p.y;
   float y=p.y-.116*p.x;
   float2 patch=p-float2(-99.,-215.);
   float near=saturate(1.-smoothstep(27.,33.,max(abs(patch.x),abs(patch.y))));
   float rim=1.-Mask.b;
   float surf=1.-smoothstep(.0,.45,Mask.r);
   float mass=.52+.19*sin(x*.417+y*.181+sin(.22*y))+.17*cos(x*.23-y*.51)+.086*sin(.327*x+.71*y);
   float depth=lerp(.52+.3*mass,saturate(.49*Mask.r+.175*Mask.g+.26*mass+.08),near);
   float3 body=lerp(float3(.105,.438,.392),float3(.017,.167,.218),depth);
   float beat=sin(.456*x+.67*y-TimeS*.67);
   float wind=sin(y*4.38+1.23*sin(.86*x+beat)+.55*x-TimeS*.84);
   float tail=sin(x*2.7+.13*y+3.*beat-TimeS*.39);
   float glint=smoothstep(.911,1.,wind)*smoothstep(.51,.91,tail)*smoothstep(.29,.83,mass);
   float breeze=sin(2.06*y+.21*x+.6*beat+TimeS*.28);
   float2 fall=p-float2(-107.5,-229.);
   float dist=length(fall);
   float ring=smoothstep(.81,1.,sin(dist*4.25+.29*wind-TimeS*2.5))*(1-smoothstep(1.,6.1,dist));
   float foam=saturate((1.-smoothstep(.03,.61,Mask.b))*smoothstep(-.4,.62,breeze+.5*beat)*.72+.31*ring);
   body*=.987+.053*breeze+.044*wind;
   body+=float3(.054,.117,.092)*near*surf;
   float3 tint=lerp(body,float3(.573,.838,.783),saturate(.46*glint+near*foam));
   return tint;""".replace('near','nearW'),{'Point':wp,'TimeS':clock,'Mask':bath},'Water under the headland')
 assign(pigment,'BASE_COLOR');assign(mul(pigment,num(.40)),'EMISSIVE_COLOR')
 assign(num(.514),'ROUGHNESS');assign(num(.094),'SPECULAR');finish()
wave('Lagoon')
def fall(name,bias):
 if not graph(name):return
 prop(m,two_sided=True)
 color=fn("""float u=Tex.x,v=1.-Tex.y;
   float d=u*33.6+sin(v*4.+u*9.);
   float flow=sin(d+.58*sin((v-TimeS*.67)*15.9));
   float pulse=sin(v*12.7-TimeS*6.2+sin(7.*u));
   float froth=saturate(.53*Ink.g+.32*Ink.r+.23*Ink.b+Density+.071*flow+.05*pulse);
   return lerp(float3(.058,.266,.314),float3(.842,.907,.832),smoothstep(.13,1.02,froth));""",{'Tex':expr('TextureCoordinate'),'Ink':expr('VertexColor'),'Density':num(bias),'TimeS':expr('Time')},'Fall direction')
 ink(name,color,.614,.10,.53)
fall('Veil',.039);fall('Plume',.147);fall('Crest',.291)
for key,tone in [('Bough',(.149,.079,.033)),('HeathDark',(.040,.101,.032)),('Heath',(.118,.233,.06)),('HeathGold',(.293,.447,.088)),('HeathEdge',(.354,.534,.112)),('Lichen',(.116,.188,.041)),('Blade',(.196,.299,.061))]:
 if graph(key):
  prop(m,two_sided=True)
  ink(key,vec(tone),.946,.031,.18)
print('DO_WATER_OK')
