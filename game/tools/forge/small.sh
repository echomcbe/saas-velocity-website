#!/bin/bash
# small.sh COMMAND ...   runs a small preview tool (quick, look, pv, prevz, gp, ex ...) when there is room for it:
# three at a time for everybody, and only while enough memory is free. Example: nice -n 5 tools/forge/small.sh python look.py poison_02 out.png
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/roomy.sh"
S=/tmp/claude-0/s/398885315569/scratchpad/slots; mkdir -p $S
while :; do for i in 1 2 3; do exec 6>$S/small$i; flock -n 6 && break 2; done; sleep 2; done
roomy 1800 300; exec "$@"
