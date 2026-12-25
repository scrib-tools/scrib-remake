"""measure.py NAME...: outline of the originals per texture, mm. Rings (z: outer radius, inner radius, centre) for turned things; -x or -y: outline along that axis (at, min and max of the two others) for blades."""
import sys,numpy as np
sys.path.insert(0,str(__import__('pathlib').Path(__file__).parent));import core
def read(k):
    V=[];G={};c=None
    for l in open(core.R/f'morrowind/originals/{k}/{k}.obj'):
        a=l.split()
        if not a:continue
        if a[0]=='v':V.append([float(x)*1000 for x in a[1:4]])
        elif a[0]=='g':c=a[1];G[c]=[]
        elif a[0]=='f':G[c].append([int(x.split('/')[0])-1 for x in a[1:]])
    return np.array(V),{g:np.array(f) for g,f in G.items() if f}
if __name__=='__main__':
    ax={'-x':0,'-y':1}.get(sys.argv[1],2);W=[a for a in sys.argv[1:] if a[0]!='-']
    for k in W:
        V,G=read(k);T=[(p[2] or '-').replace('.tga','').lower() for p in core.ORIG[k]['parts']];print('##',k)
        for i,(g,f) in enumerate(G.items()):
            P=V[np.unique(f)];o=[u for u in range(3) if u!=ax];z=P[:,ax];s=np.sort(z);cut=[s[0]-1]+[(a+b)/2 for a,b in zip(s,s[1:]) if b-a>max(1.5,.012*np.ptp(s))]+[s[-1]+1];r=[]
            for a,b in zip(cut,cut[1:]):
                q=P[(z>a)&(z<b)];lo,hi=q[:,o].min(0),q[:,o].max(0);c=(lo+hi)/2;R=np.hypot(*(q[:,o]-c).T)
                r.append(f'{q[:,ax].mean():.0f}:'+(f'{R.max():.0f}'+(f'/{R.min():.0f}' if R.min()<.7*R.max() else '')+('' if np.abs(c).max()<4 else f'@{c[0]:.0f},{c[1]:.0f}') if ax==2 else f'{lo[0]:.0f}..{hi[0]:.0f}|{lo[1]:.0f}..{hi[1]:.0f}'))
            print(' ',g,T[i] if i<len(T) else '?',len(f),' '.join(r))
