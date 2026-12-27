_g=lambda tone,**k:dict(dict(fn='grainy',tone=tone),**k)
_q=lambda tone,flat=.5,**k:dict(dict(fn='calm',tone=tone,flat=flat),**k)
_b=lambda tone,**k:dict(dict(fn='burr',tone=tone),**k)
_c=lambda tone,*F,**k:dict(dict(fn='carve',tone=tone,F=list(F)),**k)
_i=lambda tone='black',**k:dict(dict(fn='iron',tone=tone,rust=.35),**k)
_PR=[f'{g}s{i}b{u}_{j}_' for g in('','j') for i in range(9) for u in range(4) for j in range(4)] # one board on all its open levels: same shape, same shade
def _CO(m,size=2048):return dict(fn='colony',size=size,share=['peg']+_PR,p=dict(m=m),fin=dict(c9=_q('col9',.62,edge=.6,streak=.1,var=.10,k=1.2),c13=_q('col13',.62,edge=.6,streak=.1,var=.10,k=1.4),c14=_q('col14',.65,edge=.6,streak=.07,var=.08,k=1.2),up=_q('col9',.62,edge=.6,streak=.1,var=.10,k=1.2),door=_q('col9',.62,edge=.6,streak=.1,var=.10,k=1.2),gap=_q('jet',.8),iron=_i('black',rust=.6)))
def _S(fn,size=1024,share=(),p=None,**fin):return dict(fn=fn,size=size,share=list(share),p=p or {},fin=fin)
_z=lambda ax,*b,**k:dict(dict(kind='zig',ax=ax,box=b),**k)
def _KG(t,ir):return dict(fn='keg',size=2048,share=['stva','stvb','stvc','stvd','hoop','lip','post','rail','brace','foot'],p={},fin=dict(stave=_g(t,streak=.26),wood=_g(t,streak=.26),head=_g(t,streak=.26),dark=_g(t,streak=.2),iron=ir))
_BR=[(240,-300),(121,-299),(91,-290),(67,-271),(57,-234),(28,-220),(39,-123),(10,38),(-27,128),(-65,169),(-133,195),(-177,224),(-190,272),(240,272)]
def _OW(m,*G,F=(),size=2048):return dict(fn='olddesk',size=size,share=['keyh'],p=dict(m=m),fin=dict(top=_q('oldw2',.3,streak=.26),leg=_q('oldw2',.3,streak=.28),body=_q('oldw2',.3,streak=.26,boards=('z',150,.5)),knob=_q('oldw3',.5),draw=dict(fn='cut2',tone='oldw2',base='grainy',streak=.24,F=list(F),G=list(G),h=4.,ground=.66),dark=_q('jet',.8),iron=_i('strip0',rust=.12)))
PROPS={
 'furn_colony_shelf01':_CO('shelf01'),'furn_colony_shelf02':_CO('shelf02'),'furn_colony_shelf03':_CO('shelf03'),'furn_colony_shelf04':_CO('shelf04'),'furn_colony_shelf05':_CO('shelf05'),'furn_colony_shelf06':_CO('shelf06'),'furn_colony_shelf07':_CO('shelf07'),
 'furn_colony_r_shelf01':_CO('r_shelf01'),'furn_colony_r_shelf02':_CO('r_shelf02'),'furn_colony_r_shelf03':_CO('r_shelf03'),'furn_colony_r_shelf04':_CO('r_shelf04'),
 'furn_com_shelf_01':_S('cshelf',1024,('arm',),dict(x=781,y=244,bx=704,hw=18.5,dy=0),wood=_g('shel2'),arm=_g('shel2')),
 'furn_com_shelf_02':_S('cshelf',2048,('arm',),dict(x=1391,y=239,bx=1237.5,hw=37.5,dy=-5),wood=_g('shel2'),arm=_g('shel2')),
 'furn_com_shelf_03':_S('kshelf',1024,('leg','slant'),dict(x=719,b=(492,-503)),wood=dict(fn='wash',tone='khak2',flat=.35,box=(719,284),wear=(74,60,44),cr=((-40,75),(170,22)),streak=.12,var=.05),arm=dict(fn='wash',tone='khak2',flat=.45,streak=.12)),
 'furn_com_shelf_04':_S('kshelf',2048,('leg','slant'),dict(x=1038,b=(811,-821)),wood=dict(fn='wash',tone='khak2',flat=.35,box=(1038,284),wear=(74,60,44),cr=((-40,75),(170,22)),streak=.12,var=.05),arm=dict(fn='wash',tone='khak2',flat=.45,streak=.12)),
 'furn_de_shelf_01':_S('dshelf1',1024,('end',),wood=_b('swirl'),end=_c('swirl',_z('y',-545,-474,-474,474,pitch=66),_z('y',454,524,-474,474,pitch=66),h=3.,ground=.26,lift=1.75)),
 'furn_de_shelf_02':_S('dshelf2',1024,('post','slant'),wood=_g('oldw2',streak=.3),arm=_g('oldw2',streak=.3)),
 'furn_de_bookshelf_02':_S('dbook',2048,(),wood=_b('swirl'),shelf=_c('swirl',_z('y',-1500,1500,-802,-753),_z('y',-1500,1500,-115,-67),_z('y',-1500,1500,603,652),h=3.,ground=.26,lift=1.75),peg=_b('strip')),
 'furn_com_bookshelf_01':_S('cbook',2048,('side','shelf'),dict(peak=1),wood=_g('cherr',streak=.15),back=_g('cherr',streak=.12,var=.06),trim=_g('cherr',streak=.15),carve=_c('cherr',dict(kind='scroll',ax='-y',box=(-1040,1040,1100,1240),rim=12,rows=1),dict(kind='boss',ax='-y',box=(-250,250,1090,1312),rim=10,edge=0),base='grainy',h=4.)),
 'furn_com_bookshelf_02':_S('cbook',2048,('side','shelf'),dict(peak=0),wood=_g('shel2'),back=_g('shel2',streak=.12,var=.06),trim=_g('shelf'),carve=_g('shel2')),
 'furn_com_winerack':dict(_S('winer',2048,('upf','upm','upc','dnf','dnm','dnc'),wood=_g('strip',streak=.18,var=.08),lath=_g('strip',streak=.2,var=.08),back=_g('shel2',end=1,streak=.14,var=.06)),lum=1),
 'furn_de_winerack':dict(_S('winer',2048,('upf','upm','upc','dnf','dnm','dnc'),wood=_g('oldw2',streak=.2,var=.08),lath=_g('oldw2',streak=.22,var=.08),back=_g('oldw2',end=1,streak=.16,var=.06)),lum=1),
 'furn_de_winerack_01':dict(_S('winer',2048,('upf','upm','upc','dnf','dnm','dnc'),wood=_c('shel2',_z('-y',-692,-648,-1110,1110),_z('-y',648,692,-1110,1110),_z('-y',-692,692,1068,1112),_z('-y',-692,692,-1112,-1068),h=3.,ground=.26,lift=1.75,end=1),lath=_b('swirl'),back=_b('spind',end=1)),own=1),
 'furn_redoran_shelf2_01':_S('rshelf',1024,(),dict(L=[(-431,-843),(-464,-832),(-504,-790),(-538,-665),(-567,707),(-545,776),(-507,820),(-475,833),(-67,844),(-34,833),(5,790),(40,665),(69,-707),(46,-776),(9,-820),(-23,-833)],z=(34,126),logs=(((-577,410,-46),(518,480,-46)),((-512,-312,-46),(577,-397,-46)))),top=dict(fn='adobe'),log=_g('swirl')),
 'furn_redoran_shelf1_01':_S('rshelf',2048,(),dict(L=1,z=(37,118),logs=(((-630,640,-38),(605,711,-38)),((-564,-562,-38),(664,-647,-38)))),top=dict(fn='adobe'),log=_g('swirl')),
 'furn_redoran_shelf_03':_S('rshelf',2048,(),dict(L=1,z=(37,118),logs=(((-630,640,-38),(605,711,-38)),((-564,-562,-38),(664,-647,-38)))),top=dict(fn='adobe'),log=_g('swirl')),
 'contain_chest_small_01':_S('metbox',1024,(),wood=dict(fn='iron',tone='chestm',rust=.12),dark=dict(fn='iron',tone='chestd',rust=.2),top=dict(fn='cut2',tone='chestp',base='iron',rust=.05,h=2.4,G=(dict(kind='bug',ax='+z',box=(-104,104,-72,92)),)),tab=_c('worn',dict(kind='scroll',ax='-y',box=(-41,41,-8,13),rim=1.5,rows=1),base='iron',rust=.05,h=1.)),
 'contain_com_chest_01':_S('plainchest',1024,('bd0','bd1','bd2','bd3','end','hinge','knuck','drop','rope'),wood=_g('plain2',streak=.10,var=.07),lid=_g('plain2',streak=.10,var=.16),iron=_i('black',rust=.12),rope=dict(fn='rope',tone=(112,90,64),r=20.,strands=3,pitch=80.)),
 'contain_chest_large_01':_S('altar',2048,('leg','mleg','endw','front','rx','ry'),wood=_g('post',streak=.2),end=_g('post',streak=.2,fig=60.),panel=_g('doorb',streak=.3,boards=('face',88,.5)),top=_g('doorb',streak=.3),pale=dict(fn='clay',tone=(166,164,124),rough=.6,mottle=.1,chip=.03,pit=1.),gild=dict(fn='cut2',tone='gildw',base='grainy',G=(dict(kind='egg',ax='z',box=(118,759,694,812)),dict(kind='egg',ax='z',box=(118,759,-812,-694)),dict(kind='egg',ax='z',box=(120,200,-690,690)),dict(kind='egg',ax='z',box=(677,757,-690,690)),dict(kind='egg',ax='x',box=(-456,456,722,766)),dict(kind='egg',ax='x',box=(-456,456,210,254)),dict(kind='egg',ax='x',box=(-452,-406,250,726)),dict(kind='egg',ax='x',box=(406,452,250,726))))),
 'contain_chest11':_S('openchest',2048,('wx','wy','bfx','bfy','lx','ly','hng','hnb'),wood=_g('post',streak=.18,boards=('face',118,.5)),lidw=_g('post',streak=.18,boards=('x',121.7,.5)),iron=dict(fn='iron',tone='rdark',rust=.7),black=_i('black',rust=.5)),
 'furn_crate_open_01':_S('ocrate',2048,('bx','by','bz','wx','wy'),plank=_g('grey',boards=('face',146,.5),streak=.24,low=1,gap=4.),beam=dict(fn='iron',tone='crband',rust=.16,stud=dict(c=(0,0,0),h=(457,457,410),inset=36,pitch=115,r=11))),
 'furn_crate_lid_01':_S('crlid',2048,('bx','by'),plank=_g('grey',boards=('x',146,.5),streak=.24,low=1,gap=4.),beam=dict(fn='iron',tone='crband',rust=.16,stud=dict(c=(0,0,0),h=(457,457,70),inset=36,pitch=115,r=11))),
 'contain_de_crate_logo':_S('lcrate',2048,('bx','by','bz'),plank=dict(fn='stamped',tone='crat2',box=(-82,82,-250,250),boards=('face',56,.5),gap=3.),beam=_g('crat10',streak=.14)),
 'furn_de_shack_basket_01':_S('twigs',1024,('stake','rimt','rimb'),dict(R=[(181,190,-463),(236,248,-398),(269,283,-293),(301,317,156),(338,356,276)],top=(355,373,278,18),bot=(244,257,-398,13),st=[(0,250,-399),(0,284,-293),(0,319,158),(0,345,277),(0,388,463)],zt=(-440,250),nt=70),body=dict(fn='straw',tone=(84,74,60)),twig=_g('twig',streak=.2,var=.25),stake=_g('twig',streak=.24)),
 'furn_de_shack_basket_02':_S('twigs',1024,('stake','rimt','rimb'),dict(R=[(170,164,-251),(222,214,-205),(282,272,-141),(330,319,60),(338,326,152),(346,334,228)],top=(357,344,229,17),bot=(240,231,-206,12),st=[(0,228,-210),(0,272,-141),(0,338,152),(0,316,229)],zt=(-225,205),nt=60),body=dict(fn='straw',tone=(84,74,60)),twig=_g('twig',streak=.2,var=.25),stake=_g('twig',streak=.24)),
 'furn_basket_01':_S('bowlb',2048,('hand',),body=dict(fn='weave2',tone=(112,96,66),rmax=395),rim=dict(fn='rope',tone=(104,86,60),r=17.,strands=3,pitch=70.),rope=dict(fn='rope',tone=(104,86,60),r=14.,strands=3,pitch=66.)),
 'furn_com_kegstand':_KG('shel2',_i('black',rust=.4)),'furn_de_kegstand':_KG('oldw2',_i('black',rust=.35)),
 'furn_uni_weaponrack_01':_S('wrack',1024,('wind','hook','cap'),wood=_g('weth',streak=.26,k=3.),iron=_i('black',rust=.1),cord=dict(fn='rope',tone=(122,108,66),r=5.,strands=3,pitch=26.)),
 'furn_uni_spearholder_01':_S('spearh',1024,('leg','chl'),iron=dict(fn='iron',tone='moss',rust=.28,ham=1.),dark=dict(fn='iron',tone='worn',rust=.2)),
 'contain_sack00':_S('sack0',1024,(),cloth=dict(fn='cloth',tone=(180,138,108),warm=.05,k=16.,deg=6),cord=dict(fn='rope',tone=(120,86,58),r=4.,strands=2,pitch=16.)),
 'contain_com_cupboard_01':_S('ccup',1024,('strapa','strapb','dia'),wood=_q('plain',.45,streak=.12,var=.05),top=_q('plain',.45,streak=.12,var=.05,boards=('y',149,.5)),side=_q('plain',.45,streak=.12,var=.05,boards=('z',140,.5)),iron=_i('black',rust=.12)),
 'contain_com_closet_01':_S('ccloset',2048,('bpost','bandx','strapa','strapb','keyp','ring'),wood=_q('shel3',.2,streak=.24),door=_q('shel3',.2,streak=.24,var=.12),side=_q('shel3',.2,streak=.24,boards=('face',210,.5)),dark=_q('jet',.8),iron=_i('strip0',rust=.12)),
 'contain_com_drawers_01':_S('cdraw',2048,('drawl','drawr','post','knob'),wood=_q('cherr2',.1,streak=.2,boards=('z',120,.5)),trim=_q('cherr2',.1,streak=.18),dark=_g('cherd2',streak=.14),frieze=_c('cherr2',dict(kind='star',ax='-y',box=(-880,880,474,604),rim=6,pitch=250),base='grainy',h=2.,ground=.62,lift=1.4),draw=_c('cherr2',*[dict(kind='star',ax='-y',box=(x,x+390,z-92,z+92),rim=10,pitch=190) for x in(-868,-420,30,478) for z in(222,-21,-413)],base='grainy',h=4.,ground=.62,lift=1.4)),
 'contain_com_hutch_01':_S('chutch',2048,('foot','post','hin','pull','knob','back'),wood=_q('shel3',.15,streak=.24),trim=_q('shel4',.3,streak=.16),back=_q('shel3',.15,streak=.26,var=.12),side=_q('shel3',.15,streak=.24,boards=('y',160,.5)),door=_q('door3',.4,streak=.14),panel=_q('door4',.4,streak=.10,k=3.),iron=_i('black',rust=.1)),
 'contain_de_closet_01':_S('dclos1',2048,('leg','bfr','bsd','bow','hinp','hbolt','grip','keyp','keyh','kb'),wood=_b('swirl'),skirt=_c('swirl',dict(kind='scroll',ax='y',box=(-1330,1330,-838,-640),rim=16,rows=1),dict(kind='scroll',ax='x',box=(-440,450,-838,-640),rim=16,rows=1),h=4.),crown=_c('swirl',_z('y',-1300,1300,982,1068,pitch=74),_z('x',-460,510,982,1068,pitch=74),h=3.,ground=.26,lift=1.75),orna=_c('swirl',*[dict(kind='boss',ax='-y',box=(a,a+220,b,b+220),rim=12) for a in(-352,132) for b in(-548,-318,-88)],h=4.),dark=_b('strip'),iron=_i('strip0',rust=.12)),
 'contain_de_drawers_01':_S('ddraw1',2048,('leg','bfr','bsd','rose','rosr'),wood=_b('swirl'),skirt=_c('swirl',_z('y',-985,995,-398,-318,pitch=62),_z('x',-350,360,-398,-318,pitch=62),h=3.,ground=.26,lift=1.25),crown=_c('swirl',_z('y',-985,995,556,628,pitch=56),_z('x',-350,360,556,628,pitch=56),h=3.,ground=.26,lift=1.25),draw=_c('swirl',dict(kind='boss',ax='-y',box=(-800,14,146,498),rim=22),dict(kind='boss',ax='-y',box=(0,814,146,498),rim=22),dict(kind='boss',ax='-y',box=(-834,840,-72,218),rim=20),dict(kind='boss',ax='-y',box=(-854,856,-300,-38),rim=20),h=3.,ground=.62,lift=1.08),iron=_i('strip0',rust=.12)),
 'contain_de_drawers_02':_OW('drawers_02',dict(kind='corner',ax='-y',box=(-930,884,-27,228)),dict(kind='corner',ax='-y',box=(-930,884,-349,-95)),dict(kind='corner',ax='-y',box=(-928,-62,290,530)),dict(kind='corner',ax='-y',box=(10,876,287,533))),
 'contain_de_closet_02':_OW('closet_02',dict(kind='corner',ax='-y',box=(-1100,1068,-872,-540))),
 'contain_de_desk_01':_OW('desk_01',*[dict(kind='corner',ax='-y',box=(a,a+763,-32,130)) for a in(-798,32)],F=[dict(kind='scroll',ax='-y',box=(a,a+375,514,651),rim=9,rows=1) for a in(448,27,-393,-813)]),
 'contain_de_table_01':_OW('table_01',size=1024),
 'contain_de_table_02':_OW('table_02',*[dict(kind='corner',ax='-y',box=(a,a+674,214,372)) for a in(-726,14)]),
}
for _k in PROPS: # broad wood: OpenMW gets a height map, twice as deep as measured
    if _k.startswith(('contain_', 'furn_com_bookshelf', 'furn_de_bookshelf')):PROPS[_k]['relief']=2
