"""The finished piece in the files each game reads, in out/games/<game>/ like project/export.py, and as .glb with bones for everything else (out/armor/). Then every file is read back and checked.
A worn piece has no far levels in either game (both hang plain shapes named after the slot on the skeleton): OpenMW takes the full mesh, Morrowind with MGE XE, which bends it on the processor, the first far level. The cloth is a shape of its own in the same file."""
import json,struct,sys
from pathlib import Path
import numpy as np,folders
sys.path[:0]=[str(folders.ROOT/'pipe'),str(folders.ROOT/'project')];import nif,dds,export,skin,levels
W=folders.WORK;J=levels.J;K=J['name'];M=nif.M;OUT=folders.ROOT/'out/games';GLB=folders.ROOT/'out/armor';LEVEL={'openmw-pbr':0,'openmw':0,'mge-xe':1};SHEET={'mge-xe':2048} # a 32-bit program: a smaller sheet
# How far a piece may leave the original's box, in metres. Its ends meet other pieces (arms at the sides, greaves below), so they keep their place; front and back may stand out where rings and straps are made that the original only painted; cloth hangs freely.
ENDS,FACES,CLOTH=.005,.020,.040
MODEL=J['original'].replace('\\','/').lower()
def read(i):
    "Level i: [(name, mesh, weights)]."
    Z=np.load(W/'levels.npz');Q=np.load(W/'weights.npz');return [(k,{a:Z[f'{k}_{i}_{a}'] for a in('v','uv','n','f')},Q[f'{k}_{i}_w']) for k in('armor','cloth') if f'{k}_{i}_v' in Z],[str(b) for b in Q['bones']]
def model(i):
    "The .nif tree: the skeleton's nodes by name, and under it the shapes."
    t,B,bind,_=skin.skeleton(J['original']);at={}
    def node(b):n=nif.new('NiNode',name=b['name'],flags=b['flags'],t=b['t'],r=b['r'],s=b['s']);at[b['name']]=n;n['kids']=[node(c) for c in b['kids'] if c and c['type']=='NiNode'];return n
    r=node(t);home=at[J['slot'].split()[-1]];P,N=read(i);assert N==B;kids=[]
    for j,(k,m,w) in enumerate(P):
        x=export.shape(m,f"{J['slot']} {j}",export.looks(K));v=x['data']['mesh']['v'];q=[];u=[]
        for b,n in enumerate(B):
            c=np.nonzero(w[:,b]>0)[0]
            if not len(c):continue
            R,T,s=bind[n];p=s*(v[c]@R.T)+T;mid=(p.min(0)+p.max(0))/2;u.append(at[n]);q.append(dict(r=R,t=T,s=s,centre=mid,radius=float(np.linalg.norm(p-mid,axis=1).max()),i=c,w=w[c,b]))
        x['skin']=nif.new('NiSkinInstance',root=r,bones=u,data=nif.new('NiSkinData',bones=q));kids.append(x)
    home['kids']=list(home['kids'])+kids;return r
