"""Paint of the second build: the shell takes its hides from the pattern, the other parts have finishes of their own."""
import os,numpy as np,cv2 as cv
import folders
W=folders.S(folders.WORK);sat=lambda x:np.clip(x,0,1);CX=-20.5;CV={}
FIN={k:dict(fn=k+'2') for k in('torso','cap','thong','strap','ring','clasp','bronze','gold','claw','pearl','wrap','pouch','flap','bind','scarf','scarfin')}
def canvas():
    if not CV:
        Z=np.load(W+('canvas.npz' if os.environ.get('CUIRASS_FULL')=='1' else 'draft.npz'));CV.update({k:Z[k].astype('f') for k in Z.files});q=CV['H'].shape[1]/420/2.7;CV['q']=q;CV['D']=CV['H']-cv.GaussianBlur(CV['H'],(0,0),4.5*q)
    return CV
def near(x,on):
    "Fills what lies beside the island with its nearest paint, so slopes at the rim stay true."
    if on.all() or not on.any():return x
    _,l=cv.distanceTransformWithLabels(np.uint8(~on),cv.DIST_L2,3,labelType=cv.DIST_LABEL_PIXEL);v=np.zeros((l.max()+1,)+x.shape[2:],x.dtype);v[l[on]]=x[on];return v[l]
def where(p):
    "Pattern place of every texel, along the ray from the body's axis."
    x,y,z=p.x-CX,p.y,p.z;a=np.degrees(np.arctan2(x,-y));k=np.hypot(x,y);v=np.where(z<=20,z,20+2.2*np.degrees(np.arctan2(z-20,k)));return a,v
def pick(p,names,a,v):
    c=canvas();q=c['q'];x=((a+210)*2.7*q-.5).astype('f');y=((142-v)*q-.5).astype('f');o=[]
    for n in names:
        t=c[n];s=p.shape;B=30000;o.append(np.concatenate([np.concatenate([cv.remap(t,x[i:i+B,j:j+B],y[i:i+B,j:j+B],cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE) for j in range(0,s[1],B)],1) for i in range(0,s[0],B)],0))
    return o