#SHAPES
COL=dict(r_shelf01=dict(U=[[-21,2867,0,5922,90,367,86],[-1454,2524,0,3219,120,367,86]],K=[[-1140,2275,1180,1557,15,52,8]],S=[[[(-2756,1718),(-1780,1154),(-1025,1778),(-114,1982),(-95,3240),(-1637,2827)],14,88,[5661,4213]],[[(-1204,2265),(-1198,2243),(-103,2537),(-109,2559)],9,113,[601]],[[(-1204,2265),(-1195,2234),(-100,2527),(-109,2559)],9,113,[1838]],[[(-2749,1715),(-2113,1347),(-1320,2140),(-1689,2775)],9,88,[245,3089]],[[(-2749,1715),(-2113,1347),(-1320,2140),(-1689,2775)],9,87,[833,2403]],[[(-1177,2216),(-94,2506),(-95,3240),(-1543,2852)],9,88,[3093,2261,245]],[[(-2491,1546),(-2157,1352),(-82,2550),(-72,2942)],9,95,[4118,5566]]],B=[(-2379,1516,60,[3072,2393,1883,812]),(-1492,2402,30,[812,2393,1883,3072]),(-118,2816,0,[1440,2242,3072,756]),(-1320,2491,30,[1440,2242,3072,756])]),
 r_shelf02=dict(U=[[28,2909,0,5922,90,367,86],[-1408,2515,0,3219,120,367,86]],K=[],S=[[[(-1140,2211),(-56,2501),(-58,3235),(-1506,2847)],9,88,[3089,245,2034]],[[(-2700,1662),(-2065,1294),(-1272,2087),(-1640,2722)],9,88,[3089,245,1543]],[[(-2764,1705),(-1788,1142),(-994,1811),(-61,2020),(-42,3279),(-1607,2860)],14,87,[5850,4242,3219]],[[(-1140,2211),(-56,2501),(-58,3235),(-1506,2847)],9,87,[765,2616]],[[(-2700,1662),(-2065,1294),(-1272,2087),(-1640,2722)],9,87,[765,2616]],[[(-2518,1538),(-2184,1344),(-29,2588),(-19,2981)],9,95,[4147,5755]]],B=[(-1277,2498,30,[2017,756,2608,3072]),(-1451,2351,30,[756,2608,3072,1524]),(-2338,1466,60,[2608,3070,756,1524]),(-75,2822,0,[756,2017,2608,3072])]),
 r_shelf03=dict(U=[[10,2863,0,5969,90,367,86],[-2468,1488,0,5545,150,367,86],[-1418,2532,0,3219,120,367,86]],K=[],S=[[[(-2768,1739),(-1793,1176),(-999,1845),(-65,2054),(-47,3313),(-1611,2894)],14,87,[5372,3219]],[[(-2522,1572),(-2189,1378),(-33,2622),(-23,3015)],9,95,[5277]],[[(-2725,1720),(-2090,1352),(-1297,2145),(-1665,2780)],9,87,[2616,1479,3005]],[[(-1154,2221),(-70,2512),(-72,3246),(-1520,2858)],9,87,[2446,1629,3005]],[[(-2725,1720),(-2090,1352),(-1297,2145),(-1665,2780)],9,88,[897,245]],[[(-1154,2221),(-70,2512),(-72,3246),(-1520,2858)],9,88,[245,897]]],B=[(-79,2767,0,[873,1611,2426,2989]),(-1281,2442,30,[1611,2426,2989,873]),(-1448,2400,30,[1461,2598,2989,881]),(-2336,1515,60,[2598,2989,881,1461])]),
 r_shelf04=dict(U=[[-2,2827,0,3219,90,367,86],[1463,2441,0,3219,60,367,86]],K=[],S=[[[(1113,1763),(1761,1059),(2860,1672),(1715,2818),(-149,3265),(-149,2138)],14,87,[3219]],[[(2130,1276),(2766,1644),(1706,2704),(1337,2069)],9,88,[245,2338,1586,3089]],[[(81,2412),(1164,2122),(1530,2759),(82,3147)],9,88,[245,704,2897]],[[(81,2412),(1164,2122),(1530,2759),(82,3147)],9,87,[1801,2319]]],B=[(2400,1445,120,[1569,2317,3068]),(1514,2332,150,[2317,3068,1569]),(1323,2449,150,[1784,2300,2888,694]),(122,2776,0,[2300,2888,694,1784])]),
 shelf01=dict(U=[[0,0,0,3219,90,367,86],[-1968,0,0,3219,90,367,86]],K=[[-980,-422,1,282,0,906,42]],S=[[[(-1883,-473),(-86,-473),(-86,451),(-1883,451)],9,52,[1580]],[[(-1883,-473),(-86,-473),(-86,451),(-1883,451)],9,51,[2283]],[[(-2005,-473),(30,-473),(30,451),(-2005,451)],9,51,[3213]],[[(-1892,-473),(-90,-473),(-90,450),(-1892,450)],13,52,[286]]],B=[(-101,13,0,[1570,2273]),(-1855,13,0,[1570,2273])]),
 shelf02=dict(U=[],K=[[456,-382,1,282,0,832,42],[527,-634,1,282,90,696,43]],S=[[[(-375,-462),(1288,-462),(1288,462),(-375,462)],9,51,[3057,1672]],[[(-346,-1330),(578,-1330),(578,-462),(-346,-462)],9,51,[3083,1672,990]],[[(-346,-1330),(578,-1330),(578,-462),(-346,-462)],9,52,[2364]],[[(-375,-462),(1288,-462),(1288,462),(-375,462)],9,52,[2364,991]],[[(-375,-462),(1288,-462),(1288,462),(-375,462)],13,52,[286]],[[(-346,-1330),(578,-1330),(578,-462),(-346,-462)],13,52,[286]]],B=[(1266,428,0,[975,1662,2353]),(92,-1312,90,[975,1662,2353])]),
 shelf03=dict(U=[[0,0,0,3219,90,367,69],[2294,0,0,2364,90,367,86]],K=[[1138,-382,1,282,0,1070,42]],S=[[[(69,-462),(2569,-462),(2569,462),(69,462)],9,52,[2364]],[[(69,-462),(2208,-462),(2208,462),(69,462)],9,51,[1458,762]],[[(69,-462),(2208,-462),(2208,462),(69,462)],13,52,[286]]],B=[(2177,-16,0,[2353,748,1440]),(92,-16,0,[2353,1440,748])]),
 shelf04=dict(U=[[0,0,0,3219,90,367,86]],K=[],S=[],B=[]),
 shelf05=dict(U=[],K=[[-222,-319,1,282,135,520,42]],S=[[[(90,-743),(1016,-744),(-648,917),(-646,-8)],9,52,[2364]],[[(90,-743),(1016,-744),(-648,917),(-646,-8)],9,51,[1672,979]],[[(90,-743),(1016,-744),(-646,918),(-646,-8)],13,52,[286]]],B=[(574,-741,136,[969,1654,2350]),(-635,446,136,[2350,1654,969])]),
 shelf06=dict(U=[[688,0,0,3219,90,367,86],[-730,0,0,3219,90,367,86]],K=[[-17,-422,1,282,0,631,42]],S=[[[(-644,-473),(602,-473),(602,451),(-644,451)],9,52,[1686,2487,924]],[[(-765,-473),(717,-473),(717,451),(-765,451)],9,51,[3213]],[[(-652,-473),(597,-473),(597,450),(-652,450)],13,52,[286]]],B=[(586,13,0,[1570,2273]),(-616,13,0,[1570,2273])]),
 shelf07=dict(U=[[-16,16,0,5922,90,367,86]],K=[],S=[],B=[]))
def clip_(L,n_,c):
 L=np.asarray(L,float);o=[];n_=np.asarray(n_,float)
 for i in range(len(L)):
  a,b=L[i],L[(i+1)%len(L)];da,db=a@n_-c,b@n_-c
  if da<=0:o.append(a)
  if da*db<0:o.append(a+(b-a)*da/(da-db))
 return np.array(o)
