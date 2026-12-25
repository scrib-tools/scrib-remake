"""tones.py FAMILY|NAME...: mean surface colour (area weighted, 0..255) of the original and of the remake, and their ratio of brightness."""
import sys;sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent))
import core,cv2 as cv,numpy as np
A=core.props()
def old(k):
    D=core.R/f'morrowind/originals/{k}';V=[];U=[];mt={};cur=None;S=np.zeros(3);W=0;c=None;T={}
    for l in open(D/f'{k}.mtl'):
        a=l.split(None,1)
        if a and a[0]=='newmtl':cur=a[1].strip()
        elif a and a[0]=='map_Kd':mt[cur]=a[1].strip()
    for l in open(D/f'{k}.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(x) for x in a[1:4]])
        elif a[0]=='vt':U.append([float(x) for x in a[1:3]])
        elif a[0]=='usemtl':
            c=a[1]
            if c in mt and c not in T:T[c]=cv.imread(str(D/mt[c]))[...,::-1].astype(float)
        elif a[0]=='f' and c in T:
            i=[[int(y or 1)-1 for y in x.split('/')[:2]] for x in a[1:4]];p=np.array([V[q[0]] for q in i]);u=np.array([U[q[1]] for q in i]);w=np.linalg.norm(np.cross(p[1]-p[0],p[2]-p[0]));t=T[c];b=np.random.default_rng(1).dirichlet((1,1,1),60)@u;h,g=t.shape[:2];S+=w*t[((1-b[:,1])%1*h).astype(int)%h,(b[:,0]%1*g).astype(int)%g].mean(0);W+=w
    return S/W
def new(k):
    m=np.load(core.R/'props'/k/'art/mesh.npz');t=cv.imread(str(core.R/f'out/textures/remake/{k}.png'))[...,::-1].astype(float);n=len(t);p=m['v'][m['f']];w=np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1);b=np.random.default_rng(1).dirichlet((1,1,1),20);u=np.einsum('sb,fbc->fsc',b,m['uv'][m['f']]);c=t[np.clip((u[...,1]*n).astype(int),0,n-1),np.clip((u[...,0]*n).astype(int),0,n-1)].mean(1);c2=t[np.clip(((1-u[...,1])*n).astype(int),0,n-1),np.clip((u[...,0]*n).astype(int),0,n-1)].mean(1);z=lambda q:(q*w[:,None]).sum(0)/w.sum();return z(c) if (c==0).all(1).mean()<(c2==0).all(1).mean() else z(c2)
if __name__=='__main__':
    for k in [k for k in A if k in sys.argv[1:] or A[k]['file'][:-3] in sys.argv[1:]]:a,b=old(k),new(k);print(f'{k:28}',a.round().astype(int).tolist(),b.round().astype(int).tolist(),'x%.2f'%(b.mean()/a.mean()))
