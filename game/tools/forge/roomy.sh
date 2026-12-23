# roomy.sh: source it, then `roomy MB [TRIES]` waits (two seconds per try, 90 tries unless told otherwise) until that much memory is free.
# The machine stops programs when memory runs out, usually the browser that is just testing the game. What counts is the smaller of two
# numbers: what the machine has left, and what is left of the limit for all our programs together (that one is reached first).
free_mb() {
  local a l u i d=/sys/fs/cgroup/memory$(awk -F: '$2=="memory"{print $3}' /proc/self/cgroup); a=$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)
  if [ -r "$d/memory.limit_in_bytes" ]; then l=$(cat "$d/memory.limit_in_bytes"); u=$(cat "$d/memory.usage_in_bytes"); i=$(awk '$1=="total_inactive_file"{print $2}' "$d/memory.stat")
    if [ ${#l} -lt 15 ]; then l=$(( (l - u + ${i:-0}) / 1048576 )); [ "$l" -lt "$a" ] && a=$l; fi; fi; echo "$a"
}
roomy() { local i; for i in $(seq 1 ${2:-90}); do [ "$(free_mb)" -ge "$1" ] && return 0; sleep 2; done; return 0; }
