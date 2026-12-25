# famgrid.sh FAMILY SIZE COLS [FROM TO]: remakes of a family in one picture, work/fg.jpg, seen as the originals in grid.py
cd "$(dirname "$0")/.."; python pipe/grid.py fg $2 $3 $(python -c "
import sys;sys.path.insert(0,'pipe');import core
A=core.props();L=['+'+k for k in A if A[k]['file']=='$1.py'];print(*L[${4:-1}-1:${5:-99}])")
