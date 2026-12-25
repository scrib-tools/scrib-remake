"""origs.py OUT SIZE NAME...: the originals with their own textures, no Blender: work/OUT.jpg. Long things are shown lying, flat side to the eye."""
import sys,cv2 as cv,numpy as np,re
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
def one(k,S,d=None,cull=False):
    D=core.R/f'morrowind/originals/{k}';V=[];U=[];G={};c=None;mt={};cur=None
    for l in open(D/f'{k}.mtl'):
        a=l.split(None,1)
        if not a:continue
        if a[0]=='newmtl':cur=a[1].strip()
        elif a[0]=='map_Kd':mt[cur]=a[1].strip()
    for l in open(D/f'{k}.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(x) for x in a[1:4]])
        elif a[0]=='vt':U.append([float(x) for x in a[1:3]])
        elif a[0]=='usemtl':c=a[1]
        elif a[0]=='f':G.setdefault(c,[]).append([[int(y or 1)-1 for y in x.split('/')[:2]] for x in a[1:4]])
    V=np.array(V);U=np.array(U);im=None;box=(V.min(0),V.max(0));e=np.ptp(V,0)
    long=d is None and e.max()>2.5*np.sort(e)[1]
    if long:
        o=np.argsort(e);V=V[:,[o[1],o[2],o[0]]] if 0 else np.stack([V[:,o[2]],V[:,o[0]],V[:,o[1]]],1);box=(V.min(0),V.max(0))
    d=d or ((-.12,-1,.25) if long else (-.5,-1,.45));H=[]
    for g,f in G.items():
        f=np.array(f);t=cv.imread(str(D/mt.get(g,'?'))) if g in mt else None;t=np.full((8,8,3),128,'f') if t is None else cv.resize(t,(256,256)).astype('f');H.append((g,f,t))
    # one atlas: textures side by side
    n=len(H);T=np.hstack([h[2] if h[2].shape[0]==256 else np.full((256,256,3),128,'f') for h in H]);T=cv.resize(T,(256*n,256*n));v=[];u=[];nn=[];F=[]
    for i,(g,f,t) in enumerate(H):
        p=V[f[...,0]];q=U[f[...,1]]%1.0001;m=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);m/=np.maximum(1e-12,np.linalg.norm(m,axis=1,keepdims=True));b=len(v)*3
        for a in range(len(f)):
            F.append([len(v)+0,len(v)+1,len(v)+2]);v+=list(p[a]);u+=[[(x+i)/n,y] for x,y in q[a]];nn+=[m[a]]*3
    return core.look(dict(v=np.array(v),uv=np.array(u),n=np.array(nn),f=np.array(F)),S=S,d=d,color=T,box=box,cull=cull)
if __name__=='__main__':
    o,S,*W=sys.argv[1:];S=int(S);r=[]
    for k in W:
        p=one(k,S);e=np.sort(np.array(core.ORIG[k]["max"])-core.ORIG[k]["min"]) if o!="wide" else [0,1,1]
        if e[2]>2.5*e[1]:h=int(max(70,min(S,S*.94*1.15*e[1]/e[2]+34)));p=p[(S-h)//2:(S+h)//2]
        cv.putText(p,k,(4,13),0,.4,(255,255,255),1);r.append(p)
    if len({x.shape for x in r})>1 or r[0].shape[0]<S:
        c=2;cols=[[],[]];hh=[0,0]
        for x in r:i=int(hh[1]<hh[0]);cols[i].append(x);hh[i]+=x.shape[0]
        a=[np.vstack(q) for q in cols if q];m=max(x.shape[0] for x in a);im=np.hstack([np.vstack([x,np.zeros((m-x.shape[0],S,3),'u1')]) for x in a])
    else:
        c=min(4,len(r));r+=[np.zeros_like(r[0])]*(-len(r)%c);im=np.vstack([np.hstack(r[i:i+c]) for i in range(0,len(r),c)])
    cv.imwrite(str(core.R/f'work/{o}.jpg'),im,[1,92]);print(im.shape)
