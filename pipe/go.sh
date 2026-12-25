# go.sh FAMILY : dry, prep, paint, tones, short output
cd "$(dirname "$0")/.."; until [ ! -f work/HOLD ]; do sleep 5; done
python pipe/dry.py $1 | cut -c1-700 > work/_d.txt; grep -A12 "FAILED\|INSIDE" work/_d.txt; awk '/tris/{print $1,$2}' work/_d.txt | tr '\n' ';'; grep "off" work/_d.txt | awk '{m=0;for(i=7;i<=12;i++){x=$i;gsub(/[^0-9]/,"",x);if(x>m)m=x};if(m>3)print}'
python pipe/prep.py $1 | grep -i "error\|fail"; python -W ignore pipe/paint.py $1 | grep -v "mean colour"; python pipe/tones.py $1 | awk '{r=substr($NF,2);if(r<.88||r>1.2)print $1,$NF}' | tr '\n' ';'
