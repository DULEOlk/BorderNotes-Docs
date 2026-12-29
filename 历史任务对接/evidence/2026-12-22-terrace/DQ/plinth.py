from pathlib import Path
src=(Path(__file__).parent/'island.py').read_text(encoding="utf-8-sig")
exec(src[:src.index('def mineral(')])
for name,facets in [('Chapel',False),('Cleft',True)]:
 m=load(matpath(name));assert m.get_path_name().startswith(proj+'/')
 # Reuse the authored mesh control charts, without sampling directional colour in their old UV space.
 wp=expr('WorldPosition');plane=normalV()
 a=sampler(load(proj+'/Art/LimeCloud'),load(proj+'/Art/SlateChip'),plane,wp)
 a.update(N=plane,Tone=expr('TextureCoordinate',coordinate_index=1),Plate=expr('TextureCoordinate',coordinate_index=2)if facets else vec((0,.5,0)))
 body=fn("""float3 weight=abs(normalize(N));
 weight*=weight;weight*=weight;
 weight/=max(.001,weight.x+weight.y+weight.z);
 float3 d=Dx*weight.x+Dy*weight.y+Dz*weight.z;
 float3 q=Mx*weight.x+My*weight.y+Mz*weight.z;
 float k=dot(weight,float3(Sx.r,Sy.r,Sz.r));
 float salt=.96+1.24*(d.g-.294)+1.62*(q.g-.381);
 float cold=smoothstep(.33,.51,q.r);
 float3 prior=lerp(float3(.198,.172,.177),float3(.266,.217,.202),cold)*salt;
 float3 grain=1.+1.15*(d-.29);
 float3 dry=d*float3(.962,.961,.926);
 float3 granite=lerp(prior,dry*float3(.762,.863,.966),.49);
 float3 base=granite*lerp(float3(.415,.48,.556),float3(1.09,1.115,1.17),saturate(Tone.x));
 float3 moss=q*float3(.29,.47,.092);
 float green=saturate(Tone.y*1.79+q.r*1.43-.978);
 float3 old=lerp(base,moss,green);
 float3 rock=lerp(prior,dry*float3(.685,.769,.872),.47);
 float3 facet=rock*lerp(float3(.41,.47,.52),float3(1.17,1.145,1.12),saturate(Plate.y*1.46-.226));
 float soil=saturate(Tone.y*2.72+d.g*1.92-1.58);
 float3 cap=lerp(float3(.209,.148,.096)*salt,q*float3(.27,.39,.088),saturate(soil*1.35-.76));
 float3 result=lerp(old,lerp(facet,cap,soil),saturate(Plate.x));
 return result*(.978+.57*(q.g-.363)-.31*k*smoothstep(.236,.36,d.g));""",a,'Under the chapel')
 assign(body,'BASE_COLOR');finish()
print('DQ_TRIAL',target)
