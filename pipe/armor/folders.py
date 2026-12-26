"""Where things lie: ROOT, and for a piece of armour its own scripts (SRC) and what is built from them (WORK, never in git)."""
import os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
PIECE=os.environ.get('ARMOR_PIECE','netch_cuirass')
SRC=ROOT/'pipe/armor'/PIECE;WORK=ROOT/'work/armor_build'/PIECE;BODY=ROOT/'pipe/armor/body';WORK.mkdir(parents=True,exist_ok=True)
S=lambda p:p.as_posix()+'/'
