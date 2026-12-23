#!/bin/bash
# board.sh: the shared board of everybody who builds this game. One line per post, so all know what is happening.
#   tools/board.sh say NAME "what changed, what you need, what others must know"     post (names: tools/board.sh who)
#   tools/board.sh new NAME          everything posted since you last looked
#   tools/board.sh all [N]           the last N posts (30)
#   tools/board.sh find WORD         search the board
#   tools/board.sh who               who builds what, and how to write to them directly
# Posts are news, not orders. If two of you want the same file or disagree, write to each other; if that does not settle it, to "main".
B=/tmp/claude-0/s/398885315569/scratchpad/board; mkdir -p $B/read; touch $B/posts.txt
case "$1" in
  say) [ -n "$3" ] || { echo 'use: board.sh say NAME "text"'; exit 1; }; t=$(printf '%s' "$3" | tr '\n' ' ' | cut -c1-1000); printf '%s  %-10s %s\n' "$(date -u +%H:%M)" "$2" "$t" >> $B/posts.txt; echo posted;;
  new) f=$B/read/$2; n=$(cat $f 2>/dev/null || echo 0); tail -n +$((n + 1)) $B/posts.txt | tail -40; wc -l < $B/posts.txt > $f;;
  all) tail -n ${2:-30} $B/posts.txt;;
  find) grep -i -- "$2" $B/posts.txt | tail -30;;
  who) cat $B/who.txt;;
  *) sed -n 2,8p "$0";;
esac
