# Daedric, dragon and ebony weapons, modelled anew: claws, scales, mounts, panels and bevels are geometry, paint is only light, wear and grain.
_DK=dict(fn='dread');_CL=dict(fn='dread',base=(74,77,84),edge=(204,206,210),bright=.42,rough=.25,hol=1.25);_SI=dict(fn='dread',base=(98,101,108),edge=(220,222,226),bright=.45,rough=.24,hol=1.2)
_BK=dict(fn='dread',base=(24,25,30),edge=(120,124,136),rough=.24,streak=.10,pit=(4,4,6));_RU=dict(fn='ruby');_GO=dict(fn='gore')
_SC=dict(fn='hide',tone=(27,31,43),light=(84,96,126));_CO=dict(fn='hide',tone=(34,39,52),light=(92,102,128),rough=.55,metal=.0,line=.4);_IN=dict(fn='dread',base=(30,32,38),edge=(120,126,140),rough=.45)
def _W(fn,size=2048,p=None,share=(),**fin):return dict(fn=fn,size=size,p=p or {},share=list(share),eye=(-.35,-.25,1),fin=dict(dict(fit=_DK,claw=_CL,silver=_SI,back=_BK,stone=_RU,vein=_GO,scale=_SC,cord=_CO,core=_IN,tooth=dict(fn='dread',base=(150,148,140),edge=(226,224,214),bright=.7,rough=.26)),**fin))
# single-edged blades: rows of (y, spine x, edge x, half thickness)
_KA=[(58,-16.5,15.7,4.6),(95,-16.5,15.8,5.),(200,-16.2,16,5.2),(255,-16.4,15.7,5.2),(309,-17,14.9,5.2),(416,-18.2,13.2,5.2),(523,-19.4,11.6,5.),(580,-20,10.5,4.8),(622,-20.3,8.4,4.6),(655,-20.2,5.2,4.3),(683,-19.8,1.,3.8),(706,-19.1,-5.,3.),(724,-18.3,-11.,2.),(734,-17.7,-15.6,1.),(737,-17.5,-17.1,.3)]
_WA=[(58,-13.8,14.5,4.),(147,-13.6,14.8,4.2),(317,-13,15.3,4.2),(373,-14.2,14,4.2),(430,-15.5,12.6,4.1),(480,-16.7,11.2,3.9),(516,-17.,8.4,3.5),(543,-16.8,4.7,3.1),(566,-16.2,-1.,2.5),(584,-15.4,-7.6,1.6),(595,-14.7,-12.2,.8),(600,-14.4,-13.9,.3)]
_DA=[(92,-15.9,15.9,5.2),(366,-15.7,16.1,5.4),(634,-15.5,16.4,5.4),(723,-15.9,15.9,5.4),(812,-17.1,14.6,5.4),(901,-18.3,13.3,5.3),(990,-19.4,12,5.2),(1040,-19.9,10.6,5.),(1079,-20,8.5,4.8),(1125,-20,5.,4.5),(1168,-19.6,1.2,4.),(1200,-19,-4,3.2),(1228,-18.4,-9.6,2.2),(1247,-17.8,-14.6,1.2),(1257,-17.5,-17,.3)]
_TA=[(86,-12.2,15,5.),(174,-12.6,14.6,5.2),(236,-12.9,14.3,5.2),(266,-13,13.7,5.),(297,-13,11.8,4.7),(328,-13.1,8.6,4.2),(346,-13.3,5.2,3.6),(362,-13.4,1.,2.9),(376,-13.3,-4.6,2.),(385,-13.1,-9.4,1.),(389.5,-13,-12.5,.3)]
# two-edged blades: rows of (y, half width, half thickness)
_SS=[(84,21.5,5.6),(130,22.2,5.6),(170,20.6,5.6),(210,19.2,5.6),(238,18.5,5.6),(300,18.6,5.3),(400,19.6,4.7),(500,20.4,4.1),(560,20.9,3.7),(590,21.1,3.4),(600,21,3.3),(610,18.4,3.1),(625,13.8,2.6),(642,8.7,1.9),(658,4.,1.1),(671.8,.25,.2)]
_CM=[(120,22,5.6),(160,25,5.6),(230,24.6,5.6),(275,20.6,5.6),(300,18.6,5.6),(600,21,4.8),(1000,24.9,3.8),(1180,26.6,3.4),(1245,27.3,3.2),(1256,27.,3.2),(1268,22.6,3.),(1285,16.4,2.4),(1305,8.9,1.6),(1318,3.9,.9),(1328.2,.25,.2)]
_LS=[(214,29.6,5.6),(300,29,5.6),(400,27,5.6),(440,26.8,5.4),(560,28.2,4.8),(700,30,4.1),(845,31.6,3.3),(853,31.9,3.2),(866,28.8,3.1),(885,20.8,2.6),(907,11,1.8),(922,4.3,1.),(931.6,.25,.2)]
_DL=[(12,104),(4,132),(-2,154),(-5.6,169.6),(4,199),(13,221),(21,237),(35,261),(50,281),(65,297),(80,307.6),(89.6,312.6)];_DR=[(54,104),(56,132),(56,148),(56.4,164),(58,196),(62,224),(66,244),(72,265),(78,283),(83,297),(87,306),(90.4,312.9)];_DT=[4.6,4.8,4.8,4.8,4.8,4.7,4.5,4.1,3.5,2.7,1.5,.2]
_DD=[(56,11.6,5.6),(73,13.2,6.),(78,20,5.),(82,28,3.4),(89,23,4.8),(102,17,5.8),(109,14.8,5.8),(169,11,5.4),(280,5.4,4.),(350,2.1,2.),(385,.5,.7),(393.4,.08,.1)]
_ES=[(66,21,5.8),(120,22.6,5.8),(170,22,5.8),(214,21.4,5.8),(300,22,5.2),(420,22.6,4.3),(530,22.9,3.4),(545,22.8,3.3),(558,19.4,3.1),(575,13.8,2.6),(594,7.8,1.8),(609,3,1.),(619.1,.25,.2)]
_EL=[(140,21,5.7),(200,22.4,5.7),(250,22.2,5.7),(296,21.6,5.7),(400,22,5.1),(560,22.5,4.3),(720,22.8,3.5),(846,22.8,2.9),(858,20.,2.8),(876,14.4,2.4),(896,8,1.6),(911,3.2,.9),(921.9,.25,.2)]
_EW=[(170,39.4,5.5),(215,40,5.5),(300,40.6,5.4),(450,40.2,4.7),(620,39.8,3.8),(752,39.4,3.1),(764,37,3.),(780,26.6,2.6),(800,15,1.8),(816,6.4,1.),(826.8,.3,.2)]
_RZ=[(44,18.8,5.4),(80,16.8,5.),(140,13.4,4.2),(200,10.2,3.4),(236,8.2,2.9),(262,5.9,2.4),(290,3.6,1.8),(312,1.6,1.1),(327.4,.12,.15)]
_GD=dict(fn='dread',base=(150,108,36),edge=(255,224,140),pit=(34,18,4),bright=.45,rough=.24,hol=1.1)
_EB=dict(fit=dict(fn='dread',base=(23,24,29),edge=(168,172,180),rough=.14,wear=.9,streak=.06,bright=.10),back=dict(fn='dread',base=(38,39,44),edge=(140,143,150),rough=.16,streak=.06,pit=(4,4,6)),silver=dict(_SI,base=(120,123,130),edge=(236,237,240)),gold=_GD,vein=_GD,grip=dict(fn='hide',tone=(12,14,18),light=(56,62,74),rough=.46,metal=.0,line=.6),cord=dict(_CO,tone=(38,44,54),light=(116,124,140)))
_TW=lambda R,**k:dict(dict(fn='keen',two=([r[0] for r in R],[r[1] for r in R],[0]*len(R)),ham=3.4,wave=.9,tone=(164,167,174),body=(74,78,88)),**k)
_FACE=dict(stone=dict(_RU,lo=(70,10,0),hi=(240,92,14),glint=(255,226,160)),glow=dict(_GO,lo=(90,18,2),hi=(226,92,18),hot=(255,190,96)),gem=_RU,floor=dict(_GO,lo=(12,2,3),hi=(34,4,6),hot=(80,12,10),rough=.4),fit=dict(_DK,base=(30,32,39)),steel=dict(fn='dread',base=(40,46,58),edge=(216,221,229),bright=.24,rough=.25,streak=.08),grip=dict(fn='hide',tone=(9,10,13),light=(44,48,60),rough=.5,metal=.0,line=.6),cord=dict(_CO,tone=(62,67,78),light=(136,144,162)),silver=dict(_SI,base=(118,122,128),edge=(236,237,240)))
def _kn(R,**k):return dict(dict(fn='keen',ex=([r[0] for r in R],[r[2] for r in R])),**k)
PROPS={
 'w_katana_daedric':_W('katana',p=dict(B=_KA),blade=_kn(_KA)),
 'w_wakazashi_daedric':_W('wakazashi',p=dict(B=_WA),blade=_kn(_WA,ham=6.),scale=dict(_SC,tone=(36,38,40),light=(120,126,132)),cord=dict(_CO,tone=(40,42,46),light=(120,126,134))),
 'w_dai-katana_daedric':_W('daikatana',p=dict(B=_DA),blade=_kn(_DA)),
 'w_tanto_daedric':_W('tanto',size=1024,p=dict(B=_TA),blade=_kn(_TA,ham=5.5,wave=1.6),scale=dict(_SC,tone=(32,31,34),light=(112,112,120)),cord=dict(_CO,tone=(38,37,42),light=(118,118,128))),
 'w_shortsword_daedric':_W('shortsword',p=dict(B=_SS),blade=_TW(_SS,tone=(122,125,132),body=(54,58,66)),**_FACE),
 'w_claymore_daedric':_W('claymore',p=dict(B=_CM),blade=_TW(_CM,tone=(98,101,108),body=(42,45,52)),**_FACE),
 'w_longsword_daedric':_W('longsword',p=dict(B=_LS),blade=_TW(_LS,ham=4.,tone=(98,101,108),body=(42,45,52)),**dict(_FACE,stone=_RU,silver=dict(_SI,base=(84,87,94),edge=(196,198,204),bright=.25),claw=dict(_CL,bright=.25),tooth=dict(fn='dread',base=(116,113,104),edge=(214,210,196),bright=.4,rough=.3),orb=dict(fn='dread',base=(20,21,26),edge=(130,136,150),rough=.14,streak=0.))),
 'w_dagger_daedric':_W('daggerdaedric',size=1024,p=dict(L=_DL,R=_DR,T=_DT),blade=dict(fn='keen',two=([(a[1]+b[1])/2 for a,b in zip(_DL,_DR)],[(b[0]-a[0])/2 for a,b in zip(_DL,_DR)],[(b[0]+a[0])/2 for a,b in zip(_DL,_DR)]),ham=3.4,wave=.9),**dict(_FACE,stone=_RU,fit=dict(_DK,base=(38,46,57)),steel=dict(fn='dread',base=(92,96,104),edge=(232,234,238),bright=.55,rough=.24,streak=.08),claw=dict(_CL,base=(60,70,82)))),
 'w_dagger_dragon':_W('daggerdragon',size=1024,p=dict(B=_DD),blade=_TW(_DD,ham=4.,body=(166,172,176)),fit=dict(_DK,base=(92,93,95),edge=(228,228,228),bright=.22),claw=dict(_CL,base=(120,121,123)),silver=dict(_SI,base=(132,133,136),edge=(238,238,238)),stone=_RU,vein=_GO,orb=dict(_RU,lo=(2,20,10),hi=(20,120,56),glint=(170,250,200))),
 'w_shortsword_ebony':_W('shortswordebony',p=dict(B=_ES),blade=_TW(_ES,wave=0.,ham=5.),**_EB),
 'w_longsword_ebony':_W('longswordebony',p=dict(B=_EL),blade=_TW(_EL,wave=0.,ham=5.),**_EB),
 'w_broadsword_ebony':_W('broadswordebony',p=dict(B=_EW),blade=_TW(_EW,wave=0.,ham=8.),**_EB),
 'w_ebony_scimitar':_W('ebonyscimitar',blade=dict(fn='dread',base=(196,199,205),edge=(246,247,249),bright=.5,rough=.15,streak=.02,pit=(20,20,24)),**dict(_EB,fit=dict(_EB['fit'],rough=.09,streak=0.,wear=.5),back=dict(_EB['back'],base=(26,27,32),rough=.10,streak=0.,wear=.6),stone=dict(_RU,lo=(70,30,2),hi=(236,150,26),glint=(255,240,190)),gold=dict(_GD,base=(172,108,30),edge=(255,212,112),bright=.68,hol=1.3),vein=dict(_GD,base=(206,142,48),edge=(255,226,138),bright=.8,rough=.2,hol=.55),band=dict(_GD,base=(190,124,38),edge=(255,216,122),bright=.75,rough=.17,streak=.02,hol=1.3))),
 'w_art_mehrunesrazor':_W('razor',size=1024,p=dict(B=_RZ),blade=_TW(_RZ,wave=.0,ham=4.,tone=(206,220,220),body=(150,168,168)),fit=dict(fn='dread',base=(164,177,174),edge=(236,243,241),pit=(52,60,57),bright=.45,rough=.28),silver=dict(_SI,base=(166,178,176),edge=(240,246,244)),back=dict(_BK,base=(66,78,78)),pom=dict(fn='dread',base=(150,162,158),edge=(236,242,240),pit=(40,46,44),bright=.3,rough=.2),gold=_GD,cord=dict(_CO,tone=(104,88,64),light=(190,174,142)),core=dict(_IN,base=(52,46,34))),
}
#SHAPES
PIECE=300
# -- helpers: curves that taper, things that lie on an oval grip, blades with their own facets
def hook(name,kind,Q,r,sides=8,n=4,rib=0.,ribs=5,flat=.85,p=.75,end=.62,tw=0.):
 "Claw or horn along points: round, tapering to a point; rib = height of rings near its root (part of r), up to end."
 Q=[(list(q)+[0])[:3] for q in Q];C=curve(Q,n);t=np.linspace(0,1,len(C));R_=np.maximum(r*(1-t)**p,.12)
 if rib:C=np.array([np.array([np.interp(u,t,C[:,i]) for i in range(3)]) for u in np.concatenate([np.repeat(np.linspace(0,end,ribs+1),2)[1:-1]+np.tile([.0,-.012],ribs)*1.,[end+.12,end+.22,.94,1.]])]);u=np.concatenate([np.repeat(np.linspace(0,end,ribs+1),2)[1:-1],[end+.12,end+.22,.94,1.]]);R_=np.maximum(r*(1-u)**p,.12);R_[1:2*ribs:2]*=1+rib;C=np.array(C)
 rod(name,kind,C,R_,sides,flat,twist=tw)
def ridge(name,kind,Q,N_,r,h=1.,close=False,c=((-1,-.3),(-.52,.78),(.52,.78),(1,-.3))):
 "Half-round bar lying on a surface: points Q, the surface's direction N_ there, half width r, height h times r. What nobody can see is not built."
 Q=np.asarray(Q,float);N_=np.broadcast_to(np.asarray(N_,float),Q.shape);r=np.broadcast_to(np.asarray(r,float),(len(Q),));m=len(Q);o=[]
 if close:Q=np.vstack([Q,Q[:1]]);N_=np.vstack([N_,N_[:1]]);r=np.append(r,r[0]);m+=1
 for i in range(m):
  a,b=(Q[i-1] if i else (Q[-2] if close else Q[0])),(Q[i+1] if i<m-1 else (Q[1] if close else Q[-1]));x=unit(np.cross(unit(b-a),N_[i]));o.append([Q[i]+x*r[i]*u+N_[i]*r[i]*h*v for u,v in c])
 with part(name,orient=False):full('w',kind,np.array(o),even=True,grain='v')
