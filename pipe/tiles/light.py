"""light.py [tex]: the house for the games, as a mod folder: work/tiles/mod/Data Files/{meshes/hl,textures/remake/hlaalu,hlaalu_house.esp}, and placed.json = what stands where, in the house's own frame (units, turn in degrees as Morrowind has it).
Models: the light pieces of kit.py, the room of house_model.py as one, the door by itself (turns on its hinge). Sheets for PBR shaders: _nh = normals with height in alpha, _spec = metal, roughness, shade.
Glass is two layers on the same faces: glass_tint multiplies what is behind it (41 = destination colour, zero), glass over it is the surface itself (237 = plain blend). One blended layer cannot colour a bright street seen from a dark room."""
import os,sys,json,struct;os.environ['HL_LIGHT']='1'
from pathlib import Path;import numpy as np,cv2 as cv
R=Path(__file__).resolve().parents[2];sys.path[:0]=[str(R/'pipe/tiles'),str(R/'pipe'),str(R/'work/tiles')]
import nif,dds,kit,hlaalu as H,house_model as M;from shape import Tile
OUT=R/'work/tiles/mod/Data Files';S=R/'out/textures/remake/hlaalu';SHEET=lambda m:kit.SHEETS.get(m,m)
def model(name,parts,used):
    "parts: material -> (mesh, tint or None)."
    kids=[];parts=[q for m,v in parts.items() for q in([('glass_tint',v)] if m=='glass' else [])+[(m,v)]]
    for m,(a,t) in parts:
        if m[:5]=='cloth':n=len(a['v']);a=dict(v=np.concatenate([a['v'],a['v']-.3*a['n']]),n=np.concatenate([a['n'],-a['n']]),uv=np.concatenate([a['uv']]*2),f=np.concatenate([a['f'],a['f'][:,::-1]+n]));t=None if t is None else np.concatenate([t,t])     # one sheet, seen from both sides
        n=len(a['v']);assert max(n,len(a['f']))<65536,(name,m,n);used.add(SHEET(m));c=np.ones((n,4),'<f4')
        if t is not None:c[:,:3]=t
        g=dict(v=a['v'].astype('<f4'),n=a['n'].astype('<f4'),c=c,uv=np.stack([a['uv'][:,0],1-a['uv'][:,1]],1).astype('<f4')[None],f=a['f'])
        props=[nif.new('NiTexturingProperty',maps=[dict(tex=nif.new('NiSourceTexture',file=f'textures\\remake\\hlaalu\\{SHEET(m)}.dds',mip=1))]+[None]*6),nif.new('NiMaterialProperty',flags=1,shine=0.,**(dict(ambient=(0,0,0),diffuse=(0,0,0),emissive=(1,1,1)) if m=='glass_tint' else {}))]+([nif.new('NiAlphaProperty',flags=dict(glass=237,glass_tint=41)[m])] if m[:5]=='glass' else [])     # the tint is self-lit: how much passes does not hang on the light in the room
        kids.append(nif.new('NiTriShape',name=m,flags=4,props=props,data=nif.new('NiTriShapeData',mesh=g)))
    f=OUT/f'meshes/hl/{name}.nif';f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(nif.dump(nif.new('NiNode',name=name,flags=12,kids=kids)));return sum(len(a['f']) for _,(a,_) in parts)
def record(tag,**k):
    b=b''.join(t.encode()+struct.pack('<I',len(d))+d for t,d in k.items());return tag.encode()+struct.pack('<III',len(b),0,0)+b
def plugin(names,door):
    z=lambda s:s.encode('latin1')+b'\0';L=[record('STAT',NAME=z(n),MODL=z(f'hl\\{n}.nif')) for n in names]+[record('DOOR',NAME=z(door),MODL=z(f'hl\\{door}.nif'),FNAM=z('Door'),SNAM=z('Door Heavy Open'),ANAM=z('Door Heavy Close'))]
    h=record('TES3',HEDR=struct.pack('<fI32s256sI',1.3,0,b'scrib-remake',b'The Hlaalu house: inside and outside in one',len(L)));(OUT/'hlaalu_house.esp').write_bytes(h+b''.join(L))
