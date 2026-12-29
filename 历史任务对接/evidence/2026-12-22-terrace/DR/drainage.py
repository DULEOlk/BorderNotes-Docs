"""Bake terrain measurements for edge blending, with a separate tile for each coast. No asset or heightmap editing."""
from pathlib import Path
out=Path(__file__).resolve().parent
exec((out.parent/'DQ/Landing/base.py').read_text(encoding='utf-8-sig').replace("r=work.parents[1]","r=work.parent"))
from roads import Lanes
from struct import pack
trees=[]
for name in ['GroundLand00','GroundLand01']:
 v,t,m,sl=fetch(name);trees.append(bvh(v,t))
n=512;atlas=np.zeros((n*2,n*2,3),np.uint8)
def lowpass(a,span):
 # Binomial derivative of the continuous height field, not raw triangle slope.
 for k in range(span):
  a=np.pad(a,1,mode='edge');a=(a[1:-1,1:-1]*4+a[:-2,1:-1]+a[2:,1:-1]+a[1:-1,:-2]+a[1:-1,2:])*.125
 return a
for tile,(left,bottom,width,road)in enumerate([(-185,91,88,'08 pit'),(108,224,96,'06 strand'),(87,-200,132,'07 cape'),(-30,-207,132,'07 cape')]):
 step=width/n; x=left+step*(np.arange(n)+.5);y=bottom+step*(np.arange(n)+.5)
 heights=np.full((n,n),-40.,dtype=np.float32)
 for tr in trees:
  for row,h in enumerate(y):
   for col,x1 in enumerate(x):
    a,_,_,_=tr.ray_cast((x1,h,209.),-Z,270.)
    if a and a.z>heights[row,col]:heights[row,col]=a.z
 f=lowpass(heights,13)
 dy,dx=np.gradient(f,step)
 nz=1./np.sqrt(1.+dx*dx+dy*dy)
 slope=lowpass(nz,9)
 routes=controls['lanes']
 names=[road]+(['04 east','01 climb']if tile==1 else [])
 margin=np.full_like(nz,6.)
 for key in names:
  w,points=routes[key]
  for u,v0 in controls['curves'](points):
   i,j=round((u-left)/step),round((v0-bottom)/step)
   b0=math.ceil(7./step)
   if i<-b0 or j<-b0 or i>n+b0 or j>n+b0:continue
   ss=slice(max(0,i-b0),i+b0);tt=slice(max(0,j-b0),j+b0)
   margin[tt,ss]=np.minimum(margin[tt,ss],np.hypot(y[tt,None]-v0,x[None,ss]-u)-w)
 concavity=lowpass(f,58)-f
 value=np.stack((slope,(margin+3.)/8.,.5+concavity*.7),axis=2)
 i=(tile%2)*n;j=(tile//2)*n
 atlas[j:j+n,i:i+n]=np.rint(np.clip(value,0.,1.)*255).astype(np.uint8)
 print(tile,np.min(nz),np.max(nz),flush=True)
 if tile==1:
  for i in [132,135,141,145,151,157,162,167,172,176]:
   print('S',i,' '.join('%d:%.2f'%(k,heights[int((k-bottom)/step),int((i-left)/step)])for k in (264,267,269,270,271,272,274,276,278,279,281,283,285,287)))
(out/'Contour.tga').write_bytes(pack('<BBBHHBHHHHBB',0,0,2,0,0,0,0,0,n*2,n*2,24,32)+atlas[:,:,::-1].tobytes())