def pair(f):f(-1);f(1)
def oval(a,b,cx=0.,cz=0.,pw=2.):
 "Point on an oval body at angle t (degrees, 90 = front), height y, h mm above it."
 def S_(t,y,h=0.):
  t=np.radians(np.asarray(t,float));c,s=np.cos(t),np.sin(t);e=2/pw;C=np.sign(c)*np.abs(c)**e;Z=np.sign(s)*np.abs(s)**e;n=np.stack(np.broadcast_arrays(np.sign(C)*np.abs(C)**(pw-1)/a,np.sign(Z)*np.abs(Z)**(pw-1)/b),-1);n=n/np.linalg.norm(n,axis=-1,keepdims=True);y=np.asarray(y,float);x=cx+a*C+n[...,0]*h;z=cz+b*Z+n[...,1]*h;return np.stack(np.broadcast_arrays(x,y,z),-1)
 return S_
def scale_(name,kind,S_,t,y,wt,l,h=1.1,up=1,keel=.45,k=2):
 "One keeled scale on an oval body: hidden root at y, tip l further on (up = 1 or -1), half width wt degrees."
 v=np.array([0,.3,.62,.86,1.]);w=np.array([.80,1.,.84,.44,.06]);H=np.array([-.15,.55,1.,.92,-.25])*h;u=np.linspace(-1,1,2*k+1);G=np.stack([S_(t+u*wt*b*up,np.full(len(u),y+up*l*a)-up*.10*l*0*np.abs(u),c*(1-np.abs(u)**1.6*(1-keel*0))-(.35*np.abs(u)**4)*h) for a,b,c in zip(v,w,H)])
 with part(name,orient=False):full('s',kind,G[::-1],flat=None,even=True,grain='v')
def scales(S_,y0,y1,rowsT,step,wt,l,h=1.1,up=1,kind='scale',skip=None,k=1,tag='sc'):
 "Rows of scales over a body, the later row lying under the tips of the one before."
 n=0;y=y0;i=0
 while (y1-y)*up>.3*step:
  for t in rowsT[i%len(rowsT)]:
   if not(skip and skip(S_(t,y+up*l*.55))):scale_(f'{tag}{n}',kind,S_,t,y,wt,l*(1 if abs(y1-y)>l else abs(y1-y)/l),h,up,k=k);n+=1
  y+=up*step;i+=1
def laces(S_,y0,y1,t0,half,step,r=1.,kind='cord',lift=.1,m=3,tag='l'):
 "Crossed lacing along one side of a grip: real cords, one over the other."
 n=max(1,round((y1-y0)/step));d=(y1-y0)/n;u=np.linspace(-1,1,m+1)
 for i in range(n):
  for s in(-1,1):
   f=lambda q:S_(t0+s*half*u,y0+d*(i+.5)+u*d*.5,q);A=f(0.);h=lift+(r*.95*np.cos(u*pi/2)**2 if s>0 else 0*u)-1.1*np.abs(u)**6*r;N_=f(1.)-A;ridge(f'{tag}{i}{s}',kind,A+N_*h[:,None],N_,r)
def gem(name,x,y,z,a,b,h,s=1,kind='stone',n=10):
 "Polished stone standing h above z on one flat side (s = 1 front, -1 back)."
 t=np.linspace(0,2*pi,n+1)*s;rings(name,kind,[np.stack([x+a*r*np.cos(t),y+b*r*np.sin(t),np.full(n+1,s*(z+h*u))],1) for r,u in((1.,-.35),(.95,.35),(.66,.82),(.2,1.))])
def eye_(S_,x,y,a,b,s,r=1.,lift=.2,n=5,name='m',kind='fit',a0=13.):
 "Almond-shaped mount round a stone on a grip."
 f=np.linspace(0,1,n+1);arc=[(a*np.sin(pi*q)**.85,b*(1-2*q)) for q in f];L=np.array(arc+[(-p,q) for p,q in arc[-2:0:-1]]);t=np.degrees(np.arccos(np.clip((x+L[:,0])/a0,-1,1)))*s;h=lift+.35*np.abs(L[:,1])/b;A=S_(t,y+L[:,1],h);ridge(name,kind,A[::s],(S_(t,y+L[:,1],h+1)-A)[::s],r*(1.3-.35*np.abs(L[:,1])/b)[::s],1.25,True)
def zones(name,B,Z,cz=0.):
 "Single-edged blade: B = rows (y, spine, edge, half thickness), Z = facets [(finish, [(part of the way from spine to edge, part of the half thickness)...])]; every facet keeps its crisp lines."
 with part(name):
  for i,(k,pts) in enumerate(Z):
   for s in(1,-1):
    G=np.array([[(a+(e-a)*f,y,cz+s*t*h) for f,h in pts] for y,a,e,t in B]);full(f'{i}{"ab"[s<0]}',k,G if s>0 else G[:,::-1],even=True,grain='v')
def flame(name,kind,Q,r,z,s,n=2,h=.8):
 "A curl of enamel laid on a flat side at height z."
 C=curve([(x,y,s*z) for x,y in Q],n);t=np.linspace(0,1,len(C));ridge(name,kind,C,(0,0,s),np.maximum(r*np.minimum(1,(t+.12)*4)*(1-t)**.6,.1),h)
def beaded(name,kind,y0,y1,rx,rz,n=36,prof=((.34,-.02),(.40,.02),(.44,-.30),(.80,-.30),(.84,.0),(.93,.06),(1.,-.18)),lob=0.,m=0,cx=0.,cz=0.):
 "Oval guard plate: hub, sunk field and raised rim on both faces; prof = (part of the radius, height over the face as a part of its half thickness)."
 th=np.linspace(0,2*pi,n+1);c=(y0+y1)/2;h=(y1-y0)/2;k=1+lob*np.cos(m*th);P_=[(f,c-h*(1+q)) for f,q in prof]+[(f,c+h*(1+q)) for f,q in prof[::-1]]
 rings(name,kind,[np.stack([cx+rx*(f*(1+(k-1)*(f>.7)))*np.cos(th),np.full(n+1,y),cz+rz*(f*(1+(k-1)*(f>.7)))*np.sin(th)],1) for f,y in P_],grain='u')
def studs_(name,kind,rx,rz,y,r,n,h=.8,cx=0.,cz=0.,sides=6):
 "Studs round the edge of an oval plate, looking outward."
 for i in range(n):
  a=2*pi*(i+.5)/n;N=unit((np.cos(a)/rx,0,np.sin(a)/rz));stud(f'{name}{i}',Fr((cx+rx*np.cos(a),y,cz+rz*np.sin(a)),(-N[2],0,N[0]) ,(0,1,0)) if 0 else Fr((cx+rx*np.cos(a),y,cz+rz*np.sin(a)),(N[2],0,-N[0]),(0,1,0)),r,r*h,kind,sides)
def curls(name,kind,rx,rz,y,up,n,r,cx=0.,cz=0.,f0=.46,f1=.78,a0=0.):
 "Claw-like curls lying on the face of a guard plate."
 for i in range(n):
  a=a0+2*pi*i/n;q=lambda f,d:(cx+rx*f*np.cos(a+d),y,cz+rz*f*np.sin(a+d));C=curve([q(f0,-.10),q((f0+f1)/2,-.16),q(f1,.06),q(f1*.97,.34),q((f0+f1)/2+.02,.46)],2);t=np.linspace(0,1,len(C));ridge(f'{name}{i}',kind,C,(0,up,0),np.maximum(r*(1-t)**.6,.12))
def ringset(name,kind,rows,q,n=12,pw=2.2,close=True):
 "Body through ovals given in a creature's own directions: rows (s, half height, half width, middle height), q(s, v, w) puts them in place."
 L=curve([(*r[:3],) for r in rows],2);m=curve([(r[3],0,0) for r in rows],2)[:,0];t=np.linspace(0,2*pi,n+1);e=2/pw;C=np.sign(np.cos(t))*np.abs(np.cos(t))**e;S=np.sign(np.sin(t))*np.abs(np.sin(t))**e
 rings(name,kind,[[q(a,c+max(b,.2)*u,max(d,.2)*v) for u,v in zip(C,S)] for (a,b,d),c in zip(L,m)],close)
def dragon(q,k=1.,tag='d',jaw=1.,low=1,mane=3,tongue=1,w=1.):
 "Dragon's head: q(s, v, w) places it; s runs from the neck (0) to the snout (60), v up, w sideways; k = size, jaw = how wide it gapes."
 Q=lambda *P_:[q(s*k,v*k,z*k*w) for s,v,z in P_];qq=lambda s,v,z:q(s*k,v*k,z*k*w)
 ringset(tag+'sk','fit',[(-2,10,8,0),(10,12,9.4,1.5),(22,11,9.6,4),(33,7.6,7.4,5.6),(44,5.8,5.8,6),(53,6,5.8,6.6),(59,4.4,4.6,6.4),(62,1.6,2.4,5.6)],qq)
 if low:hook(tag+'jw','fit',Q((8,-6,0),(20,-10-3*jaw,0),(34,-12-7*jaw,0),(46,-11-9*jaw,0),(54,-8-9*jaw,0)),6.6*k,9,3,p=.42,flat=1.)
 if tongue:hook(tag+'to','vein',Q((14,-4,0),(26,-6-2*jaw,0),(37,-5-4*jaw,0),(47,-3-2*jaw,0),(53,-6,0)),3.4*k,6,2)
 for g in(-1,1):
  hook(f'{tag}br{g}','silver',Q((58,10.5,g*2),(46,11,g*4.6),(34,13.5,g*7),(20,16,g*9),(4,20,g*10),(-12,29,g*8)),3.4*k,7,2,p=.55);hook(f'{tag}hn{g}','claw',Q((16,6,g*8),(4,8,g*13),(-8,6,g*15),(-19,9,g*13)),3.4*k,7,2,rib=0.)
  hook(f'{tag}ch{g}','silver',Q((30,0,g*7),(18,-4,g*10),(6,-3,g*11),(-6,-7,g*10)),2.9*k,6,2);hook(f'{tag}lp{g}','silver',Q((20,-3,g*8),(33,-.5,g*7.4),(46,.8,g*5.8),(58,2.4,g*3.4)),1.9*k,5,2,p=.4);hook(f'{tag}no{g}','claw',Q((52,10,g*3.4),(57,13.5,g*4),(54,17.5,g*4.4)),2.*k,5,2)
  E_=np.array(Q((29,8.6,g*7.6),(32.4,8.6,g*7.2),(29,10.8,g*7.4),(29,8.6,g*9.4)));c,a,b,h=E_[0],E_[1]-E_[0],E_[2]-E_[0],E_[3]-E_[0];t=np.linspace(0,2*pi,10);rings(f'{tag}ey{g}','stone',[[c+a*r*np.cos(x)+b*r*np.sin(x)+h*z for x in t] for r,z in((1.05,-.4),(.95,.3),(.6,.8),(.15,1.))])
  for i,(s,l) in enumerate(((56,8),(49,5),(43,4.4),(37,4),(31,3.4))):hook(f'{tag}t{g}{i}','tooth',Q((s,2.5,g*(3.4+.09*(56-s))),(s-.4,-l*.45,g*(3.5+.09*(56-s))),(s-2,-l,g*(2.9+.09*(56-s)))),1.3*k,4,1)
  if low:
   for i,(s,l) in enumerate(((51,7),(44,4.5),(37,4),(30,3.4))):b_=-8-8*jaw;hook(f'{tag}u{g}{i}','tooth',Q((s,b_-1,g*2.6),(s+.6,b_+l*.55,g*3.4),(s-.6,b_+l,g*3.2)),1.25*k,4,1)
 for i in range(mane):hook(f'{tag}mn{i}','claw',Q((14-9*i,13-1.5*i,0),(7-9*i,19-1.5*i,0),(-3-9*i,22-1.5*i,0)),3.*k,6,2)
def mask(q,tag='m',k=1.,horns=1,mouth=1,brow='silver',s_=1,small=0,mk='vein'):
 "Horned demon's face on one side of a fitting: q(u, v, w) = across, up, out; about 34 wide and 60 high at k = 1."
 Q=lambda *P_:[q(u*k,v*k,w*k) for u,v,w in P_]
 hook(tag+'ns','silver',Q((0,-3.4,1.6),(0,0,2.6),(0,5,2.),(0,11,.8),(0,17,-.6)),3.*k,6,2,p=.5)
 for g in(-1,1):
  K=lambda nm,kind,r,*P_,**a:hook(f'{tag}{nm}{g}',kind,Q(*[(g*u,v,w) for u,v,w in P_]),r*k,**(dict(a,n=1,sides=max(4,a['sides']-1)) if small else a))
  K('bw',brow,3.1,(1.5,4.6,1.6),(6,7.6,2.4),(11.5,11,1.8),(16,17,.4),(18,24,-1.),sides=6,n=2,p=.5)
  K('ck',brow,2.6,(3.4,-1.6,1.4),(9,-.6,1.8),(13.4,-5,1.2),(13.6,-12,.8),(10.6,-18,.6),sides=6,n=2,p=.4)
  K('cb','fit',2.2,(11.5,5,.6),(16,2,.2),(18,-5,-.6),(16.6,-14,-1.),sides=5,n=2,p=.4)
  c=np.array(Q((g*7.4,3.6,.4),(g*11.6,5.2,.4),(g*6.8,5.8,.4),(g*7.4,3.6,2.2)));a,b,h=c[1]-c[0],c[2]-c[0],c[3]-c[0];t=np.linspace(0,2*pi,10);rings(f'{tag}ey{g}','stone',[[c[0]+a*r*np.cos(x)+b*r*np.sin(x)+h*z for x in t] for r,z in((1.05,-.5),(.95,.3),(.6,.8),(.15,1.))])
  K('nz','fit',1.5,(1.4,-1.2,2.),(3.2,-2.8,2.2),(2.8,-4.2,1.4),sides=5,n=1,p=.4)
  if mouth:
   K('lu',brow,1.8,(.2,-6,1.4),(5,-5.2,1.8),(9,-8.4,1.2),(9.4,-14,.6),sides=5,n=2,p=.35);K('ll',brow,2.2,(-.2,-23.6,1.),(5,-23.2,1.2),(9,-20.6,.8),(10.4,-16,.4),sides=5,n=2,p=.35)
   K('fu','tooth',1.7,(5,-6.6,1.6),(5.4,-11.6,2.2),(4.4,-17.6,1.8),sides=6,n=2);K('fl','tooth',1.5,(7.6,-21.4,1.4),(7.9,-15,2.2),(6.9,-9.6,2.),sides=5,n=2)
   if small!=1:
    for i,(u,l) in enumerate(((1.1,3.4),(2.9,4.2))):K(f'tu{i}','tooth',.95,(u,-6.4,.9),(u,-6.4-l*.6,1.3),(u*.96,-6.4-l,1.),sides=4,n=1);K(f'tl{i}','tooth',.95,(u,-23,.9),(u,-23+l*.6,1.2),(u*.96,-23+l,1.),sides=4,n=1)
  if horns:K('ho','claw',4.2*horns,(9,12,-1.),(15.5,18,-.6),(20.5,26,-1.),(22,37,-2.),sides=7,n=3,rib=.14,ribs=4)
 if mouth:
  c=np.array(Q((0,-14.4,-.6),(7.,-14.4,-.6),(0,-6.6,-.6),(0,-14.4,.7)));a,b,h=c[1]-c[0],c[2]-c[0],c[3]-c[0];t=np.linspace(0,2*pi,13);rings(tag+'mo',mk,[[c[0]+a*r*np.cos(x)+b*r*np.sin(x)+h*z for x in t] for r,z in((1.05,-.8),(.9,.2),(.5,.8),(.1,1.))])
def prongs(tag,Q,r=3.,kind='claw',**a):
 "The same horn on both sides."
 for g in(-1,1):hook(f'{tag}{g}',kind,[(g*x,y,z) for x,y,z in Q],r,**a)
