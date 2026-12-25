# Pots, bowls and urns. Outline and colour along it come from the original (pipe/chain.py), shape and patterns are new.
def M(kind,z=None,n=8,col=None,**k):
 d=dict(kind=kind,n=n,**k)
 if z:d['z']=z
 if col:d['col']=col
 return d
def T(size,part,fin,*also,more=(),**k):return dict(fn='pots',size=size,p=dict(parts=[part,*more],also=also,**k),fin=fin)
def C(*mo,**k):return dict(clay=dict(dict(fn='pot',base='clay',motifs=mo,chip=.4,body_=(160,108,70)),**k))
_DK=(58,28,14);_red=lambda *mo,**k:C(*mo,**dict(dict(glaze=.30,wob=1.5,pit=5.),**k));_gz=lambda *mo,**k:C(*mo,**dict(dict(glaze=.92,wob=3.,chip=.35,body_=(140,132,108)),**k))
_wood=lambda *mo,**k:dict(clay=dict(dict(fn='pot',base='wood',motifs=mo,scan='rough_wood_x',k=4.,deg=10,polish=.5,sat_=1.),**k))
_urn=lambda z,b,top,*mo,**k:C(M('curl',z,10,h=5.,dim=.30),M('panel',b,12,(60,50,34),k=.5,h=-3.),*mo,crack=.35,chip=.5,pit=2.2,wob=6.,body_=(150,112,76),mm=9.,**k)
PROPS={
 'misc_pot_redware_01':T(1024,dict(sl=(0,8),inn=[(46,325),(38,314),(30,296),(20,240),(0,210)],bead=((147,1.6,4),(54,1.4,4),(306,1.2,3))),_red(M('arch',(58,143),10,_DK,k=.85,h=1.6),M('stripe',(152,300),40,(96,46,22),w=.35,k=.35,h=.5))),
 'misc_pot_redware_02':T(512,dict(sl=(0,7),inn=[(44,157),(33,146),(24,128),(0,98)],bead=((31,2.2,4),(77,2.,4))),_red(M('line',(82,87),1,_DK,h=-.8),M('line',(38,42),1,_DK,h=-.8),M('stripe',(86,108),30,_DK,w=.3,k=.5,h=.5))),
 'misc_pot_redware_03':T(1024,dict(sl=(0,7),inn=[(70,251),(56,238),(50,214),(40,120),(0,28)],bead=((129,2.6,6),(53,2.,5))),_red(M('arch',(132,208),14,_DK,k=.9,h=2.2,swirl=0),M('line',(58,63),1,_DK,h=-.8))),
 'misc_pot_redware_04':T(1024,dict(sl=(0,8),bead=((245,1.8,4),)),_red(M('stripe',(12,240),10,(48,22,10),w=.16,k=.85,h=-1.6),M('stripe',(12,240),10,(206,132,72),w=.10,k=.6,turn=.014),M('stripe',(12,240),10,(206,132,72),w=.10,k=.6,turn=-.014),M('stripe',(248,290),10,(48,22,10),w=.3,k=.7,h=-1.)),more=[dict(name='knob',i=1,foot=0,n=16,pts=[(18,344),(17,350),(28,355),(30,360),(20,363),(0,363)])]),
 'misc_pot_green_01':T(1024,dict(sl=(0,6),hollow=(8,26),bead=((245,2.4,5),(10,1.6,4))),_gz(M('flute',(18,236),20,h=5.,dim=.62),M('mottle',(248,300),1,(150,170,120),k=.3,pitch=30.))),
 'misc_pot_blue_01':T(1024,dict(sl=(0,9),bead=((245,2.2,5),(10,1.6,4),(300,1.5,3))),_gz(M('cell',(14,240),1,(150,190,190),pitch=26.,k=.35,h=.4),M('mottle',(14,240),1,(34,66,84),k=.55,pitch=22.),M('line',(336,342),1,(28,52,58),k=.6,h=-1.))),
 'misc_pot_blue_02':T(1024,dict(sl=(0,10),bead=((92,2.6,6),(56,2.,5),(135,2.,5),(222,1.6,4))),_gz(M('mottle',(100,220),1,(168,206,204),k=.35,pitch=40.),M('fur',(96,132),16,(30,58,64),k=.5,pitch=9.,h=.5),wob=2.)),
 'misc_pot_mottled_01':T(1024,dict(sl=(0,9),bead=((113,2.4,5),(445,1.6,4),(31,1.6,4))),_gz(M('mottle',(0,478),1,(108,82,72),k=.6,pitch=26.),M('mottle',(0,478),1,(150,158,150),k=.45,pitch=20.,seed=4,at=.4),wob=5.,crack=.5,glaze=.7)),
 'misc_bowl_orange_green_01':T(1024,dict(bead=((52,1.6,4),(-22,1.4,4))),_gz(M('stripe',(-88,-26),36,(78,92,44),w=.4,k=.35),M('line',(20,25),1,(150,92,44),k=.5),M('line',(4,7),1,(96,60,30),k=.5),M('line',(34,37),1,(96,60,30),k=.4),wob=2.5,glaze=.7)),
 'misc_pot_glass_peach_01':T(512,dict(bead=((46,2.,4),)),_gz(M('bloom',(54,128),7,(158,116,88),k=.42,h=1.6),M('panel',(14,42),12,(56,44,36),k=.5,h=-.8),wob=1.)),
 'misc_pot_glass_peach_02':T(1024,dict(sl=(0,7),inn=[(56,464),(40,456),(32,430),(40,240),(0,109)],bead=((77,2.6,5),(441,1.6,4))),_gz(M('mottle',(84,430),1,(66,40,26),k=.5,pitch=26.),M('bloom',(110,215),6,(158,112,82),k=.38,h=1.6),M('bloom',(290,385),5,(158,112,82),k=.38,h=1.4),M('stripe',(330,430),14,(190,150,116),w=.3,k=.2),wob=2.)),
 'misc_bowl_glass_peach_01':T(1024,dict(bead=((86,2.4,7),(20,2.,6))),_gz(M('mottle',(90,270),1,(84,52,30),k=.55,pitch=60.,side=''),M('mottle',(90,270),1,(176,164,124),k=.35,pitch=46.,seed=3,at=.4,side=''),wob=1.5)),
 'misc_bowl_redware_01':T(1024,dict(bead=((66,2.,5),)),_red(dict(kind='petal',r=(16,206),n=22,col=(208,118,52),k=.35,side='i',h=.6),dict(kind='line',r=(210,215),n=1,col=_DK,side='i',h=-.8),glaze=.6,wob=1.)),
 'misc_glass_yellow_01':T(1024,dict(bead=((18,1.6,4),(250,1.4,4))),_gz(M('mottle',(10,258),1,(150,138,38),k=.35,pitch=24.),M('stripe',(20,248),14,(70,66,14),w=.18,k=.35,h=-.5),chip=.25)),
 'misc_bowl_glass_yellow_01':T(1024,dict(bead=((44,2.,6),),n=36),_gz(M('mottle',(-20,100),1,(168,158,52),k=.35,pitch=60.,side=''),dict(kind='petal',r=(60,250),n=14,col=(176,166,60),k=.22,side='i',h=.5),chip=.25)),
 'misc_bowl_bugdesign_01':T(1024,dict(bead=((74,2.4,6),),n=36),_gz(M('bug',(84,232),6,(30,22,14),k=.95,h=.8),M('bug',(100,236),6,(30,22,14),k=.95,h=.8,side='i'),M('line',(240,244),1,(40,28,16),k=.7,side=''),wob=.6,glaze=.55,crack=.4)),
 'misc_bowl_white_01':T(1024,dict(bead=((11,3.,8),(150,2.5,6)),n=36),_gz(M('mottle',(-160,150),1,(190,184,140),k=.35,pitch=70.,side=''),wob=11.,glaze=.8)),
 'misc_redware_flask':T(1024,dict(sl=(0,7),bead=((121,1.6,3),(-47,1.4,4))),dict(_red(M('stripe',(-140,-52),20,(92,46,26),w=.4,k=.3,h=.5),M('fur',(-42,116),1,(90,44,24),k=.45,pitch=13.,h=.5)),cork=dict(fn='cork')),'corkf'),
 'misc_redware_pitcher':T(1024,dict(sl=(0,10),hollow=(8,-190),bead=((36,2.6,5),(48,2.2,4),(60,2.,4),(-85,1.8,5))),_red(M('mottle',(-190,30),1,(112,62,36),k=.4,pitch=34.),M('stripe',(78,226),18,(110,58,32),w=.4,k=.35,h=.5)),'pitchh'),
 'misc_redware_vase':T(1024,dict(sl=(0,8),hollow=(9,-222),bead=((140,2.4,5),(29,2.,5),(-125,1.8,5))),_red(M('stripe',(-225,20),22,(112,62,36),w=.45,k=.35,h=.5),M('fur',(40,132),1,(112,62,36),k=.3,pitch=14.,h=.4),M('stripe',(146,236),16,(112,62,36),w=.4,k=.3,h=.4))),
 'misc_redware_bowl_01':T(1024,dict(bead=((4,1.5,4),)),_red(M('line',(18,21),1,_DK,k=.5,h=-.9),M('line',(24,26),1,_DK,k=.4,h=-.7))),
 'misc_redware_bowl':T(1024,dict(bead=((-10,1.8,5),)),_red(M('line',(52,56),1,_DK,k=.5,h=-1.),M('line',(62,66),1,_DK,k=.4,h=-.8),dict(kind='line',r=(150,154),n=1,col=_DK,k=.4,side='i',h=-.8))),
 'misc_redware_plate':T(1024,dict(),_red(dict(kind='line',r=(150,154),n=1,col=_DK,k=.5,side='i',h=-.9),dict(kind='line',r=(88,92),n=1,col=_DK,k=.5,side='i',h=-.9),dict(kind='line',r=(40,42),n=1,col=_DK,k=.35,side='i',h=-.6))),
 'misc_redware_platter':dict(fn='platter',size=1024,p={},fin=_red(gain=1.25)),
 **{f'misc_com_wood_bowl_0{i}':T(1024,dict(bead=((2,1.2,3),)),_wood(M('line',(20,23),1,(40,28,18),k=.4,h=-.8),wob=2.,sat_=.9)) for i in(1,2,3)},
 **{f'misc_com_wood_bowl_0{i}':T(1024,dict(bead=((-10,1.6,4),)),_wood(M('line',(56,60),1,(40,28,18),k=.4,h=-1.),wob=2.)) for i in(4,5)},
 'misc_com_wood_cup_02':T(512,dict(sl=(0,3),pts=[(28,-86),(33,-86),(36,-73),(52,82),(56,86),(62,85),(63,81),(47,-71),(0,-74)],foot=0,grain='v') if 0 else dict(pts=[(26,-86),(32,-86),(37,-74),(63,81),(60,86),(54,86),(50,78),(40,-58),(0,-66)],foot=0,grain='v'),_wood(M('stripe',(-84,84),12,(30,20,12),w=.07,k=.8,h=-1.2,side=''),M('line',(-60,-56),1,(40,28,18),k=.5,h=-.8),M('line',(64,67),1,(40,28,18),k=.5,h=-.8))),
 'contain_urn_01':T(2048,dict(sl=(0,8),n=32,tol=5.,bead=((560,7,16),(120,6,14),(150,5,12),(-438,6,14),(-470,5,12)),k=2),_urn((-420,90),(190,350),0),'urnlug',more=[dict(name='lid',n=32,tol=4.,pts=[(262,612),(330,612),(336,636),(330,664),(292,682),(212,694),(142,712),(134,706),(110,698),(0,697)],foot=0)]),
 'contain_urn_02':T(2048,dict(sl=(0,8),n=32,tol=5.,bead=((500,7,18),(-80,6,14),(-112,5,12),(-542,6,14),(-574,5,12)),k=2),_urn((-520,-130),(0,250),0),'urnstrap',more=[dict(name='lid',n=32,tol=4.,pts=[(276,604),(350,604),(358,630),(352,656),(300,676),(222,690),(152,708),(140,700),(100,694),(70,700),(74,730),(86,768),(82,798),(52,818),(0,832)],foot=0)]),
}
#SHAPES
def corkf():body('cork','cork',[(0,150),(17,152)],[(17,152),(17.5,170),(20,196)],[(20,196),(17.5,201)],[(17.5,201),(0,201)],n=14,k=2)
def pitchh():
 Q=curve([(0,66,168),(0,100,180),(0,138,174),(0,154,140),(0,152,90),(0,146,40),(0,136,-4)],3);rod('h','clay',Q,np.linspace(8.,7.,len(Q)),10,flat=2.5,up=(0,1,0)) if 0 else rod('h','clay',Q,np.linspace(20,18,len(Q)),10,flat=.36,up=(0,0,1))
