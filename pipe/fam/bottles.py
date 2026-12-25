# Bottles, flasks and glazed goblets. Outline and colour along it come from the original (pipe/chain.py), shape and patterns are new.
def M(kind,z=None,n=8,col=None,**k):
 d=dict(kind=kind,n=n,**k)
 if z:d['z']=z
 if col:d['col']=col
 return d
def T(size,part,fin,*also,more=(),**k):return dict(fn='pots',size=size,p=dict(parts=[part,*more],also=also,**k),fin=fin)
def F(base,*mo,**k):return dict(dict(fn='pot',base=base,motifs=mo),**k)
_gl=lambda *mo,**k:F('clay',*mo,**dict(dict(glaze=.95,wob=2.,chip=.25,body_=(150,146,128),pit=5.),**k))
_met=lambda **k:F('iron',**dict(dict(rust=.10,ham=.5),**k))
def bot(sl,zc,r0,r1,ztop,fin,stop='cork',size=1024,n=28,**k):
 "A stoppered bottle: outline points sl, stopper from zc up to ztop."
 return T(size,dict(sl=sl,n=n,**k),dict(clay=fin,**({'cork':dict(fn='cork')} if stop=='cork' else {'stop':_met(i=1,rough=.3,sat_=.6)} if stop=='metal' else {'stop':_gl(i=1,wob=0.)})),{'cork':'corks','metal':'stopper','glass':'stopper'}[stop],stop=(zc,r0,r1,ztop))
