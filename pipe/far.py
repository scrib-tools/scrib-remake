"""Far levels: takes corners out of a finished model. Every corner that stays keeps its place in space and on the sheet, so all levels share one set of textures.
Quadric error after Garland and Heckbert (1997), a corner slides onto its neighbour, never to a new place; a seam of the sheet can only shorten along itself."""
import heapq,numpy as np
def weld(v,uv=None):
    q=np.round(np.asarray(v)*2e4).astype(np.int64)
    if uv is not None:q=np.concatenate([q,np.round(np.asarray(uv)*16384).astype(np.int64)],1)
    _,first,inv=np.unique(q,axis=0,return_index=True,return_inverse=True);return first,inv.reshape(-1)
def pieces(f,n):
    "Number of the connected piece of each of n corners."
    import scipy.sparse as sp;from scipy.sparse.csgraph import connected_components as cc
    return cc(sp.coo_matrix((np.ones(2*len(f)),(np.r_[f[:,0],f[:,1]],np.r_[f[:,1],f[:,2]])),shape=(n,n)),directed=False)[1]
def fewer(m,err,least=0,small=True):
    """The model with as few triangles as possible while no part leaves its old surface by more than err (metres), and never fewer than least. small: pieces smaller than err go.
    Returns the mesh and the largest distance any collapse cost."""
    f0,wp=weld(m['v']);V=m['v'][f0].astype(float);fw,wu=weld(m['v'],m['uv']);W=m['uv'][fw].astype(float);P_=wp[fw];F=wu[m['f']];p=P_[F];F=F[(p[:,0]!=p[:,1])&(p[:,1]!=p[:,2])&(p[:,0]!=p[:,2])]
    if small and len(F):
        c=pieces(P_[F],len(V));lo=np.full((c.max()+1,3),1e9);hi=-lo;np.minimum.at(lo,c,V);np.maximum.at(hi,c,V);big=np.linalg.norm(hi-lo,axis=1)>err;k=big[c[P_[F[:,0]]]];F=F[k] if k.sum()>=min(20,len(k)) else F
    T=[list(map(int,t)) for t in F];P=P_.tolist();alive=[True]*len(T);n_alive=len(T);X=V[P_[F]];N=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]);A=np.linalg.norm(N,axis=1);N/=np.maximum(A,1e-15)[:,None];D=-(N*X[:,0]).sum(1);pl=np.concatenate([N,D[:,None]],1);Q=np.zeros((len(V),4,4));w=np.maximum(A,1e-12);K=pl[:,:,None]*pl[:,None,:]*w[:,None,None];S=np.zeros(len(V))
    for j in range(3):np.add.at(Q,P_[F[:,j]],K);np.add.at(S,P_[F[:,j]],w)
    E={} # open rims hold their line
    for t in T:
        for a,b in((0,1),(1,2),(2,0)):e=(P[t[a]],P[t[b]]);E[tuple(sorted(e))]=E.get(tuple(sorted(e)),0)+1
    rim={e for e,c in E.items() if c==1};onrim={a for e in rim for a in e}
    for t,n in zip(T,N):
        for a,b in((0,1),(1,2),(2,0)):
            i,j=P[t[a]],P[t[b]]
            if tuple(sorted((i,j))) in rim:
                d=V[j]-V[i];l=np.linalg.norm(d);q=np.cross(d,n);q/=max(np.linalg.norm(q),1e-15);q=np.r_[q,-q@V[i]];q=np.outer(q,q)*l*l*4
                for x in(i,j):Q[x]+=q
    at=[set() for _ in V]
    for i,t in enumerate(T):
        for x in t:at[P[x]].add(i)
    H=np.concatenate([V,np.ones((len(V),1))],1);stamp=[0]*len(V);heap=[]
    def cost(a,b):h=H[b];return float(max(0.,h@(Q[a])@h)/max(S[a],1e-15))
    def push(a,b):
        c=cost(a,b);l=H[a,:3]-H[b,:3];heapq.heappush(heap,(c+1e-6*float(l@l),c,a,b,stamp[a],stamp[b]))
    for a,b in E:push(a,b);push(b,a)
    e2=err*err;worst=0.
    while heap and n_alive>least:
        _,c,a,b,sa,sb=heapq.heappop(heap)
        if c>e2:continue
        if stamp[a]!=sa or stamp[b]!=sb or not at[a]:continue
        go=[i for i in at[a] if b in(P[T[i][0]],P[T[i][1]],P[T[i][2]])]
        if not go or(a in onrim and tuple(sorted((a,b))) not in rim):continue
        to={}
        for i in go:x=next(q for q in T[i] if P[q]==a);y=next(q for q in T[i] if P[q]==b);to.setdefault(x,y)
        ok=True;ch=[]
        if len(({P[q] for i in at[a] for q in T[i]}&{P[q] for i in at[b] for q in T[i]})-{a,b})>len(go):continue # would fold the surface together
        for i in at[a]:
            if i in go:continue
            t=T[i];j=next(q for q in range(3) if P[t[q]]==a);x=t[j]
            if x not in to:ok=False;break
            o=[V[P[q]] for q in t];n0=np.cross(o[1]-o[0],o[2]-o[0]);o[j]=V[b];n1=np.cross(o[1]-o[0],o[2]-o[0]);l0,l1=np.sqrt(n0@n0),np.sqrt(n1@n1)
            if l1<1e-12 or n0@n1<.35*l0*l1:ok=False;break
            u=[W[q] for q in t];s0=(u[1][0]-u[0][0])*(u[2][1]-u[0][1])-(u[1][1]-u[0][1])*(u[2][0]-u[0][0]);u[j]=W[to[x]];s1=(u[1][0]-u[0][0])*(u[2][1]-u[0][1])-(u[1][1]-u[0][1])*(u[2][0]-u[0][0])
            if s0*s1<=0 and abs(s0)>1e-12:ok=False;break
            ch.append((i,j,to[x]))
        if not ok:continue
        for i in go:
            alive[i]=False;n_alive-=1
            for q in T[i]:at[P[q]].discard(i)
        for i,j,y in ch:T[i][j]=y;at[b].add(i)
        near={P[q] for i in at[b] for q in T[i]}-{b}
        if a in onrim:
            for x in list(near)+[b]:
                e=tuple(sorted((a,x)))
                if e in rim:
                    rim.discard(e)
                    if x!=b:rim.add(tuple(sorted((b,x))))
        at[a]=set();Q[b]+=Q[a];S[b]+=S[a];stamp[a]+=1;stamp[b]+=1;worst=max(worst,c)
        for x in near:push(b,x);push(x,b)
    F=np.array([t for t,k in zip(T,alive) if k],int).reshape(-1,3);return normals(V,P_,W,F),float(np.sqrt(worst))
