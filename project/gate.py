"""gate.py BATCH [--shape]: checks a batch before hand-in. The server runs the same checks with --shape (it has no game, so no colours).
First the text of the scripts (nothing but shape and paint may be in them: other people run them), then every model is built and measured."""
import ast,builtins,json,re,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent;DATA=R/'data'
SAFE='abs all any bool dict enumerate filter float int isinstance len list map max min print range reversed round set sorted str sum tuple zip True False None'.split()
NP='''abs all any append arange arccos arcsin arctan arctan2 argmax argmin argsort array asarray broadcast_arrays broadcast_to ceil clip column_stack concatenate convolve cos cosh cross cumsum deg2rad degrees diff divide dot einsum empty_like exp eye flip float32 float64 floor full full_like gradient hstack hypot int32 int64 interp isfinite linalg linspace log logical_and logical_not logical_or maximum mean median meshgrid mgrid minimum mod ndim newaxis ones ones_like outer pi power prod ptp rad2deg radians random ravel repeat roll round searchsorted sign sin sinh sort sqrt square squeeze stack std sum tan tanh tile transpose tri unique unwrap vstack where zeros zeros_like'''.split()
DENY='tofile dump dumps format format_map write write_text write_bytes read_text read_bytes open unlink mkdir system popen run load save savez fromfile loadtxt savetxt memmap ctypeslib lib ctypes setflags'.split()
def names_of(files):
    "Functions and values of the shared files that a model script may use: none that touches the disk or the system."
    ok=set()
    for f in files:
        src=f.read_text(encoding='utf8');t=ast.parse(src)
        for n in t.body:
            for q in (n.body if isinstance(n,ast.If) else [n]):
                if isinstance(q,(ast.FunctionDef,ast.ClassDef)):
                    s=ast.get_source_segment(src,q) or ''
                    if not re.search(r'\bopen\(|write_|unlink|mkdir|subprocess|\bos\.|\bexec\(|\beval\(|imwrite|np\.save|import (sil|chain)',s):ok.add(q.name)
                elif isinstance(q,ast.Assign):
                    v=ast.get_source_segment(src,q.value) or ''
                    if not re.search(r'\bPath\(|\bos\b|\bsys\b|open|json',v):ok|={m.id for g in q.targets for m in ast.walk(g) if isinstance(m,ast.Name)}
                elif isinstance(q,ast.ImportFrom) and q.module=='math':ok|={a.asname or a.name for a in q.names}
    return ok
def closed_of(files,allowed):
    "Names the shared files hold that a script may not use; it may not give its own things these names either."
    s=set()
    for f in files:
        for n in ast.walk(ast.parse(f.read_text(encoding='utf8'))):
            if isinstance(n,(ast.Import,ast.ImportFrom)):s|={(a.asname or a.name).split('.')[0] for a in n.names}
        for n in ast.parse(f.read_text(encoding='utf8')).body:
            if isinstance(n,(ast.FunctionDef,ast.ClassDef)):s.add(n.name)
            elif isinstance(n,ast.Assign):s|={m.id for g in n.targets for m in ast.walk(g) if isinstance(m,ast.Name)}
    return s-allowed-{'np'}
def text(src,allowed,closed=frozenset()):
    "Faults in the text of a script; the script is not run."
    try:t=ast.parse(src)
    except SyntaxError as e:return [f'line {e.lineno}: does not read as Python']
    bad=[];P={c:n for n in ast.walk(t) for c in ast.iter_child_nodes(n)}
    mine={n.name for n in ast.walk(t) if isinstance(n,ast.FunctionDef)}|{n.id for n in ast.walk(t) if isinstance(n,ast.Name) and isinstance(n.ctx,ast.Store)}|{a.arg for n in ast.walk(t) if isinstance(n,ast.arguments) for a in [*n.posonlyargs,*n.args,*n.kwonlyargs,*[x for x in(n.vararg,n.kwarg) if x]]}
    no=(set(dir(builtins))-set(SAFE)|set(closed)|{'np'})&(mine-{'id','pow','hash','bin'})
    if no:bad.append('these names are taken, call yours something else: '+' '.join(sorted(no)))
    mine-=no
    for n in ast.walk(t):
        w=lambda s:bad.append(f'line {getattr(n,"lineno","?")}: {s}')
        if isinstance(n,(ast.Import,ast.ImportFrom)):w('no imports: np and the shared functions are already there')
        elif isinstance(n,(ast.ClassDef,ast.AsyncFunctionDef,ast.Await,ast.Try,ast.Global,ast.Delete)):w(f'{type(n).__name__} is not allowed')
        elif isinstance(n,ast.Name):
            if n.id.startswith('__') or (n.id=='np' and isinstance(n.ctx,ast.Store)):w(f'{n.id} is not allowed')
            elif n.id=='np' and not isinstance(P.get(n),ast.Attribute):w('np only as np.something')
            elif n.id in('getattr','hasattr') and n.id not in mine:
                c=P.get(n);a=c.args[1] if isinstance(c,ast.Call) and c.func is n and len(c.args)>1 else None
                if not(isinstance(a,ast.Constant) and isinstance(a.value,str) and not a.value.startswith('_') and a.value not in DENY):w(f'{n.id} only with a plain written name')
            elif n.id!='np' and n.id not in mine and n.id not in SAFE and n.id not in allowed:w(f'{n.id} is unknown or not allowed')
        elif isinstance(n,ast.Attribute):
            b=n.value
            if n.attr.startswith('_') or n.attr in DENY:w(f'.{n.attr} is not allowed')
            elif isinstance(b,ast.Name) and b.id=='np':
                if n.attr not in NP:w(f'np.{n.attr} is not on the list')
                elif n.attr in('linalg','random') and not isinstance(P.get(n),ast.Attribute):w(f'np.{n.attr} only as np.{n.attr}.something')
            elif isinstance(b,ast.Attribute) and b.attr in('linalg','random') and n.attr not in 'norm inv det solve svd eigh default_rng'.split():w(f'{b.attr}.{n.attr} is not on the list')
    return list(dict.fromkeys(bad))