# -- helpers of the second round
def cols_(*A):return np.concatenate([np.asarray(a,float).reshape(len(a),-1) for a in A],1)
def at_(v,y):return np.interp(y,v[0],v[1]) if isinstance(v,tuple) else v
def blade2(name,B,Z,cz=0.):
 "Two-edged blade: B = rows (y, half width, half thickness[, middle x]), Z = facets from the middle out [(finish, [(part of the half width, part of the half thickness)...])]; a part may be a number or (ys, values), so that grooves open and close along the blade."
 with part(name):
  for i,(k,pts) in enumerate(Z):
   for g in(1,-1):
    for s in(1,-1):
     G=np.array([[((r[3] if len(r)>3 else 0.)+g*r[1]*at_(f,r[0]),r[0],cz+s*r[2]*at_(h,r[0])) for f,h in pts] for r in B]);full(f'{i}{"ab"[g<0]}{"ab"[s<0]}',k,G if g*s>0 else G[:,::-1],even=True,grain='v')
def sat(x):return np.clip(x,0.,1.)
def squash(k,f):
 "Thickness of everything built since point k, times f(x, y)."
 for j in range(k,len(V)):x,y,z=V[j];V[j]=(x,y,z*f(x,y))
def coil(name,kind,S_,y0,y1,pitch,h=1.1,n=14,prof=((0,0),(.12,1.),(.90,.45))):
 "Strap wound round a grip in one real helix, each turn lapping over the one before."
 t=np.linspace(0,360,n+1);m=int(np.ceil((y1-y0)/pitch))+1;o=[]
 for i in range(-1,m):
  for a,b in prof:y=y0+(i+a+t/360)*pitch;e=np.clip(np.minimum(y-y0,y1-y)/2.,0,1);o.append(S_(t,np.clip(y,y0,y1),h*b*e))
 with part(name,orient=False):full('w',kind,np.array(o)[::-1],even=True,grain='u')
def side_(M):
 "Outline round a middle line: rows (x, y, half width)."
 C=curve(M,2);d=np.gradient(C[:,:2],axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);q=np.stack([-d[:,1],d[:,0]],1)*C[:,2:];return C,np.vstack([C[:,:2]+q,(C[:,:2]-q)[::-1]])
def wing(tag,L,M,t,thin,b=5.,kind='steel',cz=0.,rim=1.5,trac=1.,gs=(1,-1)):
 "Crescent on both sides of a guard: ground steel along outline L, in it a red panel (middle line M) under black tracery inside a silver rim; thin(x, y) = its thickness toward the tip."
 for g in gs:
  k0=len(V);X=np.array([g,1.]);cut_(f'{tag}{"ab"[g<0]}',kind,(np.array(L,float)*X)[::g],t,b,edge=.12);C,I=side_(M);cut_(f'{tag}p{"ab"[g<0]}','floor',(I*X)[::-g],t+.9,.8,edge=.8)
  for s in(1,-1):
   P_=(I*X);P_=P_[::-1] if g*s>0 else P_;ridge(f'{tag}r{g}{s}','silver',cols_(P_,np.full(len(P_),s*(t/2+.1))),(0,0,s),rim,1.25,True)
   if trac:
    m=13;u=np.linspace(0,1,m);c=np.stack([np.interp(u,np.linspace(0,1,len(C)),C[:,i]) for i in range(3)],1);d=np.gradient(c[:,:2],axis=0);d/=np.linalg.norm(d,axis=1,keepdims=True);q=np.stack([-d[:,1],d[:,0]],1);z=s*(t/2+.45)
    for e in(1,-1):A=c[:,:2]+q*(e*c[:,2]*.60*np.cos(u*4*pi))[:,None];ridge(f'{tag}w{g}{s}{e}','vein',cols_(A*X,np.full(m,z)),(0,0,s),1.7*trac*(1-.55*u),.9)
    for i in(3,6,9)[:round(3*min(trac,1))]:
     for e in(1,-1):w=c[i,2];K=np.array([c[i,:2]+q[i]*e*w*.15-d[i]*w*.3,c[i,:2]+q[i]*e*w*.75,c[i,:2]+q[i]*e*w*.35+d[i]*w*.5]);ridge(f'{tag}x{g}{s}{i}{e}','vein',curve(cols_(K*X,np.full(3,z)),1),(0,0,s),np.array([.5,1.4,.3])*trac,.9)
  squash(k0,thin)
  if cz:
   for j in range(k0,len(V)):V[j]=(V[j][0],V[j][1],V[j][2]+cz)
def daeblade(R,y0,y1,yt,st=(20.,23.)):
 "Two-edged daedric blade: black steel with a red-hot groove between silver rails that open into a slot of red curls near the guard (y0 to y1); yt = where the groove ends."
 f=([y0-40,y0,y0+(y1-y0)*.35,y1-22,y1,yt-6,yt+4],[.22,.27,.30,.17,.075,.08,.0]);g=lambda d:(f[0],[v+d for v in f[1]]);w=lambda d:(f[0],[v+d for v in f[1][:-1]]+[d*.15])
 blade2('bl',R,[('vein',[(0,.46),(f,.46)]),('silver',[(f,.46),(w(.028),1.),(w(.085),1.04),(w(.12),.86)]),('back',[(w(.12),.86),(.64,.66)]),('blade',[(.64,.66),(.69,.62),(1.,0)])])
 k=[(r[0],0.,r[1]) for r in R];t=R[0][2];blade2('sl',[(y,np.interp(y,f[0],f[1])*np.interp(y,[q[0] for q in R],[q[1] for q in R])-.3,1.) for y in np.linspace(y0-30,y1-3,6)],[('back',[(0,.46*t+.25),(1.,.46*t+.2)])])
 flames_(k,y0-6,y1-14,.46*t+.2,st[0],x=0.,w=5.2,r=1.5,tag='fm')
 for g in(1,-1):flames_([(r[0],0.,g*r[1]) for r in R],y0,y1+6,.74*t,st[1],x=.53,w=3.4,r=1.1,tag=f'fs{g}',n=1)
def demonpom(y,h=1.):
 "Pommel of the daedric swords: the demon's face upside down, its ribbed horns running out into two claws; y = its collar."
 Y=lambda v:y-v*h
 tube('pc','fit',[(Y(0),14,11.8,0,0),(Y(1.5),15.4,13,0,0),(Y(2.5),15.4,13,0,0),(Y(2.5),14.2,12,0,0),(Y(5.5),14.2,12,0,0),(Y(5.5),15.4,13,0,0),(Y(7),15.4,13,0,0),(Y(8.5),13.6,11.4,0,0),(Y(20),13.8,11,0,0),(Y(32),15,10.6,0,0),(Y(40),14,9,0,0),(Y(46),8,6,0,0),(Y(48),2,2,0,0)][::-1],14,pw=2.6,k=1);tube('pe','glow',[(Y(5.4),14.9,12.6,0,0),(Y(2.6),14.9,12.6,0,0)],14,pw=2.6,k=1)
 for s in(1,-1):mask(lambda u,v,w,s=s:(u*.84,Y(30)-v*h,s*(11*(1-min(.97,abs(u*.84)/15.4)**2.6)**.385-.6+w)),f'pm{s}',.90,horns=0,mouth=1,small=1,mk='glow')
 for g in(-1,1):
  hook(f'pa{g}','claw',[(g*11,Y(33),0),(g*17,Y(39),0),(g*24,Y(48),0),(g*30,Y(57.5),0)],7.,8,3,rib=.13,ribs=4,flat=1.1,p=.6,end=.66)
  for s in(1,-1):hook(f'pb{g}{s}','silver',[(g*4,Y(38),s*7),(g*9,Y(44),s*6.6),(g*13,Y(50),s*4.6),(g*15,Y(56),s*2)],2.8,5,1);hook(f'pd{g}{s}','claw',[(g*12,Y(20),s*7),(g*17,Y(27),s*6),(g*20,Y(36),s*4),(g*22,Y(42),s*2)],2.6,5,1)
def bindgrip(S_,y0,y1,pitch=12.,step=13.5,half=30.,a=14.6,r=1.25):
 "Black leather wound in a helix, laced crosswise with pale cord on both flat sides."
 tube('core','core',[(y0-1,a-.6,a*.8,0,0),(y1+1,a-.6,a*.8,0,0)],16,k=1);coil('gr','grip',S_,y0,y1,pitch,1.3)
 for j,t in enumerate((90,270)):laces(S_,y0+1,y1-1,t,half,step,r,tag=f'l{j}_',lift=1.0,m=3)
GLY=[[(-.42,.42),(.05,.5),(.42,.28),(-.38,-.30),(.42,-.46)],[(-.40,.46),(.40,.36),(.10,-.02),(.24,-.5)],[(-.42,.20),(.42,.02)],[(-.05,.5),(.0,-.5),(.30,-.36)],[(-.36,-.46),(-.2,.42),(.40,.1),(-.1,-.1),(.36,-.5)],[(-.4,.1),(.0,.48),(.4,.08),(.02,-.48),(-.3,-.12)],[(.3,.48),(-.36,.12),(.32,-.12),(-.2,-.48)]]
def runes_(tag,y0,y1,w,h,z,pitch,r=.9,cx=0.,kind='gold',seq=(0,1,2,3,4,5,6),up=1.,faces=(1,-1),tilt=0.,m=1):
 "Raised letters one above another on both flat sides; z(x, y) = height of the ground."
 n=max(1,int((y1-y0)/pitch));Z_=z
 for i in range(n):
  Q=GLY[seq[i%len(seq)]];y=y0+pitch*(i+.5)
  for s in faces:
   P_=np.array([(cx+s*(u*w+tilt*v*w),y+v*h) for u,v in Q]);P_=np.vstack([P_[:1]]+[np.linspace(a,b,m+1)[1:] for a,b in zip(P_[:-1],P_[1:])]);C=np.array([(x,q,s*Z_(x,q)) for x,q in P_]);ridge(f'{tag}{i}{"ab"[s<0]}',kind,C,(0,0,s),r*np.interp(np.linspace(0,1,len(C)),[0,.15,.7,1],[.75,1.15,1,.45]),.8*up)
def slab2(name,L,R,T,Z,cz=0.):
 "Curved blade between two edges: L and R = the edges as points (x, y) that belong together, T = half thickness there, Z = facets [(finish, [(part of the way from L to R, part of the thickness)...])]."
 L,R=np.array(L,float),np.array(R,float)
 with part(name):
  for i,(k,pts) in enumerate(Z):
   for s in(1,-1):G=np.array([[(*(l+(r-l)*f),cz+s*t*h) for f,h in pts] for l,r,t in zip(L,R,T)]);full(f'{i}{"ab"[s<0]}',k,G if s>0 else G[:,::-1],even=True,grain='v')
def skin_(rows,pw=2.):
 "Height z(x, y) of a tube() given by its rows (y, a, b, middle x, middle z), to lay things on it."
 q=np.array([(list(r)+[0,0])[:5] for r in rows],float);q=q[np.argsort(q[:,0],kind='stable')]
 def z(x,y):a,b,m=(np.interp(y,q[:,0],q[:,i]) for i in(1,2,3));return b*(1-min(.97,abs(x-m)/a)**pw)**(1/pw)
 return z
def lay(name,kind,Q,z,s,r,h=1.,n=2,lift=0.,cz=0.,**a):
 "Curved bar (points x, y) laid on a surface z(x, y), thin at its end if r is a pair."
 C=curve([(x,y,0) for x,y in Q],n);C[:,2]=[cz+s*(z(x,y)+lift) for x,y in C[:,:2]];ridge(name,kind,C,(0,0,s),np.interp(np.linspace(0,1,len(C)),[0,.12,1],[r[0]*.6,r[0],r[1]]) if isinstance(r,tuple) else r,h,**a)
def setgem(tag,x,y,a,b,z,h,s,tilt=0.,rim=1.2,kind='stone',mk='silver',n=10,cz=0.):
 "Oval stone in a raised mount, turned by tilt degrees; z = height of the ground there."
 c,q=cos(radians(tilt)),sin(radians(tilt));t=np.linspace(0,2*pi,n+1)*s;O=lambda r,u:np.stack([x+r*(a*np.cos(t)*c-b*np.sin(t)*q),y+r*(a*np.cos(t)*q+b*np.sin(t)*c),np.full(n+1,cz+s*(z+u))],1);rings(tag,kind,[O(r,u*h) for r,u in((1.,-.5),(.95,.35),(.66,.82),(.2,1.))]);k=1+rim*.8/min(a,b);ridge(tag+'m',mk,O(k,.25)[:-1],(0,0,s),rim,1.3,True)
def sleeve_(tag,W,B,top,lip=4.6,kind='fit',n=12):
 "Smooth metal sleeve over the root of a blade: W = rows (y, half width), B = its half depth, top = its upper edge as points (part of the width, y), rimmed with silver. Gives back its height z(x, y)."
 W=np.array(W,float);X=np.array(top,float);X=np.vstack([X,X[::-1][1:]*[-1,1]]) if X[0,0]>0 else X;X=X[np.argsort(X[:,0])];y0=W[0,0];hw=lambda y:np.interp(y,W[:,0],W[:,1]);u=np.unique(np.concatenate([np.linspace(-1,1,n+1),X[:,0]]));yt=np.interp(u,X[:,0],X[:,1]);dep=lambda u,y:lip*.3+(B*(1-.34*sat((y-np.interp(u,X[:,0],X[:,1])+34)/34))-lip*.3)*(1-np.abs(u)**2.6)**.385
 for s in(1,-1):
  G=[]
  for v in(0,.25,.5,.7,.85,.95,1.):y=y0+(yt-y0)*v;G.append(np.stack([u*hw(y),y,s*dep(u,y)],1))
  G.append(np.stack([u*hw(yt)*.985,yt-.8,s*np.minimum(dep(u,yt),lip*.25+0*u)],1));G=np.array(G)
  with part(f'{tag}{"ab"[s<0]}'):full('w',kind,G if s>0 else G[:,::-1],even=True,grain='v')
  Q=np.stack([u*hw(yt)*.975,yt-1.2,s*(dep(u,yt)-.2)],1);ridge(f'{tag}r{s}','silver',Q,(0,0,s),1.5,1.1)
 return lambda x,y:float(dep(np.clip(x/hw(y),-1,1),np.float64(y)))
def volute(cx,cy,R,turns=1.3,a0=0.,g=1,m=14):
 "Points of a scroll from its rim to its eye."
 t=np.linspace(0,1,m);r=R*(1-.86*t);a=radians(a0)+g*2*pi*turns*t;return [(cx+q*cos(b),cy+q*sin(b)) for q,b in zip(r,a)]
def trio(tag,x,y,z,k,s,kind='gold'):
 "Three gold wedges round a dark middle, the mark of the ebony swords."
 for i,L in enumerate((((-9.4,0),(-3.2,5.4),(-1.8,.4),(-3.4,-5.2)),((9.4,0),(3.4,-5.2),(1.8,.4),(3.2,5.4)),((0,2.2),(-2.,6.6),(0,8.2),(2.,6.6)))):cut_(f'{tag}{i}',kind,[(x+a*k,y+b*k) for a,b in L],2.6,.9,s*z)
def ebgrip(y0,y1,gems):
 "Ebony grip: black hide, round studs in rings down the middle, cord crossed on the narrow sides."
 S_=oval(14.4,11.8,-.6);tube('core','core',[(y0-1,13.8,11.,-.6,0),(y1+1,13.8,11.,-.6,0)],16,k=1);coil('gr','grip',S_,y0,y1,17.,.9,16)
 for i,y in enumerate(gems):
  for s in(1,-1):
   k=len(V);gem(f'gm{i}{s}',-.6,y,11.4,3.3,3.6,2.9,s,'silver',10);t=np.linspace(0,2*pi,11)[:-1]*s;ridge(f'gr{i}{s}','silver',np.stack([-.6+5.7*np.cos(t),y+6.4*np.sin(t),np.full(10,s*11.7)],1),(0,0,s),1.15,1.3,True)
 for j,t in enumerate((0,180)):laces(S_,y0+1,y1-1,t,34,15.,1.3,tag=f'l{j}_',lift=.7)
