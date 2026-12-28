# sh cast.sh [names] : build + settle everyone in parallel
H=$(cd $(dirname $0);pwd);L=$H/assets/log;mkdir -p $L
printf '%s\n' ${*:-seller elder brother sister buyer clerk lawyer} | xargs -P4 -I{} sh -c "cd $H;python3 people.py {} >$L/{}.log 2>&1 && python3 settle.py {} >>$L/{}.log 2>&1;grep -hE 'SETTLED|Error|MISSING|no target|median' $L/{}.log|cut -c1-150"
[ -f assets/cast/sister_s.blend ] && python3 trim.py | grep TRIM
