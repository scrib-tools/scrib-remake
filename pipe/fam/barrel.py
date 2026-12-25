PROPS={
 'contain_barrel_01':dict(fn='barrel',size=2048,share=['stud','bstud'],p=dict(staves=22,r0=343,r1=393,z0=-477,z1=475,head=(-407,405),bands=((-256,-156),(120,220)),studs=14),
  fin=dict(stave=dict(fn='wood',boards=('ring',22),tone='grey',under=(120,-256,392),low=1),chime=dict(fn='wood',boards=('ring',22),tone='grey',scan='rough_wood_x',end=1),head=dict(fn='wood',boards=('y',118),tone='grey',low=0),band=dict(fn='iron',tone='bronze',rust=.38),hoop=dict(fn='iron',tone='black',rust=.6),stud=dict(fn='iron',tone='bright',rust=.25),bung=dict(fn='wood',tone='brown'))),
 'contain_barrel10':dict(fn='barrel',size=2048,p=dict(staves=20,r0=346,r1=428,z0=-917,z1=293,head=(-868,245),bands=((-838,-712),(88,214)),studs=0,hoops=0),
  fin=dict(stave=dict(fn='wood',boards=('ring',20),tone='post',low=1),chime=dict(fn='wood',boards=('ring',20),tone='post',end=1),head=dict(fn='wood',boards=('y',118),tone='post'),band=dict(fn='wood',tone='brace',scan='Wood066',k=3.,deg=12),bung=dict(fn='wood',tone='brown'))),
}
#SHAPES
def barrel():
 n=P.staves;g=np.random.default_rng(7);zc=(P.z0+P.z1)/2;hh=(P.z1-P.z0)/2;R=lambda z:P.r1-(P.r1-P.r0)*np.abs((z-zc)/hh)**1.9;e=.045
 a=np.concatenate([[(i+e)/n,(i+1-e)/n] for i in range(n)]+[[1+e/n]])*2*pi;rs=np.repeat(g.uniform(-1.5,2.,n),2);rs=np.append(rs,rs[0]);dz=np.repeat(g.uniform(-3.5,1.,n),2);dz=np.append(dz,dz[0]);cs,sn=np.cos(a),np.sin(a)
 def row(r,z,k=1.,up=0.):r=r+rs*k;return np.stack([r*cs,r*sn,np.full(len(a),float(z))+dz*up],1)
 mid=[z for q in P.bands for z in((q[0]+q[1])/2,)];wall=sorted([P.z0+9,P.z0+130,*mid,(mid[0]+mid[1])/2,P.z1-130,P.z1-9]);T_=34.
 with part('body'):
  full('wall','stave',[row(R(z),z) for z in wall],even=True)
  for s,z,h,m in((1,P.z1,P.head[1],'t'),(-1,P.z0,P.head[0],'b')):
   full('chime'+m,'chime',[row(R(z-9*s),z-9*s),row(R(z)-7,z,up=s),row(R(z)-T_+6,z,up=s),row(R(z)-T_,z-8*s),row(R(z)-T_-2,h,0)],grain='u',even=True)
   q=row(R(z)-T_-2,h,0)[:-1];poly('head'+m,'head',q,q[:,:2])
 def band(name,kind,z0,z1,t,b=5.):
  with part(name):full('h',kind,[row(R(z)+d,z,.6) for d,z in((-3,z0),(t,z0+b*.3),(t,z1-b*.3),(-3,z1))],grain='u',even=True)
 for i,(z0,z1) in enumerate(P.bands):
  band(f'band{i}','band',z0,z1,6. if P.studs else 13.)
  for j in range(P.studs):w=(j+.5*i)/P.studs*2*pi;z=(z0+z1)/2;stud(f'stud{i}_{j}',cyl(w+.05,z,R(z)+6.),11.,7.,'stud')
 for i,(z0,z1) in enumerate(((P.z0+30,P.z0+78),(P.z1-78,P.z1-30))[:2*getattr(P,'hoops',1)]):
  band(f'hoop{i}','hoop',z0,z1,3.2,3.)
  for j in range(2):stud(f'bstud{i}_{j}',cyl(-1.2+.055*j,(z0+z1)/2,R((z0+z1)/2)+3.),8.,4.,'hoop',6)
 with part('bung'):turn('b','bung',[(0,9),(24,9),(27,5),(27,-6)],cyl(-pi/2+pi/n,-18,R(-18)),16,tol=.6)
