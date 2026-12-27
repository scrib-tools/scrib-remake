"""seams.py [-v] : every place in the game where two finished tiles meet. Each corner on the border needs a partner with the same place, light and texture. Exit code 1 if one has none.
Two things are allowed, and counted: what lies inside a post or hub on both sides (`solid` of the tile), and flat sheets that meet turned: the dirt between the slabs, and the mats right above a pole or at a tile's corner (behind a hub or a wall)."""
import sys,json,collections;from pathlib import Path;import numpy as np;from scipy.spatial import cKDTree
R=next(p for p in [*Path(__file__).resolve().parents,Path('D:/Gamedev/scrib-remake')] if (p/'work/tiles/refs.json').exists());sys.path.insert(0,str(Path(__file__).parent));import hlaalu
from room import turn
MADE={};RIM={};SHEET=('grout','reed')
def rim(n,k,ax,s):
    "Corners of tile n after k quarter turns whose edge lies in its border: materials, places, light, texture places, inside something solid?"
    if (n,k,ax,s) not in RIM:
        t=MADE.setdefault(n,hlaalu.TILES[n]()).turned(k);m,v,l,u=[],[],[],[]
        for a,q in t.done().items():
            f=q['f'];e=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);on=np.abs(q['v'][:,ax]-128*s)<.02;i=np.unique(e[on[e].all(1)]);m+=[a]*len(i);v.append(q['v'][i]);l.append(q['n'][i]);u.append(q['uv'][i])
        RIM[n,k,ax,s]=np.array(m),np.concatenate(v),np.concatenate(l),np.concatenate(u),t.solid
    return RIM[n,k,ax,s]
inside=lambda v,S:np.any([(np.hypot(v[:,0]-x,v[:,1]-y)<r)&(v[:,2]>=z) for x,y,r,z in S],axis=0) if S else np.zeros(len(v),bool)
def compare(A,B,step):
    "Faults of A's corners against B's: rows (kind, material, place)."
    (m,v,l,u,S),(m2,v2,l2,u2,S2)=A,B;v2=v2+step;hid=inside(v,S)&inside(v,[(x+step[0],y+step[1],r,z) for x,y,r,z in S2]);o=[];tree=cKDTree(v2);n=collections.Counter(corners=len(v));wood=v[(m=='timber')&(v[:,2]>95)]
    for i,J in enumerate(tree.query_ball_point(v,.03)):
        J=np.array([j for j in J if m2[j]==m[i]],int);why=None
        if not len(J):why='no partner'
        elif np.degrees(np.arccos(np.clip(l2[J]@l[i],-1,1))).min()>1:why='light'
        elif np.abs((u2[J]-u[i])-np.round(u2[J]-u[i])).max(1).min()>.002:
            why='texture'
            if m[i] in SHEET and abs(l[i][2])>.999:
                if m[i]=='grout' or (np.hypot(*(wood[:,:2]-v[i,:2]).T)<9).any() or np.abs(v[i,:2]).min()>127.9:n['turned sheet']+=1;continue
        if why and hid[i]:n['inside a post']+=1
        elif why:n[why]+=1;o.append((why,m[i],v[i].round(1).tolist()))
    return o,n
def joins():
    "Every pair of finished tiles side by side in the game: (tile, turns, tile, turns, axis, side) -> how often."
    o=collections.Counter()
    for L in json.loads((R/'work/tiles/refs.json').read_text()).values():
        Q=[(n,np.array(p)) for n,p in((m.split('\\')[-1][:-4],p) for m,p,_ in L) if '_room_' in n and n in hlaalu.TILES]
        if len(Q)<2:continue
        P=np.array([p[:3] for _,p in Q])
        for i,j in sorted(cKDTree(P).query_pairs(257)):
            d=P[j]-P[i];ax=int(np.argmax(np.abs(d)))
            if ax<2 and abs(abs(d[ax])-256)<=.6 and np.abs(np.delete(d,ax)).max()<=.6:o[Q[i][0],turn(Q[i][1][5])%4,Q[j][0],turn(Q[j][1][5])%4,ax,1 if d[ax]>0 else -1]+=1
    return o
def main(J=None):
    say='-v' in sys.argv;J=J or joins();all_=collections.Counter()
    for (p,a,q,b,ax,s),many in J.items():
        A,D=rim(p,a,ax,s),rim(q,b,ax,-s);o=np.zeros(3);o[ax]=256*s;bad,n=compare(A,D,o);bad2,n2=compare(D,A,-o);all_+=n+n2
        if bad+bad2:
            print(p[15:],a,q[15:],b,'xy'[ax],s,f'{many} times',dict(n+n2))
            if say:
                for w,c in collections.Counter((w,m) for w,m,_ in bad+bad2).items():print('   ',*w,c,[z for x,m,z in bad+bad2 if (x,m)==w][:4])
    print(sum(J.values()),'joins in the game,',len(J),'different;',dict(all_));return any(all_[k] for k in('no partner','light','texture'))
if __name__=='__main__':sys.exit(main())