def bind(ns):
    "Puts the finishes into the painter's own namespace."
    G=ns;n,mix,soil,lin,look_up,table,rel,metal,dirt,step=[G[k] for k in('n','mix','soil','lin','look_up','table','rel','metal','dirt','step')]
    def nz(p,seed,mu,mv,u=None,v=None):return look_up(table(seed,256,256,4.,4.),(p.su if u is None else u)*8/mu+91,(p.sv if v is None else v)*8/mv+37).astype('f')
    def soil_(p):q=soil(p);q.low=0*q.low;q.grime=sat(p.crease*.9+1.5*sat(.92-p.ao)*(.6+.5*q.film)+.10*q.film);return q
    def torso2(p,w):
        a,v=where(p);P_=p.P-np.array([CX,0,0],'f');Z=np.load(W+'norm.npz');NB=np.concatenate([Z['N'],Z['N'][:,:2]],1).astype('f');VS=Z['VS']
        for _ in range(4): # the place on the body this point was lifted from: back down the body's own normal
            H0,D0=pick(p,('H','D'),a,v);b_=(a+180)%360-180;up_=H0-D0+np.interp(v,[-190,-165,-135,-100,-50,10],[0,2.5,10,8.5,3,0])*np.clip((np.abs(b_)-32)/30,0,1)*np.clip((160-np.abs(b_))/25,0,1);n_=cv.remap(NB,(a%360).astype('f'),np.interp(v,VS,np.arange(len(VS))).astype('f'),cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE);q_=P_-n_*up_[...,None].astype('f');k_=np.hypot(q_[...,0],q_[...,1]);a2=np.degrees(np.arctan2(q_[...,0],-q_[...,1]));z_=q_[...,2];v2=np.where(z_<=20,z_,20+2.2*np.degrees(np.arctan2(z_-20,k_)));da=((a2-a+180)%360)-180;ok=p.on&(np.abs(da)<12)&(np.abs(v2-v)<25);a=np.where(ok,a+da,a).astype('f');v=np.where(ok,v2,v).astype('f')
        H,C,R,A=pick(p,('D','C','R','A'),a,v);g=pick(p,('G',),a,v)[0]/255;q=soil_(p);H=near(H,p.on);f1=n(p.S('Leather037','Height',11.,91));f2=n(p.S('Leather037','Height',6.,93));fi=nz(p,71,3.,22.);k1,k2=g[...,0],g[...,1];C=C*(1+.045*f1*k1+.05*f2*k2+.05*fi*k2)[...,None];r=R/255+.05*f1*k1+.05*f2*k2+.05*q.film-.02;p.ao*=.35+.65*A/255;q.dust=.25*q.dust
        s=p.slope('Leather037',11.,11,91)*k1[...,None]+p.slope('Leather037',6.,13,93)*k2[...,None]+rel(p,near(H+.10*fi*k2,p.on));sp=sat((40-np.abs((a%360)-180))/8)*(v<115)*(v>-215);p.ao=np.maximum(p.ao,.55*sp);k=.5*sat(q.film-.35);C=mix(C,k*.5,(30,21,14));return C,r,0*r,.5+0*r,s
    def leather(p,tone,dark_,pale,seed,rough=.6,k=11.,deg=11,mot=1.,rub=.8,extra=None,grime=(18,12,9)):
        q=soil_(p);A,B,D=nz(p,seed,44,52),nz(p,seed+1,16,18),nz(p,seed+2,5,6);t=.55*A+.35*B+.2*D;f=n(p.S('Leather037','Height',k,91));c=lin(tone)*np.ones(p.shape+(1,),'f');c=mix(c,sat(t*.6)*mot,dark_);c=mix(c,sat(-t*.5-.12)*mot,pale);c=c*(1+.05*f+.05*D)[...,None];r=rough+.05*f+.05*B;H=.25*B+.15*D
        if extra:c,r,H=extra(p,q,c,r,H)
        e=sat(p.crest*(.7+.6*q.cloud))*rub;c=mix(c,.5*e,np.array(pale,'f')*1.05);r=r-.12*e;return dirt(p,q,c,r,0*r,.5+0*r,p.slope('Leather037',k,deg,91)+rel(p,H),grime=grime)
    def cap2(p,w):return leather(p,(62,38,24),(32,20,14),(118,80,52),131,rub=.9)
    def bind2(p,w):return leather(p,(46,29,18),(22,14,10),(84,55,33),133,rough=.52)
    def strap2(p,w):
        p.ao=np.maximum(p.ao,.5)
        def t(p,q,c,r,H):
            L=max(p.t['w'],p.t['h']);u,v=(p.u,p.v) if p.t['w']>p.t['h'] else (p.v,p.u);S_=min(p.t['w'],p.t['h']);a=np.abs(np.degrees(np.arctan2(p.x-CX,p.y)));k=p.on
            if k.any() and np.corrcoef(u[k][::97],a[k][::97])[0,1]<0:u=L-u # u runs from the spine outwards
            e=L-u;fold=step(e,17.,15.);H=H+1.0*fold;c=c*(1-.6*np.exp(-((e-17.)/1.3)**2))[...,None];s=np.maximum(np.exp(-((e-13.5)/.7)**2),np.exp(-((e-10.8)/.7)**2))*(np.sin(v*2.6)>-.3);c=mix(c,.75*s,(156,132,96));H=H+.6*s
            c=mix(c,.55*np.exp(-((u-13)/13)**2)*sat(.8+.4*nz(p,138,12,5,u,v)),(186,166,152));c=c*(1-.6*np.exp(-u/3.2))[...,None];d=np.minimum(v,S_-v);c=mix(c,.4*np.exp(-((d-1.6)/1.)**2)*sat(.6+.6*nz(p,139,9,9,u,v)),(166,142,126));c=c*(1-.5*np.exp(-d/.8))[...,None];cr=nz(p,137,3.5,16,u,v);c=c*(1+.10*nz(p,136,40,4,u,v)-.16*sat(cr-.5))[...,None];return c,r,H-.3*sat(cr-.5)
        return leather(p,(86,67,57),(44,32,27),(138,114,100),135,rough=.55,extra=t,rub=.5,mot=1.2)
    def thong2(p,w):
        q=soil_(p);L=max(p.t['w'],p.t['h']);u,v=(p.u,p.v) if p.t['w']>p.t['h'] else (p.v,p.u);S_=min(p.t['w'],p.t['h']);g=.8+.3*np.random.default_rng(p.seed).uniform();tw=np.sin(u*2.3+v*2.2);d=np.minimum(v,S_-v)/S_*2;e=np.minimum(u,L-u);c=lin((150,122,82))*g*(1+.16*tw)[...,None]*(.55+.5*sat(d*1.6))[...,None];c=c*(.35+.65*sat(e/2.6))[...,None];return dirt(p,q,c,.72+.05*tw,0*p.u,.5+0*p.u,rel(p,.28*tw),grime=(26,18,12))
    def ring2(p,w):p.ao=np.maximum(p.ao,.5);c,r,m,h,s=metal(p,w,(182,182,186),'Metal041A',5.,3.,.34,rusty=.45,oxide=.5);f=nz(p,141,7,7);c=c*(1+.16*f)[...,None];e=sat(p.crease*2+.5*sat(-f-.4));c=mix(c,.55*e,(34,28,24));return c,r+.08*f+.15*e,m,h,s
    def orn(p):
        "Where on a clasp: x -1..1 across, y mm from its middle."
        W_,L_=(p.t['w'],p.t['h']) if p.t['h']>p.t['w'] else (p.t['h'],p.t['w']);x,y=(p.u,p.v) if p.t['h']>p.t['w'] else (p.v,p.u);return x-W_/2,y-L_/2,L_
    def clasp2(p,w):
        "A rough casting: two rings on top, a ribbed neck, two small rings below; black in the hollows, bare on what stands out."
        x,y,L=orn(p);g=lambda d,w_:np.exp(-(d/w_)**2);H=np.zeros(p.shape,'f');K=np.zeros(p.shape,'f');W2=max(2.,(min(p.t['w'],p.t['h']))/2);x=x+.5*nz(p,157,8,8);y=y+.5*nz(p,158,8,8)
        s=1. if p.z[p.on][np.argmax(y[p.on])]<p.z[p.on][np.argmin(y[p.on])] else -1.;y=y*s # y grows downwards on the plate
        if L>40:
            for cx,cy,R_ in((-W2*.52,-L*.28,W2*.42),(W2*.52,-L*.28,W2*.42),(-W2*.54,L*.33,W2*.32),(W2*.54,L*.33,W2*.32)):d=np.hypot(x-cx,y-cy);H+=1.6*np.sqrt(sat(1-((d-R_*.72)/(R_*.38))**2));K=np.maximum(K,step(d,R_*.52,R_*.34))
            f_=sat((y+L*.44)/(L*.86));rw=W2*(.46-.24*f_);H+=2.*np.sqrt(sat(1-(x/rw)**2))*sat((L*.43-np.abs(y))/3) # the ridge, narrowing down
        H-=1.9*K;f1=nz(p,155,2.2,2.2);f2=nz(p,156,6,6);H+=.22*f1+.35*f2
        c,r,m,h,sl=metal(p,w,(168,170,178),'Metal041A',5.,3.,.36,rusty=.35,oxide=.6);lo=sat(cv.GaussianBlur(H.astype('f'),(0,0),2.2*p.s)-H);hi=sat(H-cv.GaussianBlur(H.astype('f'),(0,0),2.6*p.s)-.1);wr=sat(.55+.5*nz(p,159,9,9));c=mix(c*(.95+.12*f2)[...,None],sat(.8*hi+.2*sat(p.crest))*wr,(216,217,222));c=mix(c,sat(1.05*lo+.30*(H<.25)+.20*sat(f2)),(34,28,25));c=c*(1-.95*K)[...,None];r=r+.28*sat(lo*1.4)-.10*sat(hi)+.4*K;m=m*(1-.8*K)*(1-.35*sat(lo*1.4))*.85;return c,r,m,h,sl+rel(p,H)
    def bronze2(p,w):
        c,r,m,h,s=metal(p,w,(92,72,42),'Metal041A',5.,4.,.42,rusty=.35,oxide=.6);x=p.x-CX;ax=np.abs(x);rib=(np.abs(ax-33.5)<4.4)*np.sin((ax-33.5)*2.4);f=nz(p,151,9,9);H=.7*rib+.25*f*(ax<24);c=c*(1+.18*rib+.14*f)[...,None];c=mix(c,.6*sat(-rib)*(np.abs(ax-33.5)<4.4),(20,15,9));e=np.exp(-((np.hypot(x,p.z+306-2)-21)/5)**2);c=c*(1-.35*e)[...,None];return c,r+.06*f,m,h,s+rel(p,H)
    def gold2(p,w):c,r,m,h,s=metal(p,w,(226,164,58),'Metal041A',5.,3.,.24,rusty=0.,oxide=.25);f=nz(p,153,6,6);c=mix(c,.5*sat(p.crease*2+sat(.7-p.ao)),(58,36,12));return c*(1+.07*f)[...,None],r+.05*f,m,h,s+rel(p,.12*f)
    def claw2(p,w):
        "Polished gold: deep yellow-brown, one narrow glint along it, dark at the root."
        t=sat((p.z.max()-p.z)/max(1.,np.ptp(p.z[p.on])));c,r,m,h,s=metal(p,w,(236,160,52),'Metal041A',5.,2.,.28,rusty=0.,oxide=.08);u=(p.u/p.t['w'],p.v/p.t['h']);u=u[0] if p.t['w']<p.t['h'] else u[1];d_=p.slope is not None;g=sat(.5-.5*p.di[...,1])**6 if hasattr(p,'di') else np.exp(-((((u*2)%1)-.5)/.10)**2);k=step(t,.20,.05);c=mix(c,.65*g*(1-k),(255,240,188));c=mix(c,.45*sat(np.abs(((u*2)%1)-.5)*3-.8),(112,66,18));c=mix(c,.75*k,(44,26,13));f=nz(p,154,3,12);return c*(1+.05*f)[...,None],r+.25*k,m*(1-.6*k)*.72,h,s+rel(p,.06*f)
    def pearl2(p,w):q=soil_(p);f=nz(p,83,9,9);g=nz(p,84,4,18);c=lin((150,156,164))*(1+.06*f+.05*g)[...,None];c=mix(c,.3*sat(f),(150,140,150));return dirt(p,q,c,.27+.05*q.film+.03*g,0*p.u,.5+0*p.u,rel(p,.06*g))
    def wrap2(p,w):
        "Short fur combed down the belt, pressed flat and dirty beside every clasp."
        q=soil_(p);a=np.degrees(np.arctan2(p.x-CX,-p.y));x=a*2.4;y=p.z+6*nz(p,164,26,26);ca=np.full(p.shape,99.,'f')
        import json
        for q_ in json.load(open(W+'clasps.json')):ca=np.minimum(ca,np.hypot(p.x-q_[0],p.y-q_[1]))
        G_=lambda sd,mx,my:look_up(table(sd,256,256,1.,1.),(x+2.2*nz(p,165,16,16))/mx/256*1.,y/my/256) if False else nz(p,sd,mx,my,x+1.*nz(p,165,16,16),y)
        h1=G_(161,.8,4.5);h2=G_(162,1.7,9.);h3=G_(166,4.,13.);b=nz(p,163,24,20);t=.55*h1+.45*h2+.35*h3+.15*b;c=lin((103,75,48))*np.ones(p.shape+(1,),'f');c=mix(c,sat(t*.6),(60,41,26));c=mix(c,sat(-t*.5-.1),(156,118,78));c=c*(1-.72*np.exp(-(np.maximum(0,ca-13.)/4.2)**2))[...,None];ed_=sat((np.abs(p.z+306)-19)/12);c=c*(1-.55*ed_)[...,None];return dirt(p,q,c,.84+.04*h1,0*x,.5+0*x,rel(p,.34*h1+.55*h2+.3*h3),grime=(16,11,8))
    def ochre(p,c):o=nz(p,176,20,16);e=nz(p,177,7,6);c=mix(c,.30*sat(.8*o+.4*e-.1),(98,66,26));return mix(c,.24*sat(1.1*nz(p,178,15,13)+.5*e-.95),(150,116,84))
    def pouch2(p,w):
        def t(p,q,c,r,H):b=nz(p,171,60,7);c=c*(1+.12*b)[...,None];return ochre(p,c),r,H+.3*b
        return leather(p,(44,28,17),(21,14,9),(80,53,31),173,rough=.50,extra=t,rub=1.)
    def flap2(p,w):
        def t(p,q,c,r,H):
            if min(p.t['h'],p.t['w'])>18:
                d=np.minimum(np.minimum(p.u,p.t['w']-p.u),np.minimum(p.v,p.t['h']-p.v));s=np.exp(-((d-4.6)/.8)**2)*(np.sin((p.u+p.v)*1.5)>-.35);g=np.exp(-((d-4.6)/1.8)**2);c=mix(c*(1-.45*g)[...,None],.8*s,(136,104,62));H=H-.8*g+1.2*s
            return ochre(p,c),r,H
        return leather(p,(48,31,18),(23,15,10),(86,58,33),175,rough=.48,extra=t,rub=1.)
    def cloth_(p,tone,dirt_,seed,stains=1.):
        q=soil_(p);u,v=(p.u,p.v) if p.t['w']>p.t['h'] else (p.v,p.u);wv=3.2*nz(p,seed+1,46,46,u,v)+1.2*nz(p,seed+2,15,15,u,v);rib=np.sin((v+wv)*2*np.pi/3.3);fi=nz(p,seed+3,2.2,1.4,u,v);b=nz(p,seed+4,58,34,u,v);b2=nz(p,seed+5,20,14,u,v);c=lin(tone)*(1+.07*rib+.05*fi+.05*b2)[...,None];bd=nz(p,seed+7,150,13,u,v+.6*wv);c=mix(c,stains*.72*sat(.75*bd+.35*b+.2*b2-.22),(150,102,58));c=mix(c,stains*.6*sat(-.6*b+.4*b2-.45),(112,94,64));c=mix(c,stains*.35*sat(-bd*.6-.35),(214,204,170));cr=nz(p,seed+6,40,40,u,v);H=.22*rib+.10*fi+1.6*np.exp(-(cr/.16)**2)*sat(.5+b2)
        g=.65*q.grime+.30*sat(.8-p.ao);c=mix(c,sat(g),dirt_);return q,u,v,c,H
    def scarf2(p,w):
        q,u,v,c,H=cloth_(p,(188,165,122),(72,56,34),181);g=np.random.default_rng(p.seed+3);L,S_=max(p.t['w'],p.t['h']),min(p.t['w'],p.t['h'])
        for i in range(max(0,int(L*S_/9500))): # tears drawn together with coarse black thread
            a=g.uniform(-.6,.6)+(np.pi/2)*(g.random()<.4);x0,y0=g.uniform(.1,.9)*L,g.uniform(.22,.78)*S_;x,y=(u-x0)*np.cos(a)+(v-y0)*np.sin(a),(v-y0)*np.cos(a)-(u-x0)*np.sin(a);l=g.uniform(13,24);y=y+1.4*np.sin(x*.18+i);k=np.exp(-(y/.55)**2)*(np.abs(x)<l);z=np.abs(((x/4.6)%1)-.5)*4.6;st=np.exp(-((z-0*y)/.55)**2)*(np.abs(y+.25*np.sin(np.floor(x/4.6)*3))<3.2)*(np.abs(x)<l);c=mix(c,.85*sat(k+st),(26,18,13));H=H-1.*k+.6*st
        d=np.minimum(v,S_-v);tl=p.key.startswith('tail');H=H+.8*np.exp(-((d-2.5)/1.2)**2) if p.key.startswith(('tail','turn')) else H;c=mix(c*(.94 if tl else 1.),(.40 if tl else 0.)*np.exp(-(d/5.5)**2)*sat(.7+.4*nz(p,188,20,20,u,v)),(112,92,58));c=mix(c,(.36 if tl else 0.)*sat(1.2*nz(p,189,110,18,u,v)-.25),(140,96,56));return dirt(p,q,c,.86+0*u,0*u,.5+0*u,rel(p,H),grime=(40,28,18))
    def scarfin2(p,w):q,u,v,c,H=cloth_(p,(112,84,56),(30,20,13),191);k=sat((p.z.max()-p.z)/40);return dirt(p,q,c*(1-.72*k)[...,None],.9+0*u,0*u,.5+0*u,rel(p,H),grime=(22,15,10))
    ns.update({k:v for k,v in locals().items() if k.endswith('2') and callable(v)})