def sheet(n):
    f=OUT/f'textures/remake/hlaalu/{n}.dds'
    if n[:5]=='glass':                                              # old bottle glass: dark green as Morrowind's (its tx_glass_amber_02 is green, 29 41 29, with ochre flecks), wavy, a few bubbles; one sees through it
        g=np.random.default_rng(5);N=512;y,x=np.mgrid[:N,:N]*2*np.pi/N;w=lambda k,s:sum(np.cos(a*x+b*y+p) for a,b,p in zip(g.integers(-k,k+1,s),g.integers(-k,k+1,s),g.uniform(0,6.28,s)))/np.sqrt(s/2)
        big,mid,och=w(3,9),w(8,14),np.clip(w(5,12)-1.3,0,.45);h=.6*big+.25*mid
        for a,b,r in zip(g.integers(0,N,46),g.integers(0,N,46),g.uniform(2,6,46)):d=np.hypot((np.arange(N)[None]-a+N/2)%N-N/2,((np.arange(N)[:,None]-b+N/2)%N-N/2)*.7);h=h+.35*np.exp(-(d/r)**2)
        dx,dy=[(np.roll(h,-1,i)-np.roll(h,1,i))*5. for i in(1,0)];n_=np.dstack([-dx,dy,np.ones((N,N))]);n_/=np.linalg.norm(n_,axis=2,keepdims=True);v=1+.10*big+.06*mid
        c=np.dstack([np.clip(k*v*(1-och)+o*och,0,255) for k,o in zip((44,74,42),(104,84,34))]+[np.clip(182-10*big,0,255)])
        if n=='glass_tint':dds.write(f,np.clip(c[...,:3]*240/74,0,255),'BC1','colour');return n     # the glass's own colour, as bright as its green can be
        dds.write(f,c,'BC3','colour');dds.write(f.with_name(n+'_spec.dds'),np.dstack([0*x,0*x+30+10*np.clip(mid,0,2),0*x+255]),'BC1','data');dds.write(f.with_name(n+'_n.dds'),n_*127.5+127.5,'BC5','normal');return n
    if n=='cloth_w':import hanging as G;G.sheets(dds.write,f.parent);return n
    if n[:5]=='cloth':
        y,x=np.mgrid[:512,:512];w=.86+.07*np.sin(x*np.pi/2)*np.sin(y*np.pi/4)+.07*np.sin(y*np.pi/2);c=np.array((112,54,36) if n[-1]=='a' else (158,122,70));dds.write(f,np.clip(w[...,None]*c,0,255),'BC1','colour');dds.write(f.with_name(n+'_spec.dds'),np.dstack([0*x,0*x+240,0*x+255]),'BC1','data');return n
    rd=lambda s,k=cv.IMREAD_COLOR:cv.imread(str(S/f'{n}{s}.png'),k);src=[p for p in S.glob(f'{n}*.png')]
    if f.exists() and f.stat().st_mtime>max(p.stat().st_mtime for p in src):return n+' kept'
    dds.write(f,rd('')[...,::-1],'BC1','colour');dds.write(f.with_name(n+'_spec.dds'),rd('_spec')[...,::-1],'BC1','data');N=rd('_n')[...,::-1]
    if (S/f'{n}_h.png').exists():h=rd('_h',cv.IMREAD_UNCHANGED);h=cv.resize(h,N.shape[1::-1]) if h.shape!=N.shape[:2] else h;dds.write(f.with_name(n+'_nh.dds'),np.dstack([N,h/257.]),'BC3','normal')
    else:dds.write(f.with_name(n+'_n.dds'),N,'BC5','normal')
    return n
def furniture(cell="Balmora, Dralcea Arethi's House"):
    "The cell's own things with their record names: (id, model, place, turn)."
    src=(R/'work/tiles/shells.py').read_text().split('B=[(rec')[0].replace("if 'door' in q:inn[nm]+=1","\n                            if 'door' in q:inn[nm]+=1\n                            if nm==CELL_ and 'p' in q:KEEP_.append(q)");g=dict(CELL_=cell,KEEP_=[]);exec(src,g);return g['KEEP_'],g['rec']
def main():
    kit.build();plans=dict(house=kit.Plan(**kit.ARETHI),long=kit.Plan(**kit.ATHREN));used=set();n={};names=sorted({k for p in plans.values() for k,*_ in p.L})
    for k in names:n[k]=model('hl_'+k,kit.tinted(k),used)
    a,_=M.house();n['room']=model('hl_room',{m:(q,None) for m,q in kit.reduce(a,.12).done().items()},used);D=M.leaf(0.);h=np.array([-4.,-61.2,0]);n['door']=model('hl_door',{m:({**q,'v':q['v']-h},None) for m,q in D.done().items()},used)
    import hanging as G;n['hanging']=model('hl_hanging',{m:(q,None) for m,q in G.hanging().done().items()},used);plugin(['hl_'+k for k in names]+['hl_room','hl_hanging'],'hl_door');P={}
    for w,p in plans.items():P[w]=[('hl_'+k,[float(x) for x in at],90.*t) for k,at,t,_ in p.L]
    P['house']+=[('hl_room',[0,0,0],0.),('hl_door',[M.DOOR[0]-61.2,-256+4.,128.],90.)]
    json.dump(dict(placed=P,used=sorted(used),triangles=n),open(OUT.parent/'placed.json','w'));t={w:sum(n[k[3:]] for k,*_ in L) for w,L in P.items()};print('triangles',t,'room',n['room'],'door',n['door']);print('sheets',sorted(used));return used
if __name__=='__main__':
    used=main() if 'tex' not in sys.argv else json.load(open(OUT.parent/'placed.json'))['used']
    if 'tex' in sys.argv:
        from concurrent.futures import ProcessPoolExecutor as E
        with E(4) as p:
            for r in p.map(sheet,used):print(r,flush=True)
