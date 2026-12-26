"""Bone weights: each corner moves like the original's surface beside it, so the new piece bends with the body and with its neighbours (greaves, pauldrons) as the old one did.
Hard parts (metal, stone, bags) take one set of weights for the whole piece, so they never bend. Then the bend test. Units here: the game's own (64 = 0.9144 m)."""
import numpy as np;from scipy.spatial import cKDTree
import folders,vanilla,nif,far
M=nif.M;R3=lambda b:np.asarray(b['r'],float).reshape(3,3)
def skeleton(model):
    "Bones of the original: names, tree, the matrices that bring a corner into each bone; and its skinned surface."
    t=vanilla.tree(model);S=[(b,y) for b,y in nif.walk(t) if b['skin']];bind={};surf=[]
    for s,_ in S:
        for b,q in zip(s['skin']['bones'],s['skin']['data']['bones']):bind[b['name']]=(q['r'].reshape(3,3).astype(float),q['t'].astype(float),float(q['s']))
    B=sorted(bind);at={n:i for i,n in enumerate(B)}
    for s,_ in S:
        m=s['data']['mesh'];w=np.zeros((len(m['v']),len(B)))
        for b,q in zip(s['skin']['bones'],s['skin']['data']['bones']):w[q['i'],at[b['name']]]+=q['w']
        surf.append((s['name'],m,w))
    return t,B,bind,surf
def weights(m,piece_of,hard,surf,keep=4):
    "piece_of: number of the part of each corner; hard: does that part stay stiff."
    V=[];N=[];W=[];g=np.random.default_rng(0)
    for _,s,w in surf:
        P=s['v'][s['f']].astype(float);n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);A=np.linalg.norm(n,axis=1);k=A>1e-6;f=s['f'][k];P,n,A=P[k],n[k]/A[k,None],A[k];c=np.ceil(A*6+4).astype(int);i=np.repeat(np.arange(len(c)),c);b=g.dirichlet((1,1,1),len(i));V.append((P[i]*b[...,None]).sum(1));N.append(n[i]);W.append((w[f[i]]*b[...,None]).sum(1))
    V,N,W=map(np.concatenate,(V,N,W));v=m['v']/M;d,i=cKDTree(V).query(v,k=24);u=np.exp(-(d/np.maximum(d[:,:1],.35))**2)*np.clip((N[i]*m['n'][:,None]).sum(-1)+.35,.02,1);o=(W[i]*u[...,None]).sum(1);o/=o.sum(1,keepdims=True)
    # soft parts: evened out along the surface, so no fold of the pattern tears
    _,p=far.weld(m['v']);n=p.max()+1;c=np.bincount(p,minlength=n)[:,None];X=np.stack([np.bincount(p,o[:,j],n) for j in range(o.shape[1])],1)/c;f=p[m['f']];e=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1),axis=0);dg=np.maximum(np.bincount(e.ravel(),minlength=n),1)[:,None]
    for _ in range(12):Y=np.zeros_like(X);np.add.at(Y,e[:,0],X[e[:,1]]);np.add.at(Y,e[:,1],X[e[:,0]]);X=.5*X+.5*Y/dg
    o=X[p]
    for q in np.unique(piece_of):
        k=piece_of==q
        if hard[q]:o[k]=o[k].mean(0)
    s=np.sort(o,1)[:,-keep][:,None];o=np.where(o>=s,o,0);o[o<.01]=0;return o/o.sum(1,keepdims=True)
