"""Adjust just the last standing position at the church; retain source CSV and indices."""
import csv,sys,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src=root.parent/'CD_Export'/'Slice';dest=root/'Tools'/('Slice'+sys.argv[1])
for suffix in ('','_Tour'):
    path=src/('Route'+suffix+'.csv')
    marks=src/('Anchors'+suffix+'.csv')
    lines=path.read_text(encoding='utf-8-sig').splitlines()
    anchors=marks.read_text(encoding='utf-8-sig').splitlines()
    index=next(i for i,row in enumerate(anchors) if row.startswith('Chapel,'))
    fields=anchors[index].split(',')
    id=int(fields[-1])
    print(path.name,'Chapel',id,'door',lines[id+1])
    px,py,pz=map(float,lines[id+1].split(','))
    assert abs(px-41.53)<.02 and abs(py-2.)<.02
    # Re-space both 1.4 m approaches. Avoid both the door hardware and the two small treads.
    for sign in (-1,1):
        stop=id+1
        j=stop
        while True:
            j+=sign
            x,y,z=map(float,lines[j].split(','))
            if x>=43.05:break
            assert abs(y-2.)<.02 and abs(j-stop)<20
        for k in range(stop,j,sign):
            q=42.06+(x-42.06)*abs(k-stop)/abs(j-stop)
            lines[k]=f'{q:.5f},2.00000,96.14000'
    fields[1:4]=lines[id+1].split(',')
    anchors[index]=','.join(fields)
    print('player',lines[id+1])
    (dest/path.name).write_text('\n'.join(lines)+'\n',encoding='utf-8')
    (dest/marks.name).write_text('\n'.join(anchors)+'\n',encoding='utf-8')
