"""Measures the originals for the shape and paint files: triangles per texture, outlines from above, girth along y, mean colour. Millimetres."""
import sys,functools,numpy as np,cv2 as cv
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
@functools.lru_cache(8)
def tris(k):
    "Triangles (n,3,3), their uv, texture index per triangle, names, pictures (rgb)."
    D=core.R/f'morrowind/originals/{k}';V=[];U=[];mt={};c=None;T=[];Q=[];I=[];N=[]
    for l in open(D/f'{k}.mtl'):
        a=l.split(None,1)
        if a and a[0]=='newmtl':cur=a[1].strip()
        elif a and a[0]=='map_Kd':mt[cur]=a[1].strip()
    for l in open(D/f'{k}.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(x)*1000 for x in a[1:4]])
        elif a[0]=='vt':U.append([float(x) for x in a[1:3]])
        elif a[0]=='usemtl':
            c=a[1]
            if c not in N:N.append(c)
        elif a[0]=='f':i=[[int(y or 1)-1 for y in x.split('/')[:2]] for x in a[1:4]];T.append([V[q[0]] for q in i]);Q.append([U[q[1]] for q in i]);I.append(N.index(c))
    pic=[cv.imread(str(D/mt[c]))[...,::-1].astype(float) if c in mt else np.full((4,4,3),128.) for c in N];return np.array(T),np.array(Q),np.array(I),[mt.get(c,'?').lower() for c in N],pic
def pick(k,tex='',box=None):
    "Which triangles: tex = part of the texture's name (several with |), box = x0,x1,y0,y1 around their middles."
    T,_,I,N,_=tris(k);w=np.array([any(t in n for t in tex.split('|')) for n in N])[I];m=T.mean(1)
    if box:w&=(m[:,0]>=box[0])&(m[:,0]<=box[1])&(m[:,1]>=box[2])&(m[:,1]<=box[3])
    assert w.any(),(k,tex,box,N);return w
def tone(k,tex='',box=None):
    T,U,I,_,pic=tris(k);S=np.zeros(3);W=0
    for i in np.where(pick(k,tex,box))[0]:
        a=np.linalg.norm(np.cross(T[i,1]-T[i,0],T[i,2]-T[i,0]));b=np.random.default_rng(1).dirichlet((1,1,1),60)@U[i];t=pic[I[i]];h,g=t.shape[:2];S+=a*t[((1-b[:,1])%1*h).astype(int)%h,(b[:,0]%1*g).astype(int)%g].mean(0);W+=a
    return S/W
def rows(k,tex='',box=None,n=24,ys=None,sm=0.):
    "Girth along y: (y, half x, half z, middle x, middle z)."
    T=tris(k)[0][pick(k,tex,box)];y0,y1=T[...,1].min(),T[...,1].max();ys=np.linspace(y0+.02,y1-.02,n) if ys is None else np.clip(ys,y0+.02,y1-.02);o=[]
    for y in ys:
        P=[]
        for a,b in((0,1),(1,2),(2,0)):
            A,B=T[:,a],T[:,b];w=(A[:,1]-y)*(B[:,1]-y)<=0;d=B[w,1]-A[w,1];t=np.where(np.abs(d)>1e-9,(y-A[w,1])/np.where(np.abs(d)>1e-9,d,1),0);P.append(A[w]+t[:,None]*(B[w]-A[w]))
        P=np.concatenate(P)
        if not len(P):continue
        lo,hi=P.min(0),P.max(0);o.append([y,(hi[0]-lo[0])/2,(hi[2]-lo[2])/2,(hi[0]+lo[0])/2,(hi[2]+lo[2])/2])
    o=np.array(o)
    if sm:
        for j in range(1,5):
            for _ in range(int(sm)):o[1:-1,j]=(o[:-2,j]+2*o[1:-1,j]+o[2:,j])/4
    return [tuple(r) for r in o]
def rounded(L,corner=50.,n=3,tol=.12):
    "Closed outline: sharp corners stay, what lies between becomes a smooth line."
    L=np.asarray(L,float);m=len(L);a=L-np.roll(L,1,0);b=np.roll(L,-1,0)-L;la,lb=np.linalg.norm(a,axis=1),np.linalg.norm(b,axis=1);t=np.degrees(np.arccos(np.clip((a*b).sum(1)/np.maximum(la*lb,1e-9),-1,1)));C=[i for i in range(m) if t[i]>corner]
    if len(C)<2:C=[0,m//2]
    o=[]
    for i,j in zip(C,C[1:]+[C[0]+m]):
        Q=np.array([L[q%m] for q in range(i,j+1)]);o.append(Q[0])
        if len(Q)<3:continue
        for s in range(len(Q)-1):
            p1,p2=Q[s],Q[s+1];p0=Q[s-1] if s else 2*p1-p2;p3=Q[s+2] if s+2<len(Q) else 2*p2-p1;d=[max(1e-3,np.linalg.norm(x)**.5) for x in(p1-p0,p2-p1,p3-p2)];t1=(p1-p0)/d[0]-(p2-p0)/(d[0]+d[1])+(p2-p1)/d[1];t2=(p2-p1)/d[1]-(p3-p1)/(d[1]+d[2])+(p3-p2)/d[2];t1,t2=t1*d[1],t2*d[1]
            for u in np.linspace(0,1,n+1)[1:]:o.append((2*u**3-3*u*u+1)*p1+(u**3-2*u*u+u)*t1+(3*u*u-2*u**3)*p2+(u**3-u*u)*t2)
        o.pop()
    o=np.array(o);q=cv.approxPolyDP(o.astype('f')[:,None],tol,True)[:,0];return q.astype(float)
def mask(k,tex='',box=None,clip=None,s=4.):
    T=tris(k)[0][pick(k,tex,box)][...,:2];lo=T.min((0,1))-4;hi=T.max((0,1))+4;M=np.zeros(((hi-lo)*s).astype(int)[::-1]+1,'u1')
    for t in T:cv.fillPoly(M,[np.round((t-lo)*s*16).astype(np.int32)],1,shift=4)
    M=cv.morphologyEx(M,cv.MORPH_CLOSE,np.ones((5,5),'u1'))
    if clip:
        y=np.arange(M.shape[0])/s+lo[1];x=np.arange(M.shape[1])/s+lo[0];M[(y<clip[2])|(y>clip[3])]=0;M[:,(x<clip[0])|(x>clip[1])]=0
    return M,lo,s
def outline(k,tex='',box=None,clip=None,sym=False,eps=.8,corner=50.,n=3,tol=None,which=0,min_=30.):
    "Outline from above of the picked triangles, corners kept, biggest first; sym = right half mirrored; which=None gives all, holes left out."
    M,lo,s=mask(k,tex,box,clip)
    tol=tol or max(.26,.0018*max(M.shape)/s)
    if sym:
        c=int(round((0-lo[0])*s));w=max(c,M.shape[1]-c-1);Z=np.zeros((M.shape[0],2*w+1),'u1');Z[:,w-c:w-c+M.shape[1]]=M;R=Z[:,w:];Z=np.hstack([R[:,:0:-1],R]);M=Z;lo=np.array([-w/s,lo[1]])
    C,_=cv.findContours(M,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE);C=sorted(C,key=cv.contourArea,reverse=True);o=[]
    for c in C:
        if cv.contourArea(c)/s/s<min_:continue
        q=cv.approxPolyDP(c,eps*s,True)[:,0]/s+lo;q=rounded(q,corner,n,tol) if len(q)>4 and n>1 else q;A=.5*np.sum(q[:,0]*np.roll(q[:,1],-1)-q[:,1]*np.roll(q[:,0],-1));o.append(q if A>0 else q[::-1])
    return o if which is None else o[which]
