"""pack.py [BATCH...] [--games] : one zip per finished batch in out/pack/, for a release: the models (.glb), their textures, the licence and a list.
--games: the same for OpenMW and MGE XE instead, out of what export.py made, in out/pack/<game>/. Uploads nothing."""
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
GAME={'openmw-pbr':('OpenMW with PBR shaders','''Install: unpack into a folder of its own and add it as a data folder, below everything it should replace. Needs OpenMW and the shaders of https://github.com/wareya/OpenMW-PBR.
settings.cfg, section [Shaders]: auto use object normal maps = true, auto use object specular maps = true
NAME_n.dds normals (DirectX, green down), NAME_nh.dds the same with height in alpha (parallax), NAME_spec.dds red = metal, green = roughness, blue = shade
Do not mix with the plain OpenMW package: _spec means something else there.'''),
'openmw':('OpenMW as it is','''Install: unpack into a folder of its own and add it as a data folder, below everything it should replace.
settings.cfg, section [Shaders]: auto use object normal maps = true, auto use object specular maps = true
NAME_n.dds normals, NAME_nh.dds the same with height in alpha (parallax), NAME_spec.dds colour of the shine with its sharpness in alpha. Not for PBR shaders.'''),
'mge-xe':('Morrowind with MGE XE','''Install: unpack into Data Files, or add it with a mod manager. Then make the distant land of MGE XE again.
The shade is painted into the colour, because this engine has no maps for it. Far levels are inside the models.''')}
GREAD='''Scrib remake for {game}: {title}, {n} models

NOT TRIED IN THE GAME. The files were only checked by a program. Tell us what you see, good or bad: https://github.com/scrib-tools/scrib-remake/issues

{how}

meshes/ and textures/ belong side by side. NAME_dist.nif is OpenMW's far model.
{left}Made by {by} with {model}. Licence: CC BY-NC 4.0 (LICENSE.txt). Use and change them with credit ("Scrib remake"), never sell them.
Pictures and the other packages: https://scrib-tools.github.io/scrib-remake/
No file of the original game is in here. Not connected to Bethesda or ZeniMax.
'''
def games(b,M):
    import export,core;P=core.props()
    A=[k for g in b['groups'] for k in g if k not in M.get('skipped',{})];K=[k for k in A if not export.gone(k)];no=[k for k in A if export.gone(k)];o=[];held=[k for k in K if export.check(k,P[k])];K=[k for k in K if k not in held] # what fails the check never goes out
    if not K:return f'{b["id"]}: nothing for the games, all carry a flame, a light or movement'
    for g,(name,how) in GAME.items():
        F=[]
        for k in K:p=export.place(k);F+=[f'meshes/{p}.nif']+[x for x in [f'meshes/{p}_dist.nif']+[f'textures/remake/{k}{s}.dds' for s in('_n','_nh','_spec')] if (export.OUT/g/x).exists()]+[f'textures/remake/{k}.dds']
        gone=[x for x in F if not (export.OUT/g/x).exists()]
        if gone:return f'{b["id"]}: {len(gone)} files missing, not packed: {gone[:3]}'
        z=O/g/f'scrib-remake_{b["id"]}_{g}.zip';z.parent.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as Z:
            Z.writestr('README.txt',GREAD.format(game=name,how=how,title=b['title'],n=len(K),by=M['by'],model=M['model'],left=f'Left out, because the original carries a flame, a light or movement that ours would lose: {", ".join(no)}\n' if no else '')+(f'Held back, because the check of size or texture places found a fault: {", ".join(held)}\n' if held else ''));Z.write(R/'LICENSE-MODELS','LICENSE.txt')
            for x in F:Z.write(export.OUT/g/x,x)
        o.append(f'{g} {z.stat().st_size>>20} MB')
    return f'{b["id"]}: {len(K)} models, {len(no)} left out, {len(held)} held back, '+', '.join(o)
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
    J=json.loads((R/'data/models.json').read_text());sys.path.insert(0,str(R/'project'));gm='--games' in sys.argv;W=[a for a in sys.argv[1:] if a[0]!='-']
    for b in json.loads((R/'data/batches.json').read_text()):
        f=R/f'data/made/{b["id"]}.json'
        if f.exists() and (not W or b['id'] in W):print((lambda m:games(b,m) if gm else pack(b,m,J))(json.loads(f.read_text(encoding='utf8'))),flush=True)
