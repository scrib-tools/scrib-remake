_w=lambda t,**k:dict(dict(fn='grainy',tone=t),**k)
_F=lambda fn,fin,size=2048,**p:dict(fn=fn,size=size,p=p,fin=fin)
_li=dict(fn='linen',tone=(240,232,219))
_C=dict(red=dict(field=(118,78,65),ground=(86,48,38),pat=(132,88,66)),grey=dict(field=(96,87,71),ground=(70,62,50),pat=(118,106,84)),olive=dict(field=(82,73,59),ground=(58,56,46),pat=(98,94,76)),green=dict(field=(88,96,68),ground=(50,62,40),pat=(110,122,80)),
 purple=dict(kind='frame',field=(84,49,51),ground=(66,40,44),pat=(128,92,94),line=(152,120,120)),orange=dict(kind='border',field=(88,42,43),ground=(94,52,43),pat=(166,108,72)),bluec=dict(kind='border',field=(26,42,50),ground=(38,42,49),pat=(98,100,109)),
 aqua=dict(kind='damask',field=(36,43,46),ground=(26,30,34),pat=(98,112,108)),burg=dict(kind='brocade',field=(124,44,37),ground=(124,44,37),pat=(156,102,58)),blue=dict(kind='damask',field=(82,88,107),pat=(108,115,136),bw=0))
_b=lambda c,**k:dict(_C[c],fn='blanket',**k)
def _bd(t,c,**k):return dict(top=_w(t,k=1.8),post=_w(t,k=2.8),wood=_w(t,k=2.4),linen=_li,cover=_b(c),**k)
_P=lambda c,m,t='oldb',**p:_F('postbed',_bd(t,c),m=m,**p)
_sl=lambda c,**p:_F('sleigh',dict(_bd('swirlb',c),side=dict(fn='fieldwood',tone='swirl',k=2.2,F=((-1300,-660,-316,-204),(-650,-10,-316,-204),(0,640,-316,-204),(650,1290,-316,-204)),pitch=92.,h=3.,ground=.5),end=dict(fn='fieldwood',tone='swirl',k=2.2,F=tuple((a,a+350,-316,-204) for a in range(-1060,1060,356))+((-470,470,170,400),),pitch=112.,h=3.2,ground=.55)),**p)
_bo=lambda c,**p:_F('boat',dict(_bd('swirlb',c),hull=dict(fn='carved',tone='swirl',k=2.,z=(22,112),pitch=88.)),**p)
_co=lambda c,t='tabl2',**p:_F('combed',_bd(dict(tabl2='tabl3',khaki='whitew')[t],c),t=t,**p)
_ch=lambda **p:_F('canopy',dict(_bd('cherry','blue'),pillow=dict(fn='linen',tone=(84,96,122)),frieze=dict(fn='fieldwood',tone='cherry',k=2.6,F=tuple((-1450+i*364,-1450+i*364+350,985,1130) for i in range(8)),pitch=96.,ground=.55),panel=dict(fn='fieldwood',tone='cherry',k=2.4,F=((-560,560,-100,300),),pitch=150.,ground=.5)),**p)
_bk=lambda c:_F('bunk',dict(_bd('whitew',c),leg=_w('bunkb',k=2.6),cap=dict(fn='iron',tone='black',rust=.45)))
_net=dict(fn='netcloth');_rp=dict(fn='rope',tone=(84,68,46),r=11.,pitch=34.)
PROPS={
 'active_de_bed_10':_P('red','active_de_bed_10'),'active_de_bed_14':_P('grey','active_de_bed_10'),'active_de_bed_13':_P('purple','active_de_bed_10'),'active_de_bed_11':_P('aqua','active_de_bed_10'),'active_de_bed_12':_P('bluec','active_de_bed_10'),
 'active_de_bed_04':_P('olive','active_de_bed_10',sc=(.953,1.036)),'active_de_bed_16':_P('orange','active_de_bed_16',hs=-1),'active_de_bed_15':_P('purple','active_de_bed_16',hs=-1),'active_de_bed_05':_P('green','active_de_bed_16',hs=-1),
 'active_de_bed_03':_P('grey','active_de_bed_03'),'active_de_bed_09':_P('olive','active_de_bed_09'),
 'active_de_bed_17':_bo('bluec',m='active_de_bed_17'),'active_de_bed_18':_bo('orange',m='active_de_bed_17'),'active_de_bed_19':_bo('purple',m='active_de_bed_17'),'active_de_bed_01':_bo('aqua',m='active_de_bed_17'),
 'active_de_bed_06':_bo('orange',m='active_de_bed_06'),'active_de_bed_20':_bo('purple',m='active_de_bed_06',kx=1.161),
 'active_de_bed_21':_sl('bluec'),'active_de_bed_24':_sl('grey'),'active_de_bed_25':_sl('green'),'active_de_bed_23':_sl('purple'),'active_de_bed_22':_sl('orange'),
 'active_de_bed_07':_sl('aqua',sc=(.972,.942)),'active_de_bed_26':_sl('purple',sc=(1.009,1.02),dy=302),'active_de_bed_08':_sl('orange',sc=(1.009,1.02),dy=302),'active_de_bed_27':_sl('green',sc=(1.009,1.02),dy=302),
 'furn_com_bed_04':_co('green'),'furn_com_bed_02':_co('burg'),'furn_com_bed_07':_co('green',hy=617),'furn_com_bed_03':_co('red','khaki',dz=36),'furn_com_bed_05':_co('grey','khaki',dz=36),
 'furn_com_bunk_02':_bk('grey'),'furn_com_bunk_01':_bk('red'),'furn_com_bed_01':_ch(),'furn_com_bed_06':_ch(dy=470),
 'active_de_bed_28':_F('hammock',dict(wood=_w('old',k=2.6),net=_net,rope=_rp,iron=dict(fn='iron',tone='black',rust=.4)),kind=0),'active_de_bed_02':_F('hammock',dict(wood=_w('swirl',k=2.4),bow=_w('swirlb',k=2.4),net=_net,rope=_rp,iron=dict(fn='iron',tone='black',rust=.4)),kind=1),
 'active_de_bed_30':_F('hammock',dict(wood=_w('weath',k=2.6),net=dict(fn='netcloth',tone=(58,46,30),cord=(110,88,58)),rope=_rp,iron=dict(fn='iron',tone='black',rust=.4)),kind=2),'active_de_bed_29':_F('hammock',dict(wood=_w('weath',k=2.6),net=dict(fn='netcloth',tone=(58,46,30),cord=(110,88,58)),rope=_rp,iron=dict(fn='iron',tone='black',rust=.4)),kind=3),
}
for _k,_v in PROPS.items():
 if (_v['p'].get('hs')==-1 or _v['fn']=='sleigh'):_v['fin']['cover']=dict(_v['fin']['cover'],hs=-1)
