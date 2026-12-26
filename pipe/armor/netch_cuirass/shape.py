"""Netch leather cuirass, second build: one light shell carries every hide (pattern.py), and only what stands off it is a part of its own. mm; a, v as in pattern.py."""
if 'Piece' not in globals():
    from scipy.ndimage import map_coordinates as _mc
    from scipy.spatial import Delaunay
    import scipy.sparse as _sp,scipy.sparse.linalg as _sl,os as _os,sys as _sys
    import folders as _wh;exec((_wh.ROOT/'pipe/armor/tailor.py').read_text(encoding='utf8')) # the body and its helpers: on(), pick_(), flat(), closed()
    import pattern as _pt
    _full0=full
    def full(name,kind,G,**k):
        "Parts that share a place on the sheet all fill the first one's place exactly: none runs into its neighbour's."
        n=len(cur['f']);old=dict(isl);r=_full0(name,kind,G,**k);fs=cur['f'][n:]
        for key in {f[2] for f in fs}:
            if key in old:
                U_=np.array([p for f in fs if f[2]==key for p in f[1]]);lo,hi=U_.min(0),U_.max(0);s=np.array([isl[key]['w'],isl[key]['h']])/np.maximum(1e-6,hi-lo)
                for j,f in enumerate(cur['f'][n:]):
                    if f[2]==key:cur['f'][n+j]=(f[0],[tuple((np.array(p)-lo)*s) for p in f[1]],key)
        return r
    def prepare():
        np.savez(HERE+'norm.npz',N=N_,VS=VS_)
        global _CH,_q,LOW,LV
        import cv2 as _cv
        LV=P.lod;_CH=np.load(HERE+('canvas.npz' if P.full else 'draft.npz'))['H'].astype('f');_q=_CH.shape[1]/420/2.7;LOW=_cv.GaussianBlur(_CH,(0,0),4.5*_q) # LV: 0 near .. 3 far
    def rest(a,v):
        "How far the hides stand off the body: the chest hangs over the waist."
        b=(np.asarray(a,float)+180)%360-180;b=np.where(np.asarray(a)==180,180.,b);x=(b+210)*2.7*_q-.5;y=(142-np.asarray(v,float))*_q-.5;h=_mc(LOW,[np.atleast_1d(y),np.atleast_1d(x)],order=1,mode='nearest').reshape(np.shape(a));lip=np.interp(v,[-190,-165,-135,-100,-50,10],[0,2.5,10,8.5,3,0])*np.clip((np.abs(b)-32)/30,0,1)*np.clip((160-np.abs(b))/25,0,1);return h+lip
    def lscm(V,T):
        "Flattens a sheet of triangles without leaning it: angles kept, true size on average."
        V=V.astype(float);n=len(V);e1=V[T[:,1]]-V[T[:,0]];e2=V[T[:,2]]-V[T[:,0]];l=np.linalg.norm(e1,axis=1);x2=(e2*e1).sum(1)/l;y2=np.linalg.norm(np.cross(e1,e2),axis=1)/l;s=1/np.sqrt(np.maximum(l*y2,1e-9));W=[(x2-l)+1j*y2,-(x2+1j*y2),l+0j];m=len(T);r=np.arange(m);M=_sp.csr_matrix((np.concatenate([w*s for w in W]),(np.tile(r,3),np.concatenate([T[:,0],T[:,1],T[:,2]]))),shape=(m,n));i0=int(V[:,2].argmin());i1=int(V[:,2].argmax());fx=np.array([0,1j*np.linalg.norm(V[i1]-V[i0])]);k=np.setdiff1d(np.arange(n),[i0,i1]);A=M[:,k];b=-M[:,[i0,i1]]@fx;u=np.zeros(n,complex);u[[i0,i1]]=fx;u[k]=_sl.spsolve((A.conj().T@A).tocsc(),A.conj().T@b);U=np.stack([u.real,u.imag],1);a=U[T];d=abs((a[:,1,0]-a[:,0,0])*(a[:,2,1]-a[:,0,1])-(a[:,1,1]-a[:,0,1])*(a[:,2,0]-a[:,0,0])).sum();U*=np.sqrt((l*y2).sum()/d)
        b=min(range(-30,31,2),key=lambda q:np.prod(np.ptp(U@np.array([[np.cos(np.radians(q)),-np.sin(np.radians(q))],[np.sin(np.radians(q)),np.cos(np.radians(q))]]),axis=0)));U=U@np.array([[np.cos(np.radians(b)),-np.sin(np.radians(b))],[np.sin(np.radians(b)),np.cos(np.radians(b))]]);return U-U.min(0)
    ARM=((11.5,25.),40.,18.) # half width before and behind the shoulder's middle (degrees), half height, middle
    HEM=-334.
    neck_=lambda a:124+9*np.sin(np.radians(a))**2
    def shell():
        fine=[(5.6,10.5),(9,19),(15,34),(30,60)][LV];rough=[(8.5,17),(12,26),(20,46),(36,80)][LV];n=[24,16,12,8][LV];lo=[1.,1.32,1.7] if LV<2 else [1.];c_=[]
        for side in(0,1):
            m=0 if side==0 else 180;P2=[];s=fine if side==0 else rough;vs=np.arange(-150,118,s[1]);vs=np.r_[HEM,-292,np.linspace(-262,-160,[7,4,3,2][LV]),vs];vl=np.r_[HEM,-292,np.linspace(-262,-160,[7,4,3,2][LV]),np.arange(-150,118,rough[1])];k=int(round(90/s[0]))
            aw=ARM[0][side];el=lambda a,v:np.hypot((np.abs(a-m)-90)/aw,(v-ARM[2])/ARM[1])
            for i,v in enumerate(vs):
                A=np.linspace(-90,90,2*k+1)[1:-1]+m;A=A+(i%2)*(90/k/2)*np.clip((85-np.abs(A-m))/20,0,1);A=np.r_[A,m] if side else A;P2+=[(a,v) for a in np.unique(A) if el(a,v)>lo[-1]+.32 and v<neck_(a)-6]
            for z in(-1,1):P2+=[(m+z*90,v) for v in vl if el(m+90,v)>lo[-1]+.25]
            for a in np.linspace(-90,90,[21,15,9,7][LV]):P2.append((m+a,float(neck_(m+a))))
            for r in lo:
                for t in np.arange(n)*2*np.pi/n:
                    for z in(-1,1):
                        a=aw*r*np.cos(t)
                        if a<=1e-6:P2.append((m+z*(90+a),ARM[2]+ARM[1]*r*np.sin(t)))
            P2=np.unique(np.round(np.array(P2),4),axis=0);T=Delaunay(P2*[2.7,1]).simplices;c=P2[T].mean(1);T=T[(el(c[:,0],c[:,1])>.99)&(c[:,1]<neck_(c[:,0])+.5)];e1,e2=P2[T[:,1]]-P2[T[:,0]],P2[T[:,2]]-P2[T[:,0]];ar=e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0];T=np.where(ar[:,None]<0,T[:,::-1],T)[abs(ar)>.5];h=rest(P2[:,0],P2[:,1]);h=np.where(P2[:,1]>neck_(P2[:,0])-1,-7.,np.where(P2[:,1]>neck_(P2[:,0])-14,np.minimum(h,2.),h));c_.append((P2,on(P2[:,0],P2[:,1],h),T))
        with part('shell',orient=False):
            for (P2,X,T),nm in zip(c_,('front','rear')):
                U=lscm(X,T);w=U[T];s=((w[:,1,0]-w[:,0,0])*(w[:,2,1]-w[:,0,1])-(w[:,1,1]-w[:,0,1])*(w[:,2,0]-w[:,0,0])).sum();U=U if s<0 else np.stack([U[:,0].max()-U[:,0],U[:,1]],1);add(X,[tuple(t) for t in T],U,island(nm,*U.max(0),'torso','v',1.,M0))
        # the leather goes on over the point of the shoulder: a short dropped cap, bound at its edge
        for z in(-1,1):
            t=np.linspace(0,2*np.pi,n+1);wd=np.where(np.cos(t)>0,ARM[0][0],ARM[0][1]);E=lambda r,h:(lambda a,v:on(a,v,rest(a,v)+h))(z*(90-wd*r*np.cos(t)),ARM[2]+ARM[1]*r*np.sin(t));out=np.array([z*1.,0,-.2])*(1.5+2.5*np.clip(np.sin(t),0,1))[:,None]
            R_=[E(1.055,-1.),E(1.045,1.4)+out*.5,E(1.01,1.8)+out*.6,E(.985,.2)+out*.6,E(.965,-5.),E(.93,-14.)] if LV<2 else [E(1.05,1.),E(1.,2.5)+out,E(.9,-10.)];R_=R_ if z>0 else [x[::-1] for x in R_]
            with part(f'cap{z}',orient=False):full('w','cap',np.array(R_)[::-1],even=True)
    B_=_pt.bands()
    ND=[0]
    def link(c,n_,R=8.6,r=1.55,kind='ring',up=(0,0,1),whole=False,ov=1.):
        "A ring: round outside, only the side that can be seen unless whole."
        if LV>1:return
        n_=unit(np.asarray(n_,float));x=np.cross(up,n_);x=unit(x if np.linalg.norm(x)>1e-3 else np.cross((1,0,0),n_));y=np.cross(n_,x);t=np.linspace(0,2*np.pi,[17 if R>8.3 and R<9 else 15,9][LV]);s=np.linspace(0,2*np.pi,5) if whole else np.linspace(-.35,np.pi+.35,3+(LV<1));s=s if LV<1 or whole else np.linspace(-.2,np.pi+.2,3);ND[0]+=1
        with part(f'{kind}{"w" if whole else "h"}{ND[0]%3}_{ND[0]}',orient=False):full('w',kind,np.array([[c+(x*np.cos(u)+y*ov*np.sin(u))*(R+r*np.cos(b))+n_*r*np.sin(b) for u in t] for b in s]),even=True)
    def nz_(a,v):return pick_(N_,a,v)
    def strand(name,kind,Pn,Nn,w,h,cols=3,rowsk=True):
        "A strap or thong seen from above: a low arch along points, sinking at both ends."
        Pn=np.asarray(Pn,float);T=np.gradient(Pn,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);S_=np.cross(T,Nn);S_/=np.linalg.norm(S_,axis=1,keepdims=True);w=np.broadcast_to(w,(len(Pn),));h=np.broadcast_to(h,(len(Pn),))
        pf=[(-1,-.9),(-.52,.8),(.52,.8),(1,-.9)] if kind=='thong' and cols>2 else [(-1,-.9),(0,1.),(1,-.9)] if cols<3 or kind=='thong' else [(-1.,-1.3),(-.93,.9),(.93,.9),(1.,-1.3)] # a thong is round, a strap is flat with a cut edge
        with part(name,orient=False):full('w',kind,np.array([Pn+S_*(w*k)[:,None]+Nn*(h*q)[:,None] for k,q in pf])[::-1],even=True)
    def armor():
        prepare();shell()
        # thongs round the chest's edge, over the painted ones
        if LV<1:
            import json as _j
            for i,(a,v,b,w,r,*c) in enumerate(_j.load(open(HERE+'stitches.json'))):
                k=np.array([-.02,.27,.73,1.02]);A=a+(b-a)*k;V_=v+(w-v)*k;N3=nz_(A,V_);strand(f'st{i%6}_{i}','thong',on(A,V_,rest(A,V_)+np.array([-2.6,2.4,2.4,-2.6])),N3,np.array([.75,1.,1.,.75])*r*.95,1.6,cols=3)
        # back: straps through the rings, folded back and sewn
        for i,((a0,v0),(a1,v1)) in enumerate(B_['straps']): # out of the middle ring, flat over the back, through the outer ring and folded under
            if LV>1:break
            L_=np.hypot((a1-a0)*2.3,v1-v0);t_=[0,3.6,8.,15.,.5*L_,L_-14,L_-7.5,L_-3.2,L_];k=np.array(t_)/L_;H_=[6.,12.6,12.2,8.,7.,8.,12.6,13.,6.5];w_=[3.2,3.6,4.2,7.,8.6,8.,6.4,5.6,5.];ix=[0,1,2,3,4,5,6,7,8] if LV<1 else [1,4,7];k,H_,w_=k[ix],np.array(H_)[ix],np.array(w_)[ix];A=a0+(a1-a0)*k;V_=v0+(v1-v0)*k-2.*np.sin(np.pi*k);strand(f'strap{i%6}_{i}','strap',on(A,V_,H_+1.3*(i%2)),nz_(A,V_),w_,1.5,cols=3 if LV<1 else 2)
        if LV<1: # one thong laces the middle rings together
            for i,((a,v),(b,w)) in enumerate(zip(B_['mid'],B_['mid'][1:])):
                k=np.array([0,.27,.5,.73,1.]);A=a+np.array([1.6,1.1,0,-1.1,-1.6])*(-1)**i;V_=v+(w-v)*k;strand(f'lace{i%4}_{i}','thong',on(A,V_,[5.5,12.,8.,12.,5.5]),nz_(A,V_),1.9,1.7,cols=3)
        for i,(a,v) in enumerate(B_['outer']):s=1 if a<180 else -1;n_=nz_(a,v);link(on(a,v,8.6),n_+np.array([.22*s,0,.22+.1*(i%3)]),R=8.,r=1.7)
        for i,(a,v) in enumerate(B_['mid']):link(on(a,v,9.5),nz_(a,v)+np.array([.12*(-1)**i,0,.35]),R=9.2,r=1.8)
        # the clasp that shuts the back, at the foot of the spine
        if LV<2:
            a=180+np.linspace(-6.5,6.5,5);z_=[(-203,.72,9),(-209,1.,10.5),(-226,.86,11),(-240,.62,10),(-246,.40,7.5)]
            with part('hasp',orient=False):full('w','clasp',np.array([on(180+(a-180)*k,0*a+v,np.array([h-4,h-.6,h,h-.6,h-4])) for v,k,h in z_])[::-1],even=True)
        # chest: rings through the lower edge, a chain from there to the arm's edge, the pearl on its last link
        for i,(a,v) in enumerate(B_['chest']):n_=nz_(a,v);link(on(a,v,rest(a,v)+3.4),n_*.85+np.array([.38,0,.5]),R=8.4,r=1.6)
        ch=[B_['chest'][-1]]+B_['chain']
        for i,(a,v) in enumerate(B_['chain']):
            a0,v0=ch[i];t=unit(on(a,v,0)-on(a0,v0,0));n_=nz_(a,v);b=np.cross(n_,t);link(on(a,v,rest(a,v)+(3.6 if i%2 else 4.2)),n_*(.92 if i%2 else .62)+b*(.25 if i%2 else -.72),R=8.8,r=1.55,up=t,ov=1.14,whole=i%2==0)
        a,v=B_['pearl'];n_=unit(nz_(a,v)*[1,1,.3]);c0=on(a,v,rest(a,v)+6.5);x=unit(np.cross((0,0,1.),n_));y=np.cross(n_,x);t=np.linspace(0,2*np.pi,[17,9,7,5][LV]);dm=lambda nm,kd,c,R_,h_,an,e=1.:rings_(nm,kd,[[c+(x*np.cos(q)+y*e*np.sin(q))*R_*np.cos(b)+n_*h_*np.sin(b) for q in t] for b in np.radians(an)])
        dm('pearl','pearl',c0,13.,11.5,[-15,18,48,75,89.9][:[5,4,3,3][LV]],1.05)
        if LV<2:dm('setting','ring',c0-n_*1.,14.6,3.,[-20,35,89.9]);c1=c0+np.array([0,0,15.])-n_*1;dm('bail','ring',c1,4.6,5.,[-20,40,89.9])
        belt();scarf_()
    def rings_(nm,kd,G):
        with part(nm,orient=False):full('w',kd,np.array(G),even=True)
    CLASP_XY=[]
    def onb(a,v,h):
        "The belt spans the body's hollows: place and direction averaged over some degrees."
        a,v,h=np.broadcast_arrays(np.asarray(a,float),np.asarray(v,float),np.asarray(h,float));d=np.linspace(-16,16,9);w=np.exp(-(d/10)**2);w/=w.sum();P=sum(k*on(a+e,v,0*a) for k,e in zip(w,d));n=sum(np.exp(-(e/26)**2)*nz_(a+e,v) for e in np.linspace(-40,40,11));n/=np.linalg.norm(n,axis=-1,keepdims=True);return P+n*(h+1.5)[...,None]
    def belt():
        nb=14;ca=np.arange(1,nb)*360/nb;t=np.unique(np.r_[np.concatenate([[c-7,c,c+7] for c in ca]),-9,9,360-9,np.array([c+360/nb/2 for c in np.r_[0,ca]])]) if LV<1 else np.linspace(-9,351,[0,25,15,11][LV]);t=t[(t>=-9)&(t<=351)];t=np.r_[t,351.] if t[-1]<351-1e-6 else t
        pr=[(-31,1),(-33,9),(-24,19),(0,23.5),(24,19),(33,9),(31,1)] if LV<2 else [(-33,3),(-20,20),(20,20),(33,3)];pin=lambda a:np.max([np.exp(-(((a-c+180)%360-180)/(5.8 if c else 11.))**4) for c in np.r_[ca,0]],0);prs=lambda a:np.max([np.exp(-(((a-c+180)%360-180)/16.)**4) for c in(92,268)],0);sg_=lambda a:-306+2.5*np.sin(np.radians(a)*2+.6)-5*np.cos(np.radians(a))**2*(np.cos(np.radians(a))>0)
        bh=lambda z,a:6+np.interp(z,[p[0] for p in pr],[p[1] for p in pr])*(1-.15*pin(a))*(1-.30*prs(a))*(1-.42*np.exp(-(((np.asarray(a)+180)%360-180)/20.)**6))
        with part('belt',orient=False):full('w','wrap',np.array([onb(t,sg_(t)+z*(1-.14*pin(t)),bh(z,t)) for z,h in pr]),even=True)
        if LV<2:
            for i,a in enumerate(ca):
                CLASP_XY.append(onb(np.array([a]),sg_(a),24.)[0][:2])
                if min(abs(a-92),abs(a-268))<13:continue
                L=[(34,3.6,-1.),(31,5.2,3.2),(18,5.4,3.8),(6,3.4,4.6),(-9,3.1,4.4),(-21,4.6,3.8),(-29,4.2,3.2),(-32.5,2.8,-1.)];L=L if LV<1 else [L[0],L[2],L[4],L[7]];u=np.array([-1,-.84,0,.84,1.]) if LV<1 else np.linspace(-1,1,3)
                with part(f'plate{i%3}_{i}',orient=False):full('w','clasp',np.array([onb(a+u*w_,sg_(a+u*w_)+z*.86,bh(z*.86/(1-.14*pin(a+u*w_)),a+u*w_)+h+1.3-7.*(np.abs(u)>.99)+.9*(np.abs(u)<.1)) for z,w_,h in L])[::-1],even=True)
            import json as _j;_j.dump([[float(x) for x in q] for q in CLASP_XY],open(HERE+'clasps.json','w'))
        # the buckle: a gold oval lying in a dark bronze barrel with ribbed collars
        s=np.array([-41,-37,-30,-25,-15,0,15,25,30,37,41.]);r=np.array([11,14.5,14.5,12.5,20,23.5,20,12.5,14.5,14.5,11.]);s,r=(s,r) if LV<1 else (s[[0,2,5,8,10]],r[[0,2,5,8,10]]);N0=nz_(0,-306);u=np.radians(np.linspace(-12,192,[9,7,5,4][LV]));C0=on(s/1.75,sg_(0)+0*s,21.);
        with part('barrel',orient=False):full('w','bronze',np.array([[c+N0*rr*.86*np.sin(b)+np.array([0,0,1.])*rr*1.05*np.cos(b) for b in u] for c,rr in zip(C0,r)]),even=True)
        t=np.linspace(0,2*np.pi,[21,13,9,7][LV]);c0=on(0,sg_(0),36.);T_=np.array([1.,0,0]);rings_('oval','gold',[[c0+T_*np.cos(q)*17.5*k+np.array([0,0,1.])*np.sin(q)*13*k+N0*h for q in t] for k,h in([(1.02,-1.5),(1.,3.5),(.86,4.6),(.80,3.4),(.62,6.6),(.32,8.2),(.01,8.7)] if LV<1 else [(1.,0),(.8,4.5),(.01,8)])])
        # pouches: bent to the hip, pressed into the belt, each hung on two loops
        for s_ in(-1,1):
            a=s_*92;N0=nz_(a,-306);N0=unit(np.array([N0[0],N0[1],0]));T=np.array([-N0[1],N0[0],0.]);c0=on(a,-306,30.);bend=lambda w_:-w_*w_/330.;q=np.linspace(0,2*np.pi,[17,13,9,7][LV]);sq=lambda c,p:np.sign(c)*abs(c)**p;f=lambda d,w_,z,o=0:np.stack([c0+N0*(o+d*sq(np.cos(b),.45)+bend(w_*sq(np.sin(b),.45)))+T*w_*sq(np.sin(b),.45)+np.array([0,0,z]) for b in q])
            G=[f(5,20,-71.5),f(12,31,-70),f(18,36.5,-60,1.5),f(20,38,-38,2.5),f(17.5,36,-8,1),f(16.,37.6,22.5)];G=G if LV<1 else G[1::2] if LV<2 else [G[1],G[3],G[5]]
            with part(f'pouch{s_}'):
                full('w','pouch',np.array(G),even=True);o=G[0][:-1] if LV<1 else G[0][:-1];poly('b','pouch',o,np.stack([(o-c0)@T,(o-c0)@N0],1));o=G[-1][:-1];poly('t','pouch',o,np.stack([(o-c0)@T,(o-c0)@N0],1))
            y=np.array([-.985,-.93,-.72,0,.72,.93,.985]) if LV<1 else np.linspace(-.97,.97,[7,5,3,3][LV]);PZ=[-71.5,-70,-60,-38,-8,19,30];pd,pw,po=[lambda z,q=q:np.interp(z,PZ,q) for q in([5,12,18,20,17.5,16,16],[20,31,36.5,38,36,37.6,37.6],[0,0,1.5,2.5,1,0,0])];fr_=lambda z,w:po(z)+pd(z)*np.maximum(0,1-np.minimum(1,np.abs(w)/pw(z))**(2/.45))**.225 # the pouch's own front
            def g(k):
                o=[]
                for z,t_,w_ in ((9.,0.,1.),(19.,.06,1.),(24.,.5,1.),(23.5,.88,1.),(17.,1.,1.),(-4.,1.,1.),(-19.,1.,1.),(-27.,1.,.95),(-31.,1.,.74)):w=y*w_*pw(min(z,19.));zz=np.minimum(z-(1.2*np.abs(y)**3),24.);d=-14.5+t_*(fr_(np.minimum(zz,19.),w)+14.5)+k*(1 if t_>.4 else .25);e=1+k/38.;o.append(c0+(N0*(d+bend(w))[:,None])+T*(w*e)[:,None]+np.array([0,0,1.])*(zz+k*.7*(z>18))[:,None])
                return o
            S=range(9)
            with part(f'flap{s_}',orient=False):
                o,i_=g(4.2),g(1.2);o,i_=(o,i_) if LV<1 else (o[1::2],i_[1::2]);S=range(len(o));full('w','flap',np.array([o[j] for j in range(len(S))]+[i_[-1]])[::-1])
                if LV<2:
                    for m,k1 in(('l',0),('r',-1)):full(m,'flap',np.array([[o[j][k1] for j in range(len(S))],[i_[j][k1] for j in range(len(S))]])[::(1 if k1 else -1)])
            if LV<2:
                x=T;yv=np.array([0,0,1.]);t=np.linspace(0,2*np.pi,9 if LV<1 else 7);rings_(f'pin{s_}','gold',[[c0+N0*(fr_(-15.,0.)+4.4+h)+(x*np.cos(q_)+yv*np.sin(q_))*k+np.array([0,0,-15.]) for q_ in t] for k,h in((5.4,-1.),(4.6,2.4),(.01,4.4))])
                for k_ in(-1,1):
                    w_=np.array([-7.,7.]);R_=[c0+N0*(d+bend(k_*21.))+T*(k_*21.+w_)[:,None]+np.array([0,0,z]) for d,z in((-13,8),(-13.5,22),(-17,32),(-27,35),(-34,30))]
                    with part(f'loop{k_}_{s_}',orient=False):full('w','bind',np.array(R_),even=True)
    def scarf_():
        "Its own piece (real cloth in Scrib): a thick rolled cowl, a second turn hanging low at the back, one straight end."
        nT=[44,26,14,10][LV];T=np.linspace(0,360,nT+1);tr=np.radians(T);fr=.5+.5*np.cos(tr);sm=np.sin(tr)
        vb=np.interp(T,[0,18,45,70,90,115,140,180,220,245,270,290,315,342,360],[66,74,100,113,122,118,110,106,110,118,122,113,100,74,66]);P0=on(T,vb,7.);dg=np.sin(2*tr)**2;bel=np.stack([CX+(107-5*fr+7*dg)*sm,10-(106+6*fr-10*(1-fr)+8*dg)*np.cos(tr),160-48*fr+28*np.abs(sm)**6+2*np.sin(2*tr+.5)],1);rim=np.stack([CX+87*sm,8-88*np.cos(tr),187-33*fr**1.3+3*np.sin(2*tr+1)+2*np.sin(3*tr)],1);tp=np.stack([CX+77*sm,8-77*np.cos(tr),192-33*fr**1.3+3*np.sin(2*tr+1)+2*np.sin(3*tr)],1);inr=np.stack([CX+69*sm,9-69*np.cos(tr),176-32*fr],1);inn_=np.stack([CX+64*sm,9-63*np.cos(tr),136-26*fr],1)
        Pn=pick_(N_,T,vb);s4=np.where(np.cos(tr)<0,np.abs(sm)**1.5,np.abs(sm)**4)[:,None];K_=[(0.,P0-Pn*(9+9*s4)),(.10,P0+Pn*(4-3*s4)+np.array([0,0,3.])*(1-s4)),(.42,bel),(.70,rim),(.80,tp),(.88,inr),(1.,inn_)];ks=np.array([k for k,_ in K_]);s=np.linspace(0,1,[17,10,7,5][LV]);kp=np.stack([p for _,p in K_])
        from scipy.interpolate import PchipInterpolator as _pc
        G=_pc(ks,kp,axis=0)(s);n_=np.cross(np.gradient(G,axis=1),np.gradient(G,axis=0));n_/=np.maximum(1e-6,np.linalg.norm(n_,axis=2,keepdims=True));out=np.sign((n_[3]*np.stack([sm,-np.cos(tr),0*tr],1)).sum());n_*=out;S_,T_=np.meshgrid(s,tr,indexing='ij')
        ph=2*np.pi*(2.1*S_+.35*np.sin(T_+.3)+.13*np.sin(2*T_+1));fo=(np.cos(ph)+.3*np.cos(2*ph+.8+T_))*np.interp(S_,[0,.12,.6,.78,.9,1],[.2,1,1,.5,.3,0])*(1-.85*np.abs(np.sin(T_))**2*np.clip((.40-S_)/.2,0,1))*(4.6+1.4*np.sin(T_*2+2));G=G+n_*fo[...,None];G[:,-1]=G[:,0];G=G if out>0 else G
        flip=lambda g:g[::-1] if LAST[0] else g;c=next(i for i,k in enumerate(s) if k>=.80)
        with part('scarf',orient=False):full('w','scarf',G[:c+1],even=True);full('i','scarfin',G[c:],even=True)
        # the second turn at the back
        k=np.linspace(0,1,[15,9,7,5][LV]);a=140+k*88;v=120-64*np.sin(np.pi*k)**.8+2*k;hh=1+22*np.sin(np.pi*k)**.55;w_=np.linspace(-1,1,[8,5,4,3][LV]);w0=9+16*np.sin(np.pi*k)**.6
        if LV<3:
            with part('turn',orient=False):full('w','scarf',np.array([on(a,v+w0*u,3+hh*np.sqrt(max(0,1-u*u*.98))+2.2*np.cos(u*7+k*5)) for u in w_]),even=True)
        m=[18,9,5,3][LV];w=np.linspace(0,1,m);u=np.linspace(-1,1,[6,4,3,3][LV]);ac=147+3.*np.sin(w*3.2);v=np.interp(w,[0,1],[124,-214]);R0=[]
        for i in range(m):wd=(15.5+3.5*w[i]+1.5*np.sin(w[i]*9))/2.35;z=v[i]+0*u+(9*(1-np.abs(u))-3 if i==m-1 else 0);p_=np.interp(w[i],[0,.055,.12,.3,.9,1],[0,8,22,21,19.5,17]);R0.append(on(ac[i]+u*wd,z,p_+(2.4*np.cos(u*4.6+1.3*np.sin(w[i]*4)))*(1-.3*w[i])+3.*np.sin(w[i]*7+.5)*w[i]-2.*u*u))
        R0=np.array(R0);nn=pick_(N_,np.repeat(ac[:,None],len(u),1),np.repeat(v[:,None],len(u),1))
        with part('tail',orient=False):
            full('w','scarf',R0[::-1],even=True)
            if LV<2:Q=R0-nn*2.6;full('l','scarf',np.stack([R0[:,0],Q[:,0]],1));full('r','scarf',np.stack([Q[:,-1],R0[:,-1]],1));full('e','scarf',np.stack([Q[-1],R0[-1]])[::1])
        # claws: slim, fanned, each through the scarf's edge
        for i,(x,z,tilt,ln) in enumerate(((-44,80,-.30,.86),(-6,73,.04,1.12),(29,79,.34,.82))):
            a_,v_=seen([(x,z)])[0];N0=nz_(a_,v_);p0=on(a_,v_,rest(a_,v_)+17);d=unit(np.array([tilt,0,-1.]));L=48*ln;Q=np.array([p0-d*9-N0*7,p0-d*1+N0*2.5,p0+d*L*.35+N0*5.5,p0+d*L*.72+N0*2,p0+d*L-N0*5]);rr=np.array([3.6,4.2,3.5,2.1,.3])*(.85+.2*ln);Q,rr=(Q,rr) if LV<1 else (Q[[0,2,4]],np.array([4.5,4.2,.4]))
            if LV<3:
                sd=[8,6,4][LV];t=np.linspace(0,2*np.pi,sd);x_=unit(np.cross(d,N0));full_=[[q+(x_*np.cos(b)+N0*np.sin(b))*r_ for b in t] for q,r_ in zip(Q,rr)];rings_(f'claw{i}','claw',full_[::-1])
    LAST=[0]
else:
    import dye as _f;_f.bind(globals())
