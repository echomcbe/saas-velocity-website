#!/bin/bash
# stop.sh PID [PID ...]   the only way to stop a program on this shared machine. Give the ids you wrote down when YOU started the program ("cmd & echo $!").
# Refuses lists from a search: at most 4 ids, plain numbers, each still running a tool of this project; stops that program and its own children, nothing else.
[ $# -ge 1 ] && [ $# -le 4 ] || { echo "give 1 to 4 process ids that you started yourself"; exit 1; }
kids() { for c in $(pgrep -P "$1"); do kids "$c"; done; echo "$1"; }
for p in "$@"; do
  [[ $p =~ ^[0-9]+$ ]] && [ "$p" -gt 100 ] || { echo "$p: not a plain process id"; exit 1; }
  c=$(tr '\0' ' ' < /proc/$p/cmdline 2>/dev/null); [ -n "$c" ] || { echo "$p: no longer running"; continue; }
  case "$c" in *stage.py*|*creatures/*.py*|*.mjs*|*prev*.py*|*pv.py*|*qk.py*|*show.sh*|*run.sh*|*final.sh*|*draft.sh*|*play.sh*) ;; *) echo "$p: not a tool of this project, left alone: ${c:0:90}"; continue;; esac
  echo "stopping $p: ${c:0:120}"; kill $(kids "$p") 2>/dev/null
done
