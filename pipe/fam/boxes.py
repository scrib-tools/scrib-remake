_CR=lambda c,d:dict(fn='crate',size=2048,share=['beam','brace'],p=dict(c=c,d=d),fin=dict(plank=dict(fn='wood',boards=('face',146,.5),tone='grey',low=1,gap=4.),brace=dict(fn='wood',tone='olive'),beam=dict(fn='iron',tone='bronze',rust=.45,stud=dict(c=(0,0,c),h=(457,457,457),inset=38,pitch=115,r=11))))
def _BK(tone,gold,x0,x1,y,size=1024,**k):
 r=tuple((s*y*f,3.) for f in(.32,.75) for s in(-1,1));return dict(fn='book',size=size,p=dict(x0=x0,x1=x1,y=y),fin=dict(cover=dict(fn='cover',tone=tone,gold=gold,box=(x0+34,x1,-y,y),ribs=r+tuple((a-9 if a<0 else a+9,1.2) for a,_ in r),**k),pages=dict(fn='pages')))
_M=dict(iron=dict(fn='iron',tone='black',rust=.4))
PROPS={
 'text_octavo_03':_BK((132,28,30),(158,124,72),-150,382,230,frames=((.05,.012),(.22,.012),(.25,.006)),dots=(.135,.06,17.),emblem='crest'),
 'text_octavo_05':_BK((122,72,40),(156,120,56),-229,229,279,frames=((.06,.008),(.09,.005)),edge=(74,42,24),wear=1.),
 'text_octavo_06':_BK((48,49,33),(132,112,56),-215,215,243,frames=((.05,.008),),plate=(.36,.82),emblem='mark',edge=(26,28,20),wear=.8),
 'text_octavo_07':_BK((74,18,20),(140,86,50),-215,215,264,frames=((.05,.008),),edge=(38,10,12),wear=1.),
 'text_quarto_03':_BK((44,41,34),(160,116,88),-205,205,339,frames=((.05,.01),(.27,.012),(.33,.005)),dots=(.16,.075,21.),emblem='shield',wear=.6),
 'contain_crate_01':_CR(457,0),'contain_crate_02':_CR(0,1),
 'contain_chest10':dict(fn='chest10',size=1024,p={},fin=dict(wood=dict(fn='wood',tone='olive',boards=('wall',112,.5)),iron=dict(fn='iron',tone='black',rust=.75))),
 'contain_chest_small_02':dict(fn='casket',size=1024,p={},fin=dict(wood=dict(fn='wood',tone='red',scan='Wood066',k=3.4,deg=8,polish=.5),edge=dict(fn='wood',tone='brown',scan='Wood066',k=3.4,deg=8,polish=.4),band=dict(fn='carved',z=(57,83),axis=2,pitch=30.,tone='red',scan='Wood066',k=3.4,deg=8,polish=.5),iron=dict(fn='iron',tone='bronze',rust=.2))),
 'contain_de_chest_01':dict(fn='dchest1',size=1024,share=['strap','post','foot','cap'],p={},fin=dict(wood=dict(fn='carved',z=(-222,-140),axis=2,pitch=66.,tone='swirl',scan='Wood066',k=2.4,deg=10,polish=.35),lidw=dict(fn='carved',z=(180,222),axis=2,pitch=62.,tone='swirl',scan='Wood066',k=2.4,deg=10,polish=.35),panel=dict(fn='wood',tone='swirl',scan='Wood066',k=1.8,deg=10,polish=.35),iron=dict(fn='iron',tone='black',rust=.3))),
 'contain_de_chest_02':dict(fn='dchest2',size=1024,share=['post','railxt','railyt','railx','raily'],p={},fin=dict(wood=dict(fn='wood',tone='weath',boards=('wall',104,.5)),pole=dict(fn='wood',tone='old',k=3.),iron=dict(fn='iron',tone='black',rust=.4))),
 'contain_com_chest_02':dict(fn='cchest',size=1024,share=['strapl','strapb','endl','endb','ringa','ringb'],p={},fin=dict(wood=dict(fn='grainy',tone='dark',streak=.18,boards=('wall',100,.5)),iron=dict(fn='iron',tone='strip0',rust=.12,stud=None))),
 'contain_com_sack_01':dict(fn='sack',size=1024,p=dict(k=1),fin=dict(cloth=dict(fn='cloth',tone=(98,85,61)))),
 'contain_com_sack_03':dict(fn='sack',size=1024,p=dict(k=3),fin=dict(cloth=dict(fn='cloth',tone=(98,85,61)))),
 'contain_com_sack_02':dict(fn='bag',size=1024,p={},fin=dict(cloth=dict(fn='cloth',tone=(98,85,61)),rope=dict(fn='wicker',tone=(116,96,62),stakes=26,pitch=8.))),
 'furn_kneeling_stool_01':dict(fn='kneel',size=1024,p={},fin=dict(wood=dict(fn='wood',tone='old'),cloth=dict(fn='cloth',tone=(98,91,67),k=3.6))),
}
for _k in PROPS: # broad wood: OpenMW gets a height map, twice as deep as measured
    if _k.startswith(('contain_crate', 'contain_de_crate', 'contain_chest', 'contain_com_chest', 'contain_de_chest')):PROPS[_k]['relief']=2
