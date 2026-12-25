# dr.sh FAMILY : shapes only, one line of triangles, one line per fault
cd "$(dirname "$0")/.."; python pipe/dry.py $1 | cut -c1-600 > work/_d.txt; awk '/tris/{print $1,$2}' work/_d.txt | tr '\n' ';'; echo; grep "INSIDE" work/_d.txt; grep -A7 FAILED work/_d.txt | grep "FAILED\|Error" | cut -c1-200 | head -20
grep "off" work/_d.txt | awk '{m=0;for(i=7;i<=12;i++){x=$i;gsub(/[^0-9]/,"",x);if(x>m)m=x};if(m>3)print}' | cut -c1-120
