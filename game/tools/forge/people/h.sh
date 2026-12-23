#!/bin/bash
# h.sh : hero test, both presets
cd "$(dirname "$0")"; PY=/tmp/claude-0/s/398885315569/scratchpad/bl/bin/python; export OMP_NUM_THREADS=2 NUMBA_NUM_THREADS=2; S=/tmp/claude-0/s/398885315569/scratchpad/work/humans
for w in ${1:-masc fem}; do mkdir -p $S/hero_$w; WHO=$w $PY ringbearer.py $S/hero_$w/hero_$w.glb > $S/hero_$w/build.log 2>&1; tail -1 $S/hero_$w/build.log | cut -c1-200; $PY pq.py hero_$w "${V:-front bust hero}" ${Z:-800} idle p.png; $PY pq.py hero_$w "low back" 700 blink p2.png; done
