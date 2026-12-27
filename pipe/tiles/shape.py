"""Shapes for building tiles. Game units (70 to the metre), z up, tile centre = pivot.

A building part is drawn whole, longer than the tile, and then cut at the tile's border. Two tiles that share a part draw the same one and cut it at the
same place, so corners, light and texture agree at the seam without any repair. For that, whatever makes a part uneven depends on its place in the tile,
is level at the border, and looks the same from both tiles: seams.py checks it."""
import numpy as np
U=64/.9144                                   # units to a metre
unit=lambda a:a/np.maximum(1e-9,np.linalg.norm(a,axis=-1,keepdims=True))
class Tile:
    "Triangles by material: s.m[material] = [corners, light, texture place], three rows a triangle."
    def __init__(s):s.m={};s.solid=[]    # solid: closed round things on a corner (x, y, radius, from z up); what lies inside is never seen
    def add(s,mat,v,n,uv):
        if len(v):q=s.m.setdefault(mat,[[],[],[]]);[a.append(np.asarray(b,float)) for a,b in zip(q,(v,n,uv))]
    def grid(s,mat,P,uv,cut=(),flip=False):
        "A smooth surface through rows and columns of points; it faces rows x columns, flip = the other way. cut = planes (normal, distance): what lies beyond goes away."
        P=np.asarray(P,float);uv=np.broadcast_to(np.asarray(uv,float),P.shape[:2]+(2,));d=lambda a:np.gradient(P,axis=a);n=np.cross(d(0),d(1))
        same=lambda a,b:np.allclose(a,b,atol=1e-6)
        if same(P[:,0],P[:,-1]):e=P[:,1]-P[:,-2];n[:,0]=n[:,-1]=np.cross(d(0)[:,0],e) # closed round
        n=unit(n)*(-1 if flip else 1);R,C=P.shape[:2];i=np.arange(R*C).reshape(R,C);a,b,c,e=i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1];f=np.concatenate([np.stack(t,-1).reshape(-1,3) for t in((a,e,c),(a,c,b))]) # facing along n
        f=f[:,::-1] if flip else f;f=f.ravel();s.tris(mat,P.reshape(-1,3)[f],n.reshape(-1,3)[f],uv.reshape(-1,2)[f],cut)
    def tris(s,mat,v,n,uv,cut=()):
        T=np.concatenate([v,n,uv],1).reshape(-1,3,8)
        for m,k in cut:T=clip(T,np.asarray(m,float),k)
        A=np.linalg.norm(np.cross(T[:,1,:3]-T[:,0,:3],T[:,2,:3]-T[:,0,:3]),axis=1);T=T[A>1e-5].reshape(-1,8);s.add(mat,T[:,:3],unit(T[:,3:6]),T[:,6:])
    def turned(s,k):
        "The tile after k quarter turns."
        c,q=[(1,0),(0,1),(-1,0),(0,-1)][k%4];R=np.array([[c,q,0],[-q,c,0],[0,0,1.]]);o=Tile();o.m={m:[[np.concatenate(v)@R.T],[np.concatenate(n)@R.T],[np.concatenate(u)]] for m,(v,n,u) in s.m.items()};o.solid=[(*(R@[x,y,0])[:2],r,z) for x,y,r,z in s.solid];return o
    def done(s):
        "material -> dict(v, n, uv, f) with shared corners."
        o={}
        for m,q in s.m.items():
            K=np.concatenate([np.concatenate(a) for a in q],1);_,a,b=np.unique(np.round(K,4),axis=0,return_index=True,return_inverse=True);f=b.reshape(-1,3);f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])];K=K[a];o[m]=dict(v=K[:,:3],n=K[:,3:6],uv=K[:,6:],f=f)
        return o
