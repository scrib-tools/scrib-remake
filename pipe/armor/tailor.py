"""The body armour is cut on, and the tools for it: places on the body (on, pick_, seen), a pattern laid flat (flat, closed, inside, far_), pieces of hide (piece, along_). Lengths in mm, a = degrees round the body (0 front, + to the picture's right), v = height (over 20 it climbs over the shoulders). Runs inside the kit's namespace."""
if 'Piece' not in globals():
    from scipy.ndimage import map_coordinates as _mc
    from scipy.spatial import Delaunay
    import folders as _wh;HERE=_wh.S(_wh.WORK);CX=-20.5;_Z=np.load(HERE+'form.npz');_R=_Z['R'];VS_=np.r_[np.arange(-385,20,5.),20.,20+np.arange(2,89,2.)*2.2];rng=np.random.default_rng(4)
    _a=np.radians(np.arange(360.))[None];_p=np.radians(np.maximum(0,(VS_-20)/2.2))[:,None]
    G_=np.stack([np.sin(_a)*np.cos(_p)*_R+CX,-np.cos(_a)*np.cos(_p)*_R,np.minimum(VS_,20)[:,None]+np.sin(_p)*_R],-1)
    _w=np.concatenate([G_[:,-3:],G_,G_[:,:3]],1);_ga=np.gradient(_w,axis=1)[:,3:-3];_gv=np.gradient(G_,VS_,axis=0);N_=np.cross(_ga,_gv);N_/=np.linalg.norm(N_,axis=2,keepdims=True)
    L_=np.concatenate([np.zeros((len(VS_),1)),np.cumsum(np.linalg.norm(np.diff(np.concatenate([G_,G_[:,:1]],1),axis=1),axis=2),1)],1);M_=np.concatenate([np.zeros((1,360)),np.cumsum(np.linalg.norm(np.diff(G_,axis=0),axis=2),0)],0)
    def pick_(T,a,v):
        a,v=np.broadcast_arrays(np.asarray(a,float)%360,np.asarray(v,float));sh=a.shape;a,v=a.ravel(),v.ravel();i=np.interp(v,VS_,np.arange(len(VS_)));T3=T if T.ndim==3 else T[...,None];T3=np.concatenate([T3,T3[:,:2]],1);o=np.stack([_mc(T3[...,k],[i,a],order=1,mode='nearest') for k in range(T3.shape[2])],-1).reshape(*sh,-1);return o if T.ndim==3 else o[...,0]
    def on(a,v,h=0.):
        "Point at height h over the body."
        return pick_(G_,a,v)+pick_(N_,a,v)*np.asarray(h,float)[...,None]
    def flat(a,v):
        a=np.asarray(a,float);n=np.floor(a/360);i=np.interp(v,VS_,np.arange(len(VS_)));b=a-360*n;L=_mc(L_,[i,b],order=1)+n*_mc(L_[:,-1:].repeat(2,1),[i,0*b],order=1);return np.stack([L,-pick_(M_,b,v)],-1)
    def seen(Q,back=False):
        "Places on the body from a front (or back) view: x from the middle, z."
        o=[];A=np.arange(-88,89,1.)+(180 if back else 0);g=pick_(G_,*np.meshgrid(A,VS_));vv=np.repeat(VS_[:,None],len(A),1)
        for x,z in Q:d=(g[...,0]-CX-x)**2+(g[...,2]-z)**2+np.where(vv>175,1e6,0);i=np.unravel_index(d.argmin(),d.shape);o.append((A[i[1]],VS_[i[0]]))
        return o
    K=2.7 # mm of one degree, for distances on the pattern
    def closed(Q,step=7.,n=8,sharp=False):
        Q=np.array(Q,float)*[K,1];c=np.concatenate([Q[-1:],Q,Q[:2]]);c=curve(c,n)[n:-n-1+1] if not sharp else np.concatenate([Q,Q[:1]])
        if np.linalg.norm(c[0]-c[-1])>1e-6:c=np.concatenate([c,c[:1]])
        s=np.r_[0,np.linalg.norm(np.diff(c,axis=0),axis=1).cumsum()];m=max(8,int(s[-1]/step));t=np.linspace(0,s[-1],m+1)[:-1];q=np.stack([np.interp(t,s,c[:,i]) for i in(0,1)],1);ar=(q[:,0]*np.roll(q[:,1],-1)-q[:,1]*np.roll(q[:,0],-1)).sum();return q if ar>0 else q[::-1]
    def inn(q,d):
        t=np.roll(q,-1,0)-np.roll(q,1,0);t/=np.linalg.norm(t,axis=1,keepdims=True);return q+np.stack([-t[:,1],t[:,0]],1)*np.reshape(d,(-1,1))
    def inside(P,q):
        x,y=P[:,0,None],P[:,1,None];a,b=q,np.roll(q,-1,0);return (((a[:,1]>y)!=(b[:,1]>y))&(x<(b[:,0]-a[:,0])*(y-a[:,1])/(b[:,1]-a[:,1]+1e-12)+a[:,0])).sum(1)%2==1
    def far_(P,q):
        a=q;b=np.roll(q,-1,0);d=b-a;t=np.clip(((P[:,None]-a)*d).sum(-1)/np.maximum(1e-9,(d*d).sum(-1)),0,1);return np.linalg.norm(P[:,None]-a-t[...,None]*d,axis=-1).min(1)
    def piece(name,kind,Q,off,t,step=15.,holes=(),puff=0.,fn=None,edge=(0.,1.2,3.6),sharp=False,ring=7.,dens=1.,wave=0.):
        "A cut piece of hide: rolled edge, filled with triangles, lying at height off, t thick. Returns its outline (degrees, v)."
        q=closed(Q,ring,sharp=sharp)
        if wave:s=np.arange(len(q));q=inn(q,wave*(np.sin(s*1.7)+.6*np.sin(s*.61+1)))
        H=[closed(h,min(ring,11.))[::-1] for h in holes];X=[];h_=[];F=[];tail=[]
        for c in [q]+H:
            b=[];
            for d,h in((0.,off-1.2),(edge[0]-.3,off+.55*t),(edge[1],off+t*.93),(edge[2],off+t)):b.append(sum(map(len,X)));X.append(inn(c,d));h_.append(np.full(len(c),h))
            n=len(c)
            for u,w in zip(b,b[1:]):F+=[(u+i,u+(i+1)%n,w+(i+1)%n,w+i) for i in range(n)]
            tail.append((b[-1],n))
        lo,hi=q.min(0),q.max(0);gx,gy=np.meshgrid(np.arange(lo[0],hi[0],step),np.arange(lo[1],hi[1],step*.87));gx[1::2]+=step/2;I=np.stack([gx.ravel(),gy.ravel()],1);k=inside(I,q)&(far_(I,q)>edge[2]+.5*step)
        for c in H:k&=~inside(I,c)&(far_(I,c)>edge[2]+.5*step)
        I=I[k];base=sum(map(len,X));X.append(I);h_.append(np.full(len(I),off+t));X=np.concatenate(X);h_=np.concatenate(h_);idx=np.concatenate([np.arange(a,a+n) for a,n in tail]+[np.arange(base,len(X))]);D=Delaunay(X[idx]).simplices;c=X[idx][D].mean(1);ok=inside(c,X[tail[0][0]:tail[0][0]+tail[0][1]])
        for (a,n) in tail[1:]:ok&=~inside(c,X[a:a+n])
        D=idx[D[ok]];e1,e2=X[D[:,1]]-X[D[:,0]],X[D[:,2]]-X[D[:,0]];ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0];D=np.where(ar[:,None]<0,D[:,::-1],D)[abs(ar)>1e-3];a,v=X[:,0]/K,X[:,1];d=far_(X,q);h=h_+puff*(1-np.exp(-(d/20)**2))
        if fn is not None:p0=on(a,v,h);h=h+fn(p0[:,0],p0[:,1],p0[:,2],d)*np.minimum(1,d/8)
        P=on(a,v,h);uv=flat(a,v);uv-=uv.min(0)
        with part(name,orient=False):add(P,F+[tuple(t_) for t_ in D],uv,island(name[:1]+'w',*uv.max(0),kind,'v',dens,M0))
        return np.stack([q[:,0]/K,q[:,1]],1),off+t
    def along_(q,s0,s1,gap,ends=False):
        "Places every gap mm on an outline, between two shares of its length: place and direction (pattern mm)."
        c=np.concatenate([q,q[:1]])*[K,1];s=np.r_[0,np.linalg.norm(np.diff(c,axis=0),axis=1).cumsum()];t=np.arange(s0*s[-1],s1*s[-1],gap);f=lambda t:np.stack([np.interp(t%s[-1],s,c[:,i]) for i in(0,1)],1);d=f(t+2)-f(t-2);return f(t),d/np.linalg.norm(d,axis=1,keepdims=True)