#SHAPES
def book():
 x0,x1,y=P.x0,P.x1,P.y
 for s in(-1,1):
  lo,hi=sorted((s*31,s*43));block(f'board{s}','cover',(x0+34,-y,lo),(x1,y,hi),3.5,grain=1)
 # back: a bowed strip with four raised cords
 ys=[-y,-y+4];Y=[-.75*y,-.32*y,.32*y,.75*y]
 for c in Y:ys+=[c-13,c-6,c+6,c+13]
 ys+=[y-4,y];G=[];t=np.linspace(-1,1,9)
 for i,yy in enumerate(ys):
  k=6. if any(abs(yy-c)<7 for c in Y) else 0.;e=2. if i in(0,len(ys)-1) else 0;xo=x0+6-k+e+34*np.abs(t)**2.6;zo=t*(43-e);xi=np.array([x0+42,x0+22,x0+42]);G.append(np.concatenate([np.stack([xo,np.full(9,yy),zo],1),np.stack([xi,np.full(3,yy),np.array([30,0,-30.])],1),[[xo[0],yy,zo[0]]]]))
 rings('spine','cover',G,grain='v')
 u=np.linspace(-1,1,7);a,b=x0+30,x1-13;G=[]
 for yy in(-y+13,y-13):G.append(np.concatenate([np.stack([b-9*(1-u**2),np.full(7,yy),u*33],1),[[a,yy,33],[a,yy,-33],[b,yy,-33]]]))
 rings('pages','pages',G)
def crate():
 c,h=P.c,457.;b=76.;block('in','plank',(-h+14,-h+14,c-h+14),(h-14,h-14,c+h-14),2.,grain=2);k=0
 for ax in range(3):
  for s in(-1,1):
   for t in(-1,1):
    lo=np.full(3,-h);hi=np.full(3,h);u,v=[i for i in range(3) if i!=ax]
    for a,q in((u,s),(v,t)):lo[a],hi[a]=sorted((q*h,q*(h-b)))
    # beams meet at the corners: uprights run through, the others stop at them
    if ax!=2:lo[ax]+=b if ax==1 else 0;hi[ax]-=b if ax==1 else 0
    if ax==2:lo[2]+=b;hi[2]-=b
    lo[2]+=c;hi[2]+=c;block(f'beam{ax}{k}' if 0 else f'beam{ax}_{k}','beam',lo,hi,5.,grain=ax);k+=1
 if P.d:
  L=(h-b)*2*2**.5-20;q=2**-.5
  for i,(n_,x) in enumerate((((0,-1,0),(1,0,0)),((0,1,0),(-1,0,0)),((1,0,0),(0,1,0)),((-1,0,0),(0,-1,0)),((0,0,1),(1,0,0)),((0,0,-1),(1,0,0)))):
   n_,x=np.array(n_,float),np.array(x,float);y=np.cross(n_,x);d=(x+y)*q;f=Fr(n_*(h-16)+[0,0,c],d,np.cross(n_,d));block(f'brace{i}','brace',(-L/2,-34,0),(L/2,34,13),3.,fr=f)