def clip(T,m,k):
    "Keeps the part of the triangles with m*x <= k; everything on a corner is carried to the new edge."
    d=T[:,:,:3]@m-k;d[np.abs(d)<1e-7]=0;i=(d<=0);all_=i.all(1);o=[T[all_]]
    for t,e in zip(T[~all_&i.any(1)],d[~all_&i.any(1)]):
        p=[]
        for a in range(3):
            b=(a+1)%3
            if e[a]<=0:p.append(t[a])
            if (e[a]<0<e[b]) or (e[b]<0<e[a]):
                x,y,ex,ey=(t[a],t[b],e[a],e[b]) if e[a]<0 else (t[b],t[a],e[b],e[a]);p.append(x+(y-x)*(ex/(ex-ey))) # always from the inside out: same rounding on both sides
        for j in range(1,len(p)-1):o.append(np.stack([p[0],p[j],p[j+1]])[None])
    return np.concatenate(o)
def line(Q,n):
    "Smooth line through points, n steps between two of them."
    Q=np.array(Q,float);o=[]
    for i in range(len(Q)-1):
        a,b,c,d=2*Q[0]-Q[1] if i==0 else Q[i-1],Q[i],Q[i+1],2*Q[-1]-Q[-2] if i+2==len(Q) else Q[i+2]
        for t in np.linspace(0,1,n+1)[:-1]:o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[Q[-1]])
def wave(seed,rough,s,sides,start=0.,hug=1.):
    "Unevenness of a beam, points along x points round. s = place along it in units: give the place in the TILE, not in the part, and hug = 0 at the border, or two tiles disagree there."
    s=np.asarray(s,float);t=start+np.linspace(0,2*np.pi,sides+1);g=np.random.default_rng(seed);w=np.zeros((len(s),sides+1))
    for a in range(1,4):
        for b in range(1,4):f=g.uniform(0,6.28,2);w+=g.normal()/(a+b)*np.cos(a*t+f[0])[None]*np.cos(b*s*2*np.pi/256+f[1])[:,None]
    return rough*w*np.broadcast_to(hug,len(s))[:,None]
def beam(T,mat,Q,rx,rz,w,cut=(),sides=16,square=.35,start=np.pi/2,u=None,v=None,v0=0.,size=128.,up=(0,0,1)):
    "Hewn timber along a line: rx, rz half width and height (one, or one a point); square 0 = round, 1 = boxy; w = unevenness, points along x points round. Points and texture go round from the angle start (90 degrees = up). u = place along it, v = way round it (function of the angle), both in units."
    Q=np.asarray(Q,float);N=len(Q);rx=np.broadcast_to(np.asarray(rx,float),N);rz=np.broadcast_to(np.asarray(rz,float),N);d=unit(np.gradient(Q,axis=0));x=unit(np.cross(d,up));y=np.cross(x,d)
    if u is None:u=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))])
    t=start+np.linspace(0,2*np.pi,sides+1);c,q=np.cos(t),np.sin(t);p=2+6*square;k=(np.abs(c)**p+np.abs(q)**p)**(-1/p)
    P=Q[:,None]+x[:,None]*((rx[:,None]*k+w)*c)[...,None]+y[:,None]*((rz[:,None]*k+w)*q)[...,None]
    a=v(t) if v else np.concatenate([[0],np.cumsum(np.hypot(np.diff(rx.mean()*k*c),np.diff(rz.mean()*k*q)))]);T.grid(mat,P,np.stack(np.broadcast_arrays(np.asarray(u)[:,None]/size,a[None]/size+v0),-1),cut);return P
def end(T,mat,P,cut=(),flip=False,size=60.,bulge=0.):
    "Closes the end of a beam with a flat face; the texture is centred on it."
    q=np.asarray(P)[:-1];c=q.mean(0);n=unit(np.cross(q[0]-c,q[len(q)//4]-c))*(-1 if flip else 1);x=unit(q[0]-c);y=np.cross(n,x);uv=lambda a:np.stack([.5+(a-c)@x/size,.5+(a-c)@y/size],-1);V=[];b=np.roll(q,-1,0)
    v=np.stack([np.broadcast_to(c,q.shape),q,b] if not flip else [np.broadcast_to(c,q.shape),b,q],1).reshape(-1,3);T.tris(mat,v,np.broadcast_to(n,v.shape),uv(v),cut)