def ebguard(y,tip,d,neck=1):
 "Ebony guard: one smooth black bow that ends in ringed horns, in its middle an eye-shaped boss with three gold wedges. y = its middle, tip = (x, y) of the horns, d = half depth."
 X,Y=tip;q=lambda u:(X*u,y+(Y-y)*u**2.6)
 for g in(-1,1):
  C=np.array([(g*X*u,y+(Y-y)*(.06*u+.94*u**3.1),0) for u in np.linspace(0,1,13)]);C[-1,0]=g*(X-.6);C[-2,0]=g*(X-1.6);C[-3,0]=g*(X-4.5)
  P_=[];r=[]
  for i,(p,a) in enumerate(zip(C,[15.4,15.,13.6,11.9,10.7,10.,9.5,9.1,8.4,7.4,5.8,3.4,.3])):
   P_.append(p);r.append(a)
   if i in(6,7,8,9):P_+=[p*.72+C[i+1]*.28,p*.66+C[i+1]*.34];r+=[a*1.0,a*.86]
  rod(f'ar{g}','fit',P_,r,12,.86)
  for s in(1,-1):lay(f'av{g}{s}','silver',[(g*17,y+9.5),(g*28,y+8.4),(g*42,y+7.6+(Y-y)*.18)],lambda x,v:8.4-.03*abs(x),s,(1.5,.4),1.);lay(f'aw{g}{s}','silver',[(g*17,y-9),(g*28,y-6.4),(g*42,y-3.6+(Y-y)*.18)],lambda x,v:8.4-.03*abs(x),s,(1.3,.4),1.)
 tube('bo','fit',[(y-17,15,11.6,0,0),(y-15,18,13.4,0,0),(y-9,20,14.4,0,0),(y,21,14.8,0,0),(y+9,20,14.2,0,0),(y+14,18,13,0,0),(y+17,16,10.6,0,0)],20,pw=2.7,k=1)
 for s in(1,-1):
  t=np.linspace(0,2*pi,25)[:-1]*s;ex=np.stack([17.*np.sign(np.cos(t))*np.abs(np.cos(t))**1.25,y+10.6*np.sin(t)],1);ridge(f'ey{s}','silver',cols_(ex,np.full(24,s*(d-3.4))),(0,0,s),1.9,1.3,True);rings(f'ef{s}','back',[cols_((np.vstack([ex,ex[:1]])-[0,y])*k+[0,y],np.full(25,s*z)) for k,z in((1.,d-6),(.96,d-3.0),(.5,d-2.3),(.08,d-2.1))]);trio(f'tr{s}',0,y-1,d-1.7,1.24,s)
def ebpom(y,d=18.):
 "Ebony pommel: a black cap, flat under the hand and running to a blunt keel, silver at its rim, the gold mark on both faces."
 H=[(y,17,13.6,0,0),(y-2.4,18,14.4,0,0),(y-2.6,24,d-1.6,0,0),(y-4,26.4,d-.4,0,0),(y-6.4,26.4,d-.4,0,0),(y-8,24.6,d-1.8,0,0),(y-13,21.6,13.4,0,0),(y-19,16.4,9.8,0,0),(y-24,9,5.6,0,0),(y-27,2,1.6,0,0)]
 tube('pc','fit',H[::-1],24,pw=2.3,k=1);z=skin_(H,2.3);S_=oval(26.4,d-.4,pw=2.3);t=np.linspace(0,360,29)[:-1];ridge('pr','silver',S_(t,y-5.2,-.1),S_(t,y-5.2,1.)-S_(t,y-5.2,0.),1.0,.9,True)
 for s in(1,-1):
  for g in(-1,1):lay(f'pl{g}{s}','silver',[(g*20,y-9.6),(g*13,y-15),(g*5,y-22),(0,y-25.6)],z,s,(1.2,.7),1.,n=1);lay(f'pg{g}{s}','gold',[(g*2,y-19),(g*7,y-13),(g*3.4,y-10),(g*1.6,y-13)],z,s,(1.5,.4),1.,n=2)
# -- the weapons
def gripset(S_,a,y0,y1,gems,x0=0.,b=9.,big=(5.4,8.6),up=-1,step=6.9,st=(4.1,4.7),wt=14.):
 "Daedric grip: stones in almond mounts down the middle, scales between them, crossed cord on the narrow sides."
 tube('core','core',[(y0,a,b,x0,0),(y1,a,b,x0,0)],20,k=1);hid=lambda q:any(((q[0]-x0)/(big[0]+1.6))**2+((q[1]-g)/(big[1]+.6))**2<1 for g in gems)
 A=[[t+c for c in(90,270) for t in(-42,-14,14,42)],[t+c for c in(90,270) for t in(-28,0,28)]];lo,hi=(y1-1,y0) if up<0 else (y0+1,y1)
 scales(S_,lo,hi,A,step,wt,step*1.75,1.25,up,skip=hid)
 for i,g in enumerate(gems):
  for s in(1,-1):eye_(S_,0,g,*big,s,1.05,.35,name=f'mt{i}{s}',a0=a);gem(f'gm{i}{s}',x0,g,b-.5,*st,3.,s)
 for j,t in enumerate((0,180)):laces(S_,y0+1,y1-1,t,30,10.,1.15,tag=f'l{j}_')
def flames_(B,y0,y1,z,step=15.,x=.165,w=4.6,r=1.55,cz=0.,tag='fl',kind='vein',n=2):
 "Red curls on the black back of a blade, one after another, smaller toward the point."
 y=y0;i=0
 while y<y1:
  f=1-.5*(y-y0)/(y1-y0);a=np.interp(y,[q[0] for q in B],[q[1]+x*(q[2]-q[1]) for q in B]);g=1 if i%2 else -1;v,u=w*f,step*f
  for s in(1,-1):C=curve([(a+g*v*.35,y+u*.02,cz+s*z),(a-g*v*.62,y+u*.20,cz+s*z),(a-g*v*.30,y+u*.52,cz+s*z),(a+g*v*.55,y+u*.72,cz+s*z),(a+g*v*.42,y+u*1.12,cz+s*z)],n);ridge(f'{tag}{i}{s}',kind,C,(0,0,s),r*f*np.array([.55,1.35,1.75,1.7,1.45,1.15,.9,.5,.06])[::3-n],.42)
  y+=u*1.20;i+=1
KZ=[('back',[(0,0),(.035,.80)]),('back',[(.035,.80),(.30,.97)]),('vein',[(.30,.97),(.325,.70),(.375,.70),(.40,1.)]),('blade',[(.40,1.),(.80,.50)]),('blade',[(.80,.50),(1.,0)])]
def katana():
 B=P.B;zones('bl',B,KZ);flames_(B,72,225,4.7,17);a,b=13.,9.;S_=oval(a,b,-1.);gripset(S_,a,-131,36,[21,-11,-43,-75,-107],-1.)
 beaded('ts','fit',35,42,37.2,24.8,40,lob=.018,m=8);studs_('st','silver',37.4,25,38.5,1.9,20,sides=5)
 for u,y in((1,41.),(-1,36.)):curls('cu'+'ab'[u<0],'silver',37,24.8,y,u,6,2.1)
 tube('hab','fit',[(41.5,19.4,9.2,0,0),(44,19.6,9.4,0,0),(45,18.6,8.4,0,0),(57,18.2,7.6,0,0),(58,19.,8.4,0,0),(61,19.,8.2,0,0),(62.5,18.,6.8,0,0),(66,17.4,5.6,0,0)],20,pw=3.4,k=1)
 for s in(1,-1):
  cut_(f'tg{s}','silver',[(-7,59),(-3.4,63),(-2.6,70),(0,84),(2.6,70),(3.4,63),(7,59),(3.6,50),(0,45.5),(-3.6,50)],3.4,1.5,s*7.4);gem(f'hg{s}',0,57,8.6,2.3,3.4,2.2,s,n=10)
  for i,g in enumerate((-1,1)):hook(f'hc{s}{i}','claw',[(g*4,46.5,s*8.2),(g*10,48,s*8.6),(g*13.5,53.5,s*8.),(g*10.5,59,s*7.8),(g*8,56,s*7.8)],1.5,6,2)
 for g in(-1,1):
  hook(f'fa{g}','claw',[(g*13,63,0),(g*20,68.5,0),(g*30,70.2,0),(g*38.5,74.5,0),(g*44,82,0)],4.5,9,3,rib=.16);hook(f'fb{g}','claw',[(g*12,69,0),(g*18,75.4,0),(g*26,77.6,0),(g*33.5,83.6,0)],2.9,7,3,rib=.14,ribs=4)
  for s in(1,-1):hook(f'fc{g}{s}','claw',[(g*15,60,s*4),(g*21,64,s*5),(g*26.5,64.5,s*4.2),(g*31,68,s*2.6)],2.2,6,2)
 tube('pc','fit',[(-129,13.6,9.6,-1,0),(-131,15,11,-1,0),(-133,15,11,-1,0),(-134.5,13.8,10,-1,0),(-141,14.6,10.8,-1,0),(-146,13.4,10.2,-1,0),(-150,11.5,9.2,-1,0)][::-1],16,k=1)
 rings('ps','stone',[np.stack([-1+11.6*r*np.cos(t),np.full(17,y),9.3*r*np.sin(t)],1) for t in[np.linspace(0,2*pi,17)] for r,y in((.12,-163),(.45,-162),(.78,-158.6),(.96,-153.5),(1.,-148))])
 for g in(-1,1):
  hook(f'pa{g}','claw',[(g*12-1,-134,0),(g*20-1,-135.6,0),(g*26.5,-140,0),(g*30.4,-149.5,0)],3.8,8,3,rib=.15);hook(f'pb{g}','claw',[(g*13-1,-141,0),(g*18.5-1,-144,0),(g*22-1,-150,0),(g*21-1,-157,0)],2.6,7,3)
 for i,t in enumerate((35,90,145,215,270,325)):c,s=cos(radians(t)),sin(radians(t));hook(f'pd{i}','claw',[(-1+12.6*c,-139,9.8*s),(-1+14.4*c,-145,11.8*s),(-1+12.4*c,-152,10.4*s),(-1+8.6*c,-157.4,7.4*s)],2.1,5,2)
 fitbox()
def wakazashi():
 B=P.B;zones('bl',B,KZ);flames_(B,84,215,3.9,15.5,w=3.9,r=1.3);a,b=11.,7.2;S_=oval(a,b,-.4)
 tube('core','core',[(-88,a,b,-.4,0),(29,a,b,-.4,0)],20,k=1);A=[[t+c for c in(90,270) for t in(-42,-14,14,42)],[t+c for c in(90,270) for t in(-28,0,28)]];hid=lambda q:((q[0]+.4)/8.2)**2+((q[1]+29)/23.5)**2<1 or any(((q[0]+.4)/6.8)**2+((q[1]-g)/8.6)**2<1 for g in(14,))
 scales(S_,28,-87,A,5.6,14,9.8,1.1,-1,skip=hid)
 for s in(1,-1):
  eye_(S_,0,-29,6.6,22,s,1.25,.3,n=7,name=f'mt{s}',a0=a);t=np.linspace(0,2*pi,13);L=[(4.7*np.sin(x)*(1-.12*np.cos(x)**2),18.6*np.cos(x)) for x in t[::-1]];rings(f'big{s}','stone',[[(-.4+x*r,-29+y*(1-(1-r)*.45),s*z) for x,y in L[::s]] for r,z in((1.,6.),(.98,8.),(.62,9.6),(.12,9.9))])
  for g,u in((14,1),):mask(lambda x,y,w,g=g,u=u,s=s:(-.4+x,g+u*y,s*(6.6+w)),f'f{s}{u}',.40,horns=0,mouth=0,small=1)
 for j,t in enumerate((0,180)):laces(S_,-86,28,t,30,9.5,1.05,tag=f'l{j}_')
 beaded('ts','fit',28,34,36.2,21.,40,lob=.018,m=8);studs_('st','silver',36.4,21.2,31,1.8,18,sides=5)
 for u,y in((1,33.2),(-1,28.8)):curls('cu'+'ab'[u<0],'silver',36,21,y,u,6,1.9)
 tube('hab','fit',[(33.5,16,8.2,0,0),(37,16.4,8.4,0,0),(38,15,7,0,0),(47,14.8,6.6,0,0),(48,15.6,7.4,0,0),(50.5,15.6,7,0,0),(56,14.6,4.6,0,0)],18,pw=3.2,k=1)
 for s in(1,-1):
  cut_(f'tg{s}','silver',[(-8,55),(-6,64),(-3.4,66),(0,71),(3.4,66),(6,64),(8,55),(6.4,46),(0,41.5),(-6.4,46)],3.2,1.5,s*6.4);gem(f'hg{s}',0,60.4,7.4,2.,3.,2.,s,n=10)
 prongs('fa',[(12,41,0),(19,40,0),(27,42.6,0),(33,48,0)],4.2,sides=8,n=3,rib=.15);prongs('fb',[(12,46,0),(17,48.4,0),(23,48.6,0),(28,53,0)],2.7,sides=7,n=3,rib=.14,ribs=4)
 tube('pc','fit',[(-104,9,7,0,0),(-100,11.6,8.6,0,0),(-97,12.6,9.4,0,0),(-93,12.6,9.4,0,0),(-91.5,11.4,8.2,0,0),(-87,12.4,9,0,0),(-85,11.8,8,0,0)],18,k=1)
 prongs('pa',[(10,-92,0),(18,-92.6,0),(26,-96,0),(32,-104,0)],3.8,sides=8,n=3,rib=.15);prongs('pb',[(9,-97,0),(15,-99.6,0),(20,-103,0),(22.5,-109,0)],2.4,sides=6,n=2)
 dragon(lambda s,v,w:(1.6-v+.10*s,-101-s,w),.60,jaw=1.1,mane=2,w=1.05);fitbox()