def studs(kind,L,fr,r=8,h=6):
 for i,(x,y) in enumerate(L):stud(f's{len(parts)}',fr.at(x,y,0),r,h,kind,6)
def lock(y,z,w=52,h=88,t=7):
 f=Fr((0,y,z),(1,0,0),(0,0,1));plate('lock','iron',ring(w*2,h,14,3),t,f,1.5);studs('iron',[(s*(w-13),v*(h/2-13)) for s in(-1,1) for v in(-1,1)],f.at(0,0,t),6,4);plate('hole','iron',ring(13,26,6,3),3,f.at(0,-8,t),1.)
def chest10():
 block('body','wood',(-416,-251,-226),(416,251,60),4);block('lid','wood',(-416,-251,112),(416,251,243),8);block('base','iron',(-426,-262,-229),(426,262,-157),4);block('band','iron',(-426,-262,37),(426,262,109),4)
 for s in(-1,1):f=Fr((0,s*262,74),(-s,0,0),(0,0,1));plate(f'pl{s}','iron',ring(116,60,8,2),5,f,1.5);studs('iron',[(-44,0),(44,0)],f.at(0,0,5),7,5)
 studs('iron',[(x,z) for x in(-385,-260,-130,130,260,385) for z in(-193,73)],Fr((0,-262,0),(1,0,0),(0,0,1)),9,6);f=Fr((0,-262,130),(1,0,0),(0,0,1));plate('hasp','iron',ring(58,130,10,3),7,f.at(0,-30,-9),1.5)
 for s in(-1,1):Q=curve([(x,s*y-9,z) for x,y,z in((-60,254,190),(-58,268,178),(-40,272,150),(40,272,150),(58,268,178),(60,254,190))],2);(s>0) and rod(f'h{s}','iron',Q,7,6)
def casket():
 loft('base','edge',[(244,130,-90,0,5),(250,136,-84,0,5),(258,140,-66,0,5),(258,140,-60,0,5)],5);loft('body','wood',[(248,132,-62,0,5),(303,168,3,0,5)],3);loft('lip','edge',[(303,168,2,0,5),(309,174,5,0,5),(309,174,15,0,5),(304,169,18,0,5)],4);loft('lid','wood',[(301,166,17,0,5),(218,113,46,0,5)],3);loft('rim','edge',[(222,117,43,0,5),(224,119,50,0,5),(219,114,55,0,5)],3);loft('top','band',[(213,108,53,0,5),(150,78,87,0,5),(144,73,90,0,5)],3)
 plate('tab','iron',ring(74,50,12,3),5,Fr((0,-160,16),(1,0,0),(0,.35,1)),1.5)
def strapline(name,Q,w,t,out,b=2.):
 "Flat strap along points; out = the way its face looks."
 along(name,'iron',ring(w,t,b,1),Q,right=np.cross(unit(np.array(Q[-1],float)-np.array(Q[0],float)),out),tol=.1)
