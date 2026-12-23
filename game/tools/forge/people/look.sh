#!/bin/bash
# look.sh NAME "views" SIZE SAMPLES : builds people/NAME.py and renders the views into work/humans/NAME/now.png. SKIP=1 render only, DRAFT=0 full quality, ONLY=head just the head, ARENA backdrop.
P=$(cd "$(dirname "$0")" && pwd); S=/tmp/claude-0/s/398885315569/scratchpad; n=$1; W=$S/work/humans/${DIR:-$n}; mkdir -p $W $S/slots; [ "${DRAFT:-1}" = 0 ] && unset DRAFT || export DRAFT=1; cd $P; export OMP_NUM_THREADS=2 NUMBA_NUM_THREADS=2
if [ -z "$SKIP" ]; then while :; do for i in 1 2; do exec 8>$S/slots/b$i; flock -n 8 && break 2; done; sleep 1; done
  rm -f $W/$n.glb; timeout ${BT:-400} $S/bl/bin/python $n.py $W/$n.glb > $W/build.log 2>&1; exec 8>&-; tail -1 $W/build.log | cut -c1-400; [ -f $W/$n.glb ] || { tail -14 $W/build.log | cut -c1-500; echo BUILD FAILED; exit 1; }; fi
[ "$2" = none ] && exit 0
while :; do for i in 1 2 3; do exec 9>$S/slots/$i; flock -n 9 && break 2; done; sleep 1; done
timeout ${RT:-400} $S/bl/bin/python studio.py $W/$n.glb $W ${3:-560} ${4:-8} "${2:-hero face}" "$POSE" ${ARENA:-sky} > $W/render.log 2>&1 && echo $W/now.png || { tail -5 $W/render.log; echo RENDER FAILED; }
