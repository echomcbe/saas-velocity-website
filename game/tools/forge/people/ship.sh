#!/bin/bash
# ship.sh names... : finish.py + packp.mjs + copy to assets/people, then data/people.json
cd "$(dirname "$0")"; S=/tmp/claude-0/s/398885315569/scratchpad; H=$S/work/humans; O=$H/out; mkdir -p $O $O/pk; F=()
for n in "$@"; do $S/bl/bin/python finish.py $H/$n/K.pkl $O/$n.glb > $O/$n.log 2>&1 && F+=($O/$n.glb) || { echo "$n failed"; tail -2 $O/$n.log; }; done
node packp.mjs $O/pk --tris ${TRIS:-17000} --tex 1024 "${F[@]}" 2>&1 | grep glb; for f in "${F[@]}"; do cp $O/pk/$(basename $f) ../../../assets/people/; done; python3 people_json.py