_gob=lambda glass,**k:dict(clay=F('clay',tone=glass,glaze=1.,chip=.12,body_=(120,120,110),deep=.36,motifs=()),iron=F('iron',M('curl',(-100,-70),14,h=.9),tone=(66,62,54),rust=.35,rough=.42,ham=.9))
_BL,_BR,_GN=(58,75,81),(84,70,50),(50,72,52)
_goblet=lambda pr,g,z,f:dict(fn='gob',size=512,p=dict(pr=pr,z=z,f=f),fin=_gob(g))
_A=dict(pr=[(18,-70),(14,-52),(11.5,-34),(12,-24),(26,-14),(44,-6),(60,10),(67,31),(66,52),(60,74)],z=90,f=(-92,-84,48,18,-70));_B2=dict(pr=[(14,-64),(16,-44),(20,-20),(23,-6),(44,0),(60,10),(65,27),(63,47),(57,70),(54,77)],z=93,f=(-94,-86,55,13,-64));_C=dict(pr=[(42,-75),(34,-60),(26,-46),(22,-36),(20,-28),(22,-20),(46,-3),(61,14),(65.5,35),(64,54),(60,71)],z=88,f=(-88,-75,43,40,-74))
_peach=lambda *mo,**k:dict(clay=_gl(*mo,**dict(dict(wob=2.),**k)),stop=_met(tone=(74,72,66),rust=.3,rough=.42))
PROPS={
 **{f'misc_com_bottle_{i}':dict(fn='wicker_bottle',size=1024,p={},fin=dict(glass=_gl(glaze=1.,wob=3.,gain=.85,soft=2.,chip=.05),wick=dict(fn='wicker',tone=t,stakes=30,pitch=p_),rim=dict(fn='rope',tone=t,r=7.,strands=3,pitch=40.))) for i,t,p_ in(('09',(140,112,54),13.),('01',(112,86,54),9.),('13',(112,86,54),9.))},
 **{f'misc_de_goblet_{i}':_goblet(q['pr'],g,q['z'],q['f']) for i,g,q in(('03',_BR,_A),('08',_BL,_A),('09',_GN,_A),('01',_BL,_B2),('04',_BR,_B2),('05',_GN,_B2),('02',_GN,_C),('07',_BR,_C))},
 **{f'misc_potion_{i}_01':bot((1,10),160,22,25,239,_gl(M('stripe',(-90,150),9,(230,236,226),w=.22,k=.20),label=(-160,-104),glaze=1.,wob=5.),bead=((-42,2.4,6),(-95,2.,5),(190,2.4,5),(150,1.6,4))) for i in('cheap','fresh')},
 **{f'misc_potion_{i}_01':bot((1,10),130,20,23,205,_gl(M('fur',(-80,30),5,(210,226,220),k=.22,pitch=24.,amp=.07),label=(-142,-92),glaze=1.,wob=4.),'metal',bead=((-28,2.4,6),(-60,2.,5),(-84,2.,5),(140,1.8,4),(30,1.6,4))) for i in('bargain','standard')},
 'misc_potion_quality_01':bot((1,9),120,12,14,184,_gl(M('petal',(12,62),10,(190,240,240),k=.35,h=1.),M('stripe',(-178,-40),10,(24,70,84),w=.10,k=.5,h=-.8),label=(-30,6),glaze=1.,wob=1.),'glass',bead=((124,1.6,4),(8,1.8,4),(-34,1.8,4))),
 'misc_potion_exclusive_01':bot((1,9),150,17,22,231,_gl(M('cell',(-228,-172),1,(40,24,34),pitch=15.,k=.75),M('mottle',(-108,146),1,(54,34,46),k=.9,pitch=6.5,at=.25),M('mottle',(-108,146),1,(196,140,128),k=.35,pitch=9.,seed=5,at=.4),label=(-168,-113),glaze=.9,wob=1.),'glass',bead=((-171,2.2,5),(-110,2.2,5),(147,2.,5),(-216,1.8,5))),
 'potion_comberry_brandy_01':bot((1,9),130,17,19,187,_gl(M('stripe',(-182,-84),18,(190,196,176),w=.45,k=.7,h=.7,swirl=.35),M('stripe',(-2,70),18,(170,180,166),w=.4,k=.5,h=.5,swirl=.35),glaze=.9,wob=2.5),'metal',bead=((-76,2.4,6),(-10,2.4,6),(71,2.,5))),
 'potion_local_liquor_01':bot((1,9),112,17,19,168,_gl(M('stripe',(-46,2),20,(112,60,40),w=.4,k=.6),M('stripe',(-160,-120),20,(112,64,40),w=.4,k=.45),M('line',(14,18),1,(110,66,40),k=.6,h=-.8),glaze=.7,wob=2.5),'metal',bead=((-57,2.4,6),(9,2.4,6),(78,2.,5))),
 'potion_comberry_wine_01':bot((1,10),150,17,20,187,_gl(M('mottle',(-180,130),1,(214,212,190),k=.4,pitch=40.),M('line',(-22,-18),1,(120,124,116),k=.5),glaze=.95,wob=5.),bead=((-76,2.4,6),(-10,2.4,6),(140,1.8,4))),
 'potion_cyro_whiskey_01':bot((1,9),76,11,16,116,_gl(M('fur',(-60,36),4,(236,240,240),k=.20,pitch=19.,amp=.05),glaze=1.,wob=2.),'metal',512,bead=((-67,1.8,4),(-34,1.4,4),(70,1.4,3),(39,1.2,3))),
 'potion_cyro_brandy_01':bot((1,9),112,11,16,152,_gl(M('mottle',(-100,100),1,(196,188,140),k=.4,pitch=24.),glaze=.9,wob=4.),'glass',1024,bead=((-103,1.8,4),(-39,1.6,4),(-8,1.6,4),(35,1.6,4),(106,1.4,3))),
 'potion_t_bug_musk_01':bot((1,9),96,11,16,136,_gl(M('scale',(-84,-58),1,(70,104,80),k=.5,pitch=11.,h=.5),M('fur',(-22,86),6,(76,108,84),k=.55,pitch=7.,h=.5),M('mottle',(-130,120),1,(196,170,206),k=.25,pitch=16.,at=.4),glaze=.9,wob=.8),'glass',1024,bead=((-87,1.8,4),(-55,2.,4),(-24,2.,4),(90,1.6,3))),
 'potion_skooma_01':bot((1,9),92,12,17,143,_gl(M('mottle',(-140,118),1,(196,146,96),k=.6,pitch=13.,at=.3),M('mottle',(-140,118),1,(60,44,96),k=.5,pitch=15.,seed=4,at=.3),M('bead',(96,104),1,(214,190,226),k=.6,h=1.,pitch=6.),M('line',(90,94),1,(118,84,160),k=.7),M('line',(108,113),1,(118,84,160),k=.7),glaze=.95,wob=1.5),'glass',1024,bead=((-55,1.8,4),(-30,1.8,4),(19,1.8,4),(96,1.4,3))),
 'misc_flask_03':T(512,dict(sl=(0,4),bead=((-8,2.4,5),(19,2.6,5)),n=28),_peach(M('mottle',(24,190),1,(96,62,34),k=.35,pitch=26.),M('stripe',(24,190),8,(214,190,140),w=.10,k=.35)),'cap',cap=(196,41,219)),
 'misc_flask_02':T(1024,dict(sl=(0,6),bead=((7,1.8,4),(76,1.8,5),(238,1.4,4))),_peach(M('mottle',(10,320),1,(96,62,34),k=.35,pitch=26.),M('stripe',(80,300),8,(214,190,140),w=.10,k=.35)),'cap',cap=(323,37,344)),
 'misc_flask_01':T(1024,dict(sl=(0,6),bead=((12,1.6,4),(180,1.4,4)),n=30),_peach(M('cell',(20,176),1,(150,104,76),pitch=30.,k=.4,h=.5),M('mottle',(10,236),1,(176,122,88),k=.35,pitch=26.)),'cap',cap=(238,31,256)),
 'misc_flask_04':T(1024,dict(sl=(0,6),bead=((2,1.8,4),(39,1.8,5),(179,2.4,5)),n=28),_peach(M('mottle',(10,170),1,(96,62,34),k=.35,pitch=26.),M('stripe',(40,170),8,(214,190,140),w=.10,k=.35)),'cap',cap=(402,27,417)),
 'misc_beaker_01':T(512,dict(pts=[(77,1),(93,23),(75,161),(70,168)],hollow=(8,37),bead=((23,2.2,5),)),_peach(M('mottle',(20,156),1,(96,62,34),k=.35,pitch=26.,side=''),M('stripe',(26,156),8,(214,190,140),w=.10,k=.35)),'beakrim'),
 'misc_inkwell':T(512,dict(sl=(0,6),hollow=(7,-58),n=28,tol=.6,bead=((-13,1.4,4),)),dict(clay=_gl(M('stripe',(-56,14),12,(70,50,56),w=.12,k=.6,h=.8),liner=((8,8,10),40),wob=.5),stop=_met(motifs=(M('bead',(52,60),1,pitch=6.,h=1.),M('stripe',(34,46),40,w=.5,h=-.7)),tone=(150,150,150),rust=.04,rough=.28)),'inkrim'),
}
#SHAPES
def corks():z,a,b,t=P.stop;body('cork','cork',[(0,z),(a-1,z)],[(a-1,z),(a,(z+t)/2),(b,t-4)],[(b,t-4),(b-4,t)],[(b-4,t),(0,t-.5)],n=14,k=2)
def stopper():
 z,a,b,t=P.stop;h=t-z;zs=t-.42*h;body('stop','stop',[(0,z),(a-2,z)],[(a-2,z),(a-1,zs-.06*h)],[(a-1,zs-.06*h),(b*.95,zs),(b*1.04,zs+.09*h),(b*.95,zs+.17*h),(b*.62,zs+.21*h)],[(b*.62,zs+.21*h),(b*.74,zs+.30*h),(b*.62,zs+.38*h),(b*.3,t-.004*h),(0,t)],n=16,k=2)