def board(name,kind,L,z0,z1,b=5.,ang=0.,seed=0):
 "Flat board from an outline, grain at angle ang."
 L=np.asarray(L,float);L=L[[i for i in range(len(L)) if np.linalg.norm(L[i]-L[i-1])>3.]]
 if np.sum(L[:,0]*np.roll(L[:,1],-1)-L[:,1]*np.roll(L[:,0],-1))<0:L=L[::-1]
 L=np.vstack([L,L[:1]]);I=inset_(L,b);q=lambda M_,z:np.stack([M_[:,0],M_[:,1],np.full(len(M_),float(z))],1);ca,sa=cos(radians(ang)),sin(radians(ang))
 uv=lambda M_:np.stack([M_[:,0]*ca+M_[:,1]*sa,-M_[:,0]*sa+M_[:,1]*ca],1)
 with part(name):
  full('w',kind,[q(I,z0),q(L,z0+b),q(L,z1-b),q(I,z1)],grain='u',even=True)
  for z,m in((z0,'a'),(z1,'b')):poly(m,kind,q(I[:-1],z),uv(I[:-1]))
def planks(name,kind,L,z0,z1,n_=2,ang=0.,gap=2.,b=5.,cuts=None,suf='',seed=0,fill=0):
 "An outline sawn into n_ boards that run along ang."
 v=np.array([-sin(radians(ang)),cos(radians(ang))]);d=np.asarray(L,float)@v;cuts=np.linspace(d.min(),d.max(),n_+1) if cuts is None else cuts
 for i in range(len(cuts)-1):
  Q=clip_(clip_(L,v,cuts[i+1]-(gap if i<len(cuts)-2 else -1)),-v,-(cuts[i]+(gap if i else -1)))
  if len(Q)>2:board(f'{name}{i}{suf}',kind,Q,z0,z1,b,ang,seed+i)
  if fill and i:
   Q=clip_(clip_(shy(L,4),v,cuts[i]+fill),-v,-(cuts[i]-fill))
   if len(Q)>2:board(f'j{name}{i}{suf}','gap',Q,z0+4,z1-3,1.,ang)
def slat(n_,kind,L,t0,t1,b=4.,ax='y',up=1):
 "Board standing upright, from its outline (across, z) between t0 and t1 along ax; up: the grain runs up."
 L=np.asarray(L,float)
 if np.sum(L[:,0]*np.roll(L[:,1],-1)-L[:,1]*np.roll(L[:,0],-1))<0:L=L[::-1]
 L=np.vstack([L,L[:1]]);I=inset_(L,b);q=lambda A,t:np.stack([A[:,0],np.full(len(A),float(t)),A[:,1]] if ax=='y' else [np.full(len(A),float(t)),A[:,0],A[:,1]],1);g=I[:-1,::-1] if up else I[:-1]
 with part(n_):
  full('w',kind,[q(I,t0),q(L,t0+b),q(L,t1-b),q(I,t1)],grain='u',even=True)
  poly('a',kind,q(I[:-1],t0),g);poly('b',kind,q(I[:-1],t1),g)
def sweep(name,kind,P_,prof,ends=(0,0)):
 "Moulding: closed section (outward, z) along a path in x, y; outward is to the right of the path. ends = how far the mitre runs on per mm outward."
 P_=np.asarray(P_,float);D_=[unit(P_[min(i+1,len(P_)-1)]-P_[max(i-1,0)]) for i in range(len(P_))];pr=np.array([*prof,prof[0]],float);o=[]
 for i,(p,d) in enumerate(zip(P_,D_)):
  n_=np.array([d[1],-d[0]]);m=-ends[0] if i==0 else ends[1] if i==len(P_)-1 else 0;xy=p+pr[:,:1]*(n_+m*d);o.append(np.column_stack([xy,pr[:,1]]))
 rings(name,kind,o,grain='v')
def tiers(name,kind,cx,cy,R_,b=4.):loft(name,kind,[(a,c,z,cx,cy) for a,c,z in R_],b)
def grow():
 "Pieces that share a place differ in length: the place is as large as the largest of them, or the longer ones run off the sheet."
 for uv,k in zip(U,S):
  for a,b in uv:isl[k]['w']=max(isl[k]['w'],float(a));isl[k]['h']=max(isl[k]['h'],float(b))
# -- the colony's shop shelves: boards from their measured footprints
def turn(a):return cos(radians(a)),sin(radians(a))
def colony():
 D_=COL[P.m];L_=lambda q:np.asarray(q,float)
 for i,(x,y,z0,z1,a,l,t) in enumerate(D_['U']):
  c,s=turn(a);f=Fr((x,y,0),(c,s,0),(-s,c,0));g=np.random.default_rng(i+3);w=[-l,-l+2*l*(.46+.08*g.uniform()),l]
  for j in(0,1):block(f'up{i}{j}','up',(w[j]+(8 if j else 0),-t+3*j,z0),(w[j+1]-(0 if j else 8),t,z1-(0 if j else 9)),9,f)
  [block(f'ju{i}{q}','gap',(w[1]-9,q-3,z0+1),(w[1]+9,q+3,z1-14),1,f) for q in(-t+13,t-10)]
 for i,(x,y,z0,z1,a,l,t) in enumerate(D_['K']):
  c,s=turn(a);f=Fr((x,y,0),(c,s,0),(-s,c,0));k=z1<600
  if k:
   for j in(0,1):block(f'kick{i}{j}','c14',(-l,-t,z0+(z1-z0)*.5*j+(2 if j else 0)),(l,t-3*j,z0+(z1-z0)*(.5+.5*j)-(0 if j else 2)),6,f)
  else:block(f'jamb{i}','c13',(-l,-t,z0),(l,t,z1),2,f)
 lv0={};mid=[np.mean(e[0],0) for e in D_['S']]
 hid=lambda i,z,h:any(0<z2-z-h<150 and all(min(c_)<=m_<=max(c_) for m_,c_ in zip(mid[i],zip(*q2))) for q2,_,_,Z2 in D_['S'] for z2 in Z2) # a level right under another board: its top is black
 for i,(q,t,h,Z) in enumerate(D_['S']):
  g=[j for j,(q0,t0,h0,_) in enumerate(D_['S']) if q0==D_['S'][i][0] and t0==t and abs(h0-h)<=1][0]
  q=L_(q);kd={9:'c9',13:'c13',14:'c14'}[t];e=np.roll(q,-1,0)-q;k=int(np.linalg.norm(e,axis=1).argmax());a=float(np.degrees(np.arctan2(e[k][1],e[k][0])))
  if h>105:
   c=q.mean(0);n_=e[k]/np.linalg.norm(e[k]);f=Fr((*c,0),(n_[0],n_[1],0),(-n_[1],n_[0],0));l=np.abs((q-c)@n_).max();[block(f'cross{i}{z}','door',(-l,-15,z),(l,15,z+h),6,f) for z in Z];continue
  for z in Z:
   v=2*hid(i,z,h);lv=lv0[g,v]=lv0.get((g,v),-1)+1
   if len(q)==6: # two wings that meet in a mitre
    if P.m=='r_shelf04':wings=((q[[0,1,2,3]],1),(q[[0,3,4,5]],2))
    else:wings=((q[[0,1,2,5]],0),(q[[2,3,4,5]],1))
    for u,(w,_) in enumerate(wings):
     e2=np.roll(w,-1,0)-w;k2=int(np.linalg.norm(e2,axis=1).argmax());a2=float(np.degrees(np.arctan2(e2[k2][1],e2[k2][0])));planks(f's{g}b{u+v}_',kd,w,z,z+h,4,a2,b=4,gap=3 if kd=='c14' else 6,fill=0 if kd=='c14' else 8,suf=f'_{lv}')
   else:
    w=np.ptp(q@np.array([-sin(radians(a)),cos(radians(a))]));n_=3 if t==13 else 2
    planks(f's{g}b{v}_',kd,q,z,z+h,n_,a,gap=8,b=5,fill=10,suf=f'_{lv}')
 for i,(x,y,a,Z) in enumerate(D_['B']):
  c,s=turn(a)
  for j,z in enumerate(Z):rod(f'peg{i}{j}','c13',[(x-45*c,y-45*s,z),(x+45*c,y+45*s,z)],24,6)
 if P.m=='r_shelf01': # the cupboard's door
  c,s=turn(15);f=Fr((-653,2404,0),(c,s,0),(-s,c,0));W_=[-565,-375,-190,0,185,380,565]
  for j in range(6):block(f'door{j}','door',(W_[j]+4,-3,646),(W_[j+1]-4,12,1906-6*(j%3)),4,f)
  for j,sg in enumerate((-1,1)):
   L=1306.;ang=radians(90-34.5*sg);u=(cos(ang)*c,cos(ang)*s,sin(ang));n_=(s,-c,0);v=np.cross(n_,u);block(f'cr{j}','door',(-L/2,-46,0),(L/2,46,14+3*j),5,Fr((-653,2404-6,1276),u,v))
  Q=curve([(-498,-30,1220),(-505,-62,1250),(-507,-74,1364),(-505,-62,1480),(-498,-30,1510)],3);rod('pull','iron',[f(*q) for q in Q],9,8)
  for z in(1210,1520):plate(f'pp{z}','iron',ring(52,60,10,3),6,Fr(f(-498,-27,z),(c,s,0),(0,0,1)),1.5)
 grow()
def cshelf():
 planks('top','wood',[(-P.x,-P.y),(P.x,-P.y),(P.x,P.y),(-P.x,P.y)],263,300,2,b=7,cuts=(-P.y,.08*P.y,P.y),gap=1.2)
 for s in(-1,1):slat(f'arm{s}','arm',runs([(240,268),(240,-292)],[(240,-300),(121,-299)],[(121,-299),(91,-290),(67,-271),(57,-234)],[(57,-234),(28,-220)],[(28,-220),(39,-123),(32,-40),(10,38),(-27,128),(-65,169),(-133,195)],[(-133,195),(-168,210),(-186,240),(-190,268)],n=2,tol=1.)+np.array([0,P.dy]) if 0 else [(y+P.dy,z) for y,z in runs([(240,-300),(121,-299)],[(121,-299),(91,-290),(67,-271),(57,-234)],[(57,-234),(28,-220)],[(28,-220),(39,-123),(32,-40),(10,38),(-27,128),(-65,169),(-133,195)],[(-133,195),(-168,210),(-186,240),(-190,268)],[(-190,268),(240,268)],n=2,tol=1.)],s*P.bx-P.hw,s*P.bx+P.hw,5,'x')
def kshelf():
 planks('top','wood',[(-P.x,-284),(P.x,-284),(P.x,284),(-P.x,284)],179,222,1,b=12)
 for i,x in enumerate(P.b):
  slat(f'leg{i}','arm',[(282,-222),(64,-186),(64,190),(282,190)],x-71,x+71,8,'x');f=4;slat(f'slant{i}','arm',[(84,-130),(84,-72),(-148,190),(-194,190)],x-57,x+57,7,'x')
def dshelf1():
 planks('top','wood',[(-805,-311),(805,-311),(805,250),(-805,250)],-200,-152,2,b=8,cuts=(-311,-40,250),gap=1.)
 Q=runs([(630,-451),(375,-478)],[(375,-478),(280,-440),(189,-387),(93,-281),(59,-174),(103,-20),(194,160),(262,322),(311,452)],[(311,452),(338,472),(375,478)],[(375,478),(630,452)],n=3,tol=2.)
 for i,x in enumerate((-548,451)):slat(f'end{i}','end',Q,x,x+77,6,'x')
def dshelf2():
 planks('top','wood',[(-812,-295),(798,-295),(798,266),(-812,266)],91,139,2,b=8,cuts=(-295,0,266),gap=1.)
 for i,(x,y,t) in enumerate(((-794,256,-1),(794,256,1))):
  rod(f'post{i}','arm',[(x,y,-197),(x,y,-176),(x,y-1,0),(x,y,170),(x,y,194)],[19,33,34,33,20],10,wob=.03,seed=4)
  block(f'slant{i}','arm',(-200,-26,-17),(200,26,17),6,Fr((x-t*24,82,34),(t*.12,.88,-.46),(1,-.13*t,0)))
def dbook():
 for i,(z,x,y,y2) in enumerate(((-778,1498,311,320),(-91,1426,264,271),(628,1398,231,237))):block(f'shelf{i}','shelf',(-x,-y,z-28),(x,y2,z+28),9)
 for i,s in enumerate((-1,1)):
  loft(f'side{i}','wood',[(46,360,-1148,s*1424,0),(49,366,-1138,s*1421,0),(47,318,-960,s*1382,1),(46,284,-777,s*1353,2),(46,262,-430,s*1322,2),(46,245,-91,s*1300,2),(45,228,260,s*1290,1),(44,217,623,s*1287,1),(44,216,1090,s*1287,2),(40,196,1148,s*1287,2)],9,grain='v')
  for j,(z,x,y) in enumerate(((-778,1395,150),(-91,1340,120),(628,1322,100))):
   for sy in(-1,1):block(f'peg{i}{j}{sy}','peg',(s*x-15+s*46,sy*y-26,z-52 if 0 else z-48),(s*x+15+s*46,sy*y+26,z+48),5)
