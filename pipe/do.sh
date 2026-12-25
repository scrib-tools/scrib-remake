# do.sh FAMILY|NAMES : prep, paint, tones, picture work/seen.jpg; only faults are printed
cd "$(dirname "$0")/.."; until [ ! -f work/HOLD ]; do sleep 5; done
python pipe/prep.py "$@" 2>&1 | grep -i "error\|fail" | cut -c1-300 | head -5
python -W ignore pipe/paint.py "$@" 2>&1 | grep -v "mean colour" | grep "FAILED\|Error" | cut -c1-260 | sort | uniq | head -14
python pipe/tones.py "$@" 2>/dev/null | awk '{r=substr($NF,2);if(r<.85||r>1.15)print $1,$NF}' | tr '\n' ';'
