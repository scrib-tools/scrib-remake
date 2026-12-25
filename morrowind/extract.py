"""Reads Morrowind's archives and writes chosen models as OBJ + PNG (metres, Z up). usage: extract.py DATA_FILES OUT LIST.txt"""
import struct,sys,os,re,io,json
from pathlib import Path
import numpy as np
from PIL import Image
M=0.9144/64
class BSA:
    def __init__(s,p):
        s.f=open(p,'rb');v,h,n=struct.unpack('<3I',s.f.read(12));s.files={}
        rec=np.frombuffer(s.f.read(8*n),'<u4').reshape(n,2);no=np.frombuffer(s.f.read(4*n),'<u4');names=s.f.read(h-12*n);base=12+h+8*n
        for (sz,off),o in zip(rec,no):s.files[names[o:names.index(b'\0',o)].decode('latin1').lower()]=(base+int(off),int(sz))
    def read(s,k):o,n=s.files[k];s.f.seek(o);return s.f.read(n)
class Data:
    def __init__(s,d):s.d=Path(d);s.b=[BSA(p) for p in (s.d/'Bloodmoon.bsa',s.d/'Tribunal.bsa',s.d/'Morrowind.bsa') if p.exists()]
    def read(s,k):
        k=k.lower().replace('/','\\')
        for b in s.b:
            if k in b.files:return b.read(k)
        p=s.d/k.replace('\\','/')
        return p.read_bytes() if p.exists() else None
    def texture(s,n):
        n=n.lower().replace('/','\\');n=n[9:] if n.startswith('textures\\') else n;stem=n.rsplit('.',1)[0]
        for e in ('.dds','.tga','.bmp'):
            r=s.read('textures\\'+stem+e)
            if r:return stem,Image.open(io.BytesIO(r)).convert('RGBA')
        return stem,None
class R:
    def __init__(s,b):s.b=b;s.i=0
    def u(s,f):r=struct.unpack_from('<'+f,s.b,s.i);s.i+=struct.calcsize('<'+f);return r if len(r)>1 else r[0]
    def st(s):
        n=s.u('I')
        if n>4096:raise ValueError('string')
        r=s.b[s.i:s.i+n].decode('latin1');s.i+=n;return r
    def a(s,t,n):r=np.frombuffer(s.b,t,n,s.i);s.i+=r.nbytes;return r
    def refs(s):return list(s.a('<i4',s.u('I')))
HEAD=re.compile(rb'([\x06-\x30])\0\0\0((?:Ni|Root|Avoid|BS)[A-Za-z0-9]+)')
def nif(b):
    r=R(b);r.i=b.index(b'\n')+1;ver,n=r.u('II');B=[]
    def net():o={'name':r.st()};o['extra'],o['ctl']=r.u('ii');return o
    def av():
        o=net();o['flags']=r.u('H');o['t']=r.a('<f4',3);o['r']=r.a('<f4',9).reshape(3,3);o['s']=r.u('f');r.a('<f4',3);o['props']=r.refs()
        if r.u('I'):
            if r.u('I')!=1:raise ValueError('bound')
            r.a('<f4',15)
        return o
    for k in range(n):
        t=r.st();start=r.i;o={}
        try:
            if t in('NiNode','RootCollisionNode','NiBSAnimationNode','NiBSParticleNode','NiBillboardNode','AvoidNode'):o=av();o['kids']=r.refs();r.refs()
            elif t in('NiSwitchNode','NiLODNode'):o=av();o['kids']=r.refs();r.refs();raise ValueError('rest')
            elif t=='NiTriShape':o=av();o['data'],o['skin']=r.u('ii')
            elif t=='NiTriShapeData':
                nv=r.u('H');o['v']=r.a('<f4',nv*3).reshape(-1,3) if r.u('I') else None;o['n']=r.a('<f4',nv*3).reshape(-1,3) if r.u('I') else None;r.a('<f4',4)
                o['c']=r.a('<f4',nv*4).reshape(-1,4) if r.u('I') else None;ns=r.u('H');h=r.u('I');o['uv']=r.a('<f4',ns*nv*2).reshape(ns,nv,2) if ns else None
                nt=r.u('H');r.u('I');o['f']=r.a('<u2',nt*3).reshape(-1,3)
                for _ in range(r.u('H')):r.a('<u2',r.u('H'))
            elif t=='NiTexturingProperty':
                net();r.u('H');r.u('I');c=r.u('I');o['tex']={}
                for j in range(c):
                    if r.u('I'):
                        o['tex'][j]=r.u('i');r.u('IIIhhH')
                        if j==5:r.a('<f4',6)
            elif t=='NiSourceTexture':
                net();e=r.u('B')
                if e:o['file']=r.st()
                else:
                    if r.u('B'):r.u('i')
                r.u('III');r.u('B')
            elif t=='NiMaterialProperty':net();r.u('H');q=r.a('<f4',14);o['diffuse'],o['emissive'],o['alpha']=q[3:6],q[9:12],q[13]
            elif t=='NiAlphaProperty':net();o['aflags']=r.u('H');o['cut']=r.u('B')
            else:raise ValueError('skip')
        except (ValueError,struct.error):
            m=HEAD.search(b,start)
            while m and m[1][0]!=len(m[2]) and not m[2][:m[1][0]].isalnum():m=HEAD.search(b,m.start()+1)
            while m and len(m[2])<m[1][0]:m=HEAD.search(b,m.start()+1)
            r.i=m.start() if m else len(b)
            if not m and k<n-1:B.append((t,o));break
        B.append((t,o))
    return B