#SHAPES
def vloft(*a,**k):loft(*a,**dict(dict(grain='v'),**k))
def sec_(a,b,sides,pw,k):
 "One planar outline: oval (pw 2 to 5) or, with pw None, a rectangle with bevelled edges."
 if pw is None:
  c=min(7.,.3*min(a,b));q=np.array([(-a+c,-b),(a-c,-b),(a,-b+c),(a,b-c),(a-c,b),(-a+c,b),(-a,b-c),(-a,-b+c),(-a+c,-b)]);return q[:,0],q[:,1]
 th=np.linspace(0,2*pi,sides+1)+(pi/sides if pw>3 else 0);f=lambda c:np.sign(c)*np.abs(c)**(2/pw);u,v=f(np.cos(th)),f(np.sin(th));u=u/np.abs(u).max();v=v/np.abs(v).max();return a*k*u,b*k*v
def herm_(R_,k):
 "Smooth rows between measured ones, by their distance along the axis, without running past them."
 s=R_[:,0];h=np.diff(s)[:,None];D_=np.diff(R_,axis=0)/h;m=np.zeros_like(R_);m[0],m[-1]=D_[0],D_[-1];w=np.sign(D_[:-1])*np.sign(D_[1:])>0;m[1:-1]=np.where(w,2*D_[:-1]*D_[1:]/np.where(w,D_[:-1]+D_[1:],1),0);o=[R_[0]]
 for i in range(len(R_)-1):
  for t in np.arange(1,k+1)/k:o.append((2*t**3-3*t*t+1)*R_[i]+(t**3-2*t*t+t)*h[i]*m[i]+(3*t*t-2*t**3)*R_[i+1]+(t**3-t*t)*h[i]*m[i+1])
 o=np.array(o);o[:,0]=np.concatenate([[s[0]],*[s[i]+np.arange(1,k+1)/k*h[i] for i in range(len(h))]]);return o
def stick(name,kind,ax,R_,sides=12,pw=2.6,k=3,wob=.05,seed=0,bev=4.,fr=W):
 "Hewn post or arm with sections square to an axis, straight from the measured rows (s, middle, middle, half, half): feet stand flat."
 R_=np.array([q for q in R_ if min(q[3:])>0],float);Q=herm_(R_,k) if k>1 and len(R_)>2 else R_.copy();Q[:,3:]=np.maximum(Q[:,3:],2.5);g=np.random.default_rng(seed);kk=1-wob*g.uniform(0,1,sides);kk=np.append(kk,kk[0]);e=np.sign(Q[-1,0]-Q[0,0]);o=[]
 def ring(q,d=0.):
  u,v=sec_(max(q[3]-d,1.),max(q[4]-d,1.),sides,pw,1. if pw is None else kk*(1-.4*wob*g.uniform(0,1)));s=np.full(len(u),q[0]);P={'x':(s,q[1]+u,q[2]+v),'y':(q[1]+u,s,q[2]+v),'z':(q[1]+u,q[2]+v,s)}[ax];return fr(*P)
 b=min(bev,.4*Q[0,3:].min());b2=min(bev,.4*Q[-1,3:].min());q0=Q[0].copy();q0[0]+=e*b;q1=Q[-1].copy();q1[0]-=e*b2
 rings(name,kind,[ring(Q[0],b),ring(q0),*[ring(q) for q in Q[1:-1]],ring(q1),ring(Q[-1],b2)],grain='v')
def clip_(L,n_,c):
 L=np.asarray(L,float);o=[];n_=np.asarray(n_,float)
 for i in range(len(L)):
  a,b=L[i],L[(i+1)%len(L)];da,db=a@n_-c,b@n_-c
  if da<=0:o.append(a)
  if da*db<0:o.append(a+(b-a)*da/(da-db))
 return np.array(o)