def daikatana():
 B=P.B;c=2.1;zones('bl',B,KZ,c);flames_(B,112,290,4.8,23,cz=c);a,b=13.,7.3;S_=oval(a,b,-.8,1.8)
 tube('core','core',[(-296,a,b,-.8,1.8),(39,a,b,-.8,1.8)],20,k=1);gems=[16,-31,-78,-125,-172,-219,-266];A=[[t+d for d in(90,270) for t in(-37,0,37)],[t+d for d in(90,270) for t in(-19,19)]]
 scales(S_,38,-295,A,11.2,18.5,19.6,1.25,-1,skip=lambda q:any(((q[0]+.8)/6.9)**2+((q[1]-g)/9.)**2<1 for g in gems))
 for i,g in enumerate(gems):
  for s in(1,-1):
   eye_(S_,0,g,5.4,8.6,s,1.05,.35,n=4,name=f'mt{i}{s}',a0=a);k=len(V);gem(f'gm{i}{s}',-.8,g,b-.5,4.1,4.7,3.,s,n=8)
   for j in range(k,len(V)):V[j]=(V[j][0],V[j][1],V[j][2]+1.8)
 for j,t in enumerate((0,180)):laces(S_,-294,38,t,30,26.,1.15,tag=f'l{j}_',m=3)
 beaded("ts","fit",38,45,39.4,14.6,28,cz=1.6);studs_('st','silver',39.6,14.8,41.5,1.9,12,sides=5,cz=1.6)
 for u,y in((1,44.),):curls('cu'+'ab'[u<0],'silver',39,14.6,y,u,5,1.9,cz=1.6)
 tube('hab','fit',[(44,19,8.6,0,c),(47,19.4,9,0,c),(48,18.4,8,0,c),(72,18.,7.6,0,c),(73.5,19,8.6,0,c),(77,19,8.4,0,c),(78.5,18,7.4,0,c),(94,17.8,6.8,0,c),(95.5,18.6,7.4,0,c),(98,18.4,7,0,c),(101,17.4,5.8,0,c)],16,pw=3.4,k=1)
 for s in(1,-1):
  t=np.linspace(0,2*pi,13);L=[(6.8*np.sin(x)*(1-.35*np.cos(x)),9.8*np.cos(x)) for x in t[::-1]];rings(f'big{s}','stone',[[(x*r,58.5+y*r,c+s*z) for x,y in L[::s]] for r,z in((1.,6.4),(.96,9.),(.6,10.6),(.12,11.))]);ridge(f'bm{s}','silver',[(x*1.2,58.5+y*1.16,c+s*7.8) for x,y in L[:-1][::s]],(0,0,s),1.3,1.,True)
  mask(lambda x,y,w,s=s:(x,86+y,c+s*(7.2+w)),f'h{s}',.62,horns=0,mouth=0,small=1);cut_(f'tg{s}','silver',[(-6,98),(-2.8,103),(0,124),(2.8,103),(6,98),(0,93)],3.,1.4,c+s*6.)
 prongs('fa',[(16,47,1.4),(23,51.5,1.4),(29,59,1.4),(33.5,75,1.4)],4.4,sides=7,n=2,rib=.15);prongs('fb',[(15,75,1.4),(21,78,1.4),(26,84.5,1.4),(30,96,1.4)],3.6,sides=6,n=2,rib=.14,ribs=4)
 tube('pc','fit',[(-346,3,3,-3,1),(-343,8,6.5,-3,1),(-336,12,9,-3,1.4),(-326,13.4,9.6,-2.6,1.5),(-314,12.6,9.2,-2,1.6),(-308,13,9.6,-1.6,1.6),(-306.5,14.4,10.4,-1.4,1.6),(-300,14.4,10.4,-1.2,1.6),(-298.5,13.4,9.2,-1,1.8),(-294,13.6,8.8,-.8,1.8)],14,k=1)
 for s in(1,-1):mask(lambda x,y,w,s=s:(-2.6+x,-326-y,1.5+s*(8.4-.012*(y+3)**2+w)),f'p{s}',.62,horns=0,mouth=1,small=1)
 for g in(-1,1):hook(f'pa{g}','claw',[(g*12-1.6,-303,1.6),(g*21-1.6,-303,1.6),(g*30-2,-307,1.6),(g*39-3,-314,1.6)],4.2,7,2,rib=.15);hook(f'pb{g}','claw',[(g*11-2,-310,1.6),(g*17-2,-313.5,1.6),(g*21-2,-319,1.6),(g*22-2,-326,1.6)],2.8,6,2)
 fitbox()
def tanto():
 B=P.B;zones('bl',B,KZ)
 a,b=13.4,7.6;S_=oval(a,b,.7);gripset(S_,a,-126,26,[0,-40,-80,-114],.7,b,big=(5.2,8.2),step=6.,st=(4.,4.6))
 for s in(1,-1):
  for i,(x,y,l,r,g) in enumerate(((-4,120,64,2.8,1),(1.5,112,92,3.2,-1),(6,118,56,2.6,1),(-8.5,124,44,2.,-1),(9.5,122,34,1.8,1))):ridge(f'fl{i}{s}','vein',curve([(x,y,s*4.6),(x+g*2.4,y+l*.25,s*4.9),(x-g*1.8,y+l*.5,s*4.7),(x+g*1.6,y+l*.76,s*4.4),(x-g*.4,y+l,s*4.)],2),(0,0,s),r*np.linspace(1,.03,9)**.6,.4)
 tube('col','fit',[(24,14.6,8.6,.4,0),(27,15.6,9.4,.4,0),(31,15.6,9.4,.4,0),(32.5,14,8.4,.4,0),(39,14.6,9.,.2,0),(44,14.6,9,0,0),(45.5,13.4,8,0,0),(52,14,8.4,-1,0)],18,k=1)
 prongs('fa',[(12,34,0),(22,33,0),(34,34.6,0),(47,42,0)],4.6,sides=8,n=3,rib=.15);prongs('fb',[(12,40,0),(19,42.6,0),(27,42.8,0),(35,48,0)],3.,sides=7,n=3,rib=.14,ribs=4);prongs('fc',[(12,29,0),(19,26.4,0),(25,27,0),(30,31,0)],2.2,sides=6,n=2)
 tube('nk','fit',[(48,13.6,8.2,-1,0),(58,15.8,9.2,-1,0),(72,17,9.6,-1,0),(86,15,8.8,-2,0),(96,11,7.6,-3,0)],16,k=2);N_=oval(16.6,9.3,-1);scales(N_,50,84,[[t+d for d in(90,270) for t in(-50,-17,17,50)],[t+d for d in(90,270) for t in(-33,0,33)]],8.2,15,14.5,1.3,1,tag='nc')
 q=lambda s,v,w:(-7-v*.62-.10*s,71+s,w);dragon(q,.98,jaw=0.,low=0,mane=2,tongue=0,w=.66)
 hook('jaw','fit',[(6,76,0),(13,88,0),(18.4,101,0),(20.8,111,0),(21.6,118.6,0)],8.6,9,2,p=.45,flat=.9)
 for g in(-1,1):
  hook(f'jl{g}','silver',[(8,78,g*7.4),(13.6,90,g*7.),(18,102,g*5.),(20,113,g*2.8)],1.9,5,2,p=.4);hook(f'jc{g}','claw',[(12,72,g*7),(20,74,g*7),(25,81,g*5),(26,90,g*3)],2.6,6,2)
  for i,(y,l) in enumerate(((114,7),(107,5),(100,4.6),(93,4))):x=20.4-(114-y)*.22;hook(f'jt{g}{i}','tooth',[(x-3,y,g*(2.6+(114-y)*.12)),(x-3-l*.5,y+.6,g*(3.2+(114-y)*.12)),(x-3-l,y+1.8,g*(3.+(114-y)*.12))],1.25,4,1)
 hook('spi','claw',[(-14,60,0),(-20,68,0),(-22,80,0),(-20,92,0)],3.4,7,2)
 tube('pc','fit',[(-154,.6,.6,.6,0),(-150,3,2.6,.6,0),(-142,7.6,5.8,.6,0),(-134,11.6,8,.7,0),(-131,12.4,8.6,.7,0),(-130,14.4,9.6,.7,0),(-125,14.6,9.8,.7,0),(-123.5,13.4,8.4,.7,0)],18,k=1);[hook(f'pq{n}','silver',[(.6+13.2*cos(t),-131,8.8*sin(t)),(.6+10.6*cos(t+.25),-138,7.6*sin(t+.25)),(.6+6.6*cos(t+.5),-146,5*sin(t+.5)),(.6+1.6*cos(t+.7),-152.4,1.4*sin(t+.7))],2.3,5,2) for n,t in enumerate(np.arange(8)*pi/4+.2)]
 for s in(1,-1):mask(lambda x,y,w,s=s:(x-.2,38+y,s*(8.6+w)),f'h{s}',.40,horns=0,mouth=0,small=1)
 for g in(-1,1):hook(f'pa{g}','claw',[(g*11+.6,-127,0),(g*20+.6,-125,0),(g*28,-129,0),(g*34,-141,0)],4.4,8,3,rib=.15);hook(f'pb{g}','claw',[(g*10+.6,-131,0),(g*16+.6,-133,0),(g*20,-138,0),(g*20.6,-146,0)],2.6,6,2)
 fitbox()
def shortsword():
 daeblade(P.B,112,238,606);S_=oval(14.4,11.8);bindgrip(S_,-119,37,14.,17.);demonpom(-118)
 tube('gc','fit',[(36,18,12,0,0),(37.5,20.4,13.6,0,0),(39.4,20.4,13.6,0,0),(39.4,19.4,12.8,0,0),(43.4,19.4,12.8,0,0),(43.4,20.4,13.6,0,0),(45.4,20.4,13.6,0,0),(47,18.6,12,0,0),(60,19,11.4,0,0),(78,20.4,11.4,0,0),(92,19.6,10.4,0,0),(101,15,8.4,0,0),(107,8,6.4,0,0)],18,pw=2.8,k=1);tube('ge','glow',[(39.6,20,13.3,0,0),(43.2,20,13.3,0,0)],18,pw=2.8,k=1)
 for s in(1,-1):
  mask(lambda u,v,w,s=s:(u,84+v,s*(11.4*(1-min(.97,abs(u)/20.6)**2.8)**.357-.5+w)),f'm{s}',1.16,horns=0,mk='glow',small=2);hook(f'cr{s}','silver',[(0,93,s*10.4),(0,104,s*9.6),(0,114,s*7.8),(0,123,s*5.6)],4.2,7,2,p=.6)
  for g in(-1,1):hook(f'eb{g}{s}','claw',[(g*8,96,s*9),(g*13,105,s*8.4),(g*17,112,s*7),(g*19,121,s*5.4)],3.2,5,1)
 prongs('ea',[(15,90,0),(26,96,0),(36,107,0),(44,123,0)],8.,sides=9,n=3,rib=.13,ribs=6,flat=1.,p=.6,end=.66)
 wing('wa',[(12,46),(30,45.4),(45,45),(56,47),(80,53),(95,59),(107,66),(114,72),(125.3,83),(108,78),(95,76.5),(80,77),(69,78),(56,81),(45,85),(39,88),(28,96),(14,96)],[(29,71,8),(43,66,11.5),(58,64,10),(74,65,6.6),(90,69,2.4)],11.,lambda x,y:1-.72*sat((abs(x)-24)/100))
 fitbox()
def claymore():
 daeblade(P.B,150,300,1262,(32.,40.));S_=oval(14.4,11.8);bindgrip(S_,-253,76,26.,33.,30.,r=1.6);demonpom(-252,1.18)
 tube('gc','fit',[(74,14,11,0,0),(76,17.4,13.2,0,0),(80,17.4,13.2,0,0),(81.5,15.4,11.6,0,0),(90,17,11.8,0,0),(100,24,12.4,0,0),(112,28,12.6,0,0),(122,26,11.6,0,0),(131,18,9.6,0,0),(140,9,7.4,0,0)],18,pw=2.4,k=1)
 for s in(1,-1):
  t=np.linspace(0,2*pi,13);L=np.array([(11.5*np.sin(x)*(1-.25*np.cos(x)),14.5*np.cos(x)) for x in t[::-1]]);rings(f'big{s}','gem',[[(x*r,110+y*r,s*z) for x,y in L[::s]] for r,z in((1.,10.4),(.95,13.),(.6,14.9),(.12,15.3))]);ridge(f'bm{s}','silver',[(x*1.16,110+y*1.12,s*12.2) for x,y in L[:-1][::s]],(0,0,s),1.7,1.1,True);hook(f'cr{s}','silver',[(0,124,s*11),(0,136,s*9.2),(0,150,s*7),(0,166,s*4.8)],3.6,6,1,p=.6)
  for g in(-1,1):
   hook(f'cc{g}{s}','claw',[(g*8,126,s*10),(g*16,132,s*9),(g*21,142,s*7),(g*21,156,s*5)],3.,5,1)
 for g in(-1,1):
  rod(f'ar{g}','silver',curve([(g*14,108,0),(g*32,109,0),(g*48,108,0),(g*63,110,0),(g*76,116,0)],2),[11.5,11,10,9.6,9,9.6,10.6,9,6],8,.86)
  hook(f'pr{g}','claw',[(g*47,104,0),(g*57,94,0),(g*63,78,0),(g*58,56,0),(g*45,30,0)],7.4,8,3,rib=.13,ribs=4,p=.6,end=.6);hook(f'ps{g}','claw',[(g*33,102,0),(g*39,92,0),(g*41,80,0),(g*37,66,0)],4.4,6,1);hook(f'pt{g}','claw',[(g*52,115,0),(g*56,126,0),(g*56,136,0),(g*50,147,0)],4.6,6,1)
 th=lambda x,y:1-.62*sat((y-118)/135)
 wing('wa',[(63,122),(66,104),(66,92),(75,98),(91,90),(104,107),(116,125),(125,148),(131,170),(135,190),(136.3,209),(134,232),(130,254),(126,230),(119,208),(110,192),(101,180),(83,159),(54,144),(60,135)],[(76,112,5),(90,122,9),(104,141,11.5),(114,163,10),(122,188,6),(128,212,1.8)],11.5,th)
 wing('wb',[(13,168),(22,167),(42,176),(54,185),(64,195),(73,205),(80,216),(86,230),(88.5,246),(80,235),(73,229),(64,222),(54,216),(40,209),(28,206),(13,204)],[(24,187,8),(42,194,8.5),(60,207,5.4),(76,226,1.4)],10.,lambda x,y:1-.6*sat((abs(x)-14)/74),b=4.,trac=.9)
 fitbox()
