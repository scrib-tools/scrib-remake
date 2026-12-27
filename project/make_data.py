"""make_data.py: the maintainers' script that wrote data/models.json and data/batches.json from the game census. Contributors never need it."""
import json,re,sys
from collections import OrderedDict
from pathlib import Path
import numpy as np
R=Path(__file__).resolve().parent.parent;sys.path[:0]=[str(R/'pipe')];import core
O=json.loads((R/'morrowind/originals/models.json').read_text());A=core.props();low={k.lower():k for k in O}
P={m.split('\\')[-1][:-4].strip().lower():n for n,m,_,_ in json.loads((R/'morrowind/models.json').read_text())}
def turned(k,o):
    "The largest radius about the upright axis, where the widest ring of the original is a circle (8 corners or more): see pipe/fit.py."
    f=R/f'morrowind/originals/{k}/{k}.obj'
    if not f.exists():return {}
    v=np.array([[float(x) for x in l.split()[1:4]] for l in open(f) if l.startswith('v ')]);r=np.hypot(*(v[:,:2]-(np.array(o['min'])+o['max'])[:2]/2).T);i=r.argmax();p=np.unique(v[np.abs(v[:,2]-v[i,2])<.001][:,:2].round(4),axis=0)
    if len(p)<8:return {}
    c=np.linalg.lstsq(np.c_[2*p,np.ones(len(p))],(p**2).sum(1),rcond=None)[0][:2];q=np.hypot(*(p-c).T);a=np.sort(np.arctan2(*(p-c).T[::-1]));gap=np.diff(np.r_[a,a[0]+2*np.pi]).max()
    return dict(turned=round(float(r[i]),4)) if np.abs(q/q.mean()-1).max()<=.05 and gap<=np.radians(60) else {}
(R/'data').mkdir(exist_ok=True)
if '--turned' in sys.argv: # only that number, into the file as it is
    J=json.loads((R/'data/models.json').read_text());(R/'data/models.json').write_text(json.dumps({k:{**v,**turned(k,v)} for k,v in J.items()},indent=0),newline='\n');sys.exit()
(R/'data/models.json').write_text(json.dumps({k:dict(model=v['model'],triangles=v['triangles'],min=v['min'],max=v['max'],size_mm=v['size_mm'],placed=P.get(k.lower(),0),**turned(k,v)) for k,v in O.items()},indent=0),newline='\n')
OURS=OrderedDict(barrel='Barrels',turned='Bottles, urns, bowls, cups',boxes='Crates, chests, books, sacks',blades='Swords and daggers',weapons='Axes, maces, spears, staffs',furniture='Chairs, shelf, bucket, cutlery',lights='Lamps, sconces, torches',blades_daedric='Daedric and ebony weapons',pots='Pots, redware, wooden bowls',bottles='Wicker bottles, potions, goblets',tableware='Plates, silver, pewter, limeware',candles='Candles and chandeliers',lamps='Lamps and lanterns',tables='Tables and bars')
T=dict(p8_beds='Beds, chairs, stools',p7_storage='Chests and storage',p2_books='Books and scrolls',p3_tools='Tools and small things',p6_fire='Braziers and torches',p10_outdoor='Outdoor things',p13_dwemer='Dwemer things',p14_bones='Bones and shells',p12_cloth='Cloth, rugs, banners',p15_ingredients='Ingredients and food',p11_statues='Statues and shrines',w1_blades='Swords and daggers',w2_hafted='Axes, maces, spears, staffs',w3_ranged='Bows, arrows, throwing weapons')
B=[];used=set();skip={l.split(':')[0].strip() for l in open(R/'work/skipped.txt') if ':' in l}
for f,t in OURS.items():m=[k for k in A if A[k]['file']==f+'.py'];used|=set(m);B.append(dict(id=f,title=t,groups=[[k] for k in m]))
B[-1]['groups']+=[[k] for k in sorted(skip)];used|=skip
MOST=36
for f,t in T.items():
    G=[]
    for l in open(R/f'work/lists/{f}.txt'):
        n=[low[w.strip().lower()] for w in re.split(r'\(\d+\)',re.sub(r'\s+\d+ tri .*','',l)) if w.strip().lower() in low];n=[k for k in dict.fromkeys(n) if k not in used];used|=set(n)
        if n:G.append(n)
    i=f.split('_',1)[1]
    if i in('beds','storage'):B.append(dict(id=i,title=t,groups=G));continue
    N=sum(map(len,G));c=max(1,round(N/MOST+.2));S=[[]]
    for g in G:
        if sum(map(len,S[-1]))+len(g)/2>N/c and len(S)<c:S.append([])
        S[-1].append(g)
    i='blades_more' if i=='blades' else i
    for j,s in enumerate(S,1):B.append(dict(id=i if c==1 else f'{i}_{j}',title=t if c==1 else f'{t}, part {j} of {c}',groups=s))
assert used==set(O),(set(O)-used)
(R/'data/batches.json').write_text(json.dumps(B,indent=0),newline='\n');print(sum(len(g) for b in B for g in b['groups']),[(b['id'],sum(map(len,b['groups']))) for b in B])