def cbook():
 pk=P.peak;yb=285 if pk else 262;yf=-245 if pk else -268;zt=1196 if pk else 1232
 for i,s in enumerate((-1,1)):
  a,b=sorted((s*1010,s*1050));block(f'side{i}','wood',(a,yf+22,-1190),(b,yb,zt),4);a,b=sorted((s*962,s*1057));block(f'stile{i}','wood',(a,yf,-1196),(b,yf+30,zt),7);xc=s*1010;loft(f'fil{i}','trim',[(20,6,-1180,xc,yf-2),(20,6,1050 if pk else 1210,xc,yf-2)],4,grain='v')
 z=[-1190,-630,-20,590,zt-4]
 for i in range(3):block(f'back{i}','back',(-1012+i*675+(2 if i else 0),yb-24,-1190),(-1012+(i+1)*675-(0 if i==2 else 2),yb-(3 if i==1 else 0)-2,zt),3,grain=2)
 for i,zz in enumerate((583,-16,-638) if pk else (649,37,-562)):block(f'shelf{i}','wood',(-1010,(-193 if pk else -217),zz-24),(1010,yb-24,zz+24),7)
 block('floor','wood',(-1010,yf+10,-1205),(1010,yb-24,-1150),5);z0=-1340 if pk else -1304;cy=20 if pk else -3;d=0 if pk else 36;R_=[(1133,314,-1340),(1133,314,-1258),(1122,303,-1249),(1096,276,-1212),(1084,268,-1206),(1068,262,-1198),(1050,256,-1196)];tiers('plinth','trim',0,cy,[(a,c,z+d) for a,c,z in R_],6)
 if pk:
  out=lambda k,dz,lo:[(-k,lo),(-k,1242+dz),(0,1340+dz),(k,1242+dz),(k,lo)]
  slat('gable','carve',[(-1057,1088),(1057,1088),(1057,1200),(0,1296),(-1057,1200)],-296,-240,5,up=0);slat('gableb','wood',[(-1050,1180),(1050,1180),(0,1290)],-240,yb,4,up=0)
  for i,s in enumerate((-1,1)):
   e=lambda k,a,b:[(0,1340-a),(s*k,1340-a-k*.0869),(s*k,1340-b-k*.0869),(0,1340-b)]
   slat(f'roof{i}','wood',e(1128,0,42),-340,340,6,up=0);slat(f'mould{i}','trim',e(1088,42,96),-310,300,7,up=0)
  block('bead','trim',(-1057,-306,1070),(1057,-240,1092),6)
 else:
  tiers('crown','trim',0,5,[(1053,265,1200),(1056,270,1226),(1066,276,1231),(1080,288,1240),(1094,300,1262),(1106,306,1270),(1106,312,1276),(1106,312,1298),(1098,304,1304)],6)
  block('head','wood',(-964,yf+3,1150),(964,yf+28,1205),5)
def winer():
 X,Z,Y=693,1113,222;t=43
 for i,s in enumerate((-1,1)):a,b=sorted((s*(X-t),s*X));block(f'sidex{i}','wood',(a,-Y,-Z),(b,Y,Z),6)
 for i,s in enumerate((-1,1)):a,b=sorted((s*(Z-t),s*Z));block(f'cap{i}','wood',(-X+t-2,-Y+2,a),(X-t+2,Y-2,b),6)
 for i in range(3):block(f'back{i}','back',(-652+i*434.6+1,196,-1072),(-652+(i+1)*434.6-1,216-(i%2)*2,1072),3,grain=2)
 k=.699;x0=X-t+2;z0=Z-t+2
 for nm,sg,y0,C_ in(('up',1,-168,(1076,724,366,8,-357,-723,-1088)),('dn',-1,-150,(1093,736,376,12,-358,-725,-1092))):
  for i,c in enumerate(C_):
   j=min(i,6-i);half=i>3 and j<2;c=C_[j] if half else c # a short lath near a corner is the one of the opposite corner turned half round
   q=np.array([(-x0,c-sg*k*x0-18),(x0,c+sg*k*x0-18),(x0,c+sg*k*x0+18),(-x0,c-sg*k*x0+18)]);q=clip_(clip_(q,(0,1),z0),(0,-1),z0)
   if len(q)>2 and np.ptp(q[:,0])>60:
    v0=len(V);slat(f'{nm}{"cmf"[min(j,2)]}{i}','lath',q,y0,200,5,up=0)
    if half:moved(v0,lambda x,y,z:(-x,y,-z))
 grow()
def rshelf():
 L=P.L if P.L!=1 else [(-579,-1292),(-609,-1274),(-642,-1207),(-664,-1102),(-664,1103),(-643,1206),(-609,1274),(-579,1292),(179,1292),(209,1274),(242,1207),(264,1103),(264,-1102),(243,-1206),(209,-1274),(179,-1292)]
 L=np.array(L+L[:1],float);z0,z1=P.z;h=z1-z0;I=lambda d:inset_(L,d) if d else L;R_=[np.column_stack([I(d),np.full(len(L),z0+h*f)]) for d,f in((16,0),(5,.06),(0,.16),(0,.30),(7,.35),(7,.41),(0,.46),(0,.62),(7,.67),(7,.72),(1,.77),(4,.92),(16,1.))]
 with part('slab'):
  full('w','top',R_,grain='u',even=True)
  for q,m in((R_[0],'a'),(R_[-1],'b')):poly(m,'top',q[:-1],q[:-1][:,1::-1])
 for i,(a,b) in enumerate(P.logs):
  a,b=np.array(a,float),np.array(b,float);u=unit(b-a);rod(f'log{i}','log',[a,a+u*14,a+u*100,(a+b)/2+(0,0,-2),b-u*14,b],[20,52,79.5,78,79.5,66],14,wob=.02,seed=i+2)
# -- chests and crates
def moved(i0,f):
 "Bends or turns everything built since V had i0 points."
 for j in range(i0,len(V)):V[j]=tuple(f(*V[j]))
def studs(kind,L,fr,r=8,h=6):
 for x,y in L:stud(f's{len(parts)}',fr.at(x,y,0),r,h,kind,6)
def metbox():
 loft('foot','dark',[(306,166,-90,0,10),(309,169,-86,0,10),(309,169,-70,0,10),(303,163,-64,0,10)],5);loft('body','wood',[(303,163,-66,0,10),(306,167,-20,0,10),(306,167,2,0,10)],8);loft('lip','dark',[(303,163,0,0,10),(309,169,3,0,10),(309,169,9,0,10),(304,164,12,0,10)],5)
 loft('lid','wood',[(303,163,11,0,10),(307,168,14,0,10),(303,164,20,0,10),(262,145,45,0,10),(214,120,66,0,10),(206,112,67,0,10)],5);loft('rime','dark',[(210,116,60,0,10),(208,114,69,0,10),(200,109,70,0,10)],3);loft('rim','wood',[(201,109,66,0,10),(200,108,72,0,10),(160,90,89,0,10),(155,86,88,0,10)],3);loft('top','top',[(153,84,84,0,10),(152,83,89,0,10),(148,79,90,0,10)],2)
 block('tab','tab',(-43,-169,-9),(43,-156,14),2.5)
def plainchest():
 X=lambda z:580-(z+238)*.0946;Z=[-238,-128,-20,88,195]
 for s in(1,-1):
  for j in range(4):
   a,b=Z[j]+(1 if j else 0),Z[j+1]-(1 if j<3 else 0);i=len(V);slat(f'bd{j}{s}','wood',[(-X(a),a),(X(a),a),(X(b),b),(-X(b),b)],-274,-246,5,up=0);moved(i,lambda x,y,z:(s*x,s*(y+(z+238)*.097),z))
  i=len(V);slat(f'end{s}','wood',[(-244,-233),(-186,-233),(-160,-196),(-132,-168),(-82,-147),(82,-147),(132,-168),(160,-196),(186,-233),(244,-233),(204,190),(-204,190)],532,558,4,'x',up=0);moved(i,lambda x,y,z:(s*(x-(z+233)*.0467),s*y,z))
  Q=curve([(498,-170,92),(526,-134,50),(556,-66,-14),(563,0,-28),(556,66,-14),(526,134,50),(498,170,92)],3);rod(f'rope{s}','rope',[(s*x,s*y,z) for x,y,z in Q],19,10)
 block('floor','wood',(-530,-222,-145),(530,222,-120),3);planks('lid','lid',[(-548,-248),(548,-248),(548,250),(-548,250)],173,216,9,ang=90,gap=.8,b=9)
 for x in(-383,387):
  L=runs([(28,250),(28,162),(14,132)],[(14,132),(13,40),(13,-26)],[(13,-26),(30,-56),(16,-92),(0,-140)],[(0,-140),(-16,-92),(-30,-56),(-13,-26)],[(-13,-26),(-13,40),(-14,132)],[(-14,132),(-28,162),(-28,250)],n=2,tol=.8);plate(f'hinge{x}','iron',L+L[:1],9,Fr((x,0,215),(1,0,0),(0,1,0)),2.5);rod(f'knuck{x}','iron',[(x-29,250,220),(x+29,250,220)],16,10);block(f'drop{x}','iron',(x-28,244,135),(x+28,262,222),3)
  studs('iron',[(0,y) for y in(200,60,-62)],Fr((x,0,224),(1,0,0),(0,1,0)),9,6)
 L=[(-46,-250),(46,-250),(46,-216),(32,-164),(0,-154),(-32,-164),(-46,-216)];plate('hasp','iron',L+L[:1],11,Fr((1,0,215),(1,0,0),(0,1,0)),3);block('haspf','iron',(-45,-259,92),(47,-246,226),4);f=Fr((1,-257,122),(1,0,0),(0,0,1));plate('lock','iron',ring(96,104,12,3),11,f,2.5);plate('hole','iron',ring(18,46,8,3),3,f.at(0,-4,11),1.);studs('iron',[(a*36,b*40) for a in(-1,1) for b in(-1,1)],f.at(0,0,11),7,5)
def altar():
 cx=438.5
 for i,(a,b) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):
  L=[(-a*b*y,z) for y,z in ((777,0),(777,772),(446,772),(442,207),(478,184),(518,156),(536,132),(536,0))];j=len(V);slat(f'leg{i}' if a*b<0 else f'mleg{i}','wood',L,-298.5,-128.5,7,'x');moved(j,lambda x,y,z:(cx-a*x,-a*y,z))
 for s in(-1,1):
  j=len(V);slat(f'endw{s}','end',[(-132,772),(-132,166),(-113,157),(113,157),(132,166),(132,772)],738,772,3,'y',up=0);moved(j,lambda x,y,z:(cx-s*x,-s*y,z))
  j=len(V);block(f'front{s}','panel',(-272,-470,190),(-250,470,772),3,grain=2)
  for t in(-1,1):block(f'line{s}{t}','pale',(min(t*117,t*129),738,2),(max(t*117,t*129),771,108),3);block(f'lin{s}{t}','pale',(-292,min(t*523,t*537),2),(-160,max(t*523,t*537),128),3)
  for z in(207,722):block(f'rx{s}{z}','gild',(-288,-452,z),(-262,452,z+49),6)
  for y in(-429,429):block(f'ry{s}{y}','gild',(-287,y-23,256),(-262,y+23,722),6)
  block(f'sill{s}','wood',(-276,-470,160),(-120,470,206),6);moved(j,lambda x,y,z:(cx-s*x,-s*y,z))
 loft('slab','pale',[(328,824,772,cx),(334.5,830,778,cx),(334.5,830,826,cx),(328,823,834,cx)],8);loft('frame','gild',[(322,816,832,cx),(320,813,843,cx),(238,692,886,cx),(231,684,890,cx),(224,677,886,cx),(218,671,874,cx)],5)
 for i in range(5):block(f'top{i}','top',(cx-216+i*86.4+1,-668,840),(cx-216+(i+1)*86.4-1,668,877-(i%2)*2),4)
def openchest():
 for s in(-1,1):
  y=57.5+s*231;j=len(V);block(f'wx{s}','wood',(-414,-11.5,-450),(414,11.5,-113),3,grain=2);moved(j,lambda x,q,z:(s*x,y+s*q,z));j=len(V);block(f'wy{s}','wood',(-11.5,-219,-450),(11.5,219,-113),3,grain=2);moved(j,lambda x,q,z:(s*(402.5+x),57.5+s*q,z))
  for z in(-456,-190):
   j=len(V);block(f'bfx{s}{z}','iron',(-426,-252.5,z),(426,-240,z+71),3);moved(j,lambda x,q,w:(s*x,57.5+s*q,w));j=len(V);block(f'bfy{s}{z}','iron',(413,-241,z),(426,241,z+71),3);moved(j,lambda x,q,w:(s*x,57.5+s*q,w))
 block('floor','wood',(-400,-170,-448),(400,286,-424),3);f=Fr((0,-195,-113),(1,0,0),(0,.2079,.9781));block('lidb','lidw',(-426,0,104),(426,505,129),6,f,grain=1)
 for i,(a,b) in enumerate(((0,26),(479,505))):block(f'lx{i}','lidw',(-426,a,0),(426,b,105),5,f)
 for s in(-1,1):block(f'ly{s}','lidw',(s*413-13,27,0),(s*413+13,478,105),5,f);block(f'hng{s}','black',(s*228-56,-203,-157),(s*228+56,-190,-112),3);block(f'hnb{s}','black',(s*228-56,-238,-120),(s*228+56,-192,-98),4)
 L=runs([(-28,0),(28,0)],[(28,0),(43,14),(43,40)],[(43,40),(24,64),(13,76),(14,101)],[(14,101),(-14,101)],[(-14,101),(-13,76),(-24,64),(-43,40)],[(-43,40),(-43,14),(-28,0)],n=2,tol=.6);plate('hasp','black',L,12,Fr((0,-133,386),(1,0,0),(0,.9792,-.2028)),3)
 g=Fr((0,310,-148),(-1,0,0),(0,0,1));plate('lock','black',ring(86,71,12,3),9,g,2.5);rod('loop','black',[(-15,317,-140),(15,317,-140)],4,6)
