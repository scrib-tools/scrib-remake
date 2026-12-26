"""setup.py [DATA_FILES] [--check-only]: makes this folder ready. Python packages, the shape and paint kit (MIT), the photo-scanned materials (CC0, 1.7 GB), and the
original models out of your own copy of Morrowind. Run it again after an error: it goes on where it stopped. --check-only: packages and kit, what the server needs."""
import os,subprocess as sp,sys,json
from pathlib import Path
R=Path(__file__).resolve().parent.parent;KIT='https://github.com/genesisdone/realistic-model-remaster';AT='8b53d075d2087798622d6ee1347b39c32a078899'
TURNED=['bark_brown_01','rough_wood','weathered_planks']
def run(*a,cwd=R):
    if sp.run([str(x) for x in a],cwd=cwd).returncode:raise SystemExit('stopped at: '+' '.join(map(str,a))[:200])
def game():
    G=['C:/Program Files (x86)/Steam/steamapps/common/Morrowind','C:/GOG Games/Morrowind','C:/Program Files (x86)/GOG Galaxy/Games/Morrowind','C:/Program Files (x86)/Bethesda Softworks/Morrowind','~/.steam/steam/steamapps/common/Morrowind','~/.local/share/Steam/steamapps/common/Morrowind']
    for g in G:
        p=Path(g).expanduser()/'Data Files'
        if (p/'Morrowind.bsa').exists():return p
def main():
    if sys.version_info<(3,11):sys.exit('Python 3.11 or newer is needed')
    only='--check-only' in sys.argv;a=[x for x in sys.argv[1:] if not x.startswith('--')];run(sys.executable,'-m','pip','install','-q','-r','requirements.txt')
    if not (R/'tool/kit/kit.py').exists():
        (R/'tool').mkdir(exist_ok=True);run('git','init','-q',cwd=R/'tool');run('git','fetch','-q','--depth','1',KIT,AT,cwd=R/'tool');run('git','checkout','-q','FETCH_HEAD',cwd=R/'tool')
    for d in('work','props','out'):(R/d).mkdir(exist_ok=True)
    if only:return print('ready for shape checks')
    L=R/'tool/library';have=lambda:{q['id'] for q in json.loads((L/'textures.json').read_text(encoding='utf8'))} if (L/'textures.json').exists() else set()
    if not set(json.loads((R/'data/scans.json').read_text()))<=have():
        run(sys.executable,L/'library.py','starter')
        for i in json.loads((R/'data/scans.json').read_text()):
            if i not in have() and not i.endswith('_x'):run(sys.executable,L/'library.py','get-texture',i)
        run(sys.executable,R/'project/turn_scans.py',*[i for i in TURNED if i+'_x' not in have()])
    O=R/'morrowind/originals/models.json'
    if not O.exists():
        d=Path(a[0]) if a else game()
        if not d or not (d/'Morrowind.bsa').exists():sys.exit('Morrowind not found. Run: python project/setup.py "<your Morrowind>/Data Files"')
        l=R/'work/list.txt';M=json.loads((R/'data/models.json').read_text());l.write_text('\n'.join(m['model'] for m in M.values())+'\n');run(sys.executable,'morrowind/extract.py',d,R/'morrowind/originals',l);(R/'work/game.txt').write_text(str(d),encoding='utf8')
    n=len(json.loads(O.read_text()));N=len(json.loads((R/'data/models.json').read_text()));print(f'ready: {n} of {N} original models read'+('' if n==N else '. The missing ones need Tribunal and Bloodmoon; choose batches without them.'))
main()
