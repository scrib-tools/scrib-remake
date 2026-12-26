"""Quick stand-ins for core.mesh and core.look: same result, no loop over triangles."""
import numpy as np
def mesh(ns,sharp=38.):
    V=np.array(ns['V'])/1000;uv=np.array(ns['places'](ns['TABLE']));T=[];C=[];s=0
    for q in ns['F']:
        for j in range(1,len(q)-1):T.append((q[0],q[j],q[j+1]));C.append((s,s+j,s+j+1))
        s+=len(q)
    T=np.array(T);C=np.array(C);n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]);A=np.linalg.norm(n,axis=1);ok=A>1e-12;T,C,n,A=T[ok],C[ok],n[ok],A[ok];f=n/A[:,None]
    fl=T.ravel();o=np.argsort(fl,kind='stable');cnt=np.bincount(fl,minlength=len(V));st=np.r_[0,cnt.cumsum()][:-1];k=cnt[fl];me=np.repeat(np.arange(len(fl)),k);off=np.arange(k.sum())-np.repeat(np.r_[0,k.cumsum()][:-1],k);ot=o[st[fl][me]+off]//3
    w=((f[me//3]*f[ot]).sum(1)>np.cos(np.radians(sharp)))*A[ot];N=np.stack([np.bincount(me,w*f[ot][:,c],len(fl)) for c in range(3)],1);N/=np.maximum(1e-12,np.linalg.norm(N,axis=1,keepdims=True))
    K=np.concatenate([V[fl],uv[C.ravel()],N],1);_,first,inv=np.unique(np.round(K,5),axis=0,return_index=True,return_inverse=True);K=K[first]
    return dict(v=K[:,:3],uv=K[:,3:5],n=K[:,5:],f=inv.reshape(-1,3))
def look(m,S=700,d=(0,-1,.12),color=None,box=None,at=None,w=None):
    d=np.array(d,float);d/=np.linalg.norm(d);r=np.cross([0,0,1.],d);r/=np.linalg.norm(r);u=np.cross(d,r);lo,hi=box if box is not None else (m['v'].min(0),m['v'].max(0));c=np.array(at) if at is not None else (np.array(lo)+hi)/2;s=S*.94/(w or np.ptp(np.array([lo,hi]),axis=0).max())
    P=m['v'][m['f']];ar=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)/2*s*s;cen=(P.mean(1)-c);see=(abs(cen@r)*s<S*.6)&(abs(cen@u)*s<S*.6);k=np.where(see,np.ceil(ar*2.6+3),0).astype(int);t=np.repeat(np.arange(len(k)),k);g=np.random.default_rng(0);a,b=g.random((2,len(t)));f=a+b>1;a[f],b[f]=1-a[f],1-b[f];B=np.stack([1-a-b,a,b],1);I=m['f'][t];mix=lambda q:(q[I]*B[...,None]).sum(1);X=mix(m['v'])-c;x=(X@r*s+S/2).astype(int);y=(S/2-X@u*s).astype(int);z=X@d;ok=(x>=0)&(x<S)&(y>=0)&(y<S);i=np.nonzero(ok)[0];i=i[np.argsort(z[i])];im=np.full((S*S,3),58,'f');n=mix(m['n']);n/=np.maximum(1e-6,np.linalg.norm(n,axis=1,keepdims=True));fn=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0])[t]@d
    top=np.full(S*S,-1);top[y[i]*S+x[i]]=i;j=np.nonzero(top>=0)[0];q=top[j];L=np.array([-.45,-.55*np.sign(-d[1]+1e-6),.7]);L/=np.linalg.norm(L);sh=.28+.9*np.clip(n[q]@L,0,1);base=np.full((len(q),3),180.)
    if color is not None:U=mix(m['uv'])[q];H=len(color);base=color[np.clip(((1-U[:,1])*H).astype(int),0,H-1),np.clip((U[:,0]*H).astype(int),0,H-1)]*1.3
    im[j]=np.clip(np.where((fn[q]<0)[:,None],[40,40,230],base)*sh[:,None],0,255);return np.uint8(im.reshape(S,S,3))