def dchest1():
 loft('body','wood',[(546,206,-286),(602,252,112)],4);loft('plinth','iron',[(556,214,-291),(561,219,-286),(565,223,-250),(560,218,-244)],5);loft('rim','iron',[(605,254,80),(612,261,86),(618,266,112),(610,260,118)],5)
 loft('edge','iron',[(630,288,116),(640,297,122),(646,302,160),(636,293,171),(616,276,173)],6);loft('lid','lidw',[(620,280,166),(346,159,292)],4)
 loft('top','iron',[(346,159,284),(354,167,290),(350,163,316),(343,156,323),(286,100,323),(281,95,312)],5);loft('panel','panel',[(279,93,308),(279,93,314),(274,88,317)],4)
 for i,(a,b) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
  loft(f'post{i}','iron',[(23,21,-292,a*532,b*198),(23,21,106,a*592,b*241)],5);loft(f'foot{i}','iron',[(58,58,-323,a*504,b*170),(63,63,-317,a*504,b*170),(61,61,-300,a*504,b*170),(42,40,-275,a*508,b*174)],7)
  loft(f'cap{i}','iron',[(78,56,108,a*581,b*258),(89,67,117,a*581,b*258),(87,65,158,a*581,b*258),(60,44,188,a*566,b*250),(24,19,214,a*538,b*238)],9);rod(f'strap{i}','iron',[(a*600,b*271,180),(a*346,b*160,298)],15,8)
 lock(-262,68,96,104);studs('iron',[(x,142) for x in(-420,-280,-140,140,280,420)],Fr((0,-301,0),(1,0,0),(0,0,1)),9,6)
 for s in(-1,1):block(f'hinge{s}','iron',(s*360-70,248,64),(s*360+70,304,128),5)
def dchest2():
 block('body','wood',(-512,-252,-214),(512,252,196),4);block('lid','wood',(-524,-268,212),(524,268,240),6)
 for i,(a,b) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):rod(f'post{i}','pole',[(a*527,b*272,-250),(a*529,b*274,-100),(a*527,b*271,80),(a*526,b*270,214)],[27,24,25,23],9,wob=.05,seed=4)
 for j,z in enumerate((-190,186)):
  for s in(-1,1):rod(f'railx{j}{s}','pole',[(-560,s*276,z),(-180,s*280,z+4),(180,s*278,z-3),(560,s*276,z)],[17,19,18,17],8,wob=.05,seed=5);rod(f'raily{j}{s}','pole',[(s*533,-318,z+24),(s*536,0,z+27),(s*533,318,z+24)],[17,19,17],8,wob=.05,seed=6)
 for s in(-1,1):rod(f'railxt{s}','pole',[(-548,s*280,232),(0,s*283,235),(548,s*280,232)],[17,16,17],8,wob=.05,seed=7);rod(f'railyt{s}','pole',[(s*540,-306,233),(s*542,0,232),(s*540,306,233)],[17,16,17],8,wob=.05,seed=8)
 lock(-252,120,54,86);f=Fr((0,-300,206),(1,0,0),(0,0,1));plate('hasp','iron',ring(56,74,10,3),6,f,1.5)
 for s in(-1,1):block(f'hinge{s}','iron',(s*250-32,250,150),(s*250+32,303,204),4)
def cchest():
 hy=232;Z=103;H=196;t=np.linspace(0,pi,15);L=lambda d:np.array([(-(hy+d)*np.cos(a),Z+4+(H+d)*np.sin(a)**.92) for a in t]+[(-(hy+d),Z+4)])[::1];block('body','wood',(-536,-hy,-296),(536,hy,Z),3);arch('lid','wood',-536,536,L(0)[::-1],3)
 def strap(n,x,w):
  e='end' if abs(x)>480 else 'strap';arch(f'{e}l{n}','iron',x-w/2,x+w/2,L(9)[::-1],2);block(f'{e}b{n}','iron',(x-w/2,-hy-9,-302),(x+w/2,hy+9,Z-4),2.5)
 for i,x in enumerate((-500,-230,230,500)):strap(i,x,68 if abs(x)>480 else 44)
 block('rimb','iron',(-545,-hy-6,Z-34),(545,hy+6,Z-2),2.5);arch('riml','iron',-545,545,np.array([(-hy-6,Z+2),(hy+6,Z+2),(hy+6,Z+30),(-hy-6,Z+30),(-hy-6,Z+2)],float),2.5)
 for i,(a,b) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
  for j,z in enumerate((-262,Z-52)):loft(f'corner{i}{j}','iron',[(44,40,z-48,a*518,b*(hy-22)),(50,46,z-42,a*518,b*(hy-22)),(50,46,z+42,a*518,b*(hy-22)),(44,40,z+48,a*518,b*(hy-22))],10)
 lock(-hy-6,40,44,104,23);block('hasp','iron',(-24,-hy-36,30),(24,-hy-6,190),4)
 for i,x in enumerate((-365,365)):
  block(f'leaf{i}','iron',(x-44,hy+4,Z-30),(x+44,hy+22,Z+14),3);rod(f'knuck{i}','iron',[(x-52,hy+27,Z+14),(x+52,hy+27,Z+14)],11,8)
 for s in(-1,1):Q=[(s*(548+18*sin(a)),92*cos(a),-20-70*sin(a)) for a in np.linspace(0,pi,11)];rod(f'ringa{s}','iron',Q,9,7);[block(f'ringb{s}{b}','iron',(min(s*534,s*560),b*92-20,-36),(max(s*534,s*560),b*92+20,6),4) for b in(-1,1)]
 studs('iron',[(x,z) for x in(-500,-230,230,500) for z in(-270,-120,30)],Fr((0,-hy-9,0),(1,0,0),(0,0,1)),8,6)
