"""handin.py BATCH --by GITHUB_NAME --agent "Claude Code" --model claude-opus-5-6 [--skip NAME:"reason" ...]: the picture of every remake (never of an original) and data/made/BATCH.json, then the gate."""
import argparse,json,subprocess as sp,sys
from pathlib import Path
R=Path(__file__).resolve().parent.parent;sys.path[:0]=[str(R/'pipe'),str(R/'project')]
def pic(k):
    import core,cv2 as cv,numpy as np
    o=core.ORIG[k];b=(np.array(o['min']),np.array(o['max']));e=b[1]-b[0];d=(-.25,-.45,1) if e[2]<.25*max(e[:2]) else (-.5,-1,.62);m=dict(np.load(R/f'props/{k}/art/mesh.npz'));t=cv.imread(str(R/f'out/textures/remake/{k}.png')).astype('f')
    a=cv.resize(core.look(m,S=640,d=d,color=t,box=b),(320,320),interpolation=cv.INTER_AREA);(R/'pics').mkdir(exist_ok=True);(R/f'pics/{k}.webp').write_bytes(cv.imencode('.webp',a,[cv.IMWRITE_WEBP_QUALITY,80])[1].tobytes())
def main():
    import core;from concurrent.futures import ProcessPoolExecutor as Pool
    p=argparse.ArgumentParser();p.add_argument('batch');p.add_argument('--by',required=True);p.add_argument('--agent',required=True);p.add_argument('--model',required=True);p.add_argument('--skip',nargs='*',default=[]);p.add_argument('--no-gate',action='store_true');a=p.parse_args()
    K=[k for k,v in core.props().items() if v['file']==a.batch+'.py']
    with Pool(core.many(len(K))) as P:list(P.map(pic,K))
    (R/'data/made').mkdir(exist_ok=True);(R/f'data/made/{a.batch}.json').write_text(json.dumps(dict(by=a.by,agent=a.agent,model=a.model,skipped=dict(s.split(':',1) for s in a.skip)),indent=1,ensure_ascii=False)+'\n',encoding='utf8',newline='\n')
    print(len(K),'pictures');sys.exit(0 if a.no_gate else sp.run([sys.executable,str(R/'project/gate.py'),a.batch]).returncode)
if __name__=='__main__':main()