def fit_(L,x0,x1,y0,y1):L=np.asarray(L,float);lo,hi=L.min(0),L.max(0);return (L-lo)/(hi-lo)*np.array([x1-x0,y1-y0])+np.array([x0,y0])
def board(name,kind,L,z0,z1,b=5.,ang=0.,warp=None,seed=0,step_=230.,mid=False):
 "Flat board from an outline, grain at angle ang; warp(x,y) lifts it."
 L=np.asarray(L,float);keep=[i for i in range(len(L)) if np.linalg.norm(L[i]-L[i-1])>3.];L=L[keep]
 if np.sum(L[:,0]*np.roll(L[:,1],-1)-L[:,1]*np.roll(L[:,0],-1))<0:L=L[::-1]
 if warp:
  o=[]
  for i in range(len(L)):
   p,q=L[i],L[(i+1)%len(L)];n_=max(1,int(np.linalg.norm(q-p)//step_));o+=[p+(q-p)*j/n_ for j in range(n_)]
  L=np.array(o)
 L=np.vstack([L,L[:1]]);I=inset_(L,b);w=warp or (lambda x,y:0*x);q=lambda M_,z:np.stack([M_[:,0],M_[:,1],z+w(M_[:,0],M_[:,1])],1);ca,sa=cos(radians(ang)),sin(radians(ang));g=np.random.default_rng(seed+50);of=g.uniform(-300,300,2)
 uv=lambda M_:np.stack([M_[:,0]*ca+M_[:,1]*sa,-M_[:,0]*sa+M_[:,1]*ca],1)+of
 h=z1-z0;R_=[q(I,z0),q(L,z0+(h*.45 if mid else b)),q(L,z1-(h*.45 if mid else b)),q(I,z1)]
 with part(name):
  full('w',kind,R_,grain='u',even=True)
  for z,m in((z0,'a'),(z1,'b')):poly(m,kind,q(I[:-1],z),uv(I[:-1]))
def planks(name,kind,L,z0,z1,cuts,ang=0.,gap=1.2,seed=0,jit=0.,**a):
 "An outline sawn into boards along ang at the places cuts (mm across the grain)."
 n_=np.array([-sin(radians(ang)),cos(radians(ang))]);g=np.random.default_rng(seed)
 for i in range(len(cuts)-1):
  P=clip_(clip_(L,n_,cuts[i+1]-gap),-n_,-(cuts[i]+gap))
  if len(P)<3 or np.ptp(P@n_)<14:continue
  d=g.uniform(0,jit) if jit else 0;board(f'{name}{i}',kind,P,z0-g.uniform(0,jit),z1-d,ang=ang,seed=seed*9+i,**a)
def sweep(name,kind,P,prof,ends=(0,0)):
 "Moulding: closed section (outward, z) along a path in x, y; outward is to the right of the path. ends = how far the mitre runs on per mm outward."
 P=np.asarray(P,float);D_=[unit(P[min(i+1,len(P)-1)]-P[max(i-1,0)]) for i in range(len(P))];pr=np.array([*prof,prof[0]],float);o=[]
 for i,(p,d) in enumerate(zip(P,D_)):
  n_=np.array([d[1],-d[0]]);m=-ends[0] if i==0 else ends[1] if i==len(P)-1 else 0;xy=p+pr[:,:1]*(n_+m*d);o.append(np.column_stack([xy,pr[:,1]]))
 rings(name,kind,o,grain='v')
def circ(rx,ry,n_,ph=0.):return [(rx*cos(a),ry*sin(a)) for a in np.linspace(0,2*pi,n_+1)[:-1]+ph]
M=dict(active_de_bed_10=[('z',((-453,-1488,-747,42,44),(-397,-1472,-748,72,76),(-68,-1464,-760,48,48),(192,-1473,-732,47,48))),('z',((-453,-1546,744,48,50),(-396,-1530,744,76,80),(-94,-1502,708,56,58),(192,-1485,700,47,49))),('z',((-453,1544,676,38,40),(-407,1536,668,71,74),(-112,1545,660,55,58),(440,1554,704,44,46))),('z',((-453,1524,-732,36,37),(-406,1522,-732,76,79),(-82,1514,-727,58,59),(421,1558,-745,42,43))),('y',((-751,1517,-206,23,0),(-715,1510,-234,23,0),(-452,1474,-44,23,0),(-416,1466,-72,24,0))),('y',((364,1462,-72,23,0),(400,1455,-44,23,0),(664,1577,-195,19,0),(700,1574,-167,23,0))),('y',((-751,-1478,-134,24,0),(-715,-1470,-162,24,0),(-452,-1421,-44,23,0),(-416,-1414,-72,24,0))),('y',((364,-1423,-72,23,0),(400,-1416,-44,23,0),(663,-1504,-183,23,0),(700,-1497,-155,23,0))),('x',((1208,634,-46,24,0),(1243,641,-18,24,0),(1534,679,-219,24,0),(1570,686,-191,24,0))),('x',((-1482,706,-129,24,0),(-1447,714,-157,24,0),(-1193,580,-18,24,0),(-1158,588,-46,24,0))),('x',((1208,-616,-46,24,0),(1243,-624,-18,24,0),(1497,-722,-168,24,0),(1532,-729,-139,24,0))),('x',((-1482,-765,-100,24,0),(-1447,-772,-128,24,0),(-1193,-623,-18,24,0),(-1158,-606,-46,24,0))),('y',((-746,1558,348,24,21),(-454,1526,366,26,24),(368,1574,320,30,28),(706,1548,334,24,22)))],
 active_de_bed_16=[('z',((-466,-1433,-1180,41,52),(-410,-1418,-1180,70,90),(-81,-1410,-1195,46,58),(453,-1420,-1162,46,58))),('z',((-466,-1490,1176,46,60),(-409,-1475,1176,74,94),(-106,-1448,1134,54,68),(453,-1432,1125,46,58))),('z',((-465,1488,1096,36,47),(-419,1480,1086,69,88),(-124,1489,1078,53,68),(179,1498,1130,42,54))),('z',((-465,1468,-1163,34,44),(-419,1466,-1162,74,94),(-95,1459,-1156,55,70),(179,1502,-1178,40,51))),('y',((-1186,1462,-218,22,0),(-1142,1455,-246,22,0),(-831,1420,-56,22,0),(-788,1414,-84,22,0))),('y',((726,1409,-84,22,0),(770,1402,-56,22,0),(1082,1520,-208,18,0),(1124,1516,-180,22,0))),('y',((-1186,-1424,-147,22,0),(-1142,-1417,-175,22,0),(-831,-1369,-56,22,0),(-788,-1362,-84,22,0))),('y',((726,-1371,-84,22,0),(770,-1364,-56,22,0),(1081,-1450,-195,22,0),(1124,-1442,-167,22,0))),('x',((1164,1046,-59,28,0),(1198,1055,-31,28,0),(1478,1100,-231,28,0),(1512,1108,-203,28,0))),('x',((-1428,1132,-141,28,0),(-1394,1140,-170,28,0),(-1150,983,-31,28,0),(-1116,992,-59,28,0))),('x',((1164,-1026,-59,28,0),(1198,-1034,-31,28,0),(1442,-1150,-180,28,0),(1476,-1159,-152,28,0))),('x',((-1428,-1202,-112,28,0),(-1394,-1210,-140,28,0),(-1150,-1034,-31,28,0),(-1116,-1013,-59,28,0))),('y',((-1120,-1416,351,22,21),(-812,-1448,323,30,29),(630,-1362,360,25,24),(1090,-1423,323,22,21)))],
 active_de_bed_03=[('z',((-881,-1450,-731,86,93),(-194,-1436,-732,46,50),(423,-1428,-744,46,49),(806,-1436,-716,46,50))),('z',((-881,-1452,719,96,105),(-194,-1438,718,46,50),(301,-1466,737,46,49),(806,-1448,728,46,50))),('z',((-881,1448,719,92,99),(-304,1462,696,46,49),(120,1436,688,45,50),(806,1480,732,46,50))),('z',((-881,1454,-698,95,104),(-194,1464,-698,46,50),(185,1434,-691,46,49),(806,1478,-701,46,49))),('y',((-736,1444,317,22,0),(-699,1438,289,22,0),(-434,1403,570,22,0),(-397,1396,542,22,0))),('y',((389,1392,542,22,0),(426,1385,570,22,0),(691,1470,338,22,0),(728,1464,366,22,0))),('y',((-736,-1441,358,22,0),(-699,-1434,329,22,0),(-434,-1386,570,22,0),(-397,-1380,542,22,0))),('y',((389,-1388,542,22,0),(426,-1382,570,22,0),(691,-1466,338,22,0),(728,-1460,366,22,0))),('x',((1148,662,568,24,0),(1180,669,596,24,0),(1426,707,315,24,0),(1460,714,343,24,0))),('x',((-1446,734,392,24,0),(-1412,742,364,24,0),(-1166,608,596,24,0),(-1134,615,568,24,0))),('x',((1148,-599,568,24,0),(1180,-607,596,24,0),(1426,-706,355,24,0),(1460,-713,383,24,0))),('x',((-1446,-749,392,24,0),(-1412,-756,364,24,0),(-1166,-606,596,24,0),(-1134,-589,568,24,0)))],
 active_de_bed_09=[('z',((-941,-1505,-763,89,97),(-255,-1490,-764,48,52),(484,-1481,-776,47,52),(866,-1490,-746,48,52))),('z',((-941,-1508,750,100,110),(-255,-1492,750,48,51),(362,-1520,768,48,52),(866,-1503,760,47,52))),('z',((-941,1502,750,95,104),(-364,1518,726,47,52),(181,1490,718,47,52),(866,1537,764,47,52))),('z',((-941,1509,-729,99,108),(-255,1519,-728,47,52),(245,1489,-722,47,52),(866,1533,-732,47,52))),('y',((-768,1499,377,23,0),(-730,1492,349,23,0),(-452,1456,631,23,0),(-414,1449,603,23,0))),('y',((406,1444,603,23,0),(444,1437,631,23,0),(722,1526,399,24,0),(760,1518,427,24,0))),('y',((-768,-1495,418,23,0),(-730,-1488,390,23,0),(-452,-1438,631,24,0),(-414,-1431,603,23,0))),('y',((406,-1440,603,24,0),(444,-1434,631,24,0),(722,-1522,399,23,0),(760,-1515,427,23,0))),('x',((1190,690,628,26,0),(1226,698,656,25,0),(1480,738,375,26,0),(1514,745,403,25,0))),('x',((-1500,766,452,26,0),(-1465,774,424,25,0),(-1210,634,656,25,0),(-1176,642,628,25,0))),('x',((1190,-626,628,26,0),(1226,-633,656,25,0),(1480,-736,416,26,0),(1514,-744,444,25,0))),('x',((-1500,-782,452,25,0),(-1465,-790,424,26,0),(-1210,-632,656,26,0),(-1176,-614,628,26,0)))],
 active_de_bed_21=[('z',((-650,1459,688,51,70),(-580,1459,700,68,94),(-368,1430,703,66,95),(24,1480,818,54,82),(416,1626,856,44,42))),('z',((-650,1459,-696,51,70),(-580,1459,-706,68,94),(-368,1430,-710,66,95),(24,1480,-824,54,82),(416,1626,-864,44,41))),('z',((-651,-1385,-700,63,70),(-580,-1383,-707,84,93),(-368,-1357,-718,76,94),(-18,-1392,-809,56,77),(272,-1465,-840,53,53),(638,-1626,-868,44,43))),('z',((-651,-1385,696,63,70),(-580,-1383,703,84,93),(-368,-1357,714,76,94),(-18,-1392,806,56,77),(272,-1465,836,53,52),(638,-1626,864,44,43))),('y',((-938,1593,336,29,30),(-483,1641,361,29,30),(334,1578,317,29,30),(926,1593,336,29,30))),('y',((-937,-1595,570,29,30),(-340,-1610,552,29,30),(514,-1547,596,29,30),(938,-1595,570,29,30)))],
 active_de_bed_17=[('y',((-816,-1044,86,52,4),(-678,-1044,-94,66,22),(-392,-1044,-248,78,27),(0,-1044,-311,78,34),(377,-1044,-258,78,27),(672,-1044,-96,66,21),(810,-1044,86,52,4))),('y',((-890,-1043,-442,76,0),(-754,-1043,-359,114,81),(-659,-1044,-311,100,0),(-525,-1043,-166,103,22),(-304,-1043,-72,150,16))),('y',((304,-1043,-72,150,16),(525,-1043,-166,103,22),(659,-1044,-311,100,0),(754,-1043,-359,114,81),(890,-1043,-442,76,0))),('y',((-816,998,86,52,4),(-678,998,-94,66,22),(-392,998,-248,78,27),(0,998,-311,78,34),(377,998,-258,78,27),(672,998,-96,66,21),(810,998,86,52,4)))],
 active_de_bed_06=[('y',((-1154,-1053,-12,66,102),(-749,-1053,-248,79,27),(5,-1053,-328,79,34),(726,-1053,-258,79,27),(1147,-1053,-14,66,104))),('y',((-1303,-1052,-442,76,0),(-1162,-1052,-359,116,81),(-1062,-1052,-311,100,0),(-922,-1052,-166,104,22),(-691,-1052,-72,152,16))),('y',((691,-1052,-72,152,16),(922,-1052,-166,104,22),(1062,-1052,-311,100,0),(1162,-1052,-359,116,81),(1303,-1052,-442,76,0))),('y',((-1154,1004,-12,66,102),(-749,1004,-248,80,27),(5,1004,-328,80,34),(726,1004,-258,80,27),(1147,1004,-14,66,104)))],
 active_de_bed_02=[('y',((-629,1192,-566,60,4),(-475,1167,-475,106,93),(-175,954,-302,45,36),(208,954,-302,45,36),(508,1167,-475,106,93),(662,1192,-566,60,4)))])
def cumu(P):return np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])
def bedding(cx,cy,hx,hy,zb,zt,hs=1,white=.27,n=1,seed=1,r=100.,s='',lim=None,L=None,ph=72.,pk='linen'):
 "Mattress, tucked cover, turned-down sheet and pillows. hs = side of the head, white = part of the length that is sheet, L = how much the outline narrows (u, v -> factors)."
 lim=lim if lim is not None else BOX[1][2]-6;zt=min(zt,lim-ph*1.15) if zt+ph*1.15>lim else zt;px,py=2.2*hx/r,2.2*hy/r;g=np.random.default_rng(seed);f=[(g.uniform(.6,2.2)/600,g.uniform(.6,2.2)/600,g.uniform(0,6.3)) for _ in range(5)]
 def S(u,v,d):
  U,V_=np.meshgrid(u,v,indexing='ij');D=np.broadcast_to(np.asarray(d,float)[:,None],U.shape) if np.ndim(d) else d;e=(np.clip(1-np.abs(U)**px,0,1)*np.clip(1-np.abs(V_)**py,0,1))**(1/2.5);sq=1-.030*np.abs(U)**8*np.abs(V_)**8
  x=(hx+D*.8)*U*sq;y=(hy+D*.8+5*np.sin(x/140+seed)+4*np.sin(x/83+2*seed))*V_*sq
  if L:kx,ky=L(U,V_);x,y=x*kx,y*ky
  w=sum(np.sin(x*a+y*b+c) for a,b,c in f)/5;z=zb-6+(zt-zb+6+D+9*w-16*(1-U**2)*(1-V_**2)-14*np.abs(V_)**3*0)*e;return np.stack([cx+hs*x,cy+y,z],-1)
 ed=lambda h,m:np.concatenate([-1+np.array([0,12,42,95])/h,np.linspace(-1+190/h,1-190/h,m),1-np.array([95,42,12,0])/h]);v=ed(hy,max(5,int(hy/135)));mm=lambda a:np.clip(a/hx,-1,1);xw=hx*(1-2*white)
 def sheet_(nm,kind,G):
  a=cumu(G[:,len(v)//2]);b=cumu(G[len(G)//2]);A,B_=np.meshgrid(a,b,indexing='ij');Q=G if hs>0 else G[:,::-1]
  with part(nm+s):full('s',kind,Q,flat=np.stack([A,B_ if hs>0 else B_[:,::-1]],-1))
 if white>0:
  u=np.concatenate([-1+np.array([0,12,42,95])/hx,np.linspace(-hx+190,xw+25,10)/hx]);sheet_('cover','cover',S(u,v,9.))
  sheet_('fold','linen',S(mm(np.array([xw-3,xw+3,xw+25,xw+95,xw+155,xw+178,xw+182])),v,np.array([4,16,21,19,20,13,-3])))
  sheet_('sheet','linen',S(np.concatenate([np.linspace(xw+150,hx-190,3)/hx,1-np.array([95,42,12,0])/hx]),v,0.))
 else:sheet_('cover','cover',S(ed(hx,13),v,0.))
 fx=lambda x:cx+hs*x;w2=2*hy/n;a=min(250.,(2*hx*max(white,.27)-150)*.47)
 for i in range(n):
  yc=cy+(w2*(i+.5)-hy)*(.88 if L else 1);x0=hx-r*.45-a*1.04-(75 if L else 0);t=.05*g.uniform(-1,1)
  def at(x,y,z,yc=yc,t=t):return np.stack([fx(x0+x+t*y),yc+y-t*x,zt+ph*.50+z*(.62 if 0 else 1)-np.where(z<0,.45*z,0)+.0*x],-1)
  _pil(f'pillow{s}{i}',pk,a,w2*(.41 if n==1 else .44)*(.86 if L else 1),ph*1.0,at,seed+i,flip=hs<0)
def _pil(name,kind,X,Y,Z,at,seed,nu=11,nv=12,flip=False):
 "Feather pillow: full in the middle, dented where a head lay, corners out."
 g=np.random.default_rng(seed);f=[(g.uniform(1,3.5),g.uniform(1,3.5),g.uniform(0,6.3)) for _ in range(6)];s=lambda n_:np.sin(np.linspace(-1,1,n_)*pi/2)*.55+np.linspace(-1,1,n_)*.45;u,v=np.meshgrid(s(nu),s(nv));x=X*u*(1-.10*(1-v*v)*np.abs(u)**4);y=Y*v*(1-.07*(1-u*u)*np.abs(v)**4);e=np.sqrt(np.clip(1-np.abs(u)**4,0,1)*np.clip(1-np.abs(v)**5,0,1));w=sum(np.sin(i*u*2+j*v*2+p) for i,j,p in f)/6;dent=np.exp(-((u/.55)**2+(v/.42)**2))
 with part(name):
  for m,k in(('t',1),('b',-1)):
   z=k*Z*e*(1+.16*w*(k>0)-(.30*dent if k>0 else 0));P_=at(x,y,z);P_=P_[:,::-1] if flip else P_;full(m,kind,P_,flat=np.stack([x,y],-1)[:,::-1] if flip else np.stack([x,y],-1))
def frame(x0,x1,y0,y1,z0,z1,s='',t=62,side='wood',end='wood',n=2):
 "Bed box: boards on edge, boarded floor just below their top."
 h=(z1-z0)/n
 for j in range(n):
  a,b=z0+j*h+(1 if j else 0),z0+(j+1)*h-(1 if j<n-1 else 0);o=2.5*(j%2)
  for i,(ya,yb) in enumerate(((y0,y0+t),(y1-t,y1))):block(f'rail{s}{i}{j}',side,(x0,ya+o*(i==0),a),(x1,yb-o*(i==1),b),7)
  for i,(xa,xb) in enumerate(((x0,x0+t),(x1-t,x1))):block(f'cross{s}{i}{j}',end,(xa+o*(i==0),y0+t+.5,a),(xb-o*(i==1),y1-t-.5,b),7)
 m=max(3,round((y1-y0)/330));Y=np.linspace(y0+t-4,y1-t+4,m+1)
 for i in range(m):block(f'floor{s}{i}','top',(x0+t-4,Y[i]+1,z0+24),(x1-t+4,Y[i+1]-1,z1-10),4)
def scaled_(R_,ax,sx,sy,dy=0,dz=0):
 f=lambda y:np.sign(y)*(abs(y)*sy+dy);o=[]
 for q in R_:
  if ax=='z':o.append((q[0]+dz,q[1]*sx,f(q[2]),q[3]*sx,q[4]*sy))
  elif ax=='y':o.append((f(q[0]),q[1]*sx,q[2]+dz,q[3]*sx,q[4]))
  else:o.append((q[0]*sx,f(q[1]),q[2]+dz,q[3]*sy,q[4]))
 return o
def post_(n_,R_,**a):stick(n_,'post','z',R_,**dict(dict(sides=11,pw=2.5,k=3,wob=.06,bev=9),**a))
def postbed(m,hs=1,sc=None):
 b=P.name;lo,hi=BOX;bunk=b[-2:] in('03','09');M_=M[m];sx,sy=sc or (1,1)
 if m.endswith('16'):sx,sy=(hi[0]-lo[0])/3097,(hi[1]-lo[1])/2539
 for i,(ax,R_) in enumerate(M_):
  R_=scaled_(R_,ax,sx,sy)
  if ax=='z':post_(f'post{i}',R_,seed=i);continue
  if i==12:stick('bar','post','y',R_,sides=9,pw=2.3,k=3,wob=.08,seed=5);continue
  a=(np.array(R_[0])+R_[1])/2;c=(np.array(R_[2])+R_[3])/2;p,q=((a[1],a[0],a[2]),(c[1],c[0],c[2])) if ax=='y' else ((a[0],a[1],a[2]),(c[0],c[1],c[2]));p,q=np.array(p),np.array(q);md=(p+q)/2+np.array((0,0,8.));rod(f'brace{i}','post',[p-(q-p)*.04,p+(md-p)*.5+(0,0,3),md,q+(q-p)*.02],[23,21,20,22],7,wob=.08,seed=i)
 if bunk:
  k=dict(active_de_bed_03=(-1464,1488,-737,749,((531,787,909),(-639,-383,-261)),-1365,1399,-665,668),active_de_bed_09=(-1520,1545,-769,782,((592,847,969),(-700,-444,-322)),-1417,1452,-694,697))[b]
  for j,(z0,z1,zt) in enumerate(k[4]):frame(k[0],k[1],k[2],k[3],z0,z1,s='ab'[j]);bedding((k[5]+k[6])/2,(k[7]+k[8])/2,(k[6]-k[5])/2,(k[8]-k[7])/2,z1-10,zt,seed=j+2,s='ab'[j],lim=hi[2]-4 if j==0 else 9999)
 elif m.endswith('10'):frame(-1502*sx,1562*sx,-752*sy,721*sy,-84,172);bedding(35*sx,-20*sy,1434*sx,661*sy,162,294,seed=int(b[-2:]))
 else:frame(-1447*sx,1506*sx,-1187*sy,1149*sy,-95,160);bedding(35*sx,-24*sy,1382*sx,1078*sy,150,263,hs=-1,n=2,seed=int(b[-2:]))
def lerp_(a,b,t):return a+(b-a)*t
def boat(m,kx=1.):
 wide=m.endswith('06');lo,hi=BOX;K=[(-1551,-270),(-1417,-743),(1372,-743),(1404,-599),(1550,-270),(1551,263),(1404,602),(1372,740),(-1417,740),(-1539,263)] if not wide else [(-1565,-656),(-1430,-1150),(1385,-1150),(1396,-1032),(1564,-656),(1565,649),(1396,1035),(1385,1146),(-1430,1146),(-1553,649)]
 K=np.array(K,float);K[:,0]*=kx;yb=684 if wide else 296;c=[]
 for i in range(len(K)):
  p,a,b=K[i],K[i-1],K[(i+1)%len(K)]
  for t in np.linspace(0,1,4):
   u=p+(a-p)*min(.42,75/np.linalg.norm(a-p));w=p+(b-p)*min(.42,75/np.linalg.norm(b-p));c.append((1-t)**2*u+2*t*(1-t)*p+t*t*w)
 C=[]
 for i in range(len(c)):
  a,b=c[i],c[(i+1)%len(c)];n_=max(1,int(np.linalg.norm(b-a)//420));C+=[a+(b-a)*j/n_ for j in range(n_)]
 C=np.array(C);C=np.vstack([C,C[:1]]);ym=np.abs(K[:,1]).max();B_=C*np.array([1055/1551*1.,yb/ym]);I=C*np.array([1-46/1551/kx,1-46/ym]);o=[np.column_stack([I,np.full(len(C),146.)]),np.column_stack([I,np.full(len(C),163.)]),np.column_stack([lerp_(I,C,.25),np.full(len(C),173.)]),np.column_stack([lerp_(I,C,.8),np.full(len(C),173.)])]
 for z,s,g_ in((164,0,0),(126,0,0),(118,.012,0),(16,.016,0),(8,0.0,0),(-14,.012,0),(-60,.14,0),(-112,.40,0),(-154,.70,0),(-182,1.,0)):o.append(np.column_stack([lerp_(C,B_,s),np.full(len(C),float(z))]))
 rings('hull','hull',o,grain='v')
 sx=lambda R_:[(q[0],q[1]*kx,*q[2:]) for q in R_]
 for i,j in((0,3),(1,2)):
  _,R_=M[m][j if i else 0];Q=[(x*kx,y,z,ax_,26.) for y,x,z,ax_,az in _arc(m)] if 0 else None
  s_=(-1044,998)[i] if not wide else (-1053,1004)[i];ye=831 if not wide else 1200;zz=(90,-94,-248,-311,-248) if not wide else (90,-60,-250,-328)
  Y=[-1.,-.965,-.82,-.47,0,.47,.82,.965,1.];Z=[84,10,-94,-240,-314,-240,-94,10,84];limb(f'cradle{i}','post',[(s_*kx,y*ye,z-(14 if wide else 0),h,24) for y,z,h in zip(Y,Z,(46,56,66,76,79,76,66,56,46))],n=2,sides=9,pw=3.,wob=.04,seed=i)
  for s in(-1,1):
   w=(890,816,690,600,525,410,304) if not wide else (1303,1220,1092,1000,922,802,691);limb(f'leg{i}{s}','post',[(s_*kx,s*y,z,h,k_) for y,z,h,k_ in zip(w,(-400,-388,-320,-250,-166,-112,-74),(116,112,98,96,102,122,146),(40,50,50,46,42,36,26))],n=1,sides=9,pw=4.,wob=.04,seed=i+3)
 e=1034 if wide else 630;X=[(1371,.99,128),(1431,.83,228),(1478,.47,374),(1494,0,414),(1478,-.47,374),(1431,-.83,228),(1371,-.99,128)];dx=14 if wide else 0
 limb('archo','post',[((x+dx)*kx,y*e,z,34,28) for x,y,z in X],n=3,sides=9,pw=2.6,wob=.05,seed=7,up=(1,0,0));e2=e*.8
 limb('archi','post',[((x+dx)*kx,y*e2,z,20,17) for x,y,z in((1445,1.,346),(1465,.64,232),(1492,0,166),(1465,-.64,232),(1445,-1.,346))],n=3,sides=8,pw=2.2,wob=.07,seed=8,up=(1,0,0))
 z0,z1=(150,308) if wide else (146,290);hx,hy=((1500*kx,1102) if wide else (1484,698));e_=(.90,.56) if not wide else (.915,.60)
 def nar(U,V):a=np.clip((np.abs(U)-e_[0])/(1-e_[0]),0,1);b=np.clip((np.abs(V)-.36)/.64,0,1);return 1-0*U,1-a*.42*np.abs(V)*1.
 bedding(0,0,hx-40,hy-32,z0,z1,n=2 if wide else 1,seed=int(P.name[-2:]),L=nar)
def sleigh(sc=(1,1),dy=0):
 sx,sy=sc;f=lambda y:np.sign(y)*(np.abs(y)*sy+dy)
 for i,(ax,R_) in enumerate(M['active_de_bed_21']):
  R_=scaled_(R_,ax,sx,sy,dy)
  if ax=='z':post_(f'post{i}',R_,seed=i,sides=11,pw=3.,k=3,wob=.05)
  else:stick(f'bar{i}','post','y',R_,sides=9,pw=2.3,k=3,wob=.08,seed=i)
 n_=7 if not dy else 9;Y=np.linspace(-700,700,(4 if not dy else 6)+1)*sy*(1+dy/(700*sy))
 for i in range(len(Y)-1):block(f'floor{i}','top',(-1347*sx,Y[i]+1,-311),(1433*sx,Y[i+1]-1,-160),4)
 for s in(-1,1):
  o=[]
  for x in np.linspace(-1405,1482,11):
   t=np.clip((x+1405)/2887,0,1);zt=-69+72*abs(2*t-1)**3.2;yy=lambda z,d:f(s*(676+d+(z+329)*.385));q=[(yy(-329,0),-329),(yy(-329,54),-329),(yy(-322,60),-322),(yy(zt-8,60),zt-8),(yy(zt,54),zt),(yy(zt,6),zt),(yy(zt-8,0),zt-8),(yy(-322,0),-322),(yy(-329,0),-329)];o.append([(x*sx,y,z) for y,z in (q if s>0 else q[::-1])])
  rings(f'side{s}','side',o,grain='v')
 # ends lean outward: boards one above the other
 for i,(sg,x0,x1,z1,cuts) in enumerate(((-1,-1360,-1556,483,(-344,-118,120,483)),(1,1434,1560,275,(-344,-60,275)))):
  X=lambda z:lerp_(x0,x1,np.clip((z+344)/(z1+344),0,1)**1.25);yh=lambda z:f(702+(z+344)*.19)
  for j in range(len(cuts)-1):
   a,b=cuts[j]+(1.5 if j else 0),cuts[j+1]-(1.5 if j<len(cuts)-2 else 0);o=[];top=j==len(cuts)-2
   for t in np.linspace(-1,1,7 if j<len(cuts)-2 else 11):
    q=[];zb=b-(0 if not top else 34*abs(t)**2.5)
    for z,d in((a,4),(a+5,-1),(zb-6,-1),(zb,5),(zb,39),(zb-6,45),(a+5,45),(a,40),(a,4)):q.append((sg*0+X(z)*sx+sg*(d-20),t*yh(z),z))
    o.append(q[::-1] if sg>0 else q)
   rings(f'end{i}{j}','end',o,grain='v')
 bedding(37*sx,1,(1404-15)*sx,738*sy+dy-10,-160,37 if not dy else 29,hs=-1,n=2 if dy else 1,seed=int(P.name[-2:]),r=120)
def peg_(n_,p,u,w,h=22,r=62):
 with part(n_):0
def pyr(n_,kind,p,ax,sg,h,a=60,b=60):
 "Square head of a through tenon: a low pyramid."
 p=np.array(p,float);N_=np.zeros(3);N_[ax]=sg;U=np.array((0,1.,0)) if ax==0 else np.array((1.,0,0));V_=np.cross(N_,U);loft(n_,kind,[(a,b,-6),(a,b,h*.25),(a*.80,b*.80,h*.5),(6,6,h)],b=3,fr=Fr(p,U,V_))
def combed(t,hy=0,dz=0):
 kh=t=='khaki'
 for i,(x,y) in enumerate(((1433,712),(1433,-709),(-1439,-709),(-1439,712))):
  y+=np.sign(y)*hy;tall=x>0;top=(382 if tall else 265)
  R_=[(37,38,-447),(39,39,-440),(56,56,-318),(72,72,-191),(72,72,top-20),(68,68,top-8),(60,60,top)]
  if kh:R_=[(a,b,z+dz) for a,b,z in R_[:4]]+[(72,72,(386 if tall else 282)-4),(64,64,(394 if tall else 290)),(5,5,(411 if tall else 320))]
  else:R_+=[(34,34,top+9),(30,30,top+18),(42,42,top+27),(50,50,top+36),(50,50,top+42),(36,36,top+52),(6,6,447 if tall else 356)]
  vloft(f'post{i}','post',[(a,b,z,x,y) for a,b,z in R_],7);s=np.sign(y);e=np.sign(x)
  for j,z in enumerate((54+dz,-122+dz)):pyr(f'pegx{i}{j}','post',(1504 if e>0 else -1510,y,z),0,e,26 if e>0 else 25)
  pyr(f'pegy{i}','post',(x,s*(784+hy) if s>0 else -780-hy,-30+dz),1,s,31)
 frame(-1440,1440,-735-hy,750+hy,-191+dz,147+dz,t=60);bedding(-3,5,1370,688+hy,137+dz,254+dz,n=2 if hy else 1,seed=int(P.name[-2:]),r=110)
def bunk():
 for i,(x,y) in enumerate(((-1430,680),(-1430,-682),(1430,680),(1430,-682))):
  h=72;vloft(f'lega{i}','leg',[(h,h,-1016,x,y),(h,h,-424,x,y)],7);vloft(f'legb{i}','post',[(62,62,-440,x,y),(56,56,-420,x,y),(56,56,480,x,y),(62,62,500,x,y)],7);vloft(f'legc{i}','post',[(h,h,482,x,y),(h,h,940,x,y)],7);vloft(f'cap{i}','cap',[(h,h,934,x,y),(h,h,972,x,y),(66,66,982,x,y),(8,8,1016,x,y)],5)
 for j,(z0,z1,zt) in enumerate(((551,856,928),(-782,-478,-406))):
  s='ab'[j];frame(-1440,1440,-700,700,z0,z1,s=s,t=58,side='leg' if j==0 else 'wood')
  for i,(x,y) in enumerate(((-1,-1),(-1,1),(1,-1),(1,1))):
   for k in(0,1):pyr(f'peg{s}{i}{k}','post',(x*1430,y*750,z0+(75,225)[k]),1,y,12,34,34)
  bedding(-6,-2,1366,630,z1-10,zt+30,seed=j+4,s=s,r=100,lim=1010 if j==0 else 9999)
def canopy(dy=0):
 Y=lambda y:y+np.sign(y)*dy
 for j,(a,b) in enumerate(((-869,-727),(-725,-584))):
  for s in(-1,1):block(f'rail{j}{s}','wood',(-1400,min(s*640,s*(702-j*3))+s*dy,a),(1400,max(s*640,s*(702-j*3))+s*dy,b),7);block(f'cross{j}{s}','wood',(min(s*1330,s*(1420-j*3)),-640-dy,a),(max(s*1330,s*(1420-j*3)),640+dy,b),7)
 for i in range(4):block(f'floor{i}','top',(-1330,lerp_(-640-dy,640+dy,i/4)+1,-850),(1330,lerp_(-640-dy,640+dy,(i+1)/4)-1,-640),4)
 L=[(-1390,-590),(1345,-590),(1345,-122),(910,-122),(880,-130),(840,-170),(790,-262),(720,-390),(668,-462),(610,-491),(-850,-491),(-905,-470),(-960,-396),(-1010,-300),(-1046,-268),(-1080,-263),(-1390,-263)];w=640+dy;R_=[(-w,-590),(w,-590),(w,-263),(w-190,-263),(w-225,-280),(w-290,-396),(w-340,-470),(w-390,-491)];R_=R_+[(-y,z) for y,z in R_[:1:-1]]
 cap=lambda Q:[(a,b) for a,b in Q]
 for s in(-1,1):
  y0=s*676+s*dy-(2 if s<0 else 0)*0;Q=L if 0 else L
  loftx=[(x,z) for x,z in Q];o=[]
  yout(f'side{s}','wood',Q,y0-21,y0+21);sweepz(f'cap{s}','post',[q for q in L[2:]],y0,28)
 arch('foot','wood',-1404,-1362,R_+R_[:1],5);sweepx('capf','post',R_[2:],-1383,28)
 # headboard: framed field between slim columns with round arches
 h=628+dy;block('back','panel',(1362,-h,-600),(1392,h,1000),4);n_=4 if not dy else 7;W_=2*(h-30)/n_
 for s,(a,b) in enumerate(((-600,-420),(700,990))):block(f'rl{s}','post',(1346,-h,a),(1407,h,b),6)
 for i in range(n_+1):
  y=-h+30+i*W_;lathe(f'col{i}','post',[(20,-425),(26,-410),(26,-380),(17,-366),(15,-20),(17,330),(26,346),(28,372),(20,378)],8,fr=lambda X,Y_,Z,y=y:np.stack(np.broadcast_arrays(1356+X,y+Y_,Z),-1))
  if i<n_:t=np.linspace(0,pi,9);rod(f'ar{i}','post',[(1354,y+W_/2-(W_/2)*cos(a),380+min(W_/2,300)*sin(a)) for a in t],17,6)
 for i,(x,y) in enumerate(((1384,670),(1384,-668),(-1384,670),(-1384,-668))):
  y=Y(y);fr=lambda X,Y_,Z,x=x,y=y:np.stack(np.broadcast_arrays(x+X,y+Y_,Z),-1)
  vloft(f'pa{i}','post',[(72,72,-1224,x,y),(72,72,-150,x,y)],8);vloft(f'pb{i}','wood',[(66,66,-152,x,y),(72,72,-142,x,y),(72,72,-122,x,y),(60,60,-108,x,y)],5);vloft(f'pc{i}','post',[(66,66,664,x,y),(72,72,672,x,y),(72,72,980,x,y)],8)
  lathe(f'pd{i}','post',[(52,-112),(60,-100),(60,-84),(46,-72),(42,-40),(48,60),(50,180),(44,420),(40,590),(46,606),(58,618),(60,634),(50,646),(54,668)],11,fr=fr)
 A,B_=1490,770+dy
 for i,(p,q,k) in enumerate((((-A,-B_),(A,-B_),'frieze'),((A,-B_),(A,B_),'wood'),((A,B_),(-A,B_),'frieze'),((-A,B_),(-A,-B_),'wood'))):
  sweep(f'fr{i}',k,[p,q],[(-60,977),(-8,977),(-4,985),(0,1140),(-60,1140)],(1,1));sweep(f'mo{i}','post',[p,q],[(-60,1136),(4,1136),(8,1150),(26,1172),(40,1186),(40,1200),(-60,1200)],(1,1));sweep(f'ml{i}','post',[p,q],[(-60,977),(8,977),(10,990),(2,1002),(-60,1002)],(1,1))
 L_=[(-1530,-810-dy),(1530,-810-dy),(1530,810+dy),(-1530,810+dy)];m=5 if not dy else 8;planks('top','top',L_,1196,1224,tuple(np.linspace(-811-dy,811+dy,m+1)),b=6);block('ceil','wood',(-1440,-720-dy,1090),(1440,720+dy,1130),4)
 bedding(10,-2,1330,632+dy,-600,-400,white=0,seed=4,n=2 if dy else 1,ph=80,pk='pillow',r=130)
def yout(n_,kind,L,y0,y1,b=5.):
 "Outline in x, z carried from y0 to y1."
 L=np.asarray(L,float)
 if np.sum(L[:,0]*np.roll(L[:,1],-1)-L[:,1]*np.roll(L[:,0],-1))<0:L=L[::-1]
 L=np.vstack([L,L[:1]]);I=inset_(L,b);q=lambda A,y:np.stack([A[:,0],np.full(len(A),float(y)),A[:,1]],1);R_=[q(I,y1),q(L,y1-b),q(L,y0+b),q(I,y0)]
 with part(n_):
  full('w',kind,R_,grain='u',even=True)
  poly('a',kind,q(I[:-1],y1),I[:-1]);poly('b',kind,q(I[:-1],y0),I[:-1])
def capline(n_,kind,Q,fr,h):rod(n_,kind,[fr(a,b) for a,b in Q],15,8,flat=1.9)
def sweepz(n_,kind,Q,y,h):0
def sweepx(n_,kind,Q,x,h):0
def hammock(kind):
 lo,hi=BOX;z0=dict([(0,186),(1,201),(2,-125),(3,82)])[kind];sag=(534,534,574,574)[kind];ye=(590,584,490,490)[kind];X1=1420 if kind<2 else 1440;N_=19;v=np.linspace(-1,1,15);U_=np.linspace(-1,1,N_)
 def S(d):
  o=[]
  for u in U_:
   wy=ye+(708-ye)*(1-abs(u)**2.2);ze=z0-(318 if kind<2 else 300)*(1-abs(u)**1.9);dp=(z0-sag-ze+318*0)*(1-u*u) if 0 else -((sag-(318 if kind<2 else 300))*(1-abs(u)**2.));r=[]
   for t in v:r.append((u*X1,wy*t*(1-.02*abs(t)),ze+dp*(1-abs(t)**2.2)+d*(1-abs(u)**12*.6)+(6*np.sin(5*t+3*u)+5*np.sin(9*u-4*t))*(1-u*u)))
   o.append(r)
  return np.array(o)
 T,B_=S(9.),S(-9.);G=np.concatenate([T,B_[:,::-1],T[:,:1]],1)[:,::-1];a=cumu(T[:,7]);b=cumu(G[N_//2]);A,Bb=np.meshgrid(a,b,indexing='ij')
 with part('net'):full('n','net',G,flat=np.stack([A,Bb],-1))
 for s in(-1,1):
  e=T[:,0 if s<0 else -1];rod(f'edge{s}','rope',[tuple(q) for q in e[::1]],15,7)
  xb,zb=(1430,196) if kind==0 else (1435,210) if kind==1 else (1445,-128) if kind==2 else (1445,80);yb=635 if kind<2 else 521
  if kind<2:rod(f'bar{s}','wood',[(s*xb,-yb,zb),(s*xb,-yb*.4,zb),(s*xb,yb*.4,zb),(s*xb,yb,zb)],[26,28,28,26],10,wob=.06,seed=s+2)
  else:rod(f'bar{s}','wood',[(s*1435,-yb,zb+12),(s*1456,-yb*.5,zb-4),(s*1464,0,zb-11),(s*1456,yb*.5,zb-4),(s*1435,yb,zb+12)],[24,27,28,27,24],10,wob=.06,seed=s+2)
  for d in(-1,1):
   y=d*(yb-49 if kind<2 else 481);lathe(f'coil{s}{d}','rope',[(27,-24),(37,-20),(38,-10),(33,-7),(38,-3),(38,8),(33,11),(37,15),(36,24),(27,27)],10,fr=lambda X,Y_,Z,s=s,y=y:np.stack(np.broadcast_arrays(s*(xb if kind<2 else 1436)+X,y+Z,zb+(0 if kind<2 else 12)+Y_),-1))
  ax,az=((1734,440),(1735,454),(1940,256),(2500,482))[kind]
  for j,yy in enumerate(((-.95,.95) if kind<2 else (-.93,-.34,.34,.93))):
   p=np.array((s*(xb+4),yy*yb*(.98 if kind<2 else 1),zb+8));q=np.array((s*ax,(17 if kind<2 else 6)+yy*8,az));rod(f'line{s}{j}','rope',[p,p+(q-p)*.33-(0,0,8),p+(q-p)*.67-(0,0,8),q],8,6)
  if kind<2:lathe(f'loop{s}','rope',[(26,-30),(40,-24),(42,-8),(36,-4),(42,2),(42,18),(36,22),(40,30),(28,36)],12,fr=lambda X,Y_,Z,s=s:np.stack(np.broadcast_arrays(s*(ax+5)+X,17+Z,az+Y_),-1));rod(f'hook{s}','iron',[(s*(ax-24),17,az+4),(s*(ax-14),17,az+34),(s*(ax+4),17,az+42),(s*(ax+34),17,az+42),(s*(ax+52),17,az+40)],8,7)
  else:
   R0,dz_=(100,0) if kind==2 else (106,0);cx,cz=((2032,316) if kind==2 else (2612,(520 if s>0 else 525)));t=np.linspace(0,2*pi,17);_=[]
   k=ringk[kind];rod(f'ring{s}','iron',[(s*(cx+k[0]*cos(a)),(14 if s>0 else -12)+k[2]*sin(a),cz+k[1]*cos(a)) for a in t],k[3],8,close=False);rod(f'knot{s}','rope',[(s*(ax-30),4,az-12),(s*(ax-6),4,az),(s*(ax+22),4,az+10)],[16,30,18],9)
 if kind==0:
  for i,(y,_) in enumerate(((16,0),)):stick('beam','wood','x',((-1452,16,-540,66,41),(0,16,-540,68,42),(1486,16,-540,66,41)),sides=12,pw=5.,k=3,wob=.04)
  for s in(-1,1):
   stick(f'up{s}','wood','z',((-580,s*984,16,50,58),(0,s*1448,16,50,58),(580,s*1884,16,46,58)),sides=12,pw=4.5,k=3,wob=.04,seed=s+1);stick(f'foot{s}','wood','y',((-570,s*1020,-550,56,34),(0,s*1020,-550,57,35),(600,s*1020,-550,56,34)),sides=12,pw=4.5,k=2,wob=.05,seed=s+4);rod(f'br{s}','wood',[(s*1310,16,-556),(s*1248,16,-420),(s*1184,16,-282)],[20,19,20],9)
 if kind==1:
  Q=[(-1800,540),(-1745,400),(-1580,150),(-1346,-84),(-1008,-292),(-546,-430),(0,-472),(546,-430),(1008,-292),(1346,-84),(1580,150),(1745,400),(1800,540)];limb('bow','bow',[(x,16,z,h,50) for (x,z),h in zip(Q,(72,76,88,98,101,106,106,106,101,98,88,76,72))],n=2,sides=10,pw=4.,wob=.03,seed=2)
  for s in(-1,1):limb(f'cr{s}','wood',[(s*x,y,z,h,k_) for y,x,z,h,k_ in((-625,1204,-540,60,30),(-560,1190,-520,84,44),(-475,1167,-475,72,42),(-330,1065,-380,48,36),(-175,985,-325,46,36),(16,960,-316,48,36),(208,985,-325,46,36),(360,1065,-380,48,36),(508,1167,-475,72,42),(592,1190,-520,84,44),(658,1204,-540,60,30))],n=1,sides=9,pw=3.,wob=.05,seed=s+4)
ringk={2:(86,46,132,10),3:(108,36,126,11)}
def _p(f):
 def g():
  f(**{k:v for k,v in vars(P).items() if k!='name'});fitbox(.05)
  for v in isl.values():v['dens']*=.3 if v['part'].startswith(('floor','ceil')) else 1.15 if v['part'].startswith(('hull','pillow','cover')) else 1.
 return g
postbed,boat,sleigh,combed,bunk,canopy,hammock=map(_p,(postbed,boat,sleigh,combed,bunk,canopy,hammock))
