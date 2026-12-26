"""handin.py BATCH --by GITHUB_NAME --agent "Claude Code" --model claude-opus-5-6 [--skip NAME:"reason" ...]: the public pictures (pipe/photo.py: the remake, its sheets, the original from the same places) and data/made/BATCH.json, the files for OpenMW and MGE XE (export.py), then the gate."""
import argparse,json,subprocess as sp,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent;sys.path[:0]=[str(R/'pipe'),str(R/'project')]
def main():
    import core,photo,numpy as np;from concurrent.futures import ProcessPoolExecutor as Pool
    p=argparse.ArgumentParser();p.add_argument('batch');p.add_argument('--by',required=True);p.add_argument('--agent',required=True);p.add_argument('--model',required=True);p.add_argument('--skip',nargs='*',default=[]);p.add_argument('--no-gate',action='store_true');a=p.parse_args()
    K=[k for k,v in core.props().items() if v['file']==a.batch+'.py']
    with Pool(core.many(len(K))) as P:T={k:n for k,n,_ in P.map(photo.one,[(k,R/'pics') for k in K])}
    (R/'data/made').mkdir(exist_ok=True);(R/f'data/made/{a.batch}.json').write_text(json.dumps(dict(by=a.by,agent=a.agent,model=a.model,triangles=T,skipped=dict(s.split(':',1) for s in a.skip)),indent=1,ensure_ascii=False)+'\n',encoding='utf8',newline='\n')
    sp.run([sys.executable,str(R/'project/export.py'),a.batch])
    print(len(K),'models pictured');sys.exit(0 if a.no_gate else sp.run([sys.executable,str(R/'project/gate.py'),a.batch]).returncode)
if __name__=='__main__':main()
