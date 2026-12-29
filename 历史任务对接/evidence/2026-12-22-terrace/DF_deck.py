"""Re-export only bridge batches to a separate folder. Preserve 01 files."""
from pathlib import Path
import sys,bpy
source=Path(__file__).resolve().with_name('DF_export.py')
code=source.read_text(encoding='utf-8-sig')
def patch(a,b):
 global code
 assert code.count(a)==1,a
 code=code.replace(a,b)
patch("dst=root/'CD_Export'/'Slice'","dst=root/'CD_Export'/'Slice02'")
patch("for file in Path('CD_Export/Gate03').glob('*.png'):",'for file in ():')
patch("for k in ('NW','Shore'):",'for k in ():')
patch(" if role=='GateEntry':", """ if n.startswith('Chapel | Bridge and stepped') or n=='C2 | Structural core':
  q=(f[:,2]>.995)&(z>84)&(z<84.06)
  print('REMAP landing',n,q.sum())
  layer[q]=mat('Paving')
 if role=='GateEntry':""")
patch("b.context.view_layer.update()\ng=b.context.evaluated_depsgraph_get()", """deck=s.objects['12  Deck surface'].data
assert len(deck.polygons)==960 and all(face.normal.z<-.98 for face in deck.polygons)
deck.flip_normals()
deck.update()
assert all(face.normal.z>.98 for face in deck.polygons)
print('DECK_FACE_UP',len(deck.polygons),min(face.normal.z for face in deck.polygons))
b.context.view_layer.update()
g=b.context.evaluated_depsgraph_get()""")
sys.argv=sys.argv[:1]+['--','BridgeEntry','BridgeChapel','GroundAbbey']
for o in bpy.context.scene.objects:
 if o.name.startswith(('09  ','BZ Crag | Cascade','CA Water |','17  Field')):
  print('WATER',o.name,[m.name for m in o.data.materials if m])
exec(compile(code,str(source),'exec'))
q=source.parent/'CD_Export'/'Slice02'/'Ready.txt'
q.write_text('BridgeChapel00.fbx\nBridgeEntry00.fbx\nGroundAbbey00.fbx\n')
