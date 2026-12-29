"""Bake water/stone contact and shallow-water mask from the actual game scene in metres."""
from pathlib import Path
import zlib,struct
exec((Path(__file__).parent/'land.py').read_text(encoding='utf-8-sig'))
def tr(path):
 _,_,_,v,t,_=read(path);s=v[t];lo=s.min(1);hi=s.max(1);ids=(lo[:,0]<-64)&(hi[:,0]>-135)&(lo[:,1]<249)&(hi[:,1]>178)
 return geoTree(v,t[ids])
land=[tr(p)for p in [fRoot/'DK/Surface/GroundLand00.fbx',fRoot/'DK/Surface/GroundLand01.fbx',here/'Falls/DOFallsRock.fbx',here/'Falls/DICascade.fbx',here/'Rocks/DOHeadlands.fbx',here/'Rocks/StoneCliffs00.fbx']]
sz=512;sea=np.full((sz,sz),-50.)
for i in range(sz):
 y=247-(i+.5)*67/sz
 for j in range(sz):
  x=-133+(j+.5)*67/sz
  for q in land:
   pt=q.ray_cast((x,y,84.5),(0.,0.,-1.),30.)[0]
   if pt:sea[i,j]=max(sea[i,j],pt.z)
a=sea>=77.95
ds=np.where(a,0.,8.)
for _ in range(58):
 for dire in (-1,1):
  for axis in (0,1):
   ds=np.minimum(ds,np.roll(ds,dire,axis=axis)+67/sz)
d=np.maximum(0.,78.-sea)
im=np.stack([np.clip(ds/6.4,0,1),np.clip(d/4.2,0,1),np.clip(ds*1.28,0,1)],axis=2)
def chunk(name,array):
 return struct.pack('>I',len(array))+name+array+struct.pack('>I',zlib.crc32(name+array))
array=(im*255+.5).astype('uint8')
out=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',sz,sz,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(b'\0'+k.tobytes()for k in array),7))+chunk(b'IEND',b'')
(here/'Falls/Bathymetry.png').write_bytes(out)
note('LAKE',len(out),int(a.sum()),np.percentile(ds,[50,75,90,98]))
