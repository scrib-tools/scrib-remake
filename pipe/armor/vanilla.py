"""Reads one piece of the original game out of your own copy: its shape and textures for the pictures, its skeleton and weights for ours. Nothing of it goes into git."""
import json,sys,types,importlib.util,numpy as np
import folders;sys.path[:0]=[str(folders.ROOT/'pipe')];import nif
def data():
    "The game's archives. setup.py wrote down where they are; else ARMOR_DATA names the folder."
    import os
    f=folders.ROOT/'work/game.txt';d=os.environ.get('ARMOR_DATA') or (f.read_text(encoding='utf8').strip() if f.exists() else '')
    if not d:raise SystemExit('Run once: python project/setup.py "<your Morrowind>/Data Files"')
    m=types.ModuleType('extract');exec(compile((folders.ROOT/'morrowind/extract.py').read_text(encoding='utf8').rsplit('\nmain()',1)[0],'extract.py','exec'),m.__dict__);return m,m.Data(d)
def tree(model):_,D=data();return nif.load(D.read('meshes\\'+model))
def pictures(model,name):
    "The original as OBJ and PNG in morrowind/originals/NAME, for the picture maker."
    o=folders.ROOT/'morrowind/originals'/name
    if (o/f'{name}.obj').exists():return
    m,D=data();S=m.shapes(m.nif(D.read('meshes\\'+model)));o.mkdir(parents=True,exist_ok=True);t=[f'mtllib {name}.mtl'];q=[];b=1
    for i,s in enumerate(S):
        n,im=D.texture(s['tex']);im.save(o/(n+'.png'));q+=[f'newmtl m{i}','Kd .8 .8 .8',f'map_Kd {n}.png'];t.append(f'g s{i}\nusemtl m{i}')
        t+=['v %.5f %.5f %.5f'%tuple(x*m.M) for x in s['v']]+['vt %.5f %.5f'%(a,1-c) for a,c in s['uv']]+['vn %.4f %.4f %.4f'%tuple(x) for x in s['n']]+['f '+' '.join(f'{int(a)+b}/{int(a)+b}/{int(a)+b}' for a in r) for r in s['f']];b+=len(s['v'])
    (o/f'{name}.obj').write_text('\n'.join(t));(o/f'{name}.mtl').write_text('\n'.join(q))
