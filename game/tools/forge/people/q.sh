#!/bin/bash
# q.sh NAME "views" [SIZE] : quick build and software render, result work/humans/NAME/q.png
S=/tmp/claude-0/s/398885315569/scratchpad; WD=$S/work/humans/$1; mkdir -p $WD; rm -f $WD/q.png; cd "$(dirname "$0")"; [ "${DRAFT:-1}" = 0 ] && unset DRAFT || export DRAFT=1; V="${2:-hero face}" Z=${3:-560} OMP_NUM_THREADS=2 NUMBA_NUM_THREADS=2 timeout 580 $S/bl/bin/python $1.py $WD/$1.glb 2>&1 | tail -${T:-4} | cut -c1-600