POSES=dict(rest={},bow={'Bip01 Spine':('x',14),'Bip01 Spine1':('x',16),'Bip01 Spine2':('x',14)},lean={'Bip01 Spine':('x',-8),'Bip01 Spine1':('x',-10),'Bip01 Spine2':('x',-8)},twist={'Bip01 Spine':('z',12),'Bip01 Spine1':('z',14),'Bip01 Spine2':('z',14)},side={'Bip01 Spine':('y',10),'Bip01 Spine1':('y',10),'Bip01 Spine2':('y',10)},arms={'Bip01 L UpperArm':('y',-60),'Bip01 R UpperArm':('y',60),'Bip01 L Clavicle':('y',-12),'Bip01 R Clavicle':('y',12)},stride={'Bip01 L Thigh':('x',-35),'Bip01 R Thigh':('x',30),'Bip01 L UpperArm':('x',30),'Bip01 R UpperArm':('x',-30),'Bip01 Spine1':('z',8)})
def pose(t,B,bind,name):
    "Matrix of every bone from the rest to a pose: turns about the figure's own axes (it looks along -y, its left is +x, z up), each at its joint."
    turn=POSES[name];o={};root=t
    def rot(a,d):c,s=np.cos(np.radians(d)),np.sin(np.radians(d));i='xyz'.index(a);r=np.eye(3);j,k=(i+1)%3,(i+2)%3;r[j,j]=r[k,k]=c;r[j,k]=-s;r[k,j]=s;return r
    def go(b,R,T,Rp,Tp,s):
        R2=R@R3(b);T2=T+s*(R@np.asarray(b['t'],float));Rq=Rp@R3(b);Tq=Tp+s*(Rp@np.asarray(b['t'],float));s2=s*b['s']
        if b['name'] in turn:Rq=(Rp@R.T)@rot(*turn[b['name']])@R2
        o[b['name']]=(R2,T2,Rq,Tq)
        for c in b.get('kids',()):
            if c and c['type']=='NiNode':go(c,R2,T2,Rq,Tq,s2)
    go(root,np.eye(3),np.zeros(3),np.eye(3),np.zeros(3),1.);G=None;Q=[]
    for n in B:
        R,T,Rq,Tq=o[n];a,b,s=bind[n];A=np.eye(4);A[:3,:3]=a*s;A[:3,3]=b;X=np.eye(4);X[:3,:3]=R;X[:3,3]=T;Y=np.eye(4);Y[:3,:3]=Rq;Y[:3,3]=Tq;G=X@A if G is None else G;Q.append(np.linalg.inv(G)@Y@A)
    return np.array(Q)
def bend(v,n,W,Q):
    "Corners and normals (game units) in a pose."
    T=np.einsum('vb,bij->vij',W,Q);p=np.einsum('vij,vj->vi',T[:,:3,:3],v)+T[:,:3,3];q=np.einsum('vij,vj->vi',T[:,:3,:3],n);return p,q/np.maximum(1e-9,np.linalg.norm(q,axis=1,keepdims=True))
def strain(m,v0,v1):
    "How much edges stretch, and the share of the surface that turns inside out against its own corners."
    f=m['f'];e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);a=np.linalg.norm(v0[e[:,0]]-v0[e[:,1]],axis=1);b=np.linalg.norm(v1[e[:,0]]-v1[e[:,1]],axis=1);k=a>.15;return b[k]/a[k]
def stiff(m,N,kind,J):
    "Number of the part of every corner and whether it stays stiff: a hard part is one connected piece, the ones named in 'together' (a pouch with its flap) count as one."
    _,p=far.weld(m['v']);c=far.pieces(p[m['f']],p.max()+1)[p[m['f'][:,0]]];g={x:i for i,v in enumerate(J['together'].values()) for x in v};base=[n.split('/')[0] for n in N];base=[b if b in g else b.rsplit('_',1)[0] if b.rsplit('_',1)[0] in g else b for b in base];hard=np.isin(kind,J['stiff']);key=np.where(hard,[1000000+g[b] if b in g else i for b,i in zip(base,c)],-1);u,q=np.unique(key,return_inverse=True);o=np.zeros(len(m['v']),int);h=np.zeros(len(m['v']),bool);o[m['f'].ravel()]=np.repeat(q,3);h[m['f'].ravel()]=np.repeat(hard,3);assert (o[m['f']]==q[:,None]).all(),'a hard and a soft part share a corner';return o,np.array([k>=0 for k in u])
def main():
    "Weights at full detail; a far level keeps corners of the full mesh, so it takes theirs."
    import json,levels;W_=folders.WORK;J=levels.J;Z=dict(np.load(W_/'levels.npz'));P=levels.split();N,kind=json.loads((W_/'parts.json').read_text());N,kind=np.array(N),np.array(kind);cl=np.isin(kind,J['cloth']);t,B,bind,surf=skeleton(J['original']);o={}
    for k,m in P.items():
        s=cl if k=='cloth' else ~cl;q,h=stiff(m,N[s],kind[s],J);w=weights(m,q,h,surf);o[f'{k}_part']=q;o[f'{k}_hard']=h;T=cKDTree(np.c_[m['v']*1e3,m['uv']*4e3]);i=0
        while f'{k}_{i}_v' in Z:d,j=T.query(np.c_[Z[f'{k}_{i}_v']*1e3,Z[f'{k}_{i}_uv']*4e3]);assert d.max()<.05,'a corner of a level is not in the full mesh';o[f'{k}_{i}_w']=w[j].astype('f4');i+=1
        print(k,len(w),'corners,',int(h.sum()),'stiff parts, bones used:',', '.join(f'{b[6:]} {x:.0%}' for b,x in zip(B,w.mean(0)) if x>0))
    np.savez(W_/'weights.npz',bones=np.array(B),**o)
if __name__=='__main__':main()
