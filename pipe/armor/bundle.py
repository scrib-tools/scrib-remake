"""Packs the finished pieces of data/armor.json for a release: out/pack/scrib-remake_armor_ID.zip (.glb and .png) and one zip for each game in out/pack/<game>/. What fails give.py's check is not packed. Uploads nothing."""
import json,os,sys,zipfile
from pathlib import Path
import folders
R=folders.ROOT;sys.path[:0]=[str(R/'pipe'),str(R/'project')];import give,importlib.util as iu
_s=iu.spec_from_file_location('project_pack',R/'project/pack.py');P=iu.module_from_spec(_s);_s.loader.exec_module(P) # the texts of the prop packages
WORN="""
A worn piece: it replaces the male model of this armour ({title}). Women still wear the original, and so does the piece when it lies on the ground: those two models are not made yet.
Look at the arm holes: ours are open, the original's shoulders were closed. If you see a gap at the shoulder without pauldrons, please tell us.
"""
GLTF="""Scrib remake: {title}

NOT TRIED IN A RUNNING GAME. Tell us what you see: https://github.com/scrib-tools/scrib-remake/issues

meshes/     glTF binary, metres, y up, with the original's bones and weights. NAME.glb is the full model, NAME_far1 to NAME_far3 are for {far} metres and farther.
            The cloth is a mesh of its own in the same file ("scarf"), so a game can let it move.
textures/   NAME.png colour, NAME_n.png normals (DirectX, green down), NAME_spec.png red = metal, green = roughness, blue = occlusion

Made by {by} with {model}. Licence: CC BY-NC 4.0 (LICENSE.txt). Use and change it with credit ("Scrib remake"), never sell it.
The body it was cut on is MakeHuman's (CC0) and is not in here. No file of the original game is in here. Not connected to Bethesda or ZeniMax.
"""
def main():
    a=next(x for x in json.loads((R/'data/armor.json').read_text(encoding='utf8')) if x['name']==give.K);b=give.check()
    if b:print('\n'.join(b));return 1
    mb={};O=R/'out/pack';O.mkdir(parents=True,exist_ok=True)
    def zip_(z,text,F):
        z.parent.mkdir(parents=True,exist_ok=True)
        with zipfile.ZipFile(z,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as Z:
            Z.writestr('README.txt',text);Z.write(R/'LICENSE-MODELS','LICENSE.txt')
            for f,n in F:Z.write(f,n)
        print(z.name,z.stat().st_size>>20,'MB');return max(1,round(z.stat().st_size/2**20))
    m=give.MODEL[:-4];mb['models']=zip_(O/f"scrib-remake_armor_{a['id']}.zip",GLTF.format(**{**a,'far':', '.join(map(str,a['far']))}),[(give.GLB/'meshes'/(m+s+'.glb'),f'meshes/{m}{s}.glb') for s in('','_far1','_far2','_far3')]+[(R/f'out/textures/remake/{give.K}{s}.png',f'textures/remake/{give.K}{s}.png') for s in('','_n','_spec')])
    for g,(name,how) in P.GAME.items():
        s=('',) if g=='mge-xe' else ('','_n','_spec');how=how.replace(' Then make the distant land of MGE XE again.','').replace(' Far levels are inside the models.',' The model is the first far level, because this engine bends worn things on the processor.').replace(', NAME_nh.dds the same with height in alpha (parallax)','')
        text=P.GREAD.format(game=name,how=how+'\n'+WORN.format(title=a['title']),title=a['title'],n=1,by=a['by'],model=a['model'],left='').replace(', 1 models','').replace(" NAME_dist.nif is OpenMW's far model.",'');mb[g]=zip_(O/g/f"scrib-remake_armor_{a['id']}_{g}.zip",text,[(give.OUT/g/'meshes'/give.MODEL,'meshes/'+give.MODEL)]+[(give.OUT/g/f'textures/remake/{give.K}{x}.dds',f'textures/remake/{give.K}{x}.dds') for x in s])
    f=R/'data/armor.json';D=json.loads(f.read_text(encoding='utf8'));next(x for x in D if x['name']==give.K)['mb']=mb;f.write_text(json.dumps(D,indent=1)+'\n',encoding='utf8',newline='\n')
if __name__=='__main__':sys.exit(main())