def edges(x,y,z,b,h,c=5.,top=1):
 "Frame of beams round a box: along x they run through, the others stop at them."
 for s in(-1,1):
  for t in(-1,1):
   j=len(V);block(f'bx{s}{t}','beam',(-x,-y,z-h),(x,-y+b,z),c);moved(j,lambda a,q,w:(s*a,s*q,t*w) if t>0 else (-s*a,s*q,-w));j=len(V);block(f'by{s}{t}','beam',(x-b,-y+b+1,z-h),(x,y-b-1,z),c);moved(j,lambda a,q,w:(s*a,s*q,w) if t>0 else (s*a,-s*q,-w))
   if top:j=len(V);block(f'bz{s}{t}','beam',(x-b,y-b,-z+h+1),(x,y,z-h-1),c);moved(j,lambda a,q,w:((a,q),(-q,a),(-a,-q),(q,-a))[(0,3,1,2)[(s<0)*2+(t<0)]]+(w,))
def ocrate():
 edges(457,457,410,58,76)
 for s in(-1,1):j=len(V);block(f'wx{s}','plank',(-440,-445,-390),(440,-409,390),2,grain=2);moved(j,lambda a,q,w:(s*a,s*q,w));j=len(V);block(f'wy{s}','plank',(409,-408,-390),(445,408,390),2,grain=2);moved(j,lambda a,q,w:(s*a,s*q,w))
 block('floor','plank',(-410,-410,-400),(410,410,-368),2)
def crlid():
 for s in(-1,1):j=len(V);block(f'bx{s}','beam',(-457,-457,-70),(457,-381,70),6);moved(j,lambda a,q,w:(s*a,s*q,w));j=len(V);block(f'by{s}','beam',(381,-380,-70),(457,380,70),6);moved(j,lambda a,q,w:(s*a,s*q,w))
 x=[-381,-219,-73,73,219,381]
 for i in range(5):block(f'pl{i}','plank',(x[i]+1.5,-384,-54),(x[i+1]-1.5,384,55-3*(i%2)),4)
def lcrate():
 edges(457,457,457,114,114,9.);block('in','plank',(-440,-440,-440),(440,440,440),2,grain=2)
# -- baskets, kegs, racks
def twigs():
 g=np.random.default_rng(5);R_=np.array(P.R,float);k=R_[0,1]/R_[0,0];t=11.;e=R_[-1]
 O=[(0,R_[0,2])]+[(a,z) for a,b,z in R_]+[(e[0]-8,e[2]+3),(e[0]-2*t,e[2]-2)]+[(a-2*t,z+(14 if i==0 else 0)) for i,(a,b,z) in list(enumerate(R_))[-2::-1]]+[(0,R_[0,2]+14)]
 lathe('b','body',O,20,lambda x,y,z:np.stack(np.broadcast_arrays(x,y*k,z),-1))
 rad=lambda z,a:np.interp(z,R_[:,2],R_[:,0])/np.sqrt(np.cos(a)**2+(np.sin(a)/k)**2)
 for nm,(a,b,z,w) in(('rimt',P.top),('rimb',P.bot)):
  for i in range(2):
   c=i*pi;q=[((a-w*.8+w*.62*cos(9*u+c))*cos(u),(b-w*.8+w*.62*cos(9*u+c))*sin(u),z+w*.75*sin(9*u+c)) for u in np.linspace(0,2*pi,43)];rod(f'{nm}{i}','twig',q,w*.7,5,close=False)
 for i in range(6):
  u=radians(90+60*i);f=lambda z:(cos(u),sin(u),z);rows=[]
  for j,(_,r,z) in enumerate(P.st):r=r/np.sqrt((np.cos(u)*k)**2+np.sin(u)**2);rows.append((r*cos(u),r*sin(u),z,18 if j<len(P.st)-1 else 11,14 if j<len(P.st)-1 else 9))
  limb(f'stake{i}','stake',rows,2,7,up=(cos(u),sin(u),0),wob=.14,seed=3)
 for i in range(P.nt):
  z=g.uniform(*P.zt);a=g.uniform(0,2*pi);L=g.uniform(60,150);s=g.normal(0,.55)+(.0 if i%3 else 1.2);r0=rad(z,a);q=[]
  for v in(-1,-.3,.4,1):zz=np.clip(z+v*L*sin(s),*P.zt);aa=a+v*L*cos(s)/r0;r=rad(zz,aa)+(7+3*(1-v*v)-(6 if abs(v)==1 else 0));q.append((r*cos(aa),r*sin(aa),zz))
  rod(f'tw{i}','twig',q,g.uniform(3.6,6.2),3)
def bowlb():
 O=runs([(0,-102),(120,-108),(150,-106)],[(150,-106),(286,-87),(465,-46),(533,5),(572,70)],[(572,70),(556,76)],[(556,76),(512,10),(448,-32),(280,-70),(150,-88),(0,-88)],n=4,tol=1.);lathe('b','body',O,32)
 for i in range(2):rod(f'rim{i}','rim',[((570+8*cos(8*u+i*pi))*cos(u),(570+8*cos(8*u+i*pi))*sin(u),90+8*sin(8*u+i*pi)) for u in np.linspace(0,2*pi,49)],15,6,close=False)
 rod('foot','rope',[(134*cos(u),134*sin(u),-104) for u in np.linspace(0,2*pi,33)],10,6,close=False)
 for s in(-1,1):rod(f'hand{s}','rope',[(s*x,s*y,z) for x,y,z in curve([(556,-120,88),(600,-122,96),(642,-98,103),(662,-54,106),(668,0,106),(662,54,106),(642,98,103),(600,122,96),(556,120,88)],3)],16,8)
 fitbox()
