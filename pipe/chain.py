"""chain.py NAME...: outline of the original's turned pieces, (radius, height) from the foot over the rim to the inside, and its mean colour along that outline. Shapes and finishes measure themselves with it."""
import sys,functools,numpy as np
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core,sil
@functools.lru_cache(16)
def comps(k):
    "Pieces joined by shared corners: list of dict(tri, c = axis, path = [(r,z)...], ring = is it turned)."
    T,U,I,N,_=sil.tris(k);q=np.round(T.reshape(-1,3),1);v,inv=np.unique(q,axis=0,return_inverse=True);F=inv.reshape(-1,3);par=list(range(len(v)))
    def find(a):
        while par[a]!=a:par[a]=par[par[a]];a=par[a]
        return a
    for f in F:
        for a in f[1:]:par[find(a)]=find(f[0])
    root=np.array([find(a) for a in range(len(v))]);o=[]
    for r in dict.fromkeys(root[F[:,0]]):
        w=np.where(root[F[:,0]]==r)[0];ids=np.unique(F[w]);P=v[ids];c=(P[:,:2].min(0)+P[:,:2].max(0))/2;e=np.ptp(P,0);sq=e[0]/max(e[1],1e-6);sq=sq if not .9<sq<1.12 and .4<sq<2.5 else 1.;d=(P[:,:2]-c)*(1,sq);R=np.hypot(*d.T);lim=max(1.2,.012*e.max());cl=[]
        # rings: same height and radius
        lab=-np.ones(len(ids),int)
        for i in np.argsort(P[:,2]):
            for j,m in enumerate(cl):
                if abs(P[i,2]-P[m[0],2])<lim and abs(R[i]-R[m].mean())<max(lim,.085*R[m].mean()):m.append(i);lab[i]=j;break
            else:cl.append([i]);lab[i]=len(cl)-1
        full=[len(m)>=6 or R[m[0]]<lim for m in cl];pts=np.array([(R[m].max() if len(m)>1 else R[m[0]]*(R[m[0]]>lim),P[m,2].mean()) for m in cl]);at=dict(zip(ids,lab));E={i:set() for i in range(len(cl))}
        for f in F[w]:
            L=[at[a] for a in f]
            for a,b in((0,1),(1,2),(2,0)):
                if L[a]!=L[b]:E[L[a]].add(L[b]);E[L[b]].add(L[a])
        ring=np.mean(full)>.7 and len(cl)>1;path=[]
        if ring:
            ends=[i for i in E if len(E[i])==1 or pts[i,0]<lim] or [int(pts[:,1].argmin())];s=min(ends,key=lambda i:(pts[i,1],pts[i,0]));path=[s];seen={s}
            while 1:
                n=[j for j in E[path[-1]] if j not in seen]
                if not n:break
                j=min(n,key=lambda j:np.linalg.norm(pts[j]-pts[path[-1]]));path.append(j);seen.add(j)
        o.append(dict(tri=w,c=c,path=pts[path] if ring else None,ring=ring,sq=sq,left=len(cl)-len(path),box=(P.min(0),P.max(0)),tex=sorted({N[i][:-4] for i in I[w]})))
    return sorted(o,key=lambda a:-np.linalg.norm(a['box'][1]-a['box'][0]))
def tint(k,i=0,step=2.):
    "Mean colour along the path of piece i: points (r,z), direction (nr,nz), colour, spread round the ring."
    a=comps(k)[i];T,U,I,N,pic=sil.tris(k);w=a['tri'];p=T[w];n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]);A=np.linalg.norm(n,axis=1);ok=A>1e-6;w,p,n,A=w[ok],p[ok],n[ok]/A[ok,None],A[ok];g=np.random.default_rng(1);m=np.minimum(4000,np.maximum(30,(60000*A/A.sum()).astype(int)));X=[];C=[];D=[]
    for t,j in enumerate(w):
        b=g.dirichlet((1,1,1),m[t]);x=b@p[t];u=b@U[j];q=pic[I[j]];h,l=q.shape[:2];C.append(q[((1-u[:,1])%1*h).astype(int)%h,(u[:,0]%1*l).astype(int)%l]);d=(x[:,:2]-a['c'])*(1,a['sq']);r=np.hypot(*d.T);X.append(np.stack([r,x[:,2]],1));D.append(np.stack([(d@n[t,:2])/np.maximum(r,1),np.full(len(r),n[t,2])],1))
    return tuple(np.concatenate(z) for z in(X,D,C))
if __name__=='__main__':
    for k in sys.argv[1:]:
        print('##',k)
        for i,a in enumerate(comps(k)):
            c='' if np.abs(a['c']).max()<3 else '@%d,%d'%tuple(a['c'])
            c+='' if a['sq']==1 else ' oval%.3f'%a['sq']
            if a['ring']:print(f" {i}{c} {'+'.join(a['tex'])} left{a['left']}",' '.join('%.0f,%.0f'%tuple(q) for q in a['path']))
            else:print(f" {i} {'+'.join(a['tex'])} {len(a['tri'])}t box",*[f'{l:.0f}..{h:.0f}' for l,h in zip(*a['box'])])