def normals(V,P,W,F,sharp=50.):
    "Mesh of a level: normals made new, split where faces meet at more than sharp degrees."
    X=V[P[F]];n=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]);A=np.linalg.norm(n,axis=1);k=A>1e-13;F,n,A=F[k],n[k],A[k];f=n/A[:,None];q=P[F];fl=q.ravel();o=np.argsort(fl,kind='stable');cnt=np.bincount(fl,minlength=len(V));st=np.r_[0,cnt.cumsum()][:-1];kk=cnt[fl];me=np.repeat(np.arange(len(fl)),kk);off=np.arange(kk.sum())-np.repeat(np.r_[0,kk.cumsum()][:-1],kk);ot=o[st[fl][me]+off]//3
    w=((f[me//3]*f[ot]).sum(1)>np.cos(np.radians(sharp)))*A[ot];N=np.stack([np.bincount(me,w*f[ot][:,c],len(fl)) for c in range(3)],1);N/=np.maximum(1e-12,np.linalg.norm(N,axis=1,keepdims=True));K=np.concatenate([F.ravel()[:,None],np.round(N*200)],1);_,a,b=np.unique(K,axis=0,return_index=True,return_inverse=True);c=F.ravel()[a];return dict(v=V[P[c]],uv=W[c],n=N[a],f=b.reshape(-1,3))