def sack():
 if P.k==1:pillow('s','cloth',501,276,100,at=lambda p:p+np.stack([0*p[...,0],0*p[...,0],2-6*np.cos(p[...,0]/130)*0],-1),seed=4)
 else:
  Q=curve([(-70,0,-404),(-52,0,-300),(-59,0,-150),(-36,0,20),(17,0,180),(83,0,290),(141,0,404)],8);z=Q[:,2]
  def at(p):
   h=p[...,0]*404/404;x=np.interp(h,z,Q[:,0]);s=np.gradient(Q[:,0],z);k=np.interp(h,z,s);n_=np.sqrt(1+k*k);return np.stack([x+p[...,2]/n_,p[...,1],h-p[...,2]*k/n_*(1-np.abs(p[...,0]/404)**6)],-1)
  pillow('s','cloth',404,276,104,at=at,seed=8,lump=.09)
def bag():
 g=np.random.default_rng(5);f=[(k,g.uniform(0,6.3),g.uniform(.4,1)/k) for k in(2,3,4)]
 def fold(t,r,z):k=np.exp(-((z-200)/95)**2);return 1+.035*sum(a*cos(q*t+v) for q,v,a in f)+k*(.10*sin(7*t+1)+.07*sin(11*t))
 R=runs([(0,-366),(150,-370),(232,-352)],[(232,-352),(290,-290),(318,-200),(314,-90),(276,30),(200,130),(110,192),(56,222),(46,246)],[(46,246),(58,268),(84,300),(96,352)],[(96,352),(86,348),(62,310),(34,262),(0,252)],n=4,tol=1.5);t=np.linspace(0,2*pi,41);G=[]
 for r,z in R:k=np.array([fold(a,r,z) for a in t]);w=np.clip((z-290)/80,0,1);G.append(np.stack([.922*r*k*np.cos(t),r*k*np.sin(t)*1.02-26*w,z+w*20*np.sin(3*t)],1))
 rings('b','cloth',G,close=False,grain='u')
 for i,z in enumerate((234,249)):Q=[(.922*(52+3*i)*cos(a),(52+3*i)*sin(a),z+3*sin(2*a)) for a in np.linspace(0,2*pi,21)];rod(f'r{i}','rope',Q,9,6,close=False)
 rod('tail','rope',curve([(10,-52,240),(24,-84,236),(38,-108,205),(46,-140,160)],3),[8]*9+[10],6)
def kneel():
 for s in(-1,1):
  L=np.array([(-196,-85),(-150,-85),(-120,-52),(120,-52),(150,-85),(196,-85),(188,-10),(200,54),(150,46),(0,40),(-150,46),(-200,54),(-188,-10),(-196,-85)],float);L[:,0]-=4;arch(f'end{s}','wood',*sorted((s*376+1,s*408+1)),L,4)
 block('seat','wood',(-378,-184,-17),(380,176,14),4);pillow('pad','cloth',384,190,38,at=lambda p:np.stack([p[...,0]+1,p[...,1]-4,36+np.where(p[...,2]>0,p[...,2],p[...,2]*.55)],-1),seed=2,pinch=.03,lump=.03,nu=16,nv=10)
