"""pack.py [BATCH...] : one zip per finished batch in out/pack/, for a release: the models (.glb), their textures, the licence and a list. Uploads nothing."""
import json,sys,zipfile
from pathlib import Path
R=Path(__file__).resolve().parent.parent;O=R/'out/pack'
READ='''Scrib remake: {title}, {n} models

New models for Morrowind's props and weapons: https://scrib-tools.github.io/scrib-remake/
Made by {by} with {model}. Licence: CC BY-NC 4.0 (LICENSE.txt). Use and change them with credit ("Scrib remake"), never sell them.

meshes/     glTF binary, metres, y up, the original's size and pivot, same path as the original .nif
textures/   NAME.png colour, NAME_n.png normals (DirectX, green down), NAME_spec.png red = metal, green = roughness, blue = occlusion
The .glb names only the colour texture; a game or program has to be told about the other two. Keep both folders side by side.
Not tried in a running game yet: tell us what you find, https://github.com/scrib-tools/scrib-remake/issues
No file of the original game is in here. Not connected to Bethesda or ZeniMax.
'''
def pack(b,M,J):
    K=[k for g in b['groups'] for k in g if k not in M.get('skipped',{})];F=[];gone=[]
    for k in K:
        m=J[k]['model'].replace('\\','/')[:-4]+'.glb';L=[f'meshes/{m}']+[f'textures/remake/{k}{s}.png' for s in('','_n','_spec')]
        gone+=[x for x in L if not (R/'out'/x).exists()];F+=L
    if gone:return f'{b["id"]}: {len(gone)} files missing, not packed: {gone[:3]}'
    O.mkdir(parents=True,exist_ok=True);z=O/f'scrib-remake_{b["id"]}.zip'
    with zipfile.ZipFile(z,'w',zipfile.ZIP_STORED) as Z:
        Z.writestr('README.txt',READ.format(title=b['title'],n=len(K),by=M['by'],model=M['model']));Z.write(R/'LICENSE-MODELS','LICENSE.txt')
        for x in F:Z.write(R/'out'/x,x,compress_type=zipfile.ZIP_DEFLATED if x.endswith('.glb') else None)
    return f'{z.name}: {len(K)} models, {z.stat().st_size>>20} MB'
if __name__=='__main__':
    J=json.loads((R/'data/models.json').read_text())
    for b in json.loads((R/'data/batches.json').read_text()):
        f=R/f'data/made/{b["id"]}.json'
        if f.exists() and (len(sys.argv)<2 or b['id'] in sys.argv[1:]):print(pack(b,json.loads(f.read_text(encoding='utf8')),J),flush=True)