def longsword():
 R=P.B;t=R[0][2];blade2('bl',R,[('vein',[(0,.42),(([200,846,872],[.15,.15,0]),.42)]),('silver',[(([200,846,872],[.15,.15,0]),.42),(([200,846,872],[.20,.20,.03]),.98),(([200,846,872],[.28,.28,.06]),1.02),(([200,846,872],[.34,.34,.10]),.84)]),('back',[(([200,846,872],[.34,.34,.10]),.84),(.70,.58)]),('blade',[(.70,.58),(1.,0)])])
 blade2('sl',[(y,np.interp(y,[q[0] for q in R],[q[1] for q in R])*.15-.2,1.) for y in(420,560,700,840)],[('back',[(0,.42*t+.2),(1.,.42*t+.15)])])
 runes_('ru',446,842,6.6,17,lambda x,y:.42*t-.1,28.,1.25,kind='vein',up=1.3)
 k0=len(V);cut_('to','fit',mirror_([(17,276),(14.4,300),(13,350),(12.6,405),(11.4,424),(7,434),(0,439)]),13.6,3.);[ridge(f'tr{s}','silver',curve([(-9.4,290,s*6.7),(-8.4,345,s*6.7),(-8.2,402,s*6.7),(-5,424,s*6.7),(0,430,s*6.7),(5,424,s*6.7),(8.2,402,s*6.7),(8.4,345,s*6.7),(9.4,290,s*6.7)],1)[::s],(0,0,s),1.2,1.1) for s in(1,-1)]
 for i,y in enumerate((312,342,372,402)):
  for s in(1,-1):gem(f'ts{i}{s}',0,y,6.5,3.1-.2*i,3.1-.2*i,2.2,s,'silver',5)
 S_=oval(14.4,11.8);bindgrip(S_,-134,50,22.,28.,r=1.5);tube('gn','core',[(48,14.6,12,0,0),(54,10,7.6,0,0),(98,11,8,0,0)],14,k=1)
 # the two collars, the jaws between them, the wings
 tube('ca','fit',[(97,26,13.4,0,0),(99,37,15.6,0,0),(103,45,16.8,0,0),(107,48.5,17.4,0,0),(107,46.5,16,0,0),(118,49.5,16,0,0),(118,51.5,17.4,0,0),(123,50.5,16.8,0,0),(127,44,15,0,0),(128,36,12,0,0)],20,pw=2.5,k=1)
 tube('mi','core',[(126,37,12,0,0),(150,35,10.5,0,0),(182,38,12,0,0)],18,pw=2.4,k=1)
 tube('cb','fit',[(177,36,12,0,0),(179,45,14.6,0,0),(183,50.5,16.4,0,0),(187,52.4,17,0,0),(187,50,15.6,0,0),(199,49,15.4,0,0),(199,51,16.6,0,0),(204,48.5,16,0,0),(210,40,14.6,0,0),(217,30,13.6,0,0),(222,23,13,0,0)],20,pw=2.5,k=1)
 S2=oval(46,14.6,0,0,2.5)
 for i in range(20):
  a=360*(i+.5)/20
  if abs(cos(radians(a)))<.955:
   u=i%2;hook(f'ja{i}','tooth',[S2(a,127.,-.5),S2(a,138.,.8),S2(a,150.+u,-.4),S2(a,160.+2*u,-3)],3.2,4,1);hook(f'jb{i}','tooth',[S2(a+9.,180.,-.5),S2(a+9.,170.,.8),S2(a+9.,159.-u,-.4),S2(a+9.,149.-2*u,-3)],3.2,4,1)
 for g in(-1,1):
  hook(f'wa{g}','claw',[(g*34,130,0),(g*56,131,0),(g*76,140,0),(g*88,156,0),(g*90.5,180,0)],9.4,8,3,rib=.12,ribs=6,p=.6,flat=.95);hook(f'wb{g}','claw',[(g*34,146,0),(g*54,147,0),(g*69,154,0),(g*78,170,0)],7.4,8,2,rib=.12,ribs=5,p=.6);hook(f'wc{g}','claw',[(g*34,161,0),(g*50,161,0),(g*61,166,0),(g*67,176,0)],6.,7,2,p=.6)
  cut_(f'we{g}','back',np.array([(34,130),(60,132),(78,142),(86,156),(74,161),(62,168),(34,170)])[::1]*np.array([g,1.]) if g>0 else (np.array([(34,130),(60,132),(78,142),(86,156),(74,161),(62,168),(34,170)])*np.array([-1.,1.]))[::-1],6.,2.)
  for s in(1,-1):
   for j,y in enumerate((112.5,193)):x=g*27;z=16*(1-(27/49.)**2.5)**.4-.6;gem(f'ri{g}{s}{j}',x,y,z,5.,4.6,3.4,s,'silver',7);gem(f'rj{g}{s}{j}',x,y,z+2.6,2.4,2.2,1.6,s,'back',5)
   for j,(y,q) in enumerate(((112.5,8),(193,8))):z=16*(1-(q/49.6)**2.5)**.4-.4;gem(f'rk{g}{s}{j}',g*q,y,z,2.,2.,1.6,s,'silver',5)
 # tongue over the root of the blade, its eye, the two horns on one side
 tube('do','fit',[(218,24,13.4,0,0),(224,22,13.4,0,0),(240,20.6,12.4,0,0),(258,19.8,11.4,0,0),(270,17.6,10.2,0,0),(279,12,8.4,0,0),(285,4,5.6,0,0)],20,pw=2.6,k=2);D_=oval(21.6,13.2,0,0,2.6)
 for s in(1,-1):
  eye_(D_,0,230,9.,9.4,s,1.5,.2,n=6,name=f'mt{s}',kind='silver',a0=21.6);gem(f'gm{s}',0,230,12.8,6.4,6.4,4.,s);hook(f'sp{s}','silver',[(0,241,s*12.4),(0,252,s*12.6),(0,264,s*11.4),(0,276,s*9.2),(0,286,s*6.6)],3.6,7,2,p=.45)
  for g in(-1,1):hook(f'sq{g}{s}','silver',[(g*7,240,s*11.8),(g*12.4,250,s*10.8),(g*12.6,262,s*9.8),(g*6,274,s*9.)],2.3,5,1,p=.4)
 hook('ha','claw',[(-14,246,0),(-32,246,0),(-56,238.5,0),(-84,241,0)],7.8,8,3,rib=.13,ribs=6,p=.6,flat=.95);hook('hb','claw',[(-13,263,0),(-32,262.5,0),(-54,261,0),(-81.5,268.6,0)],7.2,8,3,rib=.13,ribs=6,p=.6,flat=.95)
 # a dragon's head that bites the grip: skull and snout on one side of it, the lower jaw on the other
 def q(s,v,w):
  x=-5.6-v*1.06+.02*s;y=102-s*1.08;o=11.8*max(0,1-(x/14.4)**2)**.5+1.6
  if y<70 and abs(w)>2.6 and x>-13:w=np.sign(w)*max(abs(w),o)
  return x,y,w if abs(w)<15 else np.sign(w)*(15+.25*(abs(w)-15))
 dragon(q,1.08,tag='dr',jaw=0.,low=0,mane=0,tongue=0,w=1.35)
 tube('drck','fit',[(64,2,6,11,0),(67,7,11.8,9,0),(76,12.4,13.8,6.4,0),(90,14,14,4,0),(102,12,12.6,1,0)],16,k=1);hook('drjw','fit',[(9,88,0),(15.4,77,0),(18.6,63,0),(18,50,0),(15,40.6,0)],9.4,9,3,p=.36,flat=1.05)
 K_=oval(15.4,14.2,4.6);[scale_(f'drs{i}{"ab"[e<0]}','scale',K_,e*(90-t),y,17,13,1.7,-1,k=1) for e in(1,-1) for i,(t,y) in enumerate(((-16,101),(14,101),(44,101),(74,101),(0,92),(30,92),(60,92),(14,83),(44,83),(74,83)))]
 for g in(-1,1):
  hook(f'drjl{g}','silver',[(9,79,g*12.6),(14.4,67,g*10.4),(16,55,g*8.4),(14.6,44,g*5.4)],2.3,5,2,p=.4)
  for i,(y,l) in enumerate(((46,8),(53,6.4),(60,5.4),(67,4.6))):hook(f'drjt{g}{i}','tooth',[(13.6,y,g*(7.6+.2*(y-46))),(12-l*.45,y+.8,g*(9.8+.12*(y-46))),(12-l,y+2.4,g*12.6)],1.8,4,1)
 tube('pc','fit',[(-131.6,14,12,0,0),(-133,18,14.6,0,0),(-138,18.4,15,0,0),(-140,16.4,13.4,0,0),(-143,18,13.8,0,0)][::-1],18,k=1);tube('po','orb',[(-176.4,1,.8,0,0),(-175,8,6,0,0),(-170,15.6,11.6,0,0),(-162,20.6,15,0,0),(-153,21.8,16,0,0),(-145,19.4,14.6,0,0),(-140,15,12,0,0)],18,k=1)
 for i in range(8):c,q=cos(pi*(i+.5)/4),sin(pi*(i+.5)/4);hook(f'pq{i}','claw',[(17.4*c,-138,14.2*q),(22.6*c,-146,17.4*q),(22.8*c,-156,17.4*q),(16.6*c,-168,13*q)],3.6,6,1,p=.55)
 fitbox()
def daggerdaedric():
 c=10.;slab2('bl',P.L,P.R,P.T,[('blade',[(0,0),(.13,.50)]),('back',[(.13,.50),(.15,.62),(.46,.96)]),('silver',[(.46,.96),(.50,1.10),(.54,.96)]),('back',[(.54,.96),(.85,.62),(.87,.50)]),('blade',[(.87,.50),(1,0)])],c)
 cut_('ba','steel',[(-14,86),(-1,92),(8,96),(14,150),(9,176),(4,178),(0,152),(-7,118)],8.,4.5,c,edge=.08);cut_('bb','steel',[(58,94),(57,112),(56.5,130),(57,170),(47,176),(36,150),(33,118),(40,111)],8.,4.5,c,edge=.08);cut_('bc','steel',[(-6,169),(4,176),(14,182),(24,206),(16,216),(10,214),(3,198)],7.,4.,c,edge=.08)
 wing('pa',[(-1,40),(33,40),(30.6,66),(30.6,96),(37,122),(40,150),(38,178),(33,200),(28,216),(23,200),(16,176),(9,150),(3,122),(0,96),(.4,66)],[(16,46,8),(11.5,76,8.6),(16,102,8.4),(22,128,8.2),(26,155,6),(28,180,3),(28.4,198,1.)],14.,lambda x,y:1-.25*sat((y-60)/150),2.6,cz=c,gs=(1,),kind='steel')
 for s in(1,-1):
  for i,(u,v) in enumerate((((12,196),(30,214)),((24,226),(36,222)),((30,240),(46,232)),((44,262),(55,250)),((58,280),(63,268)),((54,196),(42,214)),((60,226),(50,236)))):m=((u[0]+v[0])/2+1.5,(u[1]+v[1])/2-3);ridge(f'cr{i}{s}','silver',[(*u,c+s*3.6),(*m,c+s*4.3),(*v,c+s*4.6)],(0,0,s),[.4,.9,.3],1.)
 H=[(47,13,8.5,11,c),(40,14.5,9.6,9.5,c),(30,17,10.6,4,c),(16,17.4,10.4,1.8,c),(0,16.2,10,1.2,c),(-20,17.4,9.8,1.8,c),(-45,18.8,9.8,4.2,c),(-70,19.6,9.6,8,c),(-88,20.4,9.2,11.6,c),(-100,19,8,12.8,c),(-108,12,5.6,12.4,c),(-113,4,2.4,12.6,c)];tube('bo','fit',H[::-1],18,pw=2.3,k=1);z=skin_(H,2.3)
 for i,(x,y,a,b,h) in enumerate(((13.6,-82,8.6,13.,5.),(9.4,-55,6.4,10,4.),(6.,-34,4.8,7.6,3.4),(6.6,-15,3.4,5.6,2.6))):
  for s in(1,-1):setgem(f'gm{i}{s}',x,y,a,b,z(x,y)-.9,h,s,-16,1.5-.15*i,mk='silver',cz=c,n=16)
 for s in(1,-1):
  for i,y in enumerate((14,2,-10,-22,-34,-46,-58,-70,-82)):x0=np.interp(-y,[-14,20,46,82],[-14.4,-14.6,-13.6,-7.6]);lay(f'ri{i}{s}','fit',[(x0,y+4),(x0+5,y+2.4),(x0+9,y-3),(x0+10.4,y-10)],z,s,(2.2,.5),1.1,n=1,cz=c)
  lay(f'sa{s}','silver',[(22,38),(8,34),(-4,24),(-9,8),(-6,-8)],z,s,(2.6,.4),1.1,cz=c);lay(f'sb{s}','silver',[(16,20),(16,2),(14.6,-20),(19,-40),(20,-62)],z,s,(2.,.4),1.1,cz=c);lay(f'sd{s}','silver',[(24,-62),(27,-80),(24,-94),(14,-102),(2,-98)],z,s,(2.2,.4),1.1,cz=c)
  hook(f'pl{s}','claw',[(2,38,c+s*8),(-6,46,c+s*7),(-10,58,c+s*5),(-7,70,c+s*3)],3.4,6,2);hook(f'pm{s}','claw',[(24,40,c+s*8),(33,46,c+s*7),(37,56,c+s*5),(35,68,c+s*3)],3.4,6,2)
 K=lambda nm,r,*Q,**a:hook(nm,'claw',[(x,y,c) for x,y in Q],r,**a)
 rod('cb','fit',curve([(8,30,c),(26,33,c),(42,36,c),(54,34,c)],2),[10.4,10.2,9.8,9.4,9,8.4,7.4],9,.9)
 K('c1',9.,(40,36),(52,46),(51,62),(44,76),(38,88.5),sides=9,n=3,rib=.12,ribs=6,p=.6);K('c2',9.,(42,34),(58,28),(65,8),(65.6,-8),(60.6,-25),sides=9,n=3,rib=.12,ribs=6,p=.6);K('c3',8.4,(-4,14),(-17,24),(-19,44),(-14,62),(-6,77.5),sides=9,n=3,rib=.12,ribs=6,p=.6)
 K('d1',4.6,(14,-3),(24,-6),(33.6,-10.6),sides=6);K('d2',4.4,(14,-32),(22,-28),(29.4,-15.6),sides=6);K('d3',5.,(22,-88),(32,-93),(39.6,-97),sides=6);K('d4',4.8,(10,-100),(14,-112),(15,-124.4),sides=6);K('d5',4.2,(22,-98),(26,-104),(25.6,-111),sides=6);K('d6',4.2,(0,-88),(-8,-93),(-14.4,-99),sides=6);K('d7',4.4,(5,-100),(-2,-106),(-8,-110),sides=6);K('d8',3.8,(18,-44),(25,-46),(29,-53),sides=6)
 fitbox()
def daggerdragon():
 R=P.B;blade2('bl',R,[('silver',[(0,1.10),(.10,.96)]),('blade',[(.10,.96),(.13,.82),(.60,.66)]),('blade',[(.60,.66),(1.,0)])])
 for s in(1,-1):
  for e in(1,-1):ridge(f'kn{s}{e}','silver',[(e*(4.6*np.cos(u*3*pi))*(1-.55*u),92+70*u,s*(5.6-1.*u)) for u in np.linspace(0,1,13)],(0,0,s),np.linspace(1.1,.4,13),1.)
 H=[(56,12,7,0,0),(44,15,8,0,0),(28,16,8.4,0,0),(8,17,8.6,0,0),(-12,17.6,8.6,0,0),(-28,16.4,8.4,0,0),(-42,12.6,7.8,0,0),(-51,10.6,7.4,0,0),(-58,14.6,8.2,0,0),(-66,19,9,0,0),(-74,21.6,9.4,0,0),(-77.4,22.4,9.4,0,0),(-77.4,16,8,0,0)];tube('bo','fit',H[::-1],20,pw=2.4,k=1);z=skin_(H,2.4)
 body('orb','orb',[(0,-14.5),(8,-12),(14.5,0),(8,12),(0,14.5)],n=18,k=3,fr=Fr((0,-86,0),(1,0,0),(0,0,-1)));k0=0
 for s in(1,-1):
  setgem(f'gm{s}',0,-18,4.6,6.6,7.9,2.8,s,0,1.5,n=12)
  for e in(1,-1):
   lay(f'al{e}{s}','silver',[(0,-1),(e*7.6,-10),(e*7.6,-26),(0,-36)],z,s,(1.7,1.),1.2,lift=.2);lay(f'le{e}{s}','silver',[(e*3,30),(e*11.6,14),(e*13.4,-10),(e*11,-32),(e*3,-49)],z,s,(1.5,1.),1.2)
   for i,(Q,r) in enumerate((([(1.4,24),(3,44),(8,60)],1.8),([(3,22),(8,38),(19,49)],2.),([(5,18),(13,30),(28,40),(42,44)],2.1),([(7,12),(15,22),(28,31),(44,36)],1.9))):lay(f'fa{i}{e}{s}','silver',[(e*x,y) for x,y in Q],lambda x,y:7.6-.012*abs(x),s,(r,.5),1.2,n=2)
   lay(f'cu{e}{s}','silver',[(e*2,-54),(e*11,-60),(e*16.6,-68),(e*11,-73),(e*6.6,-68),(e*10,-65)],z,s,(1.9,.6),1.2,n=2);lay(f'cv{e}{s}','silver',[(e*-8,-47),(e*0,-53),(e*9,-59)],z,s,(1.9,.8),1.2,lift=.6)
  for i,y in enumerate((24,18.4,13,8,3.2)):ridge(f'rb{i}{s}','fit',[(-5.4+.2*i,y-1.6,s*(z(5,y)+.2)),(0,y+.8,s*(z(0,y)+.9)),(5.4-.2*i,y-1.6,s*(z(5,y)+.2))],(0,0,s),1.9,1.1)
  for i,y in enumerate((-39,-43.4,-47.6)):ridge(f'rc{i}{s}','fit',[(-3.4+.5*i,y+1,s*(z(3,y)+.2)),(0,y-.6,s*(z(0,y)+.8)),(3.4-.5*i,y+1,s*(z(3,y)+.2))],(0,0,s),1.6,1.1)
  ridge(f'sk{s}','silver',[(x,-75.6,s*(z(x,-75)+.1)) for x in np.linspace(-20,20,9)],(0,0,s),1.5,1.2)
  hook(f'lf{s}','silver',[(0,26,s*7.4),(0,46,s*7.6),(0,66,s*6.4),(0,87.6,s*3.6)],3.2,7,3,p=.55)
 cut_('le','fit',[(0,88),(5.6,71),(10,64),(16,59),(12,40),(0,30),(-12,40),(-16,59),(-10,64),(-5.6,71)][::-1],13,5.)
 for g in(-1,1):
  for i,y in enumerate(np.arange(22,-50,-6.)):a=float(np.interp(-y,[-28,-8,12,28,42,51],[16,17,17.6,16.4,12.6,10.6]));hook(f'te{g}{i}','tooth',[(g*(a-1.5),y,0),(g*(a+1.4),y-.6,0),(g*(a+3.2),y-2.4,0)],1.7,4,1)
  rod(f'ar{g}','fit',curve([(g*8,44,0),(g*26,42.6,0),(g*44,41,0),(g*60,41,0)],3),[8.6,8.9,8.4,8.8,8.3,8.7,8.2,8.6,8.4,8.8],10,.92)
  for i,x in enumerate((20,26,32,38,44,50)):hook(f'fr{g}{i}','claw',[(g*x,36.5,0),(g*(x+1.4),32-.1*i,0),(g*(x+5),29.6+.7*i,0)],2.,4,1)
  dragon(lambda s,v,w,g=g:(g*(61+v+.0072*s*s),37+s*.96,w),.80,tag=f'd{"ab"[g<0]}',jaw=1.15,mane=1,tongue=1,w=.78)
 squash(0,lambda x,y:.86);fitbox()