def batch(i):return next((b for b in json.loads((DATA/'batches.json').read_text()) if b['id']==i),None)
def scripts(i):
    K=R/'tool/kit';kit=names_of([K/'kit.py',R/'pipe/geo.py'])|{'P','BOX','V','F','U','S','isl','parts','shrink'};fin=names_of([K/'painter.py',R/'pipe/finish.py']);bad=[]
    f=R/f'pipe/fam/{i}.py';m=R/f'pipe/more/{i}.py'
    if not f.exists():return [f'{f.relative_to(R).as_posix()} is missing']
    s=f.read_text(encoding='utf8')
    if '#SHAPES' not in s:bad.append('the line #SHAPES is missing')
    bad+=[f'{f.name} {x}' for x in text(s,kit,closed_of([K/'kit.py',R/'pipe/geo.py'],kit))]
    if m.exists():bad+=[f'more/{m.name} {x}' for x in text(m.read_text(encoding='utf8'),fin|{'lin','n'},closed_of([K/'painter.py',R/'pipe/finish.py'],fin|{'lin','n'}))]
    return bad
def hand_in(i,b,A,first=True):
    "The papers: who made it with which model, every model of the batch made or skipped with a reason."
    bad=[];f=DATA/f'made/{i}.json'
    if not f.exists():return [f'data/made/{i}.json is missing: run project/handin.py'],{}
    try:M=json.loads(f.read_text(encoding='utf8'));mod=str(M['model']);skip=dict(M.get('skipped',{}))
    except Exception as e:return [f'data/made/{i}.json does not read: {e!r}'],{}
    ok=json.loads((DATA/'agents.json').read_text())['allowed']
    if mod not in ok:bad.append(f'model {mod!r} is not on the list of data/agents.json')
    want={k for g in b['groups'] for k in g};have={k for k,v in A.items() if v['file']==i+'.py'}
    if have-want:bad.append('not in this batch: '+' '.join(sorted(have-want)[:8]))
    if want-have-set(skip):bad.append('neither made nor skipped: '+' '.join(sorted(want-have-set(skip))[:12]))
    if any(len(str(v))<12 for v in skip.values()):bad.append('a skipped model needs its reason in a sentence')
    if len(skip)>.25*len(want):bad.append(f'{len(skip)} of {len(want)} skipped: more than a quarter')
    for k in have:
        for x in('','_1','_2','_3','_maps','_old','_old1','_old2','_old3'):
            p=R/f'pics/{k}{x}.webp'
            if not p.exists() or p.stat().st_size>120000:bad.append(f'pics/{k}{x}.webp is missing or over 120 kB')
    return bad,M
def main():
    i=sys.argv[1];b=batch(i);shape='--shape' in sys.argv;draft='--draft' in sys.argv
    if not b or not re.fullmatch(r'[a-z0-9_]+',i):sys.exit(f'no batch {i!r} in data/batches.json')
    bad=scripts(i)
    if bad:print('\n'.join(bad[:40]));sys.exit(f'{len(bad)} faults in the text of the scripts; nothing was run')
    sys.path[:0]=[str(R/'pipe')];import core;sys.path.insert(0,str(R/'pipe'));import dry;from concurrent.futures import ProcessPoolExecutor as Pool
    (R/'work').mkdir(exist_ok=True);A=dry.A;K=[k for k in A if A[k]['file']==i+'.py'];twice=[k for k in K if sum(re.search(rf"['\"]{re.escape(k)}['\"]\s*:",f.read_text(encoding='utf8').split('#SHAPES')[0]) is not None for f in (R/'pipe/fam').glob('*.py'))>1]
    if twice:bad.append('made twice: '+' '.join(twice[:8]))
    if not draft:bad+=hand_in(i,b,A)[0]
    with Pool(core.many(len(K) or 1)) as P:L=[t for _,t in P.map(dry.one,K)]
    n=0
    for k,t in zip(K,L):
        m=re.match(r'\S+ (\d+) tris \(was \d+\) off \[(.*?)\](.*)',t)
        if not m:bad.append(t[:400]);continue
        T=int(m[1]);n+=T;off=[abs(int(x)) for x in m[2].split(',')];e=core.ORIG[k]['size_mm'];lim=[max(3,.02*x) for x in e]*2
        if any(o>l for o,l in zip(off,lim)):bad.append(f'{k}: off by {m[2]} mm, size {e}')
        if T>(12000 if k.startswith('w_') else 6000) or T<20: # weapons fill the screen in first person
            bad.append(f'{k}: {T} triangles')
        if 'INSIDE' in m[3]:bad.append(f'{k}: faces inside out')
    if not shape and not bad:
        import tones,numpy as np
        for k in K:
            if not (R/f'out/textures/remake/{k}.png').exists():bad.append(f'{k}: not painted');continue
            r=tones.new(k).mean()/max(1,tones.old(k).mean())
            if not .7<r<1.35:bad.append(f'{k}: brightness x{r:.2f} of the original')
        import export # what the other games read: every file is opened again and measured
        for k in K:
            if export.gone(k):continue
            if not (export.OUT/'mge-xe/textures/remake'/f'{k}.dds').exists():bad.append(f'{k}: not exported, run project/export.py {i}');continue
            bad+=export.check(k,A[k])
    print('\n'.join(bad[:60]));print(f'{len(K)} models, {n:,} triangles, {len(bad)} faults');sys.exit(bool(bad))
if __name__=='__main__':main()
