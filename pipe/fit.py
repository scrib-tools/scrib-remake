"""fit.off: is a model the size of the original and in its place? One rule for dry.py, the gate and export.py; needs only numpy and data/models.json."""
import json,numpy as np
from pathlib import Path
SIZES=json.loads((Path(__file__).resolve().parent.parent/'data/models.json').read_text())
def off(o,v):
    """o: the original's entry (min, max, and 'turned' where its widest ring is a circle of few corners), v: our corners; metres.
    Each side of the box may be max(3 mm, 2 %) off; the thin sides of long things (a quarter of the length or less) 5 mm.
    Turned things: a circle of ten corners is narrower across than a true one, so what counts there is the largest radius about the upright axis;
    a side may then reach past the original's box up to that radius, never fall short of it."""
    lo,hi=np.array(o['min']),np.array(o['max']);e=hi-lo;t=np.maximum(.003,.02*e);t=np.where(4*e<=e.max(),np.maximum(t,.005),t)
    d=np.stack([lo-v.min(0),v.max(0)-hi]);bad=np.abs(d)>t;R=o.get('turned')   # d > 0: ours reaches farther
    if R and abs(np.hypot(*(v[:,:2]-(lo+hi)[:2]/2).T).max()-R)<=max(.003,.02*R):
        bad[:,:2]&=~((d[:,:2]>0)&(d[:,:2]+e[:2]/2<=R+t[:2]))
    return bool(bad.any())
def of(k,v,o=None):
    "The same by name; o is the original's entry where the game is there."
    return off(dict(o or SIZES[k],turned=SIZES.get(k,{}).get('turned')),v)
