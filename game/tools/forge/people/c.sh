#!/bin/bash
# c.sh "names" "views" SIZE POSE : builds people from cast.py and shows them quickly, two at a time
cd "$(dirname "$0")"; PY=/tmp/claude-0/s/398885315569/scratchpad/bl/bin/python; export OMP_NUM_THREADS=2 NUMBA_NUM_THREADS=2 VW="${2:-bust hero back}" SZ=${3:-640} PO=${4:-idle}; export S=/tmp/claude-0/s/398885315569/scratchpad/work/humans PY
one() { mkdir -p $S/$1; rm -f $S/$1/$1.glb; WHO=$1 timeout 2400 $PY cast.py $S/$1/$1.glb > $S/$1/build.log 2>&1; [ -f $S/$1/$1.glb ] && { tail -1 $S/$1/build.log | cut -c1-220; $PY pq.py $1 "$VW" $SZ $PO p.png; } || { echo "$1 FAILED"; tail -5 $S/$1/build.log | cut -c1-300; }; }
export -f one; echo $1 | tr ' ' '\n' | xargs -P ${J:-2} -I{} bash -c 'one {}'
