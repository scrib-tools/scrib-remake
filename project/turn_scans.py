"""turn_scans.py ID...: a copy of a scan turned 90 degrees (grain along x), registered as ID_x."""
import sys,json,cv2,numpy as np
from pathlib import Path
L=Path(__file__).resolve().parent.parent/'tool/library/textures.json';J=json.loads(L.read_text(encoding='utf8'));rows=J if isinstance(J,list) else J.get('textures',J);rows=rows if isinstance(rows,list) else rows
for i in sys.argv[1:]:
    r=next(q for q in (rows if isinstance(rows,list) else rows.values()) if q['id']==i);d=L.parent/'textures';o=d/(i+'_x');o.mkdir(exist_ok=True);n=dict(r,id=i+'_x',folder=i+'_x',maps={},look=r['look']+', turned')
    for k,f in r['maps'].items():
        a=cv2.imread(str(d/r['folder']/f),cv2.IMREAD_UNCHANGED);b=np.rot90(a).copy()
        if k=='Normal':
            m=255 if a.dtype==np.uint8 else 65535;b[...,2]=m-np.rot90(a[...,1]);b[...,1]=np.rot90(a[...,2])   # stored BGR: new x = -old y, new y = old x
        cv2.imwrite(str(o/f),b);n['maps'][k]=f
    if isinstance(rows,list):rows[:]=[q for q in rows if q['id']!=n['id']]+[n]
    else:rows[n['id']]=n
L.write_text(json.dumps(J,indent=1),encoding='utf8')
