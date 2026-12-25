"""pieces.py NAME...: every separate piece of an original: texture, box, and along its longest axis the middle and half size of each ring, mm. Pieces of the same shape are given once with their middles."""
import sys,numpy as np
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core,measure
for k in sys.argv[1:]:
    V,G=measure.read(k);T=[(p[2] or '-').replace('.tga','').lower().replace('tx_','') for p in core.ORIG[k]['parts']];print('##',k);Vr=V.round(1);_,w=np.unique(Vr,axis=0,return_inverse=True);w=w.ravel();F=[(i,f) for i,(g,fs) in enumerate(G.items()) for f in fs];pa=np.arange(w.max()+1)
    def find(a):
        while pa[a]!=a:pa[a]=pa[pa[a]];a=pa[a]
        return a
    for _,f in F:
        for a in f[1:]:pa[find(w[a])]=find(w[f[0]])
    C={}
    for i,f in F:C.setdefault(find(w[f[0]]),([],set()));C[find(w[f[0]])][0].extend(f);C[find(w[f[0]])][1].add(T[i] if i<len(T) else '?')
    seen=[]
    for f,t in C.values():
        P=np.unique(V[f].round(0),axis=0);lo,hi=P.min(0),P.max(0);e=hi-lo;ax=int(e.argmax());s=np.sort(P[:,ax]);cut=[s[0]-1]+[(a+b)/2 for a,b in zip(s,s[1:]) if b-a>max(6,.05*e[ax])]+[s[-1]+1];r=[]
        for a,b in zip(cut,cut[1:]):
            q=P[(P[:,ax]>a)&(P[:,ax]<b)];o=[u for u in range(3) if u!=ax];l,h=q[:,o].min(0),q[:,o].max(0);r.append(f'{q[:,ax].mean():.0f}:({(l[0]+h[0])/2:.0f},{(l[1]+h[1])/2:.0f})±{(h[0]-l[0])/2:.0f},{(h[1]-l[1])/2:.0f}')
        key=(len(P),tuple(np.sort(e.round(-1))));same=[x for x in seen if x[0]==key]
        if same and len(same)>1:print('   again at',((lo+hi)/2).astype(int).tolist());seen.append((key,));continue
        seen.append((key,));print(' ','+'.join(sorted(t)),len(P),lo.astype(int).tolist(),hi.astype(int).tolist(),'along','xyz'[ax],' '.join(r[:9]))