def cap():z,r,t=P.cap;h=t-z;body('stop','stop',[(0,z),(r-4,z)],[(r-4,z),(r,z+.16*h),(r,z+.36*h),(r-2.2,z+.46*h),(r-2.2,z+.54*h),(r,z+.64*h),(r,t-3)],[(r,t-3),(r-3,t)],[(r-3,t),(r*.45,t),(r*.40,t-1.6),(0,t-1.6)],n=24,k=2)
def beakrim():body('stop','stop',[(73,160),(76,161)],[(76,161),(80,166),(80,180),(76,184)],[(76,184),(73,186),(71,196)],[(71,196),(72,200),(60,200)],[(60,200),(57,180),(63,176),(64,160)],[(64,160),(73,160)],n=28,k=1)
def inkrim():body('stop','stop',[(42,33),(47.5,34)],[(47.5,34),(50,38),(48,42),(48,52),(53,58)],[(53,58),(61,63),(62.5,70),(59,78)],[(59,78),(50,78)],[(50,78),(44,64),(41,46)],[(41,46),(42,33)],n=28,k=1)
def gob():
 L=P.pr;m=max(i for i,(r,_) in enumerate(L) if r<=24);z,(f0,f1,R,r,zt)=P.z,P.f;top=L[-1]
 body('b','clay',[(0,L[0][1]-2),L[0]],L[:m+1],L[m:],[top,(0,top[1]-4)] if 0 else [top,(top[0]-5,top[1]-1)],[(top[0]-5,top[1]-1),(top[0]-1,top[1]-24),(L[-3][0]-7,L[-3][1]),(L[-4][0]-12,L[-4][1]+2),(20,L[m][1]+26),(0,L[m][1]+22)],n=24,k=2)
 body('f','iron',[(0,f0+4),(R-10,f0+4)],[(R-10,f0+4),(R-7,f0)],[(R-7,f0),(R-1,f0+1),(R+1,(f0+f1)/2),(R-1,f1)],[(R-1,f1),(R*.72,f1+3.5),(r+6,zt-3),(r+1.5,zt+3)],[(r+1.5,zt+3),(r-3,zt+3),(0,zt+3)],n=24,k=1)
 body('r','iron',[(top[0]-4,top[1]-7),(top[0]-1,top[1]-7)],[(top[0]-1,top[1]-7),(top[0]+2.4,top[1]-4),(top[0]+1.4,top[1]+3),(top[0]-4,z-3)],[(top[0]-4,z-3),(top[0]-6,z),(top[0]-10,z-1)],[(top[0]-10,z-1),(top[0]-7.5,top[1]),(top[0]-7,top[1]-7)],[(top[0]-7,top[1]-7),(top[0]-4,top[1]-7)],n=24,k=1)
 lathe('k','iron',runs([(L[m][0]-3,L[m][1]-5),(L[m][0]+2.5,L[m][1]-4.5),(L[m][0]+4.6,L[m][1]),(L[m][0]+2.5,L[m][1]+4.5),(L[m][0]-3,L[m][1]+5)],n=2),20);fitround()
def wicker_bottle():
 pot_(pts=[(60,-190),(68,-186),(72,-100),(70,68),(33,99),(21,192),(27,202),(27,216),(19,224)],foot=0,kind='glass',n=28,bead=((186,1.4,3),),inn=[(17,220),(16,205),(0,200)])
 body('w','wick',[(0,-214),(48,-216)],[(48,-216),(54,-224),(60,-222),(70,-196),(79,-166),(84,-110),(86,-60),(85,-28)],[(85,-28),(76,-24),(72,-30)],[(72,-30),(0,-32)] if 0 else [(72,-30),(66,-120),(0,-130)],n=32)
 Q=[(83*cos(a),83*sin(a),-22) for a in np.linspace(0,2*pi,33)];rod('rim','rim',Q,6.5,7,close=False);fitround()
