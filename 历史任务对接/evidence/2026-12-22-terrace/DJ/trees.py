"""Build reusable local-space linden, cypress and boxwood. All LODs share the same seed, axes and root."""
from mathutils import Vector as V
import bpy as b, math,os,random,json
from pathlib import Path
from math import cos,sin,pi,tau,sqrt
s=b.context.scene;s.unit_settings.system='METRIC';s.unit_settings.scale_length=1
root=Path(__file__).resolve().parents[1]
dst=root/'CD_Export/DJ/Trees';dst.mkdir(parents=True,exist_ok=True)
Z=V((0,0,1));X=V((1,0,0))
def rad(a):return V((cos(a),sin(a),0))
def begin(tag):
 global rng,pos,uv,normal,ind,slot,R
 pos=[];uv=[];normal=[];ind=[];slot=[]
 rng=random.Random(13823+tag*218);R=rng.uniform
def vert(p,n,u,v):
 pos.append(tuple(p));normal.append(tuple(n.normalized()));uv.append((u,v));return len(pos)-1
def tri(a,b,c,i):
 ind.append((a,b,c));slot.append(i)
def tube(line,radii,sides):
 d=(line[-1]-line[0]).normalized()
 x=d.cross(X if abs(d.z)>.74 else Z).normalized()
 v=0
 for i,(p,r) in enumerate(zip(line,radii)):
  w=(line[min(i+1,len(line)-1)]-line[max(i-1,0)]).normalized()
  y=w.cross(x).normalized();x=y.cross(w).normalized()
  if i:v+=(p-line[i-1]).length/2.9
  k=len(pos)
  for j in range(sides+1):
   angle=tau*j/sides
   n=x*cos(angle)+y*sin(angle)
   vert(p+n*(r*(1+.05*cos(angle*4+i*.38))),n,j/sides,v)
  if i:
   a=k-sides-1
   for j in range(sides):
    tri(a+j,a+j+1,k+j+1,0);tri(a+j,k+j+1,k+j,0)
  if i in (0,len(line)-1):
   center=vert(p,-w if not i else w,.5,0)
   u=len(pos)
   for j in range(sides):
    angle=tau*j/sides
    vert(V(pos[k+j]),-w if not i else w,.5+.4*cos(angle),.4*sin(angle))
   for j in range(sides):
    if i:tri(center,u+j,u+(j+1)%sides,0)
    else:tri(center,u+(j+1)%sides,u+j,0)
