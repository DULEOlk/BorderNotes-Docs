import bpy as b,numpy as np,json,math,itertools
from mathutils import Vector
s=b.context.scene;dg=b.context.evaluated_depsgraph_get()
data=json.load(open('blocksC.json'))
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
route('rise',[(29,89),(28,79),(28,59),(27,54)],110)
route('loop',[(37,116),(4.5,116),(4,110),(4,99),(5,94),(35,94)])
route('Gate_to_tree',[(87,154.6),(87,139),(82,130),(66,115),(61,111)],78)
route('board',[(56,110),(47,107),(47,103.6)])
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

