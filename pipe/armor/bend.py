"""The bend test: the piece in every pose of skin.py beside the original in the same pose. Numbers: how far soft edges stretch, how far a stiff part drifts from the leather under it, how far the surface leaves the original's."""
import json,sys
from concurrent.futures import ProcessPoolExecutor as Pool
import numpy as np,cv2 as cv,folders
sys.path[:0]=[str(folders.ROOT/'pipe'),str(folders.SRC)];import skin,levels,fast
from scipy.spatial import cKDTree
W=folders.WORK;M=skin.M
def ours():
    Z=np.load(W/'levels.npz');Q=np.load(W/'weights.npz');m=[];w=[];h=[];p=[];b=0;o=dict(v=[],uv=[],n=[],f=[]);q0=0
    for k in('armor','cloth'):
        if f'{k}_0_v' not in Z:continue
        for a in 'v uv n'.split():o[a].append(Z[f'{k}_0_{a}'])
        o['f'].append(Z[f'{k}_0_f']+b);b+=len(o['v'][-1]);w.append(Q[f'{k}_0_w']);p.append(Q[f'{k}_part']+q0);h.append(Q[f'{k}_hard']);q0+=len(h[-1])
    return {a:np.concatenate(x) for a,x in o.items()},np.concatenate(w),np.concatenate(p),np.concatenate(h)
def theirs(surf):
    v=[];n=[];f=[];w=[];b=0
    for _,s,x in surf:v.append(s['v']*M);n.append(s['n']);f.append(s['f']+b);w.append(x);b+=len(s['v'])
    return dict(v=np.concatenate(v).astype(float),n=np.concatenate(n),f=np.concatenate(f),uv=np.zeros((b,2))),np.concatenate(w)
def cloud(m,v,n=60000):
    P=v[m['f']];A=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1);g=np.random.default_rng(0);i=g.choice(len(A),n,p=A/A.sum());b=g.dirichlet((1,1,1),n);return (P[i]*b[...,None]).sum(1)
def one(name):
    t,B,bind,surf=skin.skeleton(levels.J['original']);m,w,p,h=ours();o,wo=theirs(surf);Q=skin.pose(t,B,bind,name);v0=m['v']/M;v,n=skin.bend(v0,m['n'],w,Q);a,an=skin.bend(o['v']/M,o['n'],wo,Q);r=dict(pose=name);e=skin.strain(m,v0,v);eo=skin.strain(o,o['v']/M,a);r['stretch']=[round(float(x),2) for x in np.percentile(e,[1,99,99.9])];r['original']=[round(float(x),2) for x in np.percentile(eo,[1,99,99.9])]
    soft=~h[p];T0,T1=cKDTree(v0[soft]),v[soft];g=[]
    for q in np.nonzero(h)[0]:
        k=p==q;d,i=T0.query(v0[k]);j=np.argsort(d)[:6];g.append(max(abs(np.linalg.norm(v[k][j]-T1[i[j]],axis=1)-d[j]))*M*1e3)
    r['drift']=round(float(max(g)),1);r['off']=round(float(np.percentile(cKDTree(cloud(o,a)).query(cloud(m,v))[0],99)*M*1e3),1);S=520;C=cv.imread(str(folders.ROOT/f"out/textures/remake/{levels.J['name']}.png"));C=cv.resize(C,(2048,2048),interpolation=cv.INTER_AREA).astype('f')
    A=dict(o,v=a*M,n=an);D=dict(m,v=v*M,n=n);box=(np.minimum(A['v'].min(0),D['v'].min(0)),np.maximum(A['v'].max(0),D['v'].max(0)));I=np.hstack([fast.look(x,S=S,d=d,box=box,color=c) for d in((-.4,-1,.15),(.5,1,.2)) for x,c in((A,None),(D,C))]);cv.putText(I,name,(12,30),0,.9,(255,255,255),2);return r,I
def main():
    with Pool(4) as P:o=list(P.map(one,skin.POSES))
    for r,_ in o:print(r['pose'].ljust(7),'soft edges 1/99/99.9 %',r['stretch'],'original',r['original'],'| stiff parts drift',r['drift'],'mm | off the original',r['off'],'mm')
    (W/'bend.json').write_text(json.dumps([r for r,_ in o]));cv.imwrite(str(W/'bend.jpg'),np.vstack([i for _,i in o]))
if __name__=='__main__':main()
