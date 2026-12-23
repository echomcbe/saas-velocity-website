# roomy.sh: source it, then `roomy MB` waits (three minutes at most) until that much memory is free.
# The machine stops programs when it runs out of memory, usually the browser that is just testing the game.
roomy() { local i; for i in $(seq 1 90); do [ "$(awk '/MemAvailable/{print int($2/1024)}' /proc/meminfo)" -ge "$1" ] && return 0; sleep 2; done; return 0; }