def urnlug():
 for s in(-1,1):f=Fr((4+s*(390 if s>0 else 396),0,369),(0,s,0),(0,0,1));body(f'lug{s}','clay',[(0,-40),(34,-40)],[(34,-40),(36,20),(30,48)],[(30,48),(20,58),(0,60)],n=16,k=2,fr=lambda x,y,z,s=s:np.stack(np.broadcast_arrays(4+s*(388+z*1.0),x*3.7,369+y*.82),-1))
def urnstrap():
 for s in(-1,1):Q=curve([(s*376,0,322),(s*394,0,400),(s*378,0,470),(s*344,0,540),(s*300,0,572),(s*262,0,560)],4);rod(f'strap{s}','clay',[(x,-7,z) for x,_,z in Q],np.linspace(48,40,len(Q)),12,flat=.42,up=(1,0,0.3))
def platter():
 def ring(a,b,z,p=5.):t=np.linspace(0,2*pi,49);q=lambda c:np.sign(c)*np.abs(c)**(2/p);return np.stack([a*q(np.cos(t)),b*q(np.sin(t)),np.full(49,float(z))],1)
 G=[ring(a,b,z,p) for a,b,z,p in((0.5,.3,-51,5),(290,160,-51,5),(306,172,-55,5),(318,182,-54,5),(332,196,-44,5),(362,226,2,5.2),(384,246,42,5.4),(390,252,48,5.4),(388,251,54,5.4),(376,240,54,5.4),(350,214,8,5.2),(322,186,-32,5),(306,172,-40,5),(260,136,-42,5),(.5,.3,-42,5))];rings('t','clay',G,close=False,grain='u')
 for s in(-1,1):t=np.linspace(-pi/2,pi/2,13);Q=[(s*(378+62*cos(a)),106*sin(a),38+4*cos(a)) for a in t];rod(f'h{s}','clay',Q,8.6,8)
 fitbox(.08)
