"""Overlay only revised batches in a new revision. Raw geometry, all other imports and old maps remain untouched."""
from pathlib import Path
import unreal as u
base=Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()/'Tools'
src_script=base/'Slice.py'
c=src_script.read_text(encoding='utf-8-sig')
def patch(a,b):
 global c
 assert c.count(a)==1
 c=c.replace(a,b)
patch("assert inputs,'Empty Slice'", """assert inputs and trial=='02'
revised=src.parent/'Slice02'
changes=(revised/'Ready.txt').read_text().splitlines()
assert all(k in {x.name for x in inputs} for k in changes)
inputs=[revised/f.name if f.name in changes else f for f in inputs]
print('REVISED FBX', changes)
def coords(fn):
    override=root/'Tools'/'Slice01'/fn
    return override if override.exists() else src/fn""")
patch("shutil.copyfile(src/fn,dst/fn)","shutil.copyfile(coords(fn),dst/fn)")
patch("fn=src/('Route_'+code+'.csv')","fn=coords('Route_'+code+'.csv')")
patch("fpath=src/(what+'_'+code+'.csv')","fpath=coords(what+'_'+code+'.csv')")
exec(compile(c,str(src_script),'exec'))