def glb(i,path,tex):
    "One node per shape, metres, y up, with bones: the cloth is a mesh of its own, so a game can let it move."
    t,B,bind,_=skin.skeleton(J['original']);P,_=read(i);b=b'';view=[];acc=[];C=np.array([[1,0,0],[0,0,1],[0,-1,0.]]);y=lambda a:(a@C.T).astype('<f4');mat=lambda R,T:np.block([[R,T[:,None]],[np.zeros((1,3)),np.ones((1,1))]])
    def put(a,ty,tg=None,box=False):
        nonlocal b
        view.append(dict(buffer=0,byteOffset=len(b),byteLength=a.nbytes,**(dict(target=tg) if tg else {})));acc.append(dict(bufferView=len(view)-1,componentType={'f4':5126,'u2':5123,'u4':5125}[a.dtype.str[1:]],count=len(a),type=ty,**(dict(min=a.min(0).tolist(),max=a.max(0).tolist()) if box else {})));b+=a.tobytes();b+=b'\0'*(-len(b)%4);return len(acc)-1
    # a bone rests where the skin was bound: the inverse of its bind matrix, turned to y up, in metres
    inv={n:mat(C@np.linalg.inv(R*s)@C.T,-C@np.linalg.inv(R*s)@T*M) for n,(R,T,s) in bind.items()};up={}
    def walk(n,p):
        for c in n['kids']:
            if c and c['type']=='NiNode':
                if c['name'] in inv:up[c['name']]=p
                walk(c,c['name'] if c['name'] in inv else p)
    walk(t,None);nodes=[];ix={n:i for i,n in enumerate(B)}
    for n in B:L=inv[n] if up[n] is None else np.linalg.inv(inv[up[n]])@inv[n];nodes.append(dict(name=n,matrix=[float(x) for x in L.T.ravel()]))
    for n in B:
        k=[ix[c] for c in B if up[c]==n]
        if k:nodes[ix[n]]['children']=k
    ibm=put(np.stack([np.linalg.inv(inv[n]).T for n in B]).astype('<f4').reshape(-1,16),'MAT4');meshes=[]
    for k,m,w in P:
        o=np.argsort(-w,1)[:,:4];g=np.take_along_axis(w,o,1);o=np.where(g>0,o,0);g=(g/g.sum(1,keepdims=True)).astype('<f4');A=dict(POSITION=put(y(m['v']),'VEC3',34962,True),NORMAL=put(y(m['n']),'VEC3',34962),TEXCOORD_0=put(np.stack([m['uv'][:,0],1-m['uv'][:,1]],1).astype('<f4'),'VEC2',34962),JOINTS_0=put(o.astype('<u2'),'VEC4',34962),WEIGHTS_0=put(g,'VEC4',34962));n='scarf' if k=='cloth' and 'scarf' in J['cloth'] else K;meshes.append(dict(name=n,primitives=[dict(attributes=A,indices=put(m['f'].astype('<u4').reshape(-1),'SCALAR',34963),material=0)]));nodes.append(dict(name=n,mesh=len(meshes)-1,skin=0))
    base=len(B);D=json.dumps(dict(asset=dict(version='2.0',generator='scrib-remake'),scene=0,scenes=[dict(nodes=[ix[n] for n in B if up[n] is None]+list(range(base,len(nodes))))],nodes=nodes,skins=[dict(joints=list(range(base)),inverseBindMatrices=ibm)],meshes=meshes,materials=[dict(name=K,pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0.,roughnessFactor=1.))],textures=[dict(source=0,sampler=0)],samplers=[dict(wrapS=33071,wrapT=33071)],images=[dict(uri=tex)],accessors=acc,bufferViews=view,buffers=[dict(byteLength=len(b))])).encode();D+=b' '*(-len(D)%4);path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(D)+len(b))+struct.pack('<I4s',len(D),b'JSON')+D+struct.pack('<I4s',len(b),b'BIN\0')+b)
