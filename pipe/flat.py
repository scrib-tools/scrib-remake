"""flat.py OUT W NAME[:y0:y1]...  originals (o) or remakes (n) flat from above, tip right, ticks each 50 mm. NAME prefixed by '+' = remake."""
import sys,numpy as np,cv2 as cv
R=__import__('pathlib').Path(__file__).resolve().parent.parent.as_posix();sys.path.insert(0,R+'/pipe');import core
def orig(k):
    D=core.R/f'morrowind/originals/{k}';V=[];U=[];G={};c=None;mt={};cur=None
    for l in open(D/f'{k}.mtl'):
        a=l.split(None,1)
        if a and a[0]=='newmtl':cur=a[1].strip()
        elif a and a[0]=='map_Kd':mt[cur]=a[1].strip()
    for l in open(D/f'{k}.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(x) for x in a[1:4]])
        elif a[0]=='vt':U.append([float(x) for x in a[1:3]])
        elif a[0]=='usemtl':c=a[1]
        elif a[0]=='f':G.setdefault(c,[]).append([[int(y or 1)-1 for y in x.split('/')[:2]] for x in a[1:4]])
    V=np.array(V);U=np.array(U);H=[]
    for g,f in G.items():
        t=cv.imread(str(D/mt[g])) if g in mt else None;t=np.full((256,256,3),128,'u1') if t is None else cv.resize(t,(256,256));H.append((np.array(f),t))
    n=len(H);T=np.hstack([h[1] for h in H]);T=cv.resize(T,(256*n,256*n)).astype('f');v=[];u=[];nn=[]
    for i,(f,_) in enumerate(H):
        p=V[f[...,0]];q=U[f[...,1]];q=q-np.floor(q.min(1,keepdims=True)+1e-4);q=np.where(q.max((1,2),keepdims=True)>1.01,q%1.0001,q);m=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);m/=np.maximum(1e-12,np.linalg.norm(m,axis=1,keepdims=True))
        v+=list(p.reshape(-1,3));u+=[[(x+i)/n,y] for x,y in q.reshape(-1,2)];nn+=list(np.repeat(m,3,0))
    return dict(v=np.array(v),uv=np.array(u),n=np.array(nn),f=np.arange(len(v)).reshape(-1,3)),T
def new(k):
    return dict(np.load(core.R/'props'/k/'art/mesh.npz')),cv.imread(str(core.R/f'out/textures/remake/{k}.png')).astype('f')
def strip(a,W):
    q=a.split(':');k=q[0].lstrip('+');m,t=(new if a[0]=='+' else orig)(k);v=m['v'];lo,hi=v.min(0),v.max(0);y0,y1=(float(q[1])/1000,float(q[2])/1000) if len(q)>2 else (lo[1],hi[1])
    s=(W-20)/(y1-y0);h=int(min(420,(hi[0]-lo[0])*s+34));Z=W
    r=lambda a:np.stack([a[:,1],-a[:,0],a[:,2]],1);c=np.array([(y0+y1)/2,-(lo[0]+hi[0])/2,0]);d=np.array([(y1-y0)/2,0,0]);
    p=core.look(dict(m,v=r(v),n=r(m['n'])),S=W,d=(0,-.02,1),color=t,box=(c-d*(.94*W/(W-20)),c+d*(.94*W/(W-20))));p=p[(W-h)//2:(W+h)//2].copy()
    cv.putText(p,a+(' '+str(core.ORIG[k]['triangles']) if a[0]!='+' else ''),(4,12),0,.4,(255,255,255),1)
    for y in range(int(y0*1000//50+1)*50,int(y1*1000),50):x=int(10+(y/1000-y0)*s);cv.line(p,(x,h-1),(x,h-(10 if y%100==0 else 5)),(0,255,255),1)
    return p
if __name__=='__main__':
    o,W,*N=sys.argv[1:];W=int(W);r=[strip(a,W) for a in N];cols=[[],[]];hh=[0,0]
    for x in r:i=int(hh[1]<hh[0]);cols[i].append(x);hh[i]+=x.shape[0]
    a=[np.vstack(q) for q in cols if q];m=max(x.shape[0] for x in a);im=np.hstack([np.vstack([x,np.zeros((m-x.shape[0],W,3),'u1')]) for x in a]);cv.imwrite(o,im,[1,92]);print(im.shape)
