#!/bin/bash
# run.sh NAME WORKDIR "views" [pose.json text] [azimuth] [size] [samples]   builds creatures/NAME.py, then renders each view (hero face side back). Queues so only 3 jobs run at once.
F=$(cd "$(dirname "$0")" && pwd); S=/tmp/claude-0/s/398885315569/scratchpad; n=$1; W=$2; views=$3; pose=${4:-'{}'}; az=${5:-32}; size=${6:-640}; spp=${7:-14}; mkdir -p "$W" $S/slots; export NUMBA_NUM_THREADS=1 OMP_NUM_THREADS=2
pri() { [ "${TEX:-0}" -ge 2048 ] && renice -n -9 -p $BASHPID >/dev/null 2>&1 || renice -n -4 -p $BASHPID >/dev/null 2>&1; } # final pictures get their place first, but short previews run faster
pri; . $F/queue.sh; . $F/roomy.sh; slot() { ticket render 3 9 ''; roomy 2200 300; }
[ -n "$SKIP" ] || { slot; timeout 170 $S/bl/bin/python $F/creatures/$n.py $W/$n.glb ${TEX:-1536} > $W/build.log 2>&1 || { tail -4 $W/build.log; echo "BUILD FAILED"; exit 1; }; exec 9>&-; tail -1 $W/build.log; }
glow=$(grep -m1 '^GLOW' $F/creatures/$n.py | grep -o '#[0-9a-fA-F]*'); [ $n = water ] && export WATER=${WATER-.30}
for v in $views; do a=$az; [ $v = side ] && a=90; [ $v = back ] && a=$((az+150)); ( slot; timeout ${RT:-170} $S/bl/bin/python $F/stage.py $W/$n.glb $W/$v.png $size $spp "$pose" "${glow:-#8899ff}" $a $([ $v = face ] && echo face || echo hero) > $W/$v.log 2>&1 && echo "$W/$v.png" || { tail -3 $W/$v.log; echo "$v FAILED"; } ) & done; wait