def shortswordebony():
 daeblade(P.B,88,214,556);ebgrip(-113,44,(22,-14,-50,-86));ebpom(-113);ebguard(58.5,(67,94),18.2)
 tube('nk','fit',[(72,20,11,0,0),(76,24.6,10.4,0,0),(80,25.4,9.6,0,0),(84,24.4,8.4,0,0),(85,22.4,6,0,0)],20,pw=3,k=1);fitbox()
def longswordebony():
 daeblade(P.B,190,296,856);ebgrip(-111,38,(17,-18,-53,-88));ebpom(-111);ebguard(52,(77.6,98),18.)
 z=sleeve_('sl',[(62,24),(82,20),(98,18),(110,18),(122,20),(134,24.6),(147,31),(175,31)],11.6,[(0,173.5),(.25,160),(.48,152.4),(.72,149.4),(1.,147.4)]);runes_('ru',77,157,9.6,14.5,z,20.,1.8,m=2,up=1.1,seq=(2,1,3,0),tilt=.0)
 for s in(1,-1):lay(f'sv{s}a','silver',[(12,72),(13,90),(11,106),(14.6,128),(20,143)],z,s,(.9,.4),.9);lay(f'sv{s}b','silver',[(-12,72),(-13,90),(-11,106),(-14.6,128),(-20,143)],z,s,(.9,.4),.9)
 fitbox()
def broadswordebony():
 daeblade(P.B,170,206,762)
 z=sleeve_('sl',[(80,43),(94,39),(106,36),(118,33.6),(134,32),(148,33),(163,37),(172,42),(179.6,46.4),(210,46.4)],12.4,[(0,208.4),(.16,197),(.38,189),(.62,183.6),(1.,179.6)]);runes_('ru',102,190,14,18.5,z,29.,2.3,m=2,up=1.1,seq=(1,4,0))
 for s in(1,-1):
  for g in(-1,1):lay(f'sv{g}{s}','silver',[(g*24,100),(g*23,122),(g*21,138),(g*25,158),(g*33,172)],z,s,(1.2,.4),.9)
 H=[(-93,14,7.4,0,0),(-88,16.4,8.2,0,0),(-60,17,8.6,0,0),(6,17,8.6,0,0),(32,15.4,8,0,0),(38,14,8,0,0)];tube('gc','fit',H,20,pw=2.7,k=1);zg=skin_(H,2.7)
 for s in(1,-1):
  for g in(-1,1):lay(f'gs{g}{s}','silver',[(g*10,34),(g*10.6,20),(g*9.4,-20),(g*10.6,-62),(g*10,-90)],zg,s,1.5,1.2,n=3);[lay(f'gv{g}{s}{i}','silver',[(g*10,y),(g*13.6,y-5),(g*15,y-13)],zg,s,(1.1,.4),1.,n=1) for i,y in enumerate((18,-6,-30,-54))]
  for i,y in enumerate(np.arange(20,-86,-15.)):e=1 if i%2 else -1;lay(f'gg{s}{i}','gold',[(e*4.8,y+7),(e*-1,y+9),(e*-5,y+4.6),(e*-.6,y+.6),(e*4.6,y-3),(e*1,y-6.6),(e*-4.6,y-5)],zg,s,(1.9,.7),1.1,n=2)
 tube('nk','fit',[(31,17,9.4,0,0),(33,21,11,0,0),(35.4,21.4,11.4,0,0),(37,19,10.4,0,0),(44,19,10.4,0,0),(46,21.4,11.6,0,0),(49,21,11.6,0,0),(52,18,11,0,0)],20,pw=2.4,k=1);ZN=skin_([(30,19.2,10.5),(50,19.2,10.5)],2.4)
 for s in(1,-1):lay(f'ns{s}','gold',volute(0,40.5,3.4,1.1,90,1,9),ZN,s,1.,1.1,n=1);[lay(f'nt{s}{g}','gold',[(g*6,42.6),(g*11,38.6),(g*16,41.6)],ZN,s,(1.1,.5),1.1,n=2) for g in(1,-1)]
 A=[(0,24,15.4,75,0),(12,25,15.4,76,0),(22,22.4,14.4,74,0),(34,18.4,12.4,71,0),(46,13.6,10.4,70,0),(56,12,9,72.6,0),(63,9.6,7.8,75.6,0),(68,6,5.6,78,0),(70.4,1.5,2,78,0)];A=[(-x,a,b,c,d) for x,a,b,c,d in A[:0:-1]]+A
 tube('gu','fit',A,20,'x',2.3,k=1);K=skin_([(x,a,b,c,d) for x,a,b,c,d in A],2.3);zz=lambda x,y:K(y,x)
 for s in(1,-1):
  setgem(f'ge{s}',0,79,5.,6.4,14.6,3.,s,0,1.6,'gold','silver')
  for g in(-1,1):
   L=lambda n,Q,r,h=1.25,m=2:lay(f'{n}{g}{s}','gold',[(g*x,y) for x,y in Q],zz,s,r,h,n=m)
   L('v1',volute(54,71.6,8.6,1.35,150,-1,12),(2.,.9),m=1);L('v2',volute(27,80,8.4,1.25,20,1,11),(2.,.9),m=1);L('v3',[(46.6,76),(40,82),(33,85.6),(22,91),(12,98)],(2.1,.8));L('v4',[(48,64),(38,59.6),(28,60),(19,66),(10,68.5)],(2.1,.7));L('v5',[(60,80.6),(65,81.6),(68,77)],(1.7,.6));L('v6',[(18.4,78),(14,86),(6,90.6)],(1.7,.6));L('v7',[(43,72),(38,69),(32,69.6)],(1.5,.4))
   for i,(a,b) in enumerate(((4.,3.),(10.,7.4),(16.4,12.))):L(f'fn{i}',[(b,69-1.2*i),(a,61),(a*1.04,54+1.2*i)],(1.9,1.1),m=1)
   hook(f'cr{g}{s}','silver',[(g*7,90,s*13.4),(g*12,97,s*13),(g*15.4,107,s*12)],3.,6,2)
 for i in range(1):
  Hp=[(-85,12.6,8.6,0,0),(-88,15,11,0,0),(-92,19,13.4,0,0),(-97,26,15.4,0,0),(-103,30.4,16.6,0,0),(-110,31,17,0,0),(-116,29,16,0,0),(-122,21.6,13.6,0,0),(-128,16,11,0,0),(-133,13,8.6,0,0),(-134.6,9,6,0,0)];tube('pc','fit',Hp[::-1],22,pw=2.3,k=1);zp=skin_(Hp,2.3)
 for s in(1,-1):
  for g in(-1,1):
   L=lambda n,Q,r,h=1.3,m=2:lay(f'{n}{g}{s}','gold',[(g*x,y) for x,y in Q],zp,s,r,h,n=m)
   L('p1',[(3,-89),(5,-100),(4,-113),(6.4,-125),(3.4,-133)],(2.7,1.3));L('p2',[(7,-90),(12,-100),(11.6,-112),(14,-121),(12,-130)],(2.8,1.1));L('p3',[(11,-91),(20,-98),(21,-108),(17.6,-115),(21,-120)],(2.7,1.));L('p4',volute(24.6,-106.6,5.6,1.1,100,-1,9),(2.,.9),m=1)
  lay(f'p0{s}','silver',[(0,-90),(0,-104),(0,-118),(0,-133)],zp,s,(1.9,.8),1.3)
 fitbox()
def serpent(name,kind,Q,r,step=10.,n=7,deep=.17,v=.55,lap=.9):
 "Scaled cord along a line of points: rings of overlapping scales, each drawn out to a point (v, as a part of the radius) on its outer side."
 C=curve(Q,8);d=np.append(0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1)));m=max(3,int(d[-1]/step));a=np.linspace(0,2*pi,n+1);at=lambda u:np.array([np.interp(u,d,C[:,i]) for i in range(3)]);x=unit(np.cross(unit(C[1]-C[0]),(0,0,1)));o=[];w=v*r*np.cos(2*a)
 for i in range(m):
  for f,k in((0.,1.-deep),(lap,1.+deep*.35)):
   u=(i+f)*d[-1]/m;p=at(u);e=unit(at(u+.5)-at(u-.5));x=unit(x-e*(x@e));y=np.cross(e,x);o.append(p+(r*k*np.cos(a))[:,None]*x+(r*k*np.sin(a))[:,None]*y+w[:,None]*e)
 rings(name,kind,o,grain='v')
def ringhorn(name,Q,R,n=10,end=.80,tip='silver',kind='gold'):
 "Horn with raised rings along its root and a plain bright point."
 C=curve(Q,6);t=np.linspace(0,1,len(C));at=lambda u:np.stack([np.interp(u,t,C[:,i]) for i in range(3)],-1);rr=lambda u:np.interp(u,np.linspace(0,1,len(R)),R);u=np.linspace(0,end,n+1);U=np.stack([u[:-1]+.002,u[:-1]+(u[1]-u[0])*.9],1).ravel();k=np.tile([.88,1.10],n);rod(name,kind,at(U),rr(U)*k,10,.95);v=np.array([end-.02,end+.05,end+.12,.97,1.]);rod(name+'t',tip,at(v),np.maximum(rr(v)*[.95,.95,.9,.8,.5],.12),8,.95)
def bow_(name,kind,L,t,f,b=5.):
 "Cast plate from an outline whose depth falls off along x: half depth t*f(x). Gives back its height z(x, y)."
 k=len(V);puff(name,kind,L,2*t,b);squash(k,lambda x,y:f(x));return lambda x,y:t*f(x)