def check_glb(f):
    "Reads a .glb back: at rest every bone must leave the skin where it is, and the weights must be whole."
    b=f.read_bytes();n=struct.unpack_from('<I',b,12)[0];D=json.loads(b[20:20+n]);B=b[28+n:];bad=[]
    def get(i):a=D['accessors'][i];v=D['bufferViews'][a['bufferView']];c=dict(SCALAR=1,VEC2=2,VEC3=3,VEC4=4,MAT4=16)[a['type']];return np.frombuffer(B,{5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']],a['count']*c,v['byteOffset']).reshape(-1,c)
    N=D['nodes'];G={}
    def go(i,P):
        G[i]=P@np.array(N[i].get('matrix',np.eye(4).ravel())).reshape(4,4).T
        for c in N[i].get('children',()):go(c,G[i])
    for i in D['scenes'][0]['nodes']:go(i,np.eye(4))
    if len(G)!=len(N):bad.append('a node hangs nowhere')
    k=D['skins'][0];I=get(k['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1)
    if max(abs(G[j]@m-np.eye(4)).max() for j,m in zip(k['joints'],I))>1e-4:bad.append('bones do not rest where the skin was bound')
    for m in D['meshes']:
        a=m['primitives'][0]['attributes'];w=get(a['WEIGHTS_0'])
        if abs(w.sum(1)-1).max()>1e-5 or get(a['JOINTS_0']).max()>=len(k['joints']) or get(m['primitives'][0]['indices']).max()>=len(w):bad.append('weights or corners')
    if not (f.parent/D['images'][0]['uri']).resolve().name==K+'.png':bad.append('names the wrong picture')
    return [f'{K}: {f.name}: {x}' for x in bad]
def check():
    "What is wrong with the written files."
    import cv2 as cv
    bad=[];lo,hi=np.array(J['box'][0]),np.array(J['box'][1]);_,B,bind,surf=skin.skeleton(J['original'])
    for g in export.GAMES:
        w=lambda s:bad.append(f'{K}: {g}: {s}');t=nif.load((OUT/g/'meshes'/MODEL).read_bytes());S=[(b,y) for b,y in nif.walk(t)];V=np.concatenate([b['data']['mesh']['v'] for b,_ in S])*M
        if len(S)!=len(read(0)[0]):w('number of shapes')
        A=next(b for b,_ in S if b['name']==J['slot']+' 0')['data']['mesh']['v']*M;d=np.stack([A.min(0)-np.array(J['armor'][0]),A.max(0)-np.array(J['armor'][1])]);e=np.array([ENDS,FACES,ENDS]);far_=np.maximum(lo-V.min(0),V.max(0)-hi).max()
        if (np.abs(d)>e).any():w(f'the armour is off its place by {(d*1e3).round(1).tolist()} mm')
        if far_>CLOTH:w(f'the cloth stands out by {far_*1e3:.0f} mm')
        if not any(y[-2]['name']==J['slot'].split()[-1] for _,y in S):w('shapes are not under the slot')
        for b,_ in S:
            m=b['data']['mesh'];n=len(m['v']);s=np.zeros(n);c=np.zeros(n,int)
            if not b['name'].startswith(J['slot']):w('name of a shape')
            if not b['skin']:w('no bones');continue
            for q,d in zip(b['skin']['bones'],b['skin']['data']['bones']):
                np.add.at(s,d['i'],d['w']);np.add.at(c,d['i'],1)
                if q['name'] not in bind or abs(d['r'].reshape(3,3)-bind[q['name']][0]).max()>1e-5 or abs(d['t']-bind[q['name']][1]).max()>1e-3:w(f"bone {q['name']} does not rest as in the original")
            if abs(s-1).max()>1e-4 or c.max()>4 or c.min()<1:w('weights')
            if not np.isfinite(m['v']).all() or m['f'].max()>=n or n>65535 or m['uv'].min()<-.001 or m['uv'].max()>1.001 or (abs(np.linalg.norm(m['n'],axis=1)-1)>.02).any():w('broken corners')
            q=[x['tex']['file'] for r in b['props'] if r['type']=='NiTexturingProperty' for x in r['maps'] if x]
            if q!=[f'textures\\remake\\{K}.dds']:w(f'names the wrong picture {q}')
        for s,k in ({'':'BC1'} if g=='mge-xe' else {'':'BC1','_n':'BC5','_spec':'BC1' if g=='openmw-pbr' else 'BC3'}).items():
            f=OUT/g/f'textures/remake/{K}{s}.dds';i=dds.info(f) if f.exists() else None
            if not i or i[3]!=k or i[0]!=i[1] or i[2]!=int(np.log2(i[0]))+1:w(f'{f.name} is missing or not whole: {i}')
    for i in range(4):bad+=check_glb(GLB/'meshes'/(MODEL[:-4]+(f'_far{i}' if i else '')+'.glb'))
    return bad
def main():
    if '--check' in sys.argv:b=check();print('\n'.join(b) or 'ok');return bool(b)
    import cv2 as cv
    A=folders.ROOT/'props'/K/'art';S=export.sheets(K,np.load(A/'Body_on.npy'),None);done={}
    for g in export.GAMES:
        f=OUT/g/'meshes'/MODEL;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(nif.dump(model(LEVEL[g])))
        for n,(x,kd,h) in S[g].items():
            f=OUT/g/f'textures/remake/{n}.dds';f.parent.mkdir(parents=True,exist_ok=True);z=SHEET.get(g,len(x));i=(id(x),kd,z)
            if i not in done:dds.write(f,x if z==len(x) else cv.resize(x,(z,z),interpolation=cv.INTER_AREA),kd,h);done[i]=f.read_bytes()
            else:f.write_bytes(done[i])
    for i in range(4):glb(i,GLB/'meshes'/(MODEL[:-4]+(f'_far{i}' if i else '')+'.glb'),f'../../textures/remake/{K}.png')
    b=check();print('\n'.join(b) or 'files for three games and .glb: ok');return bool(b)
if __name__=='__main__':sys.exit(main())
