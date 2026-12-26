"""The body the armour is tailored on: CC0 human (MakeHuman/MPFB2), male, trained, brought to the widths and depths of Morrowind's torso. form.npz: R(row, col) = distance along rays."""
import numpy as np,gzip,cv2 as cv
import folders
W=folders.S(folders.WORK);TARGET=dict(c='caucasian-male-young',m='universal-male-young-maxmuscle-averageweight')
def body(mus=.55):
    V=[];F=[];g=None
    for l in gzip.open(folders.BODY/'base.obj.gz','rt'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(x) for x in a[1:4]])
        elif a[0]=='g':g=a[1]
        elif a[0]=='f' and g=='body':q=[int(x.split('/')[0])-1 for x in a[1:]];F+=[q[:3]]+([[q[0],q[2],q[3]]] if len(q)>3 else [])
    V=np.array(V)
    for f,w in(('c',1.),('m',mus)):
        for l in gzip.open(folders.BODY/(TARGET[f]+'.target.gz'),'rt'):
            a=l.split()
            if len(a)==4 and a[0]!='#':V[int(a[0])]+=w*np.array([float(x) for x in a[1:]])
    return np.stack([V[:,0],-V[:,2],V[:,1]],1)*100,np.array(F)
def cast(V,F,O,D,far=False):
    "First way out of the body along each ray."
    P=V[F];a=P[:,0];e1=P[:,1]-a;e2=P[:,2]-a;o=np.zeros(len(O))
    for s in range(0,len(O),400):
        d=D[s:s+400];q=O[s:s+400,None]-a[None];h=np.cross(d[:,None],e2[None]);det=(h*e1).sum(-1);det=np.where(abs(det)<1e-9,1e-9,det);u=(q*h).sum(-1)/det;k=np.cross(q,e1[None]);v=(k*d[:,None]).sum(-1)/det;t=(k*e2).sum(-1)/det;ok=(u>=-1e-5)&(v>=-1e-5)&(u+v<=1+1e-5)&(t>1);t=np.where(ok,t,1e9);o[s:s+400]=t.min(1)
    return o
Z0=20.;CX=-20.5
ZS=np.r_[np.arange(-385,Z0,5.),Z0];PH=np.arange(2,89,2.);VS=np.r_[ZS,Z0+PH*2.2]
def make(mus=.55,out='form.npz'):
    V,F=body(mus);V=V.copy();V[:,2]-=505;V[:,1]+=35
    F=F[(V[F][:,:,2].max(1)>-460)&(V[F][:,:,2].min(1)<330)]
    z=np.array([-385,-300,-260,-200,-140,-80,0,60,110,150,250.]);aw=np.array([128,134,141,157,174,178,182,186,186,186,186.]);fr=np.array([74,80,86,95,107,119,114,96,60,30,30.]);bk=np.array([88,92,95,105,121,131,129,120,106,90,80.])
    def meas(d,lo=None):
        q=np.array([[0,0,k] for k in np.clip(z,-385,20)]);return cast(V,F,q,np.repeat(np.array(d,float)[None],len(q),0))
    sx=np.clip((aw-6)/meas((1,0,0)),.9,1.3);sf=np.clip((fr-7)/meas((0,-1,0)),.8,1.35);sb=np.clip((bk-7)/meas((0,1,0)),.8,1.35);sf[8:]=sf[7];sb[8:]=sb[7]
    g=lambda s:(lambda t:np.interp(V[:,2],np.arange(-400,300,5.),cv.GaussianBlur(t[None].astype('f'),(0,0),5)[0]))(np.interp(np.arange(-400,300,5.),z,s))
    kx,kf,kb=g(sx),g(sf),g(sb);V[:,0]*=kx;V[:,1]*=np.where(V[:,1]<0,kf,kb)
    A=np.arange(0,360,3.);P=V[F].astype('f');az=np.degrees(np.arctan2(P[...,0],-P[...,1]))%360;ref=az[:,:1];da=(az-ref+180)%360-180;lo=ref[:,0]+da.min(1);wd=np.ptp(da,axis=1);zl,zh=P[...,2].min(1),P[...,2].max(1);pole=wd>120
    R=np.zeros((len(VS),len(A)));aa=np.radians(A)
    for c in range(0,len(A),10):
        a0,a1=A[c]-1,A[c+9]+1;near=pole|(((lo-a0)%360<=a1-a0)|((a0-lo)%360<=wd))
        for r0 in range(0,len(VS),12):
            v=VS[r0:r0+12];k=near&((zh>v[0]-1)&(zl<v[-1]+1) if v[-1]<=Z0 else zh>min(v[0],Z0)-1);p=np.radians(np.maximum(0,(v-Z0)/2.2))[:,None];b=aa[c:c+10][None];D=np.stack([np.sin(b)*np.cos(p),-np.cos(b)*np.cos(p),np.sin(p)+0*b],-1).reshape(-1,3);O=np.zeros_like(D);O[:,2]=np.repeat(np.minimum(v,Z0),b.shape[1])
            t=cast(V,F[k],O,D);R[r0:r0+12,c:c+10]=np.where(t>1e8,np.nan,np.minimum(t,208/np.maximum(1e-6,abs(D[:,0])))).reshape(len(v),-1)
    R[R>400]=np.nan;print('holes',np.isnan(R).sum())
    for i in range(len(R)):
        if np.isnan(R[i]).any():R[i]=np.where(np.isnan(R[i]),R[i-1],R[i])
    R=np.stack([np.interp(np.arange(360.),np.r_[A,360.],np.r_[q,q[0]]) for q in R])
    W=lambda R,s:cv.GaussianBlur(np.concatenate([R[:,-40:],R,R[:,:40]],1).astype('f'),(0,0),s)[:,40:-40]
    r=np.maximum(R,W(R,5.));r=np.maximum(r,W(r,4.)-1);r=W(r,2.2);np.savez(W_+out,R=r,skin=R,V=V+[CX,0,0],F=F);return r
W_=W
if __name__=='__main__':
    r=make()
    for v in (-380,-300,-200,-100,0,20,60,100,140,180):i=abs(VS-v).argmin();print(v,r[i][[0,45,90,135,180]].round())