def ebonyscimitar():
 lay_=lambda *a,**k:lay(*a,c=((-1,-.3),(0,1.),(1,-.3)),**k)
 S=curve([(13.1,355.3),(37.7,385.6),(52.8,414),(68.2,462.6),(77.2,504),(82.7,544),(84,576),(80.7,632.7),(75,670),(59,725),(47.6,754),(42.1,766)],1);G=curve([(37,346),(58,372),(72,405),(87,457),(95,501),(99,543),(99,577),(94,636),(87,675),(68,730),(52,758),(42.8,767)],1);T=4.6
 M=[(30,257),(33.6,271),(50,291),(66,306),(77,322),(86,336),(97,365),(106,399),(115,453),(119.5,500),(119.5,545),(117,580),(109,641),(99,682),(76,738),(56,764),(43,768)];G0=[(-25,208,27,236),(-24.6,240,28.4,250),(-24.2,270,23,266),(-23.8,300,21,288),(-23.5,329.4,23,312),(-5,342.4,28,331)]
 L=np.vstack([[g[:2] for g in G0],S[:,:2]]);R=np.vstack([[g[2:] for g in G0],G[:,:2]])
 slab2('sp',L,R,[T]*len(L),[('band',[(0,0),(0,.2),(.10,.86),(.17,.98)]),('back',[(.17,.98),(.215,.66),(.26,.98)]),('band',[(.26,.98),(.42,1.10),(.58,1.06)]),('back',[(.58,1.06),(.62,.72),(.66,1.06)]),('band',[(.66,1.06),(.94,.98),(1,0)])])
 A=np.vstack([[(28.4,250),(23,266),(21,288),(23,312),(28,331)],G[:,:2]]);A=curve(A,2)[:,:2];m=len(A);B=curve(M,2);B=np.stack([np.interp(np.linspace(0,1,m),np.linspace(0,1,len(B)),B[:,i]) for i in(0,1)],1)
 slab2('ch',A-[.6,0],B+[.8,0],[T]*m,[('back',[(0,.55),(1,.55)])])
 E_=[(35.8,200.6,36,200.4),(35.6,216,43.6,215),(35,234,53.6,233.5),(34,254,64.5,253.5),(33.2,270.7,74,272),(50,291,88.6,300.5),(66,306,99,324),(86,336,110,349.6),(97,365,118.4,374),(106,399,125.4,398.5),(111,426,130,424),(115,453,133.6,450),(118,476,136.6,475),(119.5,500,138.3,500.6),(120,523,137.6,524),(119.5,545,136,546),(117,580,132,582),(113.6,611,126.4,612),(109,641,119.6,641),(103,666,110.5,670),(99,682,107,682)];E2=[(134.3,622.6,134.5,622.4),(127,640,130.5,641),(118,657,127.4,658),(108.4,676.8,123.7,675.6),(99.4,686,118,696),(90,706,109,716),(76,738,88.3,749.5),(56,764,67,769),(42,767.4,44.6,786.6),(31.6,785,33,793.4),(23.2,798.8,23.3,798.7)]
 for n,e,k in(('ed',E_,1.),('tp',E2,1.12)):
  e=np.array(e,float);w=np.linalg.norm(e[:,2:]-e[:,:2],axis=1);slab2(n,e[:,:2],e[:,2:],3.5*k*np.minimum(1,.12+w/12),[('back',[(0,0),(0,.90),(.40,1.)]),('blade',[(.40,1.),(.45,.93),(.94,.12),(1,0)])])
 for s in(1,-1):
  lay_(f'rm{s}','vein',M[1:14],lambda x,y:2.6,s,1.25,1.5,n=1)
  C=(A+B)/2;W_=np.linalg.norm(A-B,axis=1);d=np.append(0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1)));k=np.append(0,np.cumsum(np.diff(d)/(1.36*np.maximum(6,(W_[1:]+W_[:-1])/2))));K0=np.interp(30,d,k);N=int(np.interp(d[-1]-58,d,k)-K0)
  def at(u,v):
   u=u+K0;c=np.array([np.interp(u,k,C[:,i]) for i in(0,1)]);e=np.array([np.interp(u+.05,k,C[:,i])-np.interp(u-.05,k,C[:,i]) for i in(0,1)]);e/=np.linalg.norm(e);return c+np.array([-e[1],e[0]])*v*np.interp(u,k,W_)/2
  z=lambda x,y:2.5
  w_=lambda u,f:np.maximum(.7,f*np.interp(np.asarray(u)+K0,k,W_))
  st=[at(u,.62*np.sin(pi*u)) for u in np.linspace(-.35,N+.4,(N+1)*4+1)];lay_(f'st{s}','vein',st,z,s,w_(np.linspace(-.35,N+.4,(N+1)*4+1),.078),1.05,n=1)
  for i in range(N):
   g=1 if i%2==0 else -1;u=np.linspace(0,1,12);r=.62*(1-.78*u);b=np.radians(200)-u*2*pi*1.08;Q=[at(i+.56+.5*q*np.cos(a),g*(-.20-q*np.sin(a)*1.0)) for q,a in zip(r,b)];lay_(f'vo{s}{i}','vein',Q,z,s,w_(i+.56,.072)*(1-.4*u),1.05,n=1);lay_(f'lf{s}{i}','vein',[at(i+.66,g*.56),at(i+.90,g*.86),at(i+1.16,g*.74),at(i+1.24,g*.30)],z,s,w_(i+1.,.085)*np.array([.5,1.1,.9,.15]),1.,n=1)
 # -- carved panel at the root
 slab2('ta',[(-29,112),(-28.6,135),(-27.4,165),(-26,190),(-25,208.6)],[(17,112),(18,135),(19.8,165),(22.6,200),(27,236.6)],[T]*5,[('band',[(0,0),(0,.3),(.07,1.02),(.13,1.02)]),('back',[(.13,1.02),(.15,.6),(.85,.6),(.87,1.02)]),('band',[(.87,1.02),(.93,1.02),(1,.3),(1,0)])])
 for s in(1,-1):
  z=lambda x,y:2.7;lay_(f'di{s}','vein',[(-24.4,208),(-8,211),(10,221),(26,236)],lambda x,y:4.4,s,2.1,1.1);lay_(f'dj{s}','silver',[(-24.4,204),(-8,206.6),(9,215),(24.6,229)],lambda x,y:3.9,s,1.,1.1)
  for j,(g,yy) in enumerate(((1,150),(-1,177),(1,199))):
   e=.4*(yy-150)/40;kk=1 if j<2 else .62;lay_(f'tv{s}{j}','vein',[(-4+g*q*kk+e,w) for q,w in volute(2,yy,11.6*kk,1.1,215,1,12)],z,s,(2.5,1.3),1.05,n=1);lay_(f'tw{s}{j}','vein',[(-4-g*3*kk+e,yy-12*kk),(-4-g*10*kk+e,yy-5*kk),(-4-g*12.5*kk+e,yy+5*kk),(-4-g*8*kk+e,yy+13*kk)],z,s,(2.6,.5),1.05,n=1)
 # -- collar, box and palmette
 f1=lambda x:max(.16,1-(abs(x+7)/47)**1.5*.86);O=[(-7,122),(6,125.4),(18,131),(29.4,137.3),(35,127),(39.6,116),(24,112.6),(8,111.4),(-7,111)];O=O+[(-14-x,y) for x,y in O[-2:0:-1]];zc=bow_('co','fit',O,21.,f1,4.)
 tube('bx','fit',[(60,29,16,-7.4,0),(74,29.6,17,-7.4,0),(92,29,16.4,-7.4,0),(114,30,17,-7.4,0)],12,pw=3.2,k=2);zb=skin_([(60,29,16),(74,29.6,17),(92,29,16.4),(114,30,17)],3.2);zb_=lambda x,y:zb(x+7.4,y)
 f2=lambda x:max(.14,1-(abs(x+7)/42)**2*.88);O=[(-7,70),(8,69.4),(24,69.6),(34.4,67),(24,57),(16,47),(5,36),(-7,28)];O=O+[(-14-x,y) for x,y in O[-2:0:-1]];zm=bow_('pa','fit',O,23.8,f2,5.)
 for s in(1,-1):
  m=lambda Q,g:[(-7+g*x,y) for x,y in Q]
  ridge(f'pr{s}','gold',np.array([(x,y,s*(zm(x,y)*.98)) for x,y in inset_(np.array(O+[O[0]],float),3.6)[:-1]]),(0,0,s),1.5,1.5,True)
  lay_(f'pm{s}','vein',[(-7,38),(-7,50),(-7,64)],zm,s,(2.6,.8),1.2);gem(f'pg{s}',-7,36.6,22.6,3.4,4.2,3.4,s,'silver',8)
  for g in(-1,1):
   for i,Q in enumerate(([(2.4,40),(6,50),(8,64)],[(5,41),(13,50),(17.5,63)],[(8.6,43.6),(19,51.6),(28,63)])):lay_(f'pp{g}{s}{i}','vein',m(Q,g),zm,s,(2.9,1.1),1.1,n=2)
   lay_(f'c1{g}{s}','vein',m([(2,114.4),(16,116),(30,118.6),(43,118.6)],g),zc,s,(1.5,.9),1.3,n=2);lay_(f'c2{g}{s}','vein',m([(3,119.6),(14,124),(24,128.6),(35,134)],g),zc,s,(1.6,.9),1.3,n=2);lay_(f'c3{g}{s}','vein',m(volute(27.6,123.4,4.4,1.1,90,-1,9),g),zc,s,(1.4,.8),1.2,n=1);lay_(f'c4{g}{s}','silver',m([(6,117.4),(13,119),(19,122.6)],g),zc,s,(1.5,.5),1.2,n=1)
   for i,x in enumerate((8.4,17.6)):lay_(f'bf{g}{s}{i}','vein',m([(x,72),(x+1,84),(x-.6,97),(x+.6,110)],g),zb_,s,1.35,1.3,n=1)
  gem(f'cg{s}',-7,116.6,20.4,4.2,3.8,3.,s,'gold',8);runes_(f'ru{s}',76,108,7.4,10,lambda x,y:17.,15.4,1.3,-7.4,seq=(1,4) if s>0 else (0,3),faces=(s,),up=1.1)
 # -- grip: hide wound round a leaning core, gold wire between the turns, a gold cap with two tongues
 F=[(62,28,15.6,-7),(40,23.4,16.4,-7),(20,21.6,16.4,-4.4),(0,20.6,16.4,-1),(-26,20.8,16,3.4),(-57,20.4,15.6,7.6),(-96,19.4,14.4,13.6),(-127,18.8,13.8,19.4),(-150,18.8,13.4,24.6)];F=np.array(F[::-1],float);o_=lambda y,i:np.interp(y,F[:,0],F[:,i])
 def S_(t,y,h=0.):t=np.radians(np.asarray(t,float));y=np.asarray(y,float);return np.stack(np.broadcast_arrays(o_(y,3)+(o_(y,1)+h)*np.cos(t),y,(o_(y,2)+h)*np.sin(t)),-1)
 coil('gr','grip',S_,-149,32,23.,.9,12);t=np.arange(0,360*8.,360/12);y=-149+t/360*23.;t,y=t[(y>-143)&(y<26)],y[(y>-143)&(y<26)];Q=S_(t,y+.4,.2);ridge('wi','gold',Q[::-1],(S_(t,y,1.)-S_(t,y,0.))[::-1],.95,1.3,c=((-1,-.3),(0,1.),(1,-.3)))
 t=np.array([0,20,38,52,61,67,71,75,80,90]);e=np.array([-16.,-15,-11,-4,4,13,20,25,27.4,28]);u=np.array([180,160,142,128,119,113,109,105,100]);q=np.array([-40.,-37,-29,-17,-5,8,17,24,27.2]);t=np.concatenate([t,u[::-1],[360-a for a in u[1:]],[360-a for a in t[::-1]]]).astype(float);b=np.concatenate([e,q[::-1],q[1:],e[::-1]])
 with part('ca',orient=False):full('w','band',np.array([S_(t,b,.2)]+[S_(t,b+(62-b)*v,1.9) for v in(.0,.2,.45,.7,1.)])[::-1],even=True,grain='v')
 ridge('cr','silver',S_(t[:-1],b[:-1]+.6,1.7),S_(t[:-1],b[:-1],1.)-S_(t[:-1],b[:-1],0.),1.7,1.1,True)
 H=[(-143,19.6,14.6,22.4,0),(-144.6,21,15.8,22.8,0),(-148.6,21,15.8,23.8,0),(-150,19.4,14.6,24.4,0),(-165,18.2,13.6,29.6,0),(-183,19.8,13,36.2,0),(-192,21,7.6,39.6,0),(-198.8,21.4,.8,40.6,0)];tube('bu','fit',H[::-1],18,pw=2.2,k=1);zp=skin_(H,2.2);Sb=lambda t,h:np.stack([22.9+(21+h)*np.cos(t),np.full(len(t),-146.6),(15.8+h)*np.sin(t)],1);t=np.linspace(0,2*pi,23)[:-1];ridge('bb','gold',Sb(t,0),Sb(t,1.)-Sb(t,0.),2.1,.8,True)
 for s in(1,-1):
  for i,Q in enumerate(([(10,-152),(17,-164),(18,-178),(22,-192)],[(18,-152),(23,-164),(27,-178),(30,-194)],[(25,-152),(32,-164),(35,-178),(40,-195)],[(33,-152),(40,-163),(44.6,-178),(50,-194)],[(40,-153),(46.6,-166),(52,-180),(57.6,-193)])):lay_(f'bl{s}{i}','vein',Q,zp,s,(2.4 if i%2==0 else 1.4,.9),1.2,n=1)
 # -- cord, horned head on the knuckle side
 U=[(66,-14,14),(62,-36,17),(50,-72,20.4),(33,-102,26),(16,-125,26.6),(3,-141,18)];serpent('ro','gold',U+[(-1.6,-145.6,0)]+[(x,y,-z) for x,y,z in U[::-1]],7.8);U=[(48,44,17),(33,61,23),(7,80,32),(-18,93.5,35),(-37,101.5,26.5)];serpent('rp','gold',U+[(-42.4,104.6,12),(-43,105,0),(-42.4,104.6,-12)]+[(x,y,-z) for x,y,z in U[::-1]],8.2)
 H=[(68.6,3,5,38,0),(65.6,9.6,15,45,0),(61,11.4,22,51,0),(54,12,25.4,57.4,0),(44,12.6,26,63.4,0),(33,12.4,27.4,67,0),(23,11.8,27.6,69.6,0),(12,10.4,24.6,72,0),(0,9.6,19.6,73.6,0),(-10,7,14,75.4,0),(-20,4,7.6,76,0),(-29,.8,1.2,75,0)];tube('hd','fit',H[::-1],16,pw=2.3,k=1);z=skin_(H,2.3)
 for s in(1,-1):
  setgem(f'ey{s}',67.4,42,5.4,3.,24.2,3.,s,-38*1.,1.5,'stone','gold',10)
  hook(f'br{s}','silver',[(79,24,s*15),(78.6,36,s*20),(72,48,s*24.6),(60,58,s*26),(47,65,s*23),(36,71,s*17)],3.6,7,2,p=.5)
  for i,Q in enumerate(([(62,24),(70,20),(79,17.6)],[(63.6,16.4),(71,12.4),(80,10)],[(65,8.6),(72,4.6),(81,2)],[(67,1),(73,-3),(81.4,-5.6)])):lay_(f'hn{s}{i}','vein',Q,z,s,(1.8,.7),1.2,n=2)
  lay_(f'hc{s}','vein',[(50,50),(56,44),(60,34),(61,25)],z,s,(1.7,.6),1.2,n=2);lay_(f'hd{s}','vein',[(76,-26),(72,-14),(70.4,-4)],z,s,(1.6,.6),1.2,n=2)
  ringhorn(f'ho{s}',[(71,8,s*14),(83,15.6,s*22),(98,28.5,s*30),(109,42,s*37),(116.4,57,s*43),(121.4,72,s*47.4),(121.8,88,s*49.6),(116.6,107,s*50.6),(108,118.4,s*49.6),(99.2,127,s*47.6)],[9.6,9.4,8.8,8.2,7.6,7.,6.2,4.6,2.6,.3])
 fitbox()
def razor():
 blade2('bl',P.B,[('back',[(0,.62),(.15,.66)]),('silver',[(.15,.66),(.20,1.),(.30,1.02),(.36,.88)]),('blade',[(.36,.88),(.62,.58)]),('blade',[(.62,.58),(1.,0)])])
 for g in(-1,1):
  L=[(0,19.4),(9,20),(18,21.4),(29,25),(40,31),(49,36.4),(57,41),(66,46),(72,55),(72.6,64),(68.6,75),(65,83)];R=[(0,48.6),(9,48),(18,47.6),(27,48.6),(36,50.4),(45,53),(52,56),(57,60),(60.4,65.6),(62,71),(63.4,77),(64.8,83)];T=[13,13,12.4,11.4,10.2,9.,8,7,5.8,4.4,2.6,.2]
  f=lambda M:[(g*x,y) for x,y in M];slab2(f'gu{g}',f(R) if g>0 else f(L),f(L) if g>0 else f(R),T,[('fit',[(0,0),(.14,.52),(.30,.70)]),('fit',[(.30,.70),(.38,1.),(.64,.98)]),('fit',[(.64,.98),(.86,.6),(1,0)])][::1] if g>0 else [('fit',[(0,0),(.14,.6),(.36,.98)]),('fit',[(.36,.98),(.62,1.),(.70,.70)]),('fit',[(.70,.70),(.86,.52),(1,0)])])
  hook(f'ba{g}','fit',[(g*63,50,0),(g*62.6,43,0),(g*62,33,0)],6.4,8,2,flat=.8,p=.7)
  for s in(1,-1):
   for i in range(1,8):
    l,r=np.array(L[i]),np.array(R[i]);t=T[i];ridge(f'ri{g}{s}{i}','silver',[(g*(l+(r-l)*v)[0],(l+(r-l)*v)[1],s*t*h) for v,h in((.04,.24),(.14,.62),(.36,1.),(.62,1.02),(.72,.74))],(0,0,s),[.6,1.3,1.5,1.2,.5],1.)
   lay(f'cu{g}{s}','silver',[(g*2,25),(g*14,27),(g*27,31.4),(g*40,38),(g*52,46.6),(g*62,56.6),(g*66,69)],lambda x,y:np.interp(abs(x),[0,18,40,57,66],[12,11.6,9.4,6.8,4.4]),s,(1.4,.4),1.)
 S_=oval(14.2,9.2,-.6,-.4);tube('core','core',[(-90,13.6,8.6,-.6,-.4),(24,13.6,8.6,-.6,-.4)],16,k=1);coil('gr','cord',S_,-87,21,5.4,1.25,14,((0,0),(.42,1.)))
 for s in(1,-1):
  cut_(f'sp{s}','silver',[(-3.6,22),(3.,22),(3.4,-30),(3.,-89),(-3.6,-89),(-4,-30)],3.,.8,s*9.2-.4)
  for i,y in enumerate(np.arange(14,-86,-12.)):gem(f'rv{s}{i}',-.4,y,10.1,1.9,2.1,1.5,s,'silver',6)
 for i,y in enumerate((19,-88)):tube(f'co{i}','fit',[(y-3,14.6,9.8,-.4,0),(y-1.6,16.6,11.4,-.4,0),(y+1.6,16.6,11.4,-.4,0),(y+3,14.6,9.8,-.4,0)],18,k=1)
 Hp=[(-86,12,8,0,0),(-89,19,11.6,0,0),(-95,23.4,14,0,0),(-103,26.6,16,0,0),(-110,28.2,17,0,0),(-118,27,17.2,0,0),(-128,24,15.4,0,0),(-138,19.4,12.4,0,0),(-148,13,8.2,0,0),(-155,7,4.6,0,0),(-160.6,.8,.6,0,0)];tube('po','pom',Hp[::-1],12,pw=2.,k=1);zp=skin_(Hp,2.)
 for s in(1,-1):
  runes_(f'ru{s}',-151,-93,5.8,9.6,lambda x,y:zp(x,y)-.1,14.5,1.05,m=2,up=1.1,faces=(s,),seq=(2,1,3,0))
  for g in(-1,1):
   for i,Q in enumerate((((10,-90),(12,-103),(17,-112),(16,-126),(10,-141)),((12,-103),(20,-104),(27,-109)),((16,-126),(21,-128),(24,-126)))):lay(f'pv{g}{s}{i}','silver',[(g*x,y) for x,y in Q],zp,s,(1.2,.5),1.,n=2 if i==0 else 1)
 fitbox()
