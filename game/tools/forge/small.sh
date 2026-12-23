#!/bin/bash
# small.sh COMMAND ...   runs a small tool (quick, look, pv, prevz, gp, count, pack ...) when it is its turn and there is room for it:
# first come, first served, three at a time for everybody, and only while enough memory is free. pack.mjs has a line of its own, one at a time.
# Short jobs run at high priority so that they are out of the way quickly; final renders fill the rest of the processor.
# Example: tools/forge/small.sh python look.py poison_02 out.png
F=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd); S=/tmp/claude-0/s/398885315569/scratchpad; mkdir -p $S/slots; . $F/queue.sh; . $F/roomy.sh
case "$*" in *pack.mjs*) TEX= ticket packs 1 6 pack;; *) TEX= ticket small 3 6 small;; esac
renice -n -6 -p $BASHPID >/dev/null 2>&1; roomy 1500 60; exec "$@"