def shapes(B):
    out=[]
    kids={int(c) for t,o in B for c in o.get('kids',[])}
    def go(i,T,R0,S,P,hid):
        if i<0 or i>=len(B):return
        t,o=B[i]
        if 't' not in o or t in('RootCollisionNode','AvoidNode'):return
        if i in roots:Tr,Rr,Sr=np.zeros(3),np.eye(3),1.   # the root's own transform is not applied by the game to statics
        else:Tr,Rr,Sr=o['t'],o['r'],o['s']
        T2=T+S*(R0@Tr);R2=R0@Rr;S2=S*Sr;P=P+[int(p) for p in o['props']];hid=hid or bool(o['flags']&1)
        if t=='NiTriShape':
            d=B[o['data']][1]
            if hid or d.get('v') is None or o['name'].lower().startswith(('tri shadow','bounding','tri attachlight','attachlight')):return
            tex=None;mat={}
            for p in P:
                q=B[p]
                if q[0]=='NiTexturingProperty' and 0 in q[1].get('tex',{}):tex=B[q[1]['tex'][0]][1].get('file')
                if q[0] in('NiMaterialProperty','NiAlphaProperty'):mat.update({a:(v.tolist() if hasattr(v,'tolist') else v) for a,v in q[1].items()})
            out.append(dict(name=o['name'],v=(S2*(R2@d['v'].T)).T+T2,n=(R2@d['n'].T).T if d['n'] is not None else None,uv=d['uv'][0] if d['uv'] is not None else None,f=d['f'],tex=tex,mat=mat))
        for c in o.get('kids',[]):go(int(c),T2,R2,S2,P,hid)
    roots={i for i,(t,o) in enumerate(B) if 't' in o and i not in kids}
    for i in sorted(roots):go(i,np.zeros(3),np.eye(3),1.,[],False)
    return out
def main():
    D=Data(sys.argv[1]);out=Path(sys.argv[2]);rep={}
    for l in Path(sys.argv[3]).read_text().splitlines():
        b=D.read('meshes\\'+l);k=l.replace('\\','/').split('/')[-1][:-4].strip()
        if not b:print('MISSING',l);continue
        try:S=shapes(nif(b))
        except Exception as e:print('FAIL',l,repr(e));continue
        if not S:print('EMPTY',l);continue
        d=out/k;d.mkdir(parents=True,exist_ok=True);o=[f'mtllib {k}.mtl'];m=[];base=1;tri=0;seen={}
        for i,s in enumerate(S):
            uv=s['uv'] if s['uv'] is not None else np.zeros((len(s['v']),2));n=s['n'] if s['n'] is not None else np.tile([0,0,1.],(len(s['v']),1))
            tn=None
            if s['tex']:
                tn,im=D.texture(s['tex'])
                if im is None:print('no texture',l,s['tex']);tn=None
                elif tn not in seen:im.save(d/(tn.replace('\\','_')+'.png'));seen[tn]=im.size
            m+=[f'newmtl m{i}','Kd '+' '.join('%.3f'%x for x in s['mat'].get('diffuse',[.8]*3))]+([f"map_Kd {tn.replace(chr(92),'_')}.png"] if tn else [])
            o.append(f'g s{i}\nusemtl m{i}')
            o+=['v %.5f %.5f %.5f'%tuple(x*M) for x in s['v']]+['vt %.5f %.5f'%(a,1-b_) for a,b_ in uv]+['vn %.4f %.4f %.4f'%tuple(x) for x in n]
            o+=['f '+' '.join(f'{int(a)+base}/{int(a)+base}/{int(a)+base}' for a in f) for f in s['f']];base+=len(s['v']);tri+=len(s['f'])
        V=np.concatenate([s['v'] for s in S])*M
        (d/f'{k}.obj').write_text('\n'.join(o));(d/f'{k}.mtl').write_text('\n'.join(m))
        rep[k]=dict(model=l,triangles=tri,min=V.min(0).round(4).tolist(),max=V.max(0).round(4).tolist(),size_mm=((V.max(0)-V.min(0))*1000).round().tolist(),textures={a:list(b) for a,b in seen.items()},parts=[[s['name'],len(s['f']),s['tex'],round(float(s['mat'].get('alpha',1)),2),bool(s['mat'].get('aflags',0)&1)] for s in S])
    (out/'models.json').write_text(json.dumps(rep,indent=1));print(len(rep),'models')
main()