def card(p,axis,width,L,W,tile,bend,normalBias,level):
 # A shallow arch and a dipped tip keep the silhouette asymmetric.
 d=axis.normalized();across=(width-d*width.dot(d)).normalized()
 if not across.length_squared:return
 side=across.cross(d).normalized()
 if side.z<0:across=-across;side=-side
 h=2 if level==0 else 1
 k=len(pos);jitter=R2(-.15,.15)
 for i in range(h+1):
  t=i/h
  for j in range(h+1):
   a=j/h;v=2*a-1
   pt=p+d*(t*L)+across*((v*.51+jitter*t*t)*W)+side*(L*(.12*(1-v*v)+t*(1-t)*.28))-Z*(t*t*bend*L)
   n=(normalBias+side*.3+across*(v*.34)+Z*.32).normalized()
   vert(pt,n,(tile%4+.018+.964*a)/4,1-(tile//4+.018+.964*(1-t))/4)
  if i:
   z=k+(i-1)*(h+1)
   for j in range(h):
    a=z+j;c=a+h+1
    tri(a,a+1,c+1,1);tri(a,c+1,c,1)
def linden(level):
 main=[V((0,0,-.15)),V((.015,0,.33)),V((-.09,.055,1.35)),V((.085,.02,2.32)),V((.22,-.10,2.95)),V((.26,-.19,3.7)),V((.13,-.25,4.56)),V((-.03,-.11,5.38)),V((-.18,.095,6.6)),V((.12,.19,7.74)),V((.28,.17,8.67))]
 tube(main,[.51,.373,.319,.31,.29,.252,.21,.16,.118,.077,.03],13 if level==0 else 7)
 for j in range(7):
  a=rad(tau*j/7)
  tube([V((0,0,.7)),a*.36+Z*.22,a*.89-Z*.07],[.154,.138,.06],6 if level==0 else 4)
 group=[]
 for i in range(12):
  theta=i*2.399+R(-.18,.18);u=rad(theta);v=rad(theta+pi*.5)
  stage=i/11
  a=main[3+i//2].copy()
  e=u*(R(2.13,2.77)*(1-stage**3))+v*R(-.24,.24)+Z*(5.05+stage*3.43+R(-.29,.26))
  k1=a*.69+e*.31+u*.25+v*R(-.23,.23)-Z*.16
  k2=a*.23+e*.77+v*R(-.3,.31)+u*.19-Z*.43
  w=(1-.44*stage)*.178
  tube([a-u*.065,k1,(k1+k2)*.5+u*.08,k2,e],[w,w*.83,w*.68,w*.44,w*.148],7 if level==0 else 5)
  for j in range(4):
   ori=k2 if j in (1,3) else (k1+k2)*.5
   tip=e+v*([-.89,-.33,.62,.97][j]+R(-.18,.17))+u*R(-.52,.46)+Z*(R(-.48,.31)+(.56 if j in(1,2)else .08))
   joint=ori*.47+tip*.53+v*R(-.17,.17)+u*.20
   tube([ori,joint,tip],[w*.45,w*.32,.018],5 if level==0 else 3)
   group.append((tip,theta+j*.53,R(.79,1.28),i))
 group.extend([(V((.25,.07,8.65)),.68,1.25,10),(V((-.43,.32,8.59)),3.3,1.1,10)])
 for j,(pt,theta,size,branch) in enumerate(group):
  for k in range(14):
   a=theta+k*2.4+R(-.35,.35);u=rad(a);v=rad(a+pi*.5)
   t=(k+.18)/14;h=1.14*t-.19
   tip=pt+(u*sqrt(1-h*h)+Z*h)*size*R(.42,.79)
   lean=R(-.55,.72)
   d=(u*R(.62,1.1)+Z*(h+lean)).normalized()
   spread=v+Z*R(-.87,.84)
   if k%3==1:spread+=Z*1.65
   idx=rng.choice([0,1,2,3] if h<.2 else [1,2,3,4,5,6,7])
   length=size*R(.79,1.45);sag=R(.12,.41)
   if level and k%2==1:continue
   if level==0 and k%2==0:tube([pt,tip],[.025,.011],4)
   card(tip*.68+pt*.32,d,spread,length*(1.18 if level else 1),length*1.1*(1.21 if level else 1),idx,sag,(tip-pt).normalized(),level)
def italian(level):
 line=[V((0,0,-.128)),V((.025,-.014,.52)),V((.035,.02,1.64)),V((.01,.047,3.5)),V((-.04,-.043,5.45)),V((.025,-.053,6.22))]
 tube(line,[.128,.088,.064,.047,.027,.008],8 if level==0 else 5)
 for k in range(78):
  t=(k+.7)/78
  a=k*2.4+R(-.21,.21);u=rad(a);v=rad(a+pi*.5)
  w=.14+.55*pow(sin(pi*(.16+.84*t)),.83)*(1-.29*t)
  z=.35+t*5.32
  p=Z*z+V((.012,.009,0))
  tip=p+u*w*R(.32,.7)+Z*R(.15,.42)
  if level==0 and k%2==0:tube([p,tip],[.016,.008],4)
  for j in range(3):
   h=R(.62,1.08)*(.77 if k>69 else 1)
   tilt=R(.37,.85)*(1-.65*t)
   d=(Z+u*tilt+v*((j-1)*.36)).normalized()
   spread=v+u*.82*(j-1)
   idx=8+rng.randrange(6)
   if level and j==1:continue
   card(p*.46+tip*.54,d,spread,h*(1.08 if level else 1),w*R(1.06,1.30)*(1.18 if level else 1),idx,.06,u+Z*.39,level)
 for i in range(5):
  v=rad(i*tau/5);card(line[-2]+Z*.11,Z+v*.21,v.cross(Z),.94,.31,12,.025,v+Z*.51,level)
def shrub(level):
 tube([Z*(-.055),Z*.198],[.04,.025],5)
 for i in range(13):
  u=rad(i*2.399);p=u*R(.06,.29)+Z*R(.09,.28)
  tube([Z*.07,p],[.021,.009],4)
  for j in range(5):
   v=rad(i*2.39+R(-1.16,1.16));d=v+Z*R(.12,1.72);size=R(.29,.48)
   if level and j%2:continue
   card(p,d,v.cross(Z)+Z*R(-.4,.45),size*(1.14 if level else 1),size,14+i%2,.22,v+Z*.54,level)
def emit(tag,level):
 name=tag+('_Far' if level else '')
 data=b.data.meshes.new(name);data.from_pydata(pos,[],ind);data.update()
 for n in ('Twig','Fan'):
  mat=b.data.materials.get(n) or b.data.materials.new(n)
  data.materials.append(mat)
 data.polygons.foreach_set('material_index',slot);data.polygons.foreach_set('use_smooth',[True]*len(ind))
 data.normals_split_custom_set_from_vertices(normal)
 tx=data.uv_layers.new(name='Base')
 tx.data.foreach_set('uv',[v for f in ind for j in f for v in uv[j]])
 assert not data.validate(clean_customdata=False),name
 assert min(t.area for t in data.polygons)>1e-9
 for ob in b.context.selected_objects:ob.select_set(False)
 obj=b.data.objects.new(name,data);s.collection.objects.link(obj);obj.select_set(True);b.context.view_layer.objects.active=obj;b.context.view_layer.update()
 assert 'FINISHED'in b.ops.export_scene.fbx(filepath=str(dst/(name+'.fbx')),use_selection=True,axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_UNITS',bake_anim=False,object_types={'MESH'},use_triangles=True,mesh_smooth_type='FACE',use_tspace=True)
 result[name]=dict(faces=len(ind),w=max(obj.dimensions.x,obj.dimensions.y),h=max(v[2] for v in pos),zmin=min(v[2] for v in pos))
 print('DJ_PLANT',name,result[name],flush=True)
result={}
for i,(tag,fn) in enumerate([('DJLinden',linden),('DJCypress',italian),('DJBox',shrub)]):
 for level in [0,1]:
  begin(i);R2=random.Random(15028).uniform;fn(level);emit(tag,level)
(dst/'Dimensions.json').write_text(json.dumps(result,indent=2))

