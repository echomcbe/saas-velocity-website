# queue.sh: source it, then `ticket NAME COUNT FD` waits until one of COUNT places NAME1..NAMECOUNT is free and holds it on file descriptor FD.
# First come, first served; final pictures (TEX 2048 and more) go before previews. Tickets of stopped programs are thrown away.
ticket() { local q=$S/slots/q_$1 t i x
  mkdir -p $q; t=$([ "${TEX:-0}" -ge 2048 ] && echo 0 || echo 1)_$(date +%s%N).$BASHPID; : > $q/$t
  while :; do
    local n=0 mine=; for x in $(ls $q 2>/dev/null); do kill -0 ${x##*.} 2>/dev/null || { rm -f $q/$x; continue; }; n=$((n + 1)); [ $x = $t ] && { mine=1; break; }; [ $n -ge $2 ] && break; done
    if [ -n "$mine" ]; then for i in $(seq 1 $2); do eval "exec $3>$S/slots/$4$i"; flock -n $3 && { rm -f $q/$t; return; }; done
      if [ $1 = webn ] && [ -z "$(ls $S/slots/q_web 2>/dev/null)" ]; then for i in 1 2; do eval "exec $3>$S/slots/web$i"; flock -n $3 && { rm -f $q/$t; return; }; done; fi; fi; sleep 1 # nobody waits in the fast line: the first of the slow line may take a free place there
  done; }