def keg():
 c=310.;m=68.;H=771.;R=lambda y:574-150*np.abs((y-m)/H)**2.;n_=20;Y=np.array([-704,-694,-440,-150,220,550,830,840]);j0=len(V)
 for i in range(n_):
  h=pi/n_;t=np.array([-.985,0,.985])*h;o=[]
  for k,y in enumerate(Y):r=R(y)-(7 if k in(0,len(Y)-1) else 0);ou=np.stack([r*np.sin(t),0*t+y,r*np.cos(t)],1);ri=R(y)-46;o.append(np.vstack([ou,[(ri*sin(h*.985),y,ri*cos(h*.985)),(-ri*sin(h*.985),y,ri*cos(h*.985))],ou[:1]]))
  a=2*pi*i/n_;ca,sa=cos(a),sin(a);rings('stv'+'abcd'[(i*3+i//4)%4]+str(i),'stave',[np.stack([q[:,0]*ca+q[:,2]*sa,q[:,1],-q[:,0]*sa+q[:,2]*ca+c],1) for q in np.array(o)],grain='v')
 G=lambda y:Fr((0,y,c),(1,0,0),(0,0,1))
 for j,(y,sg) in enumerate(((-664,-1),(800,1))):
  r=R(y)-44;cuts=np.linspace(-r,r,6);C=circle(r,n=28)[:-1]
  for i in range(5):Q=clip_(clip_(C,(1,0),cuts[i+1]-1),(-1,0),-(cuts[i]+1));k=len(V);board(f'hd{j}{i}','head',Q,-9,9,4,90);moved(k,lambda x,q,z:(x,y+(i%2)*2-sg*z*-1*0+z,c+q) if 0 else (x,y-z,c+q))
 for j,y in enumerate((-396,550)):
  w=54;L_=[(R(y-w)-3,-w),(R(y-w)+9,-w+3),(R(y)+10,0),(R(y+w)+9,w-3),(R(y+w)-3,w)]
  L_=L_ if j==0 else [(r,z) for r,z in L_]
  lathe(f'hoop{j}','iron',[(r,-z) for r,z in L_[::-1]],32,G(y),orient=False)
 for j,(y,sg) in enumerate(((-668,-1),(806,1))):lathe(f'lip{j}','iron',[(R(y)-9,-24),(R(y)+9,-20),(R(y)+9,20),(R(y)-9,24),(R(y)-9,-24)],32,G(y))
 for i,x in enumerate((-571.5,569.5)):
  for y in(-530,675):block(f'post{i}{y}','wood',(x-58,y-59,-899),(x+58,y+59,899),8)
  block(f'foot{i}','dark',(x-24,-614,-842),(x+26,753,-794),6)
  for y in(-614,753):block(f'peg{i}{y}','dark',(x-13,min(y,y*.985),-868),(x+15,max(y,y*.985),-770),2) if 0 else None
 for y in(-526,674):block(f'rail{y}','dark',(-657,y-24,814),(657,y+24,863),6)
 for y in(-532,671):
  k=len(V);t=np.linspace(-1,1,9);slat(f'brace{y}','wood',[(-579,-251)]+[(579,-251),(579,-56)]+[(x,-56-26*(1-(x/430)**2)) for x in np.linspace(430,-430,9)]+[(-579,-56)],y-32,y+32,6,up=0)
 plate('boss','iron',ring(140,126,44,3),20,Fr((0,-672,-12),(1,0,0),(0,0,1)),4);body('tap','dark',[(0,8),(34,8),(38,0)],[(38,0),(34,-60),(28,-100),(34,-128),(42,-150),(42,-172)],[(42,-172),(36,-180),(0,-180)],n=12,k=2,fr=Fr((-2,-664,-12),(1,0,0),(0,0,-1)))
 body('spout','dark',[(0,38),(22,38),(26,30)],[(26,30),(17,8),(18,-40),(27,-100)],[(27,-100),(22,-115),(0,-115)],n=10,k=2,fr=Fr((-2,-776,0)));rod('key','iron',[(-108,-820,38),(-60,-795,38),(-2,-776,38),(18,-764,38)],[13,9,10,8],8)
def wrack():
 rod('pole','wood',[(0,50,-548),(0,51,-300),(1,50,0),(0,49.5,300),(0,50,548)],[33,31.5,32,31.5,33],14,wob=.03,seed=2)
 for s in(-1,1):body(f'cap{s}','iron',[(0,24),(24,24),(34,19),(36,10)],[(36,10),(35.5,-22)],[(35.5,-22),(39,-25),(39,-34),(35,-38),(30,-38)],n=16,k=3,fr=Fr((0,50,s*542),(1,0,0),(0,s,0)))
 for i,z in enumerate((0,360,-358)):
  rod(f'wind{i}','cord',[(36.5*cos(u),50+36.5*sin(u),z-26+52*u/(8*pi)) for u in np.linspace(0,8*pi,41)],7.4,5);w=z-7 if i==0 else z-8 if i==1 else z-5
  Q=curve([(0,16,w+34),(0,10,w+10),(0,2,w-18),(0,-20,w-36),(0,-48,w-33),(0,-68,w-15),(0,-80,w+6)],3);rod(f'hook{i}','iron',Q,np.interp(np.linspace(0,1,len(Q)),[0,.5,1],[9,8.5,4.5]),8);k=len(V);stud(f'tip{i}',Fr((0,-80,w+4),(1,0,0),(0,0,1)),7,7,'iron',8)
  block(f'tang{i}','iron',(-12,9,w-6),(12,18,w+40),3)
 fitbox()
def spearh():
 oc=lambda r:np.array([(r*cos(a),r*sin(a)*1.05) for a in np.linspace(0,2*pi,17)]);S=lambda r,z:np.column_stack([oc(r),np.full(17,float(z))])
 rings('base','iron',[S(r,z) for r,z in((230,-619),(238,-613),(238,-590),(228,-584),(224,-570),(212,-548),(204,-542),(190,-543),(184,-552),(180,-585))],grain='u')
 rings('collar','iron',[S(r,z) for r,z in((148,-153),(146,-150),(146,-105),(149,-102),(164,-102),(167,-106),(167,-149),(164,-153),(148,-153))],close=False,grain='u')
 for i in range(16):
  a=2*pi*i/16;u=np.linspace(0,2*pi,11);C=np.array([168*cos(a),168*1.05*sin(a),-127.5]);d=unit(np.array([-sin(a),1.05*cos(a),0]));n_=unit(np.array([cos(a),sin(a),0]));k=i%2;e=np.array([0,0,1.]) if k else n_;rod(f'chl{i}','dark',[C+n_*(1.5 if k else 1.5)+d*40*cos(v)+(e*13 if k else e*5.5+np.array([0,0,4.]))*sin(v) for v in u],5.2,5,close=False)
 for i in range(4):a=pi/2*i;c,s=cos(a),sin(a)*1.05;rod(f'leg{i}','iron',[(204*c,204*s,-556),(200*c,200*s,-520),(160*c,160*s,-152),(158*c,158*s,-140)],[14,10,9,9],8)
 rod('pole','iron',[(0,160,-150),(0,160,-60),(0,160,300),(0,160,580)],[13,10,9.5,10],8);stud('ball',Fr((0,159,592),(1,0,0),(0,1,0)),20,24,'iron',10);body('knob','iron',[(0,-24),(14,-22),(24,-12),(25,2),(18,18),(0,25)],n=12,k=2,fr=Fr((0,159,591),(1,0,0),(0,1,0)))
 Q=curve([(-128,-50,584),(-152,-62,585),(-166,-40,585),(-165,20,585),(-118,118,585),(0,162,585),(118,118,585),(165,20,585),(166,-40,585),(152,-62,585),(128,-50,584)],3);rod('arc','iron',Q,np.interp(np.abs(np.linspace(-1,1,len(Q))),[0,.8,1],[12,10,6]),8)
def sack0():
 def at(p):
  h=p[...,0];b=1-.10*np.exp(-(h/70)**2);ear=np.clip(np.abs(h)/492-.86,0,1)/.14;return np.stack([p[...,1]*b,p[...,2]*b-10*np.sin(h/210),h+0*ear],-1)
 pillow('s','cloth',486,228,122,at=at,nu=30,nv=16,pinch=.11,seed=11,lump=.10)
 for s in(-1,1):
  for t in(-1,1):rod(f'ear{s}{t}','cloth',[(t*196,0,s*446),(t*214,2,s*470),(t*226,3,s*488)],[22,17,12],8)
 for s in(-1,1):
  i=np.linspace(-1,1,33);rod(f'seam{s}','cord',[(u*205,(-1)**k*9,s*(488-62*(1-u*u)*.62)) for k,u in enumerate(i)],4,5)
 fitbox()
# -- commoners' cupboards
def strap(n_,kind,x,y,z,L,h,s=1,t=7):
 "Forged strap hinge lying on a front: from x towards s, L long, spear point at its end."
 U=[(0,-.92),(.2,-1),(.25,-.86),(.33,-.5),(.55,-.42),(.78,-.46),(.82,-.62),(.845,-1),(.90,-.72),(1,0)];L_=[(s*L*u,h*v) for u,v in U]+[(s*L*u,-h*v) for u,v in U[-2::-1]];f=Fr((x,y,z),(1,0,0),(0,0,1));plate(n_,kind,L_[::s]+[L_[::s][0]],t,f,2.)
 rod(n_+'b',kind,[(x,y-4,z-h*1.05),(x,y-4,z+h*1.05)],h*.3,8)
 for i,u in enumerate((.10,.42,.68)):stud(f'{n_}s{i}',f.at(s*L*u,0,t*.5),h*.2,4,kind,6)
def uprights(name,kind,L,t0,t1,cuts,b=4.,gap=1.5):
 "An upright outline (across, z) made of boards side by side."
 for i in range(len(cuts)-1):
  q=clip_(clip_(L,(1,0),cuts[i+1]-(gap if i<len(cuts)-2 else -1)),(-1,0),-(cuts[i]+(gap if i else -1)));slat(f'{name}{i}',kind,q,t0,t1,b)
def ccup():
 cy=16.5;loft('body','side',[(533,350,-387,0,cy),(539,356,-381,0,cy),(539,356,300,0,cy),(535,352,318,0,cy)],9);loft('lid','top',[(541,358,312,0,cy),(560,369,330,0,cy),(566,372,350,0,cy),(572,374.5,356,0,cy),(572,374.5,376,0,cy),(562,365,387,0,cy)],7)
 for i,(a,b) in enumerate(((-539,-441),(433,539))):block(f'stile{i}','wood',(a,-348,-380),(b,-300,312),5)
 for i,(a,b) in enumerate(((-380,-289),(272,311))):block(f'rail{i}','wood',(-440,-346,a),(432,-300,b),5)
 for i in range(6):a=-437+i*144.5;block(f'door{i}','wood',(a+(.6 if i%3 else 1.6),-362,-285),(a+144.5-(.6 if i%3<2 else 1.6),-318,268),4.5)
 for i,z in enumerate((130,-147)):strap(f'strapa{i}','iron',-485,-362,z,413,24,1,9);strap(f'strapb{i}','iron',480,-362,z,413,24,-1,9)
 for i,x in enumerate((-73,66)):loft(f'dia{i}','iron',[(25.5,25.5,-4),(25.5,25.5,3),(9,9,24),(5,5,26)],2,Fr((x,-363,-8),(.7071,0,-.7071),(.7071,0,.7071)))
def shy(L,d):
 L=np.asarray(L,float);L=L if np.sum(L[:,0]*np.roll(L[:,1],-1)-L[:,1]*np.roll(L[:,0],-1))>0 else L[::-1];return [tuple(q) for q in inset_(np.vstack([L,L[:1]]),d)[:-1]]
def ccloset():
 ar=lambda x0,x1,z0,h:[((x0+x1)/2-(x1-x0)/2*cos(t),z0+h*sin(t)) for t in np.linspace(0,pi,13)]
 loft('body','side',[(1150,420,-965,1,11),(1150,420,1140,1,11)],8);planks('top','door',[(-1283,-534),(1283,-534),(1283,534),(-1283,534)],1131,1169,5,gap=1.,b=8)
 loft('under','wood',[(1212,470,1112,0,0),(1236,490,1134,0,0)],6)
 slat('head','wood',[(-1206,560),*ar(-972,-111,590,440),*ar(111,972,590,440),(1206,560),(1206,1138),(-1206,1138)],-461,-330,6,up=0)
 for i,(a,b) in enumerate(((-1206,-972),(-111,111),(972,1206))):block(f'fpost{i}','wood',(a,-461,-1169),(b,-310,562),7)
 for i,(a,b) in enumerate(((-1206,-984),(-111,111),(984,1206))):block(f'bpost{i}','wood',(a,310,-1169),(b,463,1138),7)
 for s in(-1,1):
  c=np.linspace(-980,-103,6);dr=[(-980,-585),*ar(-980,-103,590,452),(-103,-585)];dr=[(-s*x if s>0 else x,z) for x,z in dr] if s<0 else [(-x,z) for x,z in dr];slat(f'gap{s}','dark',[(x*1.012,z+(6 if z>0 else 0)) for x,z in dr],-418,-404,3);uprights(f'door{s}','door',shy(dr,16),-440,-402,c if s<0 else np.sort(-c))
  for j,(a,b,o) in enumerate(((-978,-852,0),(-847,-706,12),(-701,-572,0))):
   x0,x1=(-985,-100) if s<0 else (100,985);block(f'bandf{s}{j}','door',(x0,-436-o,a),(x1,-390,b),7);block(f'bandb{s}{j}','door',(x0,400,a),(x1,440+o*.9,b),7);block(f'bandx{s}{j}','door',tuple(np.minimum((s*1160,-330,a),(s*(1180+o),320,b))),tuple(np.maximum((s*1160,-330,a),(s*(1180+o),320,b))),7)
 block('floor','wood',(-1150,-400,-985),(1150,400,-940),4)
 for i,z in enumerate((449,-261)):
  strap(f'strapa{i}','iron',-1066,-463,z,720,39,1,11);strap(f'strapb{i}','iron',1066,-463,z,720,39,-1,11)
 for i,x in enumerate((-222,229)):
  f=Fr((x,-440,128),(1,0,0),(0,0,1));plate(f'keyp{i}','iron',ring(76,64,12,3),9,f,2.5);plate(f'keyh{i}','wood',ring(11,34,8,2),3,f.at(0,-8,5),1.);studs('iron',[(a*56,b*44) for a in(-1,1) for b in(-1,1)],f.at(0,0,5),7,5)
  t=np.linspace(0,2*pi,15);xc=(-244,250)[i];rod(f'ring{i}','iron',np.stack([xc+34*np.sin(t),-456+0*t,-8-34*np.cos(t)],1),6.5,6,close=False);stud(f'boss{i}',Fr((xc,-440,30),(1,0,0),(0,0,1)),17,26,'iron',10)
def cdraw():
 cy=16;tiers('plinth','trim',0,cy,[(966,343,-699),(972,349,-693),(972,349,-628),(966,346,-612),(944,334,-600),(928,324,-582),(919,319,-560),(916,318,-548)],7)
 loft('body','wood',[(912,315,-570,0,cy),(912,315,630,0,cy)],6)
 for k,z in(('a',-218),('b',426)):tiers('led'+k,'dark',0,cy,[(915,317,z-40),(924,322,z-32),(934,326,z-22),(950,330,z-9),(953,330,z),(950,330,z+9),(934,326,z+22),(924,322,z+32),(915,317,z+40)],6)
 loft('top','trim',[(914,317,610,0,cy),(926,324,622,0,cy),(948,336,632,0,cy),(972,349,648,0,cy),(982,354,657,0,cy),(982,354,668,0,cy),(975,350,680,0,cy),(950,342,692,0,cy),(944,340,699,0,cy)],7)
 for i,(x,y) in enumerate(((-916,-290),(916,-290),(916,320),(-916,320))):block(f'post{i}','dark',(x-28,y-22,-600),(x+28,y+22,640),7)
 block('frieze','frieze',(-886,-314,468),(886,-290,610),4,grain=0)
 for i,z in enumerate((222,-21,-413)):
  for s,m in((-1,'l'),(1,'r')):
   x0,x1=sorted((s*6,s*892));f=Fr((s*449,-322,z),(1,0,0),(0,0,1));k=lambda a,b,d:loft(f'draw{m}{i}','draw',[(443,118,-18),(443,118,8),(437,112,15),(424,99,15),(416,91,6)],2,f)
   k(0,0,0)
   rod(f'knob{m}{i}','dark',[(s*449,-324,z),(s*449,-340,z),(s*449,-346,z),(s*449,-358,z),(s*449,-368,z),(s*449,-370,z)],[17,14,30,40,24,10],12)
 for s in(-1,1):loft(f'dia{s}','trim',[(172,172,-6),(172,172,2),(122,122,26),(114,114,28),(106,106,26),(62,62,8),(52,52,8)],3,Fr((s*913,9,80),(0,.7071,s*.7071),(0,-.7071*1,s*.7071)) if s>0 else Fr((s*913,9,80),(0,-.7071,.7071),(0,-.7071,-.7071)))
def chutch():
 X=-2;m=lambda z,g:[(853,394,z-60*g),(860,401,z-46*g),(884,418,z-33*g),(910,440,z-20*g),(932,456,z-10*g),(939,461,z),(939,461,z+9*g),(930,452,z+18*g),(910,430,z+26*g),(899,419,z+33*g)]
 for i,(x,y) in enumerate(((-828,-346),(824,-346),(824,347),(-824,347))):rod(f'foot{i}','trim',[(x,y,z) for z in(-1122,-1117,-1090,-1058,-1034,-1016,-1002)],[42,49,64,73,68,50,54],12)
 tiers('base','trim',X,0,[(a,c,z) for a,c,z in m(-975,-1)][::-1],7);loft('body','side',[(848,388,-925,X,0),(848,388,-205,X,0)],5);tiers('cap','wood',X,0,m(-182,1),7)
 for i,(x,y) in enumerate(((-870,-400),(870,-400),(872,403),(-872,401))):block(f'post{i}','trim',(x-23,y-25,-940),(x+23,y+25,-190),8)
 for s,(x0,x1) in((-1,(-848,-18)),(1,(12,844))):
  cx=(x0+x1)/2;block(f'draw{s}','door',(x0+3,-404,-404),(x1-3,-385,-222),4);f=Fr((cx,-405,-313),(1,0,0),(0,0,1));loft(f'dpan{s}','panel',[(330,56,-4),(326,52,6),(322,48,7)],3,f)
  for j,(a,b,c,d) in enumerate(((x0+3,x0+118,-895,-412),(x1-118,x1-3,-895,-412),(x0+119,x1-119,-895,-815),(x0+119,x1-119,-482,-412))):block(f'fr{s}{j}','door',(a,-406,c),(b,-385,d),4)
  w=(x1-x0)/2-124;L=[(-w,-168),(w,-168),(w,100)]+[(w*(1-t)-(.0),100+44*sin(pi*(.12+.38*t))-16) for t in np.linspace(0,1,7)[1:]]+[(-w*t,100+44*sin(pi*(.12+.38*(1-t)))-16) for t in np.linspace(0,1,7)[1:-1]]+[(-w,100)]
  slat(f'pan{s}','panel',[(cx+a*1.0,-645+b) for a,b in L],-397,-385,3);slat(f'pin{s}','panel',[(cx+a*.80,-643+b*.76) for a,b in L],-410,-396,7)
  h=s*382+(1 if s>0 else -22);Q=curve([(h-105,-404,-338),(h-88,-416,-342),(h-44,-430,-352),(h+44,-430,-352),(h+88,-416,-342),(h+105,-404,-338)],2);rod(f'pull{s}','iron',Q,8.5,8)
  for t in(-1,1):plate(f'pull{s}{t}r','iron',ring(18,24,8,3),5,Fr((h+t*105,-405,-338),(1,0,0),(0,0,1)),1.5)
  k=(-100,72)[s>0];plate(f'knobr{s}','iron',ring(20,30,8,3),5,Fr((k,-407,-613),(1,0,0),(0,0,1)),1.5);rod(f'knob{s}','iron',[(k,-406,-613),(k,-411,-613),(k,-417,-613),(k,-419,-613)],[9,8,17,10],10)
  for j,z in enumerate((-512,-768)):x=s*764;block(f'hin{s}{j}','iron',(x-30,-411,z-41),(x+30,-402,z+41),2);rod(f'hinb{s}{j}','iron',[(x+s*30,-409,z-41),(x+s*30,-409,z+41)],7,8);studs('iron',[(0,-24),(0,24)],Fr((x,-411,z),(1,0,0),(0,0,1)),7,4)
 S_=runs([(370,-160),(-367,-160)],[(-367,-160),(-300,-150),(-215,-120),(-150,-76),(-60,-10),(16,84),(74,220),(110,368),(131,520),(136,669),(136,860),(134,994)],[(134,994),(104,1008),(92,1033),(94,1060),(99,1078)],[(99,1078),(141,1092)],[(141,1092),(370,1092)],[(370,1092),(370,-160)],n=2,tol=1.5)[:-1]
 for i,x in enumerate((-830,832)):slat(f'side{i}','wood',S_,x-18.5,x+18.5,5,'x')
 for i in range(5):z=-150+i*250;block(f'back{i}','back',(-815,334,z+1),(815,357,z+249),3,grain=0)
 for i,(z,y) in enumerate(((668,159),(258,84))):block(f'shelf{i}','wood',(-815,y,z-15),(815,338,z+15),6)
 loft('top','wood',[(868,132,1086,2,256),(880,140,1094,2,255),(892,146,1104,2,254),(897,150,1110,2,254),(897,150,1118,2,254),(890,144,1122,2,254)],5)
# -- the dark elves' cupboards, drawers and tables
def along_(Q,t):
 Q=curve(Q,5) if len(Q)>2 else np.asarray(Q,float);d=np.append(0.,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1)));return np.array([np.interp(t*d[-1],d,Q[:,i]) for i in range(3)])
def warped(name,kind,E_,h,ins,n_=1,m=9,gap=1.2):
 "Hewn board that is nowhere straight: E_ = front and back edge from left to right, left and right edge from front to back, as points of the outermost line; h half thickness, ins how far the edge is chamfered, n_ planks."
 F,B,L_,R_=E_;c=[np.asarray(q,float) for q in(F[0],F[-1],B[0],B[-1])]
 S=lambda s,t:(1-t)*along_(F,s)+t*along_(B,s)+(1-s)*along_(L_,t)+s*along_(R_,t)-((1-s)*(1-t)*c[0]+s*(1-t)*c[1]+(1-s)*t*c[2]+s*t*c[3])
 e=ins/np.linalg.norm(c[1]-c[0]);st=[0,e,*np.linspace(0,1,m)[1:-1],1-e,1]
 for i in range(n_):
  o=[]
  for j,s in enumerate(st):
   a,b=S(s,i/n_),S(s,(i+1)/n_);u=unit((b-a)*(1,1,0));k=.3 if j in(0,len(st)-1) else 1;z=np.array([0,0,h*k])
   lo=[(ins,-1),(0,-.3),(0,.3),(ins,1)] if i==0 else [(gap+3,-1),(gap,-.86),(gap,.86),(gap+3,1)];hi=[(ins,1),(0,.3),(0,-.3),(ins,-1)] if i==n_-1 else [(gap+3,1),(gap,.86),(gap,-.86),(gap+3,-1)]
   q=[a+u*d+z*w for d,w in lo]+[b-u*d+z*w for d,w in hi];o.append(q+q[:1])
  rings(f'{name}{i}' if n_>1 else name,kind,np.array(o)[:,::-1],grain='v')
def abase(fx,fy,hx,hy,z0,z1,Fq,Sq):
 "Splayed bracket feet with a hewn arch between each two."
 H=z1-z0
 for i,(a,b) in enumerate(((-1,-1),(1,-1),(1,1),(-1,1))):loft(f'leg{i}','wood',[(hx*k,hy*q,z0+H*t,a*fx*u,b*fy*v) for k,q,t,u,v in((.97,.94,0,1,1),(1,1,.03,1,1),(.98,.97,.12,1,.99),(.70,.86,.26,1.03,.95),(.50,.92,.5,1.035,.88),(.44,1.05,.78,1.01,.85),(.46,1.15,1.,.99,.84))],9,grain='v')
 for s in(-1,1):
  Q=[(-x,s*y,z,a,b) for x,y,z,a,b in Fq[::-1]]+[(x,s*y,z,a,b) for x,y,z,a,b in Fq];limb(f'bfr{s}','wood',Q,2,8,(0,0,1),.02,3,5.)
  Q=[(s*x,-y,z,a,b) for x,y,z,a,b in Sq[::-1]]+[(s*x,y,z,a,b) for x,y,z,a,b in Sq];limb(f'bsd{s}','wood',Q,2,8,(0,0,1),.02,4,5.)
def fb(a,f,b,z,cx=5):return (a,(b-f)/2,z,cx,(b+f)/2)
def bail(n_,kind,x,y,zb,zt,out):
 "Upright grip, bent like a branch."
 h=zt-zb;Q=curve([(x,y,zb),(x+4,y-.35*out,zb+.12*h),(x+2,y-.9*out,zb+.45*h),(x-2,y-out,zb+.68*h),(x,y-.55*out,zb+.9*h),(x,y+4,zt)],2);rod(n_,kind,Q,np.interp(np.linspace(0,1,len(Q)),(0,.15,.6,1),(13,20,28,12)),8)
def lockp(i,x,y,z,w=58,h=57):
 f=Fr((x,y,z),(1,0,0),(0,0,1));plate(f'keyp{i}','iron',ring(w,h,13,3),9,f,2.5);plate(f'keyh{i}','dark',ring(9,26,7,2),3,f.at(0,-4,5),1.)
def dclos1():
 H=-440.;ln=lambda z:(z+530)*.0412
 abase(1353,513,157,58,-1140,-900,[(0,440,-948,30,52),(415,446,-960,30,54),(873,474,-1022,44,54),(1240,506,-1098,46,40)],[(1356,0,-945,66,46),(1356,150,-957,72,48),(1378,310,-998,78,46),(1382,455,-1062,64,44)])
 loft('foot','wood',[fb(1420,-502,512,-925),fb(1438,-512,523,-920),fb(1456,-524,535,-904),fb(1458,-526,536,-888),fb(1448,-518,528,-874),fb(1412,-490,500,-862)],9)
 loft('skirt','skirt',[fb(1404,-483,493,-864),fb(1386,-474,486,-820),fb(1344,-448,466,-660),fb(1326,-440,458,-606)],8)
 loft('body','wood',[fb(1324,-390,456,-612),fb(1322,-388,457,-530),fb(1290,-362,456,200),fb(1263,-332,455,890)],8);loft('head','wood',[fb(1264,-384,455,880),fb(1263,-384,455,972)],6)
 loft('crown','crown',[fb(1263,-384,455,970),fb(1312,-436,486,1078)],6);loft('lip','wood',[fb(1312,-436,486,1074),fb(1330,-452,502,1090),fb(1340,-459,509,1104),fb(1340,-459,509,1118),fb(1328,-450,500,1132),fb(1310,-436,486,1140)],8)
 for s in(-1,1):
  i=len(V);slat(f'post{s}','wood',[(5+s*1134,-612),(5+s*1321,-612),(5+s*1262,886),(5+s*1118,886)],H,-380,7);slat(f'door{s}','wood',[(s*88,-592),(s*1128,-592),(s*1112,880),(s*600,922),(s*88,936)],-444,-395,6);moved(i,lambda x,y,z:(x,y+ln(z),z))
  i=len(V);slat(f'orna{s}','orna',[(s*118,-575),(s*366,-575),(s*366,905),(s*118,918)],-452,-440,5);moved(i,lambda x,y,z:(x,y+ln(z),z))
  Q=[(s*(84+930*cos(t)*(1-.05*sin(2*t)**2)),0,190+(612+20*cos(3*t))*sin(t)) for t in np.linspace(-pi/2,pi/2,17)];Q=[(x,-452+ln(z)-6*sin(j*pi/16),z) for j,(x,_,z) in enumerate(Q)];limb(f'bow{s}','iron',[(*q,24+15*sin(j*pi/16),13) for j,q in enumerate(Q)],1,8,(0,-1,0),.03,2,3.)
  i=len(V);block(f'hinp{s}','iron',(min(s*985,s*1092),-460,-32),(max(s*985,s*1092),-436,416),5);rod(f'hbolt{s}','iron',[(s*1098,-448,-34),(s*1098,-448,418)],13,8);moved(i,lambda x,y,z:(x,y+ln(z),z))
  for z in(20,360):stud(f'kb{s}{z}',Fr((s*1036,-459+ln(z),z),(1,0,0),(0,0,1)),17,9,'iron',8)
  bail(f'grip{s}','iron',s*270,-450+ln(200),60,382,66);lockp(s,s*270,-450,2)
 i=len(V);block('mid','dark',(-82,-446,-606),(82,-380,980),8);moved(i,lambda x,y,z:(x,y+ln(z),z))
def ddraw1():
 yf=lambda z:float(np.interp(z,(-300,204,441,560),(-279,-223,-213,-222)))
 abase(929,350,111,53,-695,-450,[(0,290,-478,26,34),(177,298,-486,27,40),(520,316,-550,38,34),(850,346,-640,42,34)],[(934,0,-478,42,28),(934,80,-481,46,30),(950,208,-528,54,30),(950,310,-600,46,34)])
 loft('foot','wood',[fb(950,-334,344,-474),fb(970,-347,357,-470),fb(988,-359,369,-456),fb(990,-361,371,-440),fb(980,-352,362,-424),fb(942,-325,336,-410)],7);loft('skirt','skirt',[fb(939,-322,333,-410),fb(916,-301,333,-354),fb(895,-279,333,-298)],6)
 loft('body','wood',[fb(895,-268,333,-302),fb(868,-240,331,-60),fb(837,-212,330,204),fb(836,-202,330,441),fb(846,-214,330,552)],7);loft('crown','crown',[fb(845,-222,330,550),fb(864,-237,331,634)],6);loft('lip','wood',[fb(864,-237,331,631),fb(878,-246,341,642),fb(890,-256,351,656),fb(890,-256,351,672),fb(880,-248,343,686),fb(864,-237,331,695)],7)
 sh=lambda n_,L:(lambda i:(slat(n_,'wood',L,-22,20,5,up=n_[0]!='r'),moved(i,lambda x,y,z:(x,y+yf(z),z))))(len(V))
 for s in(-1,1):sh(f'post{s}',[(5+s*a,z) for a,z in((882,-300),(893,-300),(866,-60),(835,204),(834,441),(844,556),(818,556),(822,204))])
 for i,(z0,z1) in enumerate(((522,556),(212,240),(-46,-18))):sh(f'r{i}',[(-845,z0),(855,z0),(855,z1),(-845,z1)])
 for k,(x0,x1,z0,z1,y) in enumerate(((-822,-8,126,520,-247),(-2,836,126,520,-247),(-852,858,-92,238,-273),(-874,875,-318,-18,-301))):
  i=len(V);zc=(z0+z1)/2;loft(f'draw{k}','draw',[((x1-x0)/2-2*(k<2),(z1-z0)/2,-30),((x1-x0)/2-2*(k<2),(z1-z0)/2,-4),((x1-x0)/2-10,(z1-z0)/2-9,5),((x1-x0)/2-15,(z1-z0)/2-14,6)],4,Fr(((x0+x1)/2,y+6,zc),(1,0,0),(0,0,1)));moved(i,lambda q,w,z:(q,w+(z-zc)*.105,z))
 for k,(x,z,y) in enumerate(((-394,329,-247),(403,329,-247),(-386,85,-273),(379,85,-273),(-392,-158,-301),(394,-158,-301))):
  f=Fr((x,y,z),(1,0,0),(0,0,1));rod(f'rose{k}','iron',[f(0,0,t) for t in(-4,4,9,16,30,38,41)],[34,40,33,15,17,12,4],12);t=np.linspace(0,2*pi,13);rod(f'rosr{k}','iron',[f(24*np.sin(a),-14-24*np.cos(a),34-6*np.cos(a)) for a in t],4.5,6,close=False)
DE=dict(
 drawers_02=dict(legs=[[(1106,-400,-713,58,42),(1106,-400,-612,88,64),(1080,-406,-441,52,38),(1012,-413,53,60,46),(979,-393,641,39,29)],[(-1100,-400,-713,56,42),(-1100,-400,-612,88,64),(-1112,-394,-360,50,36),(-1068,-408,-76,58,42),(-1009,-400,641,39,29)],[(1106,405,-713,46,34),(1106,404,-612,68,50),(1072,403,-455,55,40),(1051,374,141,66,48),(979,368,641,39,28)],[(-1100,404,-713,62,44),(-1099,404,-612,95,70),(-1063,394,-144,60,44),(-1036,380,141,50,38),(-1009,368,641,39,29)]],
  tops=[(36,22,5,[[(-1103,-448,658),(-266,-439,626),(665,-467,678),(1062,-439,658)],[(-1107,430,658),(-635,458,677),(214,427,630),(1083,455,658)],[(-1103,-448,658),(-1153,-127,624),(-1107,430,658)],[(1062,-439,658),(1104,2,648),(1083,455,658)]]),(36,20,1,[[(-1125,-429,-466),(-625,-467,-484),(224,-436,-437),(1104,-421,-466)],[(-1093,439,-466),(-257,429,-433),(675,458,-485),(1104,414,-466)],[(-1125,-429,-466),(-1143,118,-431),(-1093,439,-466)],[(1104,-421,-466),(1114,-11,-455),(1104,414,-466)]])],
  body=[(1077,404,-446,-3,-8),(1036,404,133,-5,-8),(1000,404,639,-6,-8)],drw=[(-954,-36,264,556,-439),(-16,902,261,559,-439),(-956,910,-53,254,-439),(-956,910,-375,-68,-439)],kn=[(-496,411),(451,411),(-496,106),(451,106),(-496,-214),(451,-214)],kr=(55,57,-439,35)),
 closet_02=dict(legs=[[(1234,-360,-1133,58,56),(1234,-360,-1097,66,64),(1215,-368,-390,38,38),(1164,-373,421,47,47),(1140,-353,1082,28,29)],[(-1230,-360,-1133,56,56),(-1230,-360,-1097,64,64),(-1234,-354,-391,40,34),(-1202,-368,518,46,42),(-1162,-360,1082,28,29)],[(1234,444,-1133,44,44),(1234,444,-1097,50,50),(1210,443,-776,42,42),(1194,414,483,48,48),(1140,408,1082,28,29)],[(-1229,444,-1133,62,62),(-1229,444,-1097,70,70),(-1202,434,-212,44,44),(-1182,420,760,36,36),(-1162,408,1082,28,29)]],
  tops=[(26,14,5,[[(-1235,-408,1094),(-615,-399,1071),(909,-427,1109),(1202,-399,1094)],[(-1235,470,1094),(-886,498,1108),(576,467,1074),(1217,494,1094)],[(-1235,-408,1094),(-1268,-87,1070),(-1235,470,1094)],[(1202,-399,1094),(1233,42,1087),(1217,494,1094)]])],
  body=[(1213,404,-1008,-3,32),(1213,404,-924,-3,32),(1184,404,78,-3,32),(1155,404,1081,-4,32)],drw=[(-1123,1090,-892,-519,-418)],kn=[],kr=0),
 desk_01=dict(legs=[[(864,-369,-753,54,45),(864,-369,-681,84,69),(900,-400,-388,47,39),(888,-385,215,34,29)],[(-856,-369,-753,54,44),(-856,-369,-681,82,68),(-904,-386,-501,72,42),(-872,-392,215,34,29)],[(864,379,-753,42,34),(864,379,-681,64,53),(892,412,-382,52,42),(888,376,215,34,28)],[(-857,379,-753,58,48),(-857,379,-681,90,74),(-876,403,-346,57,47),(-872,376,215,34,29)]],
  tops=[(26,14,5,[[(-958,-440,227),(-214,-431,204),(610,-459,241),(962,-431,227)],[(-958,438,227),(-540,466,240),(211,435,206),(980,462,227)],[(-958,-440,227),(-999,-119,202),(-958,438,227)],[(962,-431,227),(999,10,219),(980,462,227)]]),(26,13,1,[[(-881,-412,-104),(-40,-415,-127),(548,-430,-104),(864,-403,-104)],[(-881,409,-104),(-267,428,-125),(864,406,-104)],[(-881,-412,-104),(-900,165,-129),(-881,409,-104)],[(864,-403,-104),(900,-269,-112),(864,406,-104)]]),(25,13,2,[[(-935,109,722),(-214,89,728),(610,90,714),(943,118,722)],[(-935,416,722),(-540,413,711),(211,457,701),(962,441,722)],[(-935,109,722),(-930,262,720),(-935,416,722)],[(943,118,722),(956,280,722),(962,441,722)]])],
  body=[(855,388,-105,0,0),(885,404,213,16,0)],drw=[(7,820,-57,155,-431),(-823,-10,-55,154,-431)],kn=[(-418,50),(382,50)],kr=(48,40,-431,35),
  drw2=[(438,833,504,661,129),(17,412,504,661,129),(-403,-8,504,661,129),(-823,-429,504,661,129)],kn2=[(636,583),(215,583),(-206,583),(-629,583)],kr2=(44,30,129,26)),
 table_01=dict(legs=[[(445,-299,-438,44,53),(446,-300,-366,68,82),(393,-318,-244,44,52),(362,-324,110,58,69),(368,-332,368,42,46)],[(-446,-350,-438,44,52),(-446,-350,-366,68,84),(-400,-360,-186,42,46),(-404,-372,17,53,63),(-366,-339,368,42,47)],[(408,368,-438,34,40),(408,368,-366,52,62),(396,351,-254,48,58),(362,365,172,60,66),(350,360,368,42,46)],[(-392,372,-438,47,56),(-382,372,-366,73,88),(-380,343,-32,47,55),(-355,328,172,44,52),(-388,367,368,42,47)]],
  tops=[(35,25,4,[[(-481,-454,399),(51,-483,388),(451,-454,399)],[(-481,465,399),(-258,449,403),(-107,483,383),(451,465,399)],[(-481,-454,399),(-503,-161,403),(-481,465,399)],[(451,-454,399),(478,132,403),(451,465,399)]])],
  body=[(392,364,63,-14,-4),(382,362,369,-14,-4)],drw=[(-298,285,131,330,-381)],kn=[(-1,240)],kr=(40,31,-381,38)),
 table_02=dict(legs=[[(876,-396,-509,58,53),(876,-396,-438,86,79),(850,-406,-144,50,46),(774,-390,458,31,29)],[(-867,-397,-509,65,60),(-867,-398,-438,86,80),(-858,-392,-258,74,52),(-794,-397,458,30,29)],[(876,408,-509,46,43),(877,408,-438,68,62),(842,406,-138,58,54),(774,372,458,31,28)],[(-868,408,-509,60,56),(-868,408,-438,94,86),(-832,395,-102,59,55),(-794,371,458,30,29)]],
  tops=[(25,14,5,[[(-913,-488,470),(-218,-478,447),(552,-509,485),(881,-478,470)],[(-913,479,470),(-522,509,484),(179,475,450),(898,505,470)],[(-913,-488,470),(-950,-135,446),(-913,479,470)],[(881,-478,470),(915,7,463),(898,505,470)]]),(25,13,1,[[(-841,-412,152),(-523,-434,138),(212,-436,133),(819,-424,152)],[(-841,407,152),(-167,430,172),(502,422,138),(836,393,152)],[(-841,-412,152),(-870,5,159),(-841,407,152)],[(819,-424,152),(871,-124,177),(836,393,152)]])],
  body=[(817,390,139,-2,-5),(789,404,457,-3,-5)],drw=[(-11,714,187,399,-436),(-751,-27,189,397,-436)],kn=[(-390,294),(323,294)],kr=(43,40,-436,35)))
def fronts(n_,D_,K,kr):
 for i,(x0,x1,z0,z1,y) in enumerate(D_):a,c=(x1-x0)/2,(z1-z0)/2;loft(f'{n_}{i}','draw',[(a,c,-36),(a,c,-33),(a-22,c-21,-3),(a-26,c-25,0)],3,Fr(((x0+x1)/2,y,(z0+z1)/2),(1,0,0),(0,0,1)))
 for i,(x,z) in enumerate(K):
  a,c,y,o=kr;f=Fr((x,y,z),(1,0,0),(0,0,1));t=np.linspace(0,2*pi,17);L=((.45,-3),(.42,o*.25),(1,o*.42),(1,o*.66),(.62,o*.95),(.2,o))
  rings(f'{n_}k{i}','knob',[f(a*r*(1-.13*np.cos(4*t)**2*(r>.5))*np.cos(t),c*r*(1-.13*np.cos(4*t)**2*(r>.5))*np.sin(t),np.full(17,q)) for r,q in L],grain='u')
def olddesk():
 D_=DE[P.m]
 for i,L in enumerate(D_['legs']):limb(f'leg{i}','leg',L,1,10,(0,1,0),.05,i+2,2.6,.10)
 for i,(h,ins,n_,E_) in enumerate(D_['tops']):warped(f'top{i}','top',E_,h,ins,n_)
 loft('body','body',D_['body'],8);fronts('draw',D_['drw'],D_['kn'],D_['kr'])
 if P.m=='desk_01':
  for i,x in enumerate((-866,879)):slat(f'side{i}','leg',[(-56,216),(388,216),(388,702),(148,702),(134,620),(120,537),(84,440),(51,358),(6,290),(-30,250)],x-20.5,x+20.5,6,'x')
  block('box','body',(-846,160,466),(858,362,696),5);block('backb','body',(-846,314,218),(858,375,470),5);fronts('dtop',D_['drw2'],D_['kn2'],D_['kr2'])
 if P.m=='closet_02':
  y0=-413;AR=lambda t:(1094*np.sign(cos(t))*abs(cos(t))**1.08,370+672*sin(t)**1.05)
  slat('frame','body',[(-1135,-512),(1105,-512),(1105,372),*[(1.03*x-14,1.02*z) for x,z in map(AR,np.linspace(.06,pi-.06,17))],(-1135,372)],-386,-370,4)
  for s in(-1,1):
   for j in range(5):
    a0,a1=[radians(a) for a in((0,21,40,57,74,90)[j],(0,21,40,57,74,90)[j+1])];am=(a0+a1)/2;o=(0,-512)
    T=[AR(t) for t in np.linspace(0,pi/2,60)];T=[(1080,-512)]+[(min(x,1080),z) for x,z in T];W=[(x*.985,z*.985) for x,z in T if a0<=np.arctan2(z-o[1],x)<=a1]
    e=lambda a:min((abs(np.arctan2(z-o[1],x)-a),x*.985,z*.985) for x,z in [(1080,-512+k*30) for k in range(30)]+T)[1:]
    L=[(8+30*cos(am),-504+30*sin(am)),e(a0),*W[::4],e(a1)];L=[(max(x,9),max(z,-508)) for x,z in L];ca,sa=cos(pi/2-am),sin(pi/2-am);L=[(x*ca-(z+512)*sa,x*sa+(z+512)*ca) for x,z in L]
    i=len(V);slat(f'fan{s}{j}','leg',L,y0,-380,4);moved(i,lambda x,y,z:(s*(x*ca+z*sa),y if s>0 else -793-y,-512-x*sa+z*ca))
   for j,z in enumerate((465,-238)):
    H=[(1088,64),(1020,51),(950,85),(883,128),(790,150),(700,162),(745,120),(764,84),(709,48),(559,41),(520,72),(480,98),(400,50),(236,0)];Q=[(s*(x-8),h) for x,h in H]+[(s*(x-8),-h) for x,h in H[-2::-1]];Q=Q[::s];plate(f'fish{s}{j}','iron',Q+Q[:1],13,Fr((0,-418,z),(1,0,0),(0,0,1)),4)
    k=s*(1025 if s<0 else 994);block(f'hinp{s}{j}','iron',(k-94,-440,z-72),(k+94,-404,z+72),6);rod(f'hbolt{s}{j}','iron',[(s*1086,-428,z-74),(s*1086,-428,z+74)],15,8)
    for q in(-44,44):stud(f'kb{s}{j}{q}',Fr((k-s*30,-440,z+q),(1,0,0),(0,0,1)),13,8,'iron',8)
   c=(-179,149)[s>0];H=runs([(-37,416),(37,416)],[(37,416),(70,390),(120,330),(163,231)],[(163,231),(140,130),(104,20),(93,-73)],[(93,-73),(60,-150),(0,-211)],[(0,-211),(-60,-150),(-93,-73)],[(-93,-73),(-104,20),(-140,130),(-163,231)],[(-163,231),(-120,330),(-70,390),(-37,416)],n=2,tol=2.);plate(f'shield{s}','iron',H,14,Fr((c,-420,0),(1,0,0),(0,0,1)),5);bail(f'grip{s}','iron',c,-430,-38,334,56)
   lockp(s,c,-432,-105,30,40);x=(-556,539)[s>0];limb(f'bar{s}','leg',[(x-172,-416,-690,20,10),(x-140,-440,-690,26,14),(x-90,-466,-690,29,13),(x+90,-466,-690,29,13),(x+140,-440,-690,26,14),(x+172,-416,-690,20,10)],1,8,(0,-1,0),.05,3,3.5)
