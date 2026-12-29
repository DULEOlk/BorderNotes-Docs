import bpy as b,numpy as np,json,math,itertools
from mathutils import Vector
s=b.context.scene;dg=b.context.evaluated_depsgraph_get()
data=json.load(open('blocksG.json'))
def hit(x,y,z):return s.ray_cast(dg,(x,y,z),(0,0,-1))
def route(n,pts,top=103):
 for off in [0,-.6,.6]:
  p=list(map(Vector,pts));lst=[];L=0
  for a,g in zip(p,p[1:]):
   d=g-a;L+=d.length
   for f in np.linspace(0,1,math.ceil(d.length*8),endpoint=False):
    x,y=a+float(f)*d+Vector((-d.y,d.x)).normalized()*off
    t=hit(x,y,top);lst.append((round(t[1].z,3),round(x,2),round(y,2),t[4].name))
  gaps=[a for a,c in zip(lst,lst[1:]) if abs(a[0]-c[0])>.32]
  if gaps or off==0:print(n,round(L,2),off,'dz',round(max(abs(a[0]-c[0]) for a,c in zip(lst,lst[1:])),2),'obstacles',len(gaps),gaps[:3])
for i,(name,w,p) in enumerate(data['lanes']):route(str(i)+' '+name,p,78 if name=='Main' or name=='Road' else 115)
route('full_entry',[(87,169),(87,139),(82,130),(66,115),(61,115),(55,108)],78)
route('rise',[(34.15,86.73),(32.15,84.62),(29.05,84.46),(28.75,79),(28,75),(28,59),(27,54)],110)
route('single ascent',[(37,116),(4.5,116),(4,110),(4,99),(5,94),(15.3,94)])
route('Gate_to_tree',[(87,154.6),(87,139),(82,130),(66,115),(61,111)],78)
route('board',[(56,110),(48,103.3),(40.6,99),(34,97),(33.6,94),(31.55,94)],76.8)
route('Tavern',[(55,108),(55,97),(59.3,94.2)])
rects=[]
for j,((name,x,y,w,h,_,a),z) in enumerate(zip(data['lots'],data['levels'])):
 ca=math.cos(math.radians(a));sa=math.sin(math.radians(a));u=np.array([ca,sa]);v=np.array([-sa,ca])
 q=np.array([[x,y]+u*i+v*l for i in [-w/2-.28,w/2+.28] for l in [-h/2-.28,h/2+.28]])
 for i,(p,U,V) in enumerate(rects):
  gap=max(max(min(q@ax)-max(p@ax),min(p@ax)-max(q@ax)) for ax in [U,V,u,v])
  if gap<.1:print('overlap',i+1,j+1,round(gap,2))
 rects.append((q,u,v))
 door=np.array([x,y])+v*(h/2+1.4)
 hz=hit(*door,z+2.2)
 if abs(hz[1].z-z)>.32:print('door',j+1,door,hz[1].z,hz[4].name)
print('lots',len(rects))
route('rear lane',[(47,94),(49.5,90),(49.5,74),(55,68),(55,65)])
route('upper to chapel',[(4.5,101),(3,90),(3,66),(3,62),(11,62),(12,54),(22,53),(27,54),(26,46),(26,27),(40,27),(40,12),(36,8)])
route('view',[(40,27),(43,28),(53,28),(61,28)])
route('rear door',[(60.55,79.95),(61,74),(61,68)])

route('side return',[(61,28),(62.5,23),(62.5,9),(47,9),(36,8)])
route('tavern loop',[(28,81),(33,79),(39,74),(50,74),(61,74),(69.5,76),(69.3,83),(69.1,89),(70,94),(65,99)])

route('cross lane',[(3,87),(3,80),(12,80),(12,70),(28,70),(28,59)])
route('gallery',[(57.55,28),(57.55,19.6)],87.5)

from mathutils.bvhtree import BVHTree
terrain=BVHTree.FromObject(b.data.objects['Coast'],dg)
for i,j in [(65,110),(5,101),(23,52),(36,5),(-11,100),(-16,100),(-19,100),(61,29)]:
 print("grade",i,j,round(terrain.ray_cast(Vector((i,j,150)),Vector((0,0,-1)))[0].z,2))
print('saved project',b.data.filepath)

route('notice',[(35,105),(34.4,100.5),(33.62,100.5)])
route('left corner',[(39,94),(34.3,94),(34.8,105)])
route('right corner',[(41,116),(35.8,116),(34.8,105)])
route('to junction',[(4.5,94),(15.35,94),(15.32,90.56),(16.7,87.77),(17.2,84.13),(19.7,79.43),(20.4,70),(28,70),(28,59)])
route('street overlook',[(17.25,83.46),(21.6,83.46),(23.55,82.61)])
route('workshop entrance',[(34.8,107.6),(27,107.6)],76.43)
route('right to left',[(28,116),(11.6,116),(4.5,116),(4.5,105),(4.5,94),(15.35,94)])
route('upper link',[(11.29,94),(10.69,102.1),(11.8,110.7),(11.53,116)])
route('right foot',[(26.48,116),(26.46,119.63),(23.8,120.12),(23.25,122.9)])
route('door by turn',[(28.65,80),(28.6,83.5),(27.71,82.8)])
route('shop to stair',[(28.96,107.55),(29.45,109.5),(29.47,116),(14,116)],99)

route('upstairs rear walk',[(10,94),(10.63,102),(14.62,103.73)])
route('registry front',[(49,100),(41.3,97.4),(36,94.1),(31,94.1)],76.55)
route('between doors',[(33.9,94),(34.4,100),(34.4,106),(30,107.6),(26.81,107.6)],76.5)
for i in (10,22):
 name,x,y,w,d,h,r=data['lots'][i];r=math.radians(r)
 print('floor',name,[round(terrain.ray_cast(Vector((x+u*math.cos(r)-v*math.sin(r),y+u*math.sin(r)+v*math.cos(r),140)),Vector((0,0,-1)))[0].z,3) for u in [-w/2,0,w/2] for v in [-d/2,0,d/2]])
import hashlib
from pathlib import Path
from mathutils import Vector
base=json.load(open('C_mesh.json'))
def digest(o):
 a=np.empty(3*len(o.data.vertices),np.float32);o.data.vertices.foreach_get('co',a)
 return [hashlib.sha256(a.tobytes()).hexdigest(),list(np.array(o.matrix_world).ravel().astype(float))]
moved=[]
for i,lot in enumerate(data['lots']):
 ob=b.data.objects["B %02d | "%(i+1)+lot[0]]
 now=digest(ob)
 assert base[ob.name][0]==now[0]
 if base[ob.name][1]!=now[1]:moved.append(i+1)
 expected=Vector((lot[1],lot[2],data['levels'][i]))
 a=[ob.matrix_world@v.co for v in ob.data.vertices[:8]]
 ctr=sum(a,Vector())/8
 print('MOVED',i+1,tuple(round(c,2) for c in ctr),lot[0]) if i+1 in (11,23) else None
 assert (expected.xy-ctr.xy).length<0.01
assert moved==[11,23], moved
print('verified changes',moved,'26 buildings')
def stairprofile(y):
 return [round(hit(x,y,79.65)[1].z,2) for x in range(15,26)]
print("left former flight, upper level & registry",stairprofile(94))
print("right flight",stairprofile(116))
assert all(abs(hit(x,116,79.65)[1].z-(74+4.5*(25-x)/10))<.32 for x in range(15,26))
assert b.data.objects["B 11 | Registry"].location.y < -9
print("PASS")

