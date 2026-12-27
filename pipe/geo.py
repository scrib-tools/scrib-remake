# Extra builders on top of kit.py: every family may use them. LOD0 only (the game's bake makes its own levels).
PIECE=1400;REAL=Path(D).name
def full(name,kind,G,**k):
 "sheet() that keeps every row and column it is given."
 G=np.asarray(G,float);return sheet(name,kind,G,rows=range(len(G)),cols=range(G.shape[1]),**k)
def cyl(a,z,r):
 "Frame on a round body at angle a (radians), height z, radius r: third direction points out."
 return Fr((r*cos(a),r*sin(a),z),(-sin(a),cos(a),0),(0,0,1))
def stud(name,fr,r,h,kind,n=8):
 with part(name):
  t=np.linspace(0,2*pi,n+1);full('r',kind,[fr(a*np.cos(t),a*np.sin(t),z) for a,z in((r,-1.),(r*.94,h*.35),(r*.6,h*.88))],grain='u',even=True);o=circle(r*.6,n=n)[:-1];poly('t',kind,fr(o[:,0],o[:,1],h*.88),o)
def rings(name,kind,R_,close=True,**k):
 "Rings of points (rows, columns, 3), first column repeated at the end by the caller; ends closed with flat faces."
 R_=np.asarray(R_,float)
 with part(name):
  full('w',kind,R_,even=True,**k)
  if close:
   for i,m in((0,'a'),(-1,'b')):
    q=R_[i][:-1];c=q.mean(0);n_=unit(np.cross(q[0]-c,q[len(q)//4]-c));x=unit(q[0]-c);y=np.cross(n_,x);poly(m,kind,q,np.stack([(q-c)@x,(q-c)@y],1))
def curve(Q,n):
 "Smooth line through points."
 Q=np.array(Q,float);o=[]
 for i in range(len(Q)-1):
  a,b,c,d=Q[max(i-1,0)],Q[i],Q[i+1],Q[min(i+2,len(Q)-1)]
  for t in np.linspace(0,1,n+1)[:-1]:o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
 return np.array(o+[Q[-1]])
def rod(name,kind,Q,r,sides=8,flat=1.,up=(0,0,1),wob=0.,seed=0,close=True,twist=0.):
 "Round or oval bar along a line of points; r is one radius or one per point; wob makes it uneven like a branch."
 Q=np.asarray(Q,float);r=np.broadcast_to(np.asarray(r,float),(len(Q),));g=np.random.default_rng(seed);t=np.linspace(0,2*pi,sides+1);o=[];a=unit(Q[1]-Q[0]);x=np.cross(a,up);x=unit(x) if np.linalg.norm(x)>1e-3 else unit(np.cross(a,(1,0,0)))
 for i in range(len(Q)):
  d=unit(Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)]);x=unit(x-d*(x@d));y=np.cross(d,x);k=1+wob*g.uniform(-1,1,sides);k=np.append(k,k[0]);a_=t+twist*i;o.append(Q[i]+(r[i]*k*np.cos(a_))[:,None]*x+(r[i]*flat*k*np.sin(a_))[:,None]*y)
 rings(name,kind,o,close,grain='v')
def block(name,kind,lo,hi,b=3.,fr=W,grain=None,jit=0.,seed=0,wear=0.):
 "Bevelled board: grain runs along its longest side. jit moves its corners a little, as hand-sawn wood has it."
 lo,hi=np.array(lo,float),np.array(hi,float);e=hi-lo;ax=int(e.argmax()) if grain is None else grain;u,v=[i for i in range(3) if i!=ax];g=np.random.default_rng(seed);b=min(b,.45*min(e[u],e[v]));c=(lo+hi)/2
 I=lambda d:np.array([[lo[u]+d+b,lo[v]+d],[hi[u]-d-b,lo[v]+d],[hi[u]-d,lo[v]+d+b],[hi[u]-d,hi[v]-d-b],[hi[u]-d-b,hi[v]-d],[lo[u]+d+b,hi[v]-d],[lo[u]+d,hi[v]-d-b],[lo[u]+d,lo[v]+d+b],[lo[u]+d+b,lo[v]+d]])
 J=g.uniform(-jit,jit,(2,4,2));J=np.repeat(J,2,1);J=np.roll(J,1,1);J=np.concatenate([J,J[:,:1]],1);o=[]
 for s,d,k in((lo[ax],b,0),(lo[ax]+b,0,0),(hi[ax]-b,0,1),(hi[ax],b,1)):
  q=np.zeros((9,3));q[:,[u,v]]=I(d)+J[k];q[:,ax]=s;o.append(q)
 with part(name):
  full('w',kind,[fr(*q.T) for q in o],even=True,grain='v');w_=[v,u] if e[v]>e[u] else [u,v]
  for q,m in((o[0],'a'),(o[-1],'b')):poly(m,kind,fr(*q[:-1].T),q[:-1][:,w_])
def lathe(name,kind,prof,n=24,fr=W,close=False,dent=0.,seed=0,grain='u',oval=1.,orient=True):
 "Turned part that keeps every point of its outline: walls and flat stretches as the kit's turn, with n sides. orient=False for an open shell: the outline then runs outside up, inside down."
 with part(name,orient=orient):
  if dent or oval!=1.:
   g=np.random.default_rng(seed);h=[(k,g.uniform(0,2*pi),g.uniform(.3,1)/k) for k in(2,3,5)];turn('t',kind,prof,fr,n,grain=grain,tol=.02,shape=lambda t,r:1+dent*sum(a*cos(k*t+f) for k,f,a in h))
  else:
   globals()['TOL']=(999,)*4;pr=np.array(prof,float);turn_n(kind,pr,fr,n,grain)
def turn_n(kind,pr,fr,n,grain):
 th=np.linspace(0,2*pi,n+1);d=np.diff(pr,axis=0);disc=np.abs(d[:,0])>np.abs(d[:,1])*1.2;i=0;k=0
 while i<len(d):
  j=i
  while j<len(d) and disc[j]==disc[i]:j+=1
  q=pr[i:j+1];x,y=q[:,:1]*np.cos(th),q[:,:1]*np.sin(th);G=fr(x,y,np.broadcast_to(q[:,1:2],x.shape))
  if disc[i]:X,Y=x-x.min(),y-y.min()
  else:X=np.repeat(((th-th[0])*q[:,0].mean())[None],len(q),0);Y=np.repeat(np.concatenate([[0],np.hypot(*np.diff(q,axis=0).T).cumsum()])[:,None],n+1,1)
  key=island(f't{k}',X.max(),Y.max(),kind,'round' if disc[i] else grain,1.,M0);w=n+1;add(G.reshape(-1,3),[(u*w+v,u*w+v+1,u*w+w+v+1,u*w+w+v) for u in range(len(q)-1) for v in range(n)],np.stack([X,Y],-1).reshape(-1,2),key);i=j;k+=1
def runs(*L,n=3,tol=None):
 "Outline from pieces: each list of points is one smooth stretch, corners stay sharp where two lists meet. Points that change the line by less than tol (mm) go."
 o=[];tol=tol or .0035*max(abs(np.ptp(np.concatenate([np.array(q,float) for q in L]),0)))
 for q in L:
  c=curve([(*a,0) for a in q],n)[:,:2] if len(q)>2 else np.array(q,float);c=c[thin(c[:,None],tol)];o+=[tuple(a) for a in (c[1:] if o and np.allclose(o[-1],c[0]) else c)]
 return o
def body(name,kind,*L,n=24,k=3,fr=W,**a):lathe(name,kind,runs(*L,n=k),n,fr,**a)

def loft(name,kind,L,b=4.,fr=W,grain='u',close=True):
 "Box whose half width, half depth and middle change with height: rows of (half x, half y, z[, middle x, middle y]). Corners bevelled."
 o=[]
 for q in L:
  a,c,z=q[:3];mx,my=(list(q[3:])+[0,0])[:2];p=np.array([(-a+b,-c),(a-b,-c),(a,-c+b),(a,c-b),(a-b,c),(-a+b,c),(-a,c-b),(-a,-c+b),(-a+b,-c)]);o.append((np.stack([p[:,0]+mx,p[:,1]+my,np.full(9,float(z))],1)))
 with part(name):
  full('w',kind,[fr(*q.T) for q in o],grain=grain)
  if close:
   for q,m in((o[0],'a'),(o[-1],'b')):poly(m,kind,fr(*q[:-1].T),q[:-1][:,:2])
def pillow(name,kind,X,Y,Z,at=None,nu=22,nv=14,pinch=.13,seed=0,lump=.05,hem=0.):
 "Stuffed sack: half sizes X, Y, Z; corners stay out, edges draw in; at(x,y,z) bends it."
 g=np.random.default_rng(seed);f=[(g.uniform(1,3.5),g.uniform(1,3.5),g.uniform(0,6.3),g.uniform(.4,1)) for _ in range(6)];s=lambda n:np.sin(np.linspace(-1,1,n)*pi/2)*.6+np.linspace(-1,1,n)*.4;u,v=np.meshgrid(s(nu),s(nv));x=X*u*(1-pinch*(1-v*v)*np.abs(u)**4);y=Y*v*(1-pinch*(1-u*u)*np.abs(v)**4);e=np.sqrt(np.clip(1-np.abs(u)**3.2,0,1)*np.clip(1-np.abs(v)**3.2,0,1));w=sum(a*np.sin(i*u*2+j*v*2+p) for i,j,p,a in f)/4
 with part(name):
  for m,k in(('t',1),('b',-1)):
   z=k*Z*e*(1+lump*w*k*2);P_=np.stack([x,y,z],-1);P_=P_ if at is None else at(P_);full(m,kind,P_,flat=np.stack([x,y],-1))
def arch(name,kind,x0,x1,L,b=3.):
 "Outline in y, z carried from x0 to x1, ends closed."
 L=np.asarray(L,float);I=inset(L,b);o=[np.stack([np.full(len(q),x),q[:,0],q[:,1]],1) for q,x in((I,x0),(L,x0+b),(L,x1-b),(I,x1))]
 with part(name):
  full('w',kind,o,even=True,grain='v')
  for q,m in((o[0],'a'),(o[-1],'b')):poly(m,kind,q[:-1],q[:-1][:,1:])

_plate,_along=plate,along
def plate(name,*a,**k):
 with part(name):_plate('p',*a,**k)
def along(name,*a,**k):
 with part(name):_along('p',*a,**k)
# -- weapons lie along y, flat side to z
def tube(name,kind,rows,n=16,ax='y',pw=2.,close=True,k=3,jag=None):
 "Closed body along an axis: rows (s, half a, half b, middle a, middle b), a = x (or y along x), b = z. pw 2 is an oval, 4 a soft box. Smooth between rows when k>1; a row given twice makes a corner."
 L=[];R_=[(list(r)+[0,0])[:5] for r in rows];i=0
 while i<len(R_)-1:
  j=i+1
  while j<len(R_)-1 and R_[j]!=R_[j+1]:j+=1
  c=curve(R_[i:j+1],k) if j-i>1 and k>1 else np.array(R_[i:j+1],float);L+=[*(c[1:] if L and np.allclose(L[-1],c[0]) else c)];i=j+1 if j<len(R_)-1 else j
 th=np.linspace(0,2*pi,n+1);e=2/pw;C=np.sign(np.cos(th))*np.abs(np.cos(th))**e;S_=np.sign(np.sin(th))*np.abs(np.sin(th))**e;o=[]
 for s,a,b,ca,cb in L:
  a,b=max(a,.05),max(b,.05);u,v=ca+a*C,cb+b*S_;o.append(np.stack([u,np.full(n+1,s),v],1) if ax=='y' else np.stack([np.full(n+1,s),u,v],1))
 rings(name,kind,o,close,grain='v')
def edged(name,kind,rows,full=0,one=0,w=(.60,.30)):
 "Blade from rows (y, half width, half thickness, middle x, middle z). full = where the fuller ends (0: a plain ridge); one = side of the single edge."
 o=[]
 for r in rows:
  y,a,t,cx,cz=(list(r)+[0,0])[:5];t=max(t,.12)
  if one:p=[(a,0),(a*.30,t*.93),(-a*.80,t),(-a,t*.55),(-a,-t*.55),(-a*.80,-t),(a*.30,-t*.93)]
  elif full:
   g=np.clip((full-y)/70,0,1);d=1-.52*g;u=w[1]*(1-.0*g);p=[(a,0),(a*w[0],t*.80),(a*u,t),(a*u*.62,t*(d*.6+.4)),(0,t*d),(-a*u*.62,t*(d*.6+.4)),(-a*u,t),(-a*w[0],t*.80)];p=p+[(-x,-z) for x,z in p]
  else:p=[(a,0),(a*.62,t*.62),(0,t),(-a*.62,t*.62)];p=p+[(-x,-z) for x,z in p]
  p=np.array(p+p[:1]);o.append(np.stack([cx+p[:,0],np.full(len(p),float(y)),cz+p[:,1]],1))
 rings(name,kind,o,grain='v')
def depth_(Q,L):
 "How far points lie inside the closed outline L (negative: outside)."
 d=np.full(len(Q),1e9);odd=np.zeros(len(Q),bool)
 for a,b in zip(L[:-1],L[1:]):
  e=b-a;k=e@e
  if k<1e-12:continue
  t=np.clip((Q-a)@e/k,0,1);d=np.minimum(d,np.linalg.norm(Q-a-t[:,None]*e,axis=1))
  if a[1]!=b[1]:odd^=((a[1]>Q[:,1])!=(b[1]>Q[:,1]))&(Q[:,0]<e[0]*(Q[:,1]-a[1])/e[1]+a[0])
 return np.where(odd,d,-d)
def inset_(L,b):
 "inset() that gives way in barbs and points narrower than twice b, so the ground faces never cross."
 o=inset(L,b);todo=np.ones(len(L),bool)
 for k in(1,.75,.5,.33,.2,.1,.04):
  c=inset(L,b*k);o[todo]=c[todo];todo&=depth_(c,L)<.62*b*k
 o[-1]=o[0];return o
def cut_(name,kind,L,t,b,cz=0.,edge=.18,rot=None):
 "Flat piece from an outline in x, y: ground from its middle thickness t out to a thin edge over a width b."
 L=np.asarray(L,float);L=L if np.allclose(L[0],L[-1]) else np.vstack([L,L[:1]]);I=inset_(L,b);h=t/2;q=lambda M,z:np.stack([M[:,0],M[:,1],np.full(len(M),cz+z)],1)
 if rot is not None:ca,sa=cos(radians(rot)),sin(radians(rot));q=lambda M,z:np.stack([M[:,0]*ca-z*sa,M[:,1],M[:,0]*sa+z*ca+cz],1) # standing out from the axis at this angle
 with part(name):
  full('w',kind,[q(I,-h),q(L,-h*edge),q(L,h*edge),q(I,h)],grain='u',even=True)
  for z,m in((-h,'a'),(h,'b')):poly(m,kind,q(I[:-1],z),I[:-1])
def mirror_(L):return [(x,y) for x,y in L]+[(-x,y) for x,y in L[::-1]]
def smooth_(L,n=4):return [tuple(a[:2]) for a in curve([(*q,0) for q in L],n)]
ZF=lambda x=0,y=0,z=0:Fr((x,y,z),(1,0,0),(0,1,0))
def vane(name,kind,L,ang,t=.7,c=(0,0)):
 "Thin flat piece standing on a shaft that runs along y: outline in (distance from the axis, y)."
 a=radians(ang);f=Fr((c[0]+t/2*sin(a),0,c[1]-t/2*cos(a)),(cos(a),0,sin(a)),(0,1,0));L=np.asarray(L,float);plate(name,kind,np.vstack([L,L[:1]]) if not np.allclose(L[0],L[-1]) else L,t,f,.15)

def limb(name,kind,L,n=2,sides=10,up=(0,1,0),wob=.05,seed=0,pw=2.,bev=.12,foot=None):
 "Hewn branch, post or bent board: rows (x,y,z,half a,half b); a lies across up, b along it (as near as the direction allows). pw 2 oval, 5 a board. Ends slightly chamfered. foot cuts it level at that height."
 Q=curve(L,n) if n>1 and len(L)>2 else np.array(L,float);D_=np.array([unit(Q[min(i+1,len(Q)-1),:3]-Q[max(i-1,0),:3]) for i in range(len(Q))]);m=lambda i,s:np.array([*(Q[i,:3]+D_[i]*s*min(Q[i,3:].min()*bev*2,6.)),*Q[i,3:]]);e=lambda i:np.array([*Q[i,:3],*(Q[i,3:]*(1-bev))]);Q=np.array([e(0),m(0,1),*Q[1:-1],m(-1,-1),e(-1)]);D_=np.array([D_[0],*D_,D_[-1]]);g=np.random.default_rng(seed)
 th=np.linspace(0,2*pi,sides+1)+pi/sides*(pw>3);f=lambda c:np.sign(c)*np.abs(c)**(2/pw);C,S_=f(np.cos(th)),f(np.sin(th));u=np.array(up,float);k0=1+wob*g.uniform(-1,1,sides);o=[]
 for q,d in zip(Q,D_):
  x=unit(np.cross(d,u));y=np.cross(x,d);k=k0*(1+.5*wob*g.uniform(-1,1,sides));k=np.append(k,k[0]);o.append(q[:3]+(q[3]*k*C)[:,None]*x+(q[4]*k*S_)[:,None]*y)
 if foot is not None:o=[np.c_[p[:,:2],np.maximum(p[:,2],foot)] for p in o] # a slanted leg is cut level where it stands
 rings(name,kind,o,grain='v')
def slab(name,kind,L,z0,z1,b=6.):cut_(name,kind,L,z1-z0,b,(z0+z1)/2,1-2*b/(z1-z0))
# -- weapons measured from the original (pipe/sil.py): outlines and girths, then shaped anew ------------
def out_(tex='',box=None,**k):
 "Smoothed outline (x, y) of the original's parts with this texture; see sil.outline."
 import sil;return sil.outline(P.name,tex,box,**k)
def girth_(tex='',box=None,**k):
 import sil;return sil.rows(P.name,tex,box,**k)
def puff(name,kind,L,t,b,cz=0.,edge=.16,cap=None,prof=((.30,.60),(1.,1.)),back=True):
 "Cast piece from an outline: rounded over from its edge to a flat middle. prof = (part of b inwards, part of the half thickness); cap = another finish for the flat middle; back=False: flat behind (a relief laid on something)."
 L=np.asarray(L,float);L=L if np.allclose(L[0],L[-1]) else np.vstack([L,L[:1]]);h=t/2;I=[(inset_(L,b*a),f) for a,f in prof];q=lambda M,z:np.stack([M[:,0],M[:,1],np.full(len(M),cz+z)],1)
 R_=([q(M,-h*f) for M,f in I[::-1]]+[q(L,-h*edge)] if back else [q(L,-h)])+[q(L,h*edge)]+[q(M,h*f) for M,f in I]
 with part(name):
  full('w',kind,R_,grain='u',even=True)
  for r,M,m in((R_[0],I[-1][0] if back else L,'a'),(R_[-1],I[-1][0],'b')):poly(m,(cap or kind) if m=='b' or back else kind,r[:-1],M[:-1])
def both(name,kind,L,z,h,b,**k):
 "The same low relief on both flat sides, z = height of the ground, h = how far it stands out."
 for s in(-1,1):cut_(f'{name}{s}',kind,L,2*h,b,s*z,**k)
def shrink(L,d,eps=.5):
 "Outline drawn in by d mm; narrow places fall away, the biggest piece is kept."
 L=np.asarray(L,float);s=6.;lo=L.min(0)-3;M=np.zeros((((L.max(0)-lo+3)*s).astype(int)+1)[::-1],'u1');cv_=__import__('cv2');cv_.fillPoly(M,[np.round((L-lo)*s).astype(np.int32)],1);M=(cv_.distanceTransform(M,cv_.DIST_L2,5)>d*s).astype('u1');C,_=cv_.findContours(M,cv_.RETR_EXTERNAL,cv_.CHAIN_APPROX_NONE);q=cv_.approxPolyDP(max(C,key=cv_.contourArea),eps*s,True)[:,0]/s+lo;A=np.sum(q[:,0]*np.roll(q[:,1],-1)-q[:,1]*np.roll(q[:,0],-1));return q if A>0 else q[::-1]
def turned(name,kind,tex='',box=None,n=14,m=14,sm=1,pw=2.2,grow=0.,ys=None,k=1,clip=None,flat=1.,ends=0):
 "Round or oval body whose girth follows the original's along y."
 import sil;ys=np.linspace(*clip,m) if clip else ys;R_=sil.rows(P.name,tex,box,m,ys,sm)
 if ends:R_[0]=(R_[0][0],*R_[1][1:]);R_[-1]=(R_[-1][0],*R_[-2][1:])
 R_=spare_(np.array([r for r in R_ if not clip or clip[0]<=r[0]<=clip[1]]),.25);tube(name,kind,[(y,a+grow,b*flat+grow,x,z) for y,a,b,x,z in R_],n,pw=pw,k=k)
def spare_(R_,tol=.2):
 "Rows that lie on the straight line between their neighbours go."
 R_=np.asarray(R_,float);k=[0];i=0
 while i<len(R_)-1:
  j=len(R_)-1
  while j>i+1:
   t=((R_[i:j+1,0]-R_[i,0])/(R_[j,0]-R_[i,0]))[:,None]
   if np.abs(R_[i]+t*(R_[j]-R_[i])-R_[i:j+1]).max()<tol:break
   j-=1
  k.append(j);i=j
 return R_[k]
def straight(name,kind,tex='',box=None,m=16,tip=.12,full=0,one=0,w=(.60,.30),sm=1,thick=1.,cut=None,sharp=False):
 "Blade with the original's width and sweep; its angular point becomes a smooth one. tip = part of the length that is the point; cut = where it starts."
 import sil;A=sil.rows(P.name,tex,box,60);y0,y1=A[0][0],A[-1][0];y0=cut if cut is not None else y0;L=y1-y0;ys=np.concatenate([np.linspace(y0,y1-tip*L,m),y1-tip*L*(1-np.array([.2,.4,.58,.74,.87,.95]))]);R_=np.array(sil.rows(P.name,tex,box,ys=ys));R_[0,1:]=R_[1,1:];ys=R_[:,0];zz=np.interp(ys,ys,np.maximum.accumulate(R_[::-1,2])[::-1]);R_[:,2]=np.maximum(zz*thick,.8)
 if not sharp:
  a=R_[:,1].copy()
  for i in range(1,len(R_)-1):R_[i,1]=(a[i-1]+2*a[i]+a[i+1])/4 if ys[i]>y1-tip*1.6*L else a[i]
 R_[1:-1,3:]=(R_[:-2,3:]+2*R_[1:-1,3:]+R_[2:,3:])/4;q=R_[-1];R_=spare_(R_);edged(name,kind,[tuple(r) for r in R_]+[(y1,.35,.3,q[3],q[4])],full,one,w)
def held(y0,y1,a,b,cx=0.,cz=0.,sw=1.14,n=18,kind='grip',name='grip'):
 "Grip that swells in the middle."
 y=lambda f:y0+(y1-y0)*f;tube(name,kind,[(y(0),a*.96,b*.96,cx,cz),(y(.3),a*(1+sw)/2,b*(1+sw)/2,cx,cz),(y(.55),a*sw,b*sw,cx,cz),(y(.8),a*(1+sw)/2,b*(1+sw)/2,cx,cz),(y(1),a,b,cx,cz)],n,k=3)
def ringed(name,y,h,a,b,cz=0.,kind='fit',cx=0.,n=18):tube(name,kind,[(y-h/2,a-1.2,b-1.2,cx,cz),(y-h/2+.9,a,b,cx,cz),(y+h/2-.9,a,b,cx,cz),(y+h/2,a-1.2,b-1.2,cx,cz)],n,k=1)
def cab(name,x,y,z,a,b,h,kind='stone',n=10):
 "Polished stone or boss on both flat sides at x, y: half sizes a, b, standing h above z."
 for s in(-1,1):t=np.linspace(0,2*pi,n+1)*s;rings(f'{name}{s}',kind,[np.stack([x+a*r*np.cos(t),y+b*r*np.sin(t),np.full(n+1,s*(z+h*u))],1) for r,u in((1.,-.3),(.90,.45),(.60,.86),(.2,1.))])
def horn(name,kind,Q,r,flat=.8,sides=6,n=2):
 "Hook, claw or thorn along a line of points (x,y) or (x,y,z); r = radius at the root (or one per point), runs out to a point."
 Q=[(list(q)+[0])[:3] for q in Q];C=curve(Q,n);t=np.linspace(0,1,len(C));R_=np.interp(t,np.linspace(0,1,len(r)),r) if np.ndim(r) else np.maximum(r*(1-t**1.5),.25);rod(name,kind,C,R_,sides,flat)
def twin(f,*a,**k):
 "Runs a shape once for each side: f(side)."
 for s in(-1,1):f(s,*a,**k)
def fitbox(lim=.06):
 "Last call of a shape: brings it to the original's box when it is only a little off."
 A=np.array(V,float);lo,hi=A.min(0),A.max(0);l,h=BOX;k=(h-l)/np.maximum(hi-lo,1e-6)
 for i in range(3):
  if abs(k[i]-1)>lim and abs((h-l)[i]-(hi-lo)[i])>4:print('fitbox: far off on',i,round(k[i],2));k[i]=1.;lo[i],l=lo[i],np.array([lo[j] if j==i else l[j] for j in range(3)])
 A=(A-lo)*k+l
 for i in range(len(V)):V[i]=tuple(A[i])
def both_at(name,kind,L,cz,z,h,b=1.4):
 "both() on a piece whose middle lies at cz."
 for s in(-1,1):cut_(f'{name}{s}',kind,L,2*h,b,cz+s*z)
def cab_at(name,x,y,cz,z,a,b,h,kind='stone',n=10):
 i=len(V);cab(name,x,y,z,a,b,h,kind,n)
 for j in range(i,len(V)):q=V[j];V[j]=(q[0],q[1],q[2]+cz)
def flange_(name,kind,y0,y1,r,t,lobes=0,cx=0.,cz=0.,amp=.07):
 "Round or lobed guard plate across the blade."
 th=np.linspace(0,2*pi,41);k=1+amp*np.cos(lobes*th)*(lobes>0);rings(name,kind,[np.stack([cx+r*f*k*np.cos(th),np.full(41,float(y)),cz+t*f*k*np.sin(th)],1) for y,f in((y0,.95),(y0+1,1.),(y1-1,1.),(y1,.95))],grain='u')
def meet_(L,dx=0.,dy=0.,d=0.,eps=.4,n=2,keep=None):
 "Where an outline and its copy moved by dx, dy overlap, drawn in by d: a panel that follows one side."
 import sil;L=np.asarray(L,float);s=5.;lo=L.min(0)-4-abs(dx)-abs(dy);wh=((np.ptp(L,axis=0)+8+2*abs(dx)+2*abs(dy))*s).astype(int);cv_=sil.cv;M=[]
 for o in((0,0),(dx,dy)):
  m=np.zeros(wh[::-1],'u1');cv_.fillPoly(m,[np.round((L+o-lo)*s).astype(np.int32)],1);M.append(m)
 if keep:a,b=((np.array([keep[0],keep[2]])-lo)*s).astype(int),((np.array([keep[1],keep[3]])-lo)*s).astype(int);M[1][max(a[1],0):b[1],max(a[0],0):b[0]]=1
 m=M[0]&M[1]
 if d:m=(cv_.distanceTransform(m,cv_.DIST_L2,5)>d*s).astype('u1')
 C,_=cv_.findContours(m,cv_.RETR_EXTERNAL,cv_.CHAIN_APPROX_NONE);q=cv_.approxPolyDP(max(C,key=cv_.contourArea),eps*s,True)[:,0]/s+lo;q=sil.rounded(q,50.,n,.25);A=np.sum(q[:,0]*np.roll(q[:,1],-1)-q[:,1]*np.roll(q[:,0],-1));return q if A>0 else q[::-1]
def ribbon(tex,box,y0,y1,w,off=0.,m=12,point=.45):
 "Outline of a strip that follows the middle of a curved piece and ends in a point: w = half width, off = part of the half width it lies beside the middle."
 import sil;R_=sil.rows(P.name,tex,box,ys=np.linspace(y0,y1,m),sm=1);h=[w*min(1,max(.02,(1-i/(m-1))/point))**.6 for i in range(m)];return [(r[3]+off*r[1]+a,r[0]) for r,a in zip(R_,h)]+[(r[3]+off*r[1]-a,r[0]) for r,a in zip(R_,h)][::-1]
# -- turned things measured from the original (pipe/chain.py) ------------------------------------------
def smoothline(Q,corner=46.,n=3,fil=2.):
 "Open outline (r, z): smooth between its sharp corners, every sharp corner rounded over fil mm."
 Q=[np.array(q,float) for q in Q];Q=[q for i,q in enumerate(Q) if not i or np.linalg.norm(q-Q[i-1])>.05];m=len(Q);ang=lambda a,b:np.degrees(np.arccos(np.clip(a@b/max(1e-9,np.linalg.norm(a)*np.linalg.norm(b)),-1,1)));C=[0]+[i for i in range(1,m-1) if ang(Q[i]-Q[i-1],Q[i+1]-Q[i])>corner]+[m-1];o=[Q[0]]
 for a,b in zip(C,C[1:]):
  S_=Q[a:b+1]
  for s in range(len(S_)-1):
   p1,p2=S_[s],S_[s+1]
   if len(S_)<3:o.append(p2);continue
   p0=S_[s-1] if s else 2*p1-p2;p3=S_[s+2] if s+2<len(S_) else 2*p2-p1;d=[max(1e-3,np.linalg.norm(x)**.5) for x in(p1-p0,p2-p1,p3-p2)];t1=(p1-p0)/d[0]-(p2-p0)/(d[0]+d[1])+(p2-p1)/d[1];t2=(p2-p1)/d[1]-(p3-p1)/(d[1]+d[2])+(p3-p2)/d[2];t1,t2=t1*d[1],t2*d[1]
   for u in np.linspace(0,1,n+1)[1:]:o.append((2*u**3-3*u*u+1)*p1+(u**3-2*u*u+u)*t1+(3*u*u-2*u**3)*p2+(u**3-u*u)*t2)
 r=[o[0]]
 for i in range(1,len(o)-1):
  a,b,c=o[i-1],o[i],o[i+1];la,lb=np.linalg.norm(b-a),np.linalg.norm(c-b)
  if ang(b-a,c-b)<32 or b[0]<.5:r.append(b);continue
  d=min(fil,.42*la,.42*lb);p,q=b+(a-b)/la*d,b+(c-b)/lb*d;r+=[p,(p+q)/4+b/2,q]
 return np.array(r+[o[-1]])
def beads_(Q,L):
 "Beads (h>0) and grooves (h<0) turned into the outside of an outline: L = (z, h, half width)."
 for z,h,w in L or ():
  i=next((i for i in range(len(Q)-1) if (Q[i,1]-z)*(Q[i+1,1]-z)<=0 and Q[i,1]!=Q[i+1,1]),None)
  if i is None:continue
  f=lambda y:np.interp(y,*(np.array(sorted({float(b):float(a) for a,b in Q[max(0,i-6):i+8]}.items())).T));up=1 if Q[i+1,1]>Q[i,1] else -1;j0=i
  while j0>0 and abs(Q[j0,1]-z)<w and (z-Q[j0,1])*up>=0:j0-=1
  j1=i+1
  while j1<len(Q)-1 and abs(Q[j1,1]-z)<w:j1+=1
  N_=[(f(z+up*t*w)+h*k,z+up*t*w) for t,k in((-1,0),(-.72,.72),(0,1),(.72,.72),(1,0))];Q=np.vstack([Q[:j0+1],N_,Q[j1:]])
 return Q
def pot_(name='b',kind='clay',i=0,sl=None,pts=None,hollow=None,foot=1,corner=46,n=32,k=3,scale=.978,bead=(),fil=None,dz=0,c=None,oval=None,tol=None,inn=None,lift=0,grain='u'):
 "Turned vessel from the original's outline (piece i, points sl) or from pts. hollow = (wall mm, height of the floor inside): its own inside; inn = outline of the inside from the rim down; bead: see beads_."
 import chain;a=chain.comps(P.name)[i];Q=np.array(pts if pts is not None else a['path'][slice(*sl) if sl else slice(None)],float);Q[:,0]*=scale;Q[:,1]+=dz;S_=max(np.ptp(Q[:,1]),1.3*Q[:,0].max());fil=fil or min(6.,max(1.2,.011*S_));c=a['c'] if c is None else c;c=np.where(np.abs(c)<3,0,c);sq=oval or a['sq']
 if Q[0,0]>2:Q=np.vstack([(0,Q[0,1]),Q])
 r,z=Q[1];f=min(5.,.022*S_)*foot
 if foot and Q[0,0]<.5 and abs(Q[0,1]-z)<1 and r>5*f:Q=np.vstack([(0,z+f),(r-3.4*f,z+f),(r-2.4*f,z),Q[1:]])
 if inn is not None:Q=np.vstack([Q,inn])
 if hollow and Q[-1,0]<2:Q=Q[:-1]
 O=beads_(smoothline(Q,corner,k,fil),bead)
 if hollow:
  t,zf=hollow;m=int(np.argmax(O[:,1]>=O[-1,1]-.2)) if 0 else len(O)-1;D_=np.gradient(O,axis=0);D_/=np.maximum(1e-6,np.linalg.norm(D_,axis=1,keepdims=True));I=O+np.stack([-D_[:,1],D_[:,0]],1)*t;top=O[-1];I=np.array([q for q,w in zip(I,O) if zf<=q[1]<top[1]-.9*t and w[1]<top[1]-.5*t and q[0]>1.5]);keep=[]
  for q in I[::-1]:
   if not keep or q[1]<keep[-1][1]-.3:keep.append(q)
  I=np.array(keep) if keep else np.zeros((0,2));e=O[-1];e2=(max(1.5,(I[0,0] if len(I) else e[0]-t)),e[1]-.25*t);J=[e2] if e2[0]<e[0]-.3 else [];rf=(I[-1,0] if len(I) else e2[0]);O=np.vstack([O,*[np.array([j]) for j in J],I,[(rf*.72,zf-.25*t if len(I) else zf),(0,zf-.3*t)]])
 elif O[-1,0]>2:O=np.vstack([O,(0,O[-1,1])])
 O=O[thin(O[:,None],tol or .0022*S_)];O[:,1]+=lift;fr=lambda x,y,zz:np.stack(np.broadcast_arrays(x+c[0],y/sq+c[1],zz),-1);lathe(name,kind,O,n,fr,grain=grain);return O
def pots():
 for q in P.parts:pot_(**q)
 e=getattr(P,'also',None)
 for f in ([e] if isinstance(e,str) else e or ()):globals()[f]()
 if getattr(P,'fit',1):fitround()
def fitround(lim=.07):
 "As fitbox, but what is round stays round: x and y share one factor."
 A=np.array(V,float);lo,hi=A.min(0),A.max(0);l,h=BOX;e=np.maximum(hi-lo,1e-6);k=(h-l)/e
 if abs(k[0]/k[1]-1)<.075:k[:2]=k[:2].mean()
 for i in range(3):
  if abs(k[i]-1)>lim and abs((h-l)[i]-e[i])>4:print('fitround: far off on',i,round(k[i],2));k[i]=1.
 A=(A-(lo+hi)/2)*k+(l+h)/2
 for i in range(len(V)):V[i]=tuple(A[i])
# -- paper: bodies that are thin and bent ----------------------------------------------------------------
def skin(name,kt,kb,ke,T,B,mid=()):
 "Thin or thick body between two grids of points (rows, columns, 3): kt above, kb below, ke all round. mid = (part of the way up, mm the last column stands out there): uneven cut edge of a page block."
 T,B=np.asarray(T,float),np.asarray(B,float);n,m=T.shape[:2];I=[(0,j) for j in range(m)]+[(i,m-1) for i in range(1,n)]+[(n-1,j) for j in range(m-2,-1,-1)]+[(i,0) for i in range(n-2,-1,-1)];i,j=np.array(I).T;a,b=T[i,j],B[i,j]
 d=T[:,-1]-T[:,-2];d[:,2]=0;d/=np.maximum(1e-6,np.linalg.norm(d,axis=1,keepdims=True));out=d[i]*(j==m-1)[:,None]
 with part(name):full('t',kt,T);full('b',kb,B);full('e',ke,[b]+[b+(a-b)*f+out*o for f,o in mid]+[a],even=True)
def bent(name,kt,kb,ke,L,h,t=2.,nx=6,ny=7):
 "Sheet cut to any outline L (x, y, not closed) and bent: h(x, y) = height of its upper face; cut into nx x ny fields so that it can bend."
 L=np.asarray(L,float).round(2);lo,hi=L.min(0),L.max(0);X=[np.linspace(lo[a],hi[a],n+1).round(2) for a,n in((0,nx),(1,ny))];R_=[]
 for p,q in zip(L,np.roll(L,-1,0)):
  k={0.}
  for a in(0,1):
   if abs(q[a]-p[a])>1e-6:k|={float(f) for f in (X[a]-p[a])/(q[a]-p[a]) if 1e-4<f<1-1e-4}
  for f in sorted(k):
   c=(p+(q-p)*f)
   for a in(0,1):
    e=X[a][np.abs(X[a]-c[a]).argmin()];c[a]=e if abs(e-c[a])<.006 else c[a]
   R_.append(c.round(3))
 R_=np.array(R_)
 def clip(P_,a,v,s):
  o=[]
  for p,q in zip(P_,P_[1:]+P_[:1]):
   A,B=s*(p[a]-v)>=-1e-9,s*(q[a]-v)>=-1e-9
   if A:o.append(p)
   if A!=B and abs(q[a]-p[a])>1e-9:
    f=(v-p[a])/(q[a]-p[a])
    if 1e-9<f<1-1e-9:c=[p[0]+(q[0]-p[0])*f,p[1]+(q[1]-p[1])*f];c[a]=v;o.append(tuple(c))
  return o
 from mathutils import Vector
 with part(name):
  kk=[(island('t',*(hi-lo),kt,'u',1.,M0),0.),(island('b',*(hi-lo),kb,'u',1.,M0),-t)]
  for i in range(nx):
   for j in range(ny):
    q=[tuple(p) for p in R_]
    for a,v,s in((0,X[0][i],1),(0,X[0][i+1],-1),(1,X[1][j],1),(1,X[1][j+1],-1)):q=clip(q,a,v,s)
    q=[p for e,p in enumerate(q) if np.hypot(p[0]-q[e-1][0],p[1]-q[e-1][1])>1e-3]
    if len(q)<3:continue
    q=np.array(q);A=abs((q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]).sum())/2
    if A<.5:continue
    f=[(0,1,2,3)] if len(q)==4 and A>.99*np.prod((hi-lo)/[nx,ny]) else [tuple(e) for e in tessellate_polygon([[Vector((*e,0)) for e in q]])]
    for k,d in kk:add(np.column_stack([q,h(q[:,0],q[:,1])+d]),f if d==0 else [e[::-1] for e in f],q-lo,k)
  r=np.vstack([R_,R_[:1]]);z=h(r[:,0],r[:,1]);full('e',ke,[np.column_stack([r,z-t]),np.column_stack([r,z])],even=True)
