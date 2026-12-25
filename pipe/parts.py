import sys;sys.path.insert(0,str(__import__('pathlib').Path(__file__).resolve().parent));import core,measure,numpy as np
for k in sys.argv[1:]:
    V,G=measure.read(k);T=[(p[2] or '-').replace('.tga','').lower().replace('tx_','').replace('w_','') for p in core.ORIG[k]['parts']];Vr=V.round(1);_,w=np.unique(Vr,axis=0,return_inverse=True);w=w.ravel();pa=np.arange(w.max()+1)
    def find(a):
        while pa[a]!=a:pa[a]=pa[pa[a]];a=pa[a]
        return a
    F=[(i,f) for i,(g,fs) in enumerate(G.items()) for f in fs];key={}
    out=[];
    for i in range(len(G)):
        pa=np.arange(w.max()+1);fs=[f for j,f in F if j==i]
        for f in fs:
            for a in f[1:]:pa[find(w[a])]=find(w[f[0]])
        C={}
        for f in fs:C.setdefault(find(w[f[0]]),[]).append(f)
        for f in C.values():
            P=V[np.unique(f)];out.append((T[i] if i<len(T) else '?',len(f),P.min(0).round().astype(int).tolist(),P.max(0).round().astype(int).tolist()))
    print('##',k);last=None
    for t,n,a,b in out:print(' ',t if t!=last else '"',n,' '.join(f'{x}..{y}' for x,y in zip(a,b)));last=t
