#!/bin/bash
# two.sh "a b c" "views" AZ SIZE SPP : several creatures at once, prints only problems
S=/tmp/claude-0/s/398885315569/scratchpad/work; cd "$(dirname "$0")"; for c in $1; do ( timeout 285 ./show.sh $c "${2:-hero face}" ${3:-30} ${4:-640} ${5:-6} > $S/$c.log 2>&1 ) & done; wait
for c in $1; do grep -q FAILED $S/$c.log && { echo "== $c"; tail -n 8 $S/$c.log | cut -c1-330 | grep -v '\^\^\^\^'; } || echo "$c ok $(grep saved $S/$c.log)"; done
