#!/usr/bin/env bash
# foundry.sh UNTIL: The Bell Foundry with the language model still loaded: >5 GiB free for 60 s before it starts, >4.6 GiB before its two short pieces, the renderer aborts below 4.15 GiB.
cd /dev/shm/take1; . ./settings.sh; U=$1; export REEL=$HOME/.local/state/chirp-video/rated/r05; unset LAB; mkdir -p aside unfinished; mv final/04-*.mp4 aside/ 2>/dev/null; echo "start $(date -u +%T), out by $U"
taskset -c 13-15 bash -c "exec python3 watch.py $(date -ud "$U" +%s)" & W=$!; sleep .3
bash film.sh "$U" 04:14:$(( $(date -ud "$U" +%s)-$(date +%s)-190 )); KEEP=4710 bash film.sh "$U" ends; wait $W
python3 -c "
from ends import *
import sys
ok=(NEW/'04n.mp4').exists() and len(packets(NEW/'04n.mp4'))==wants()[4] and all((NEW/f'04-{a}.mp4').exists() and len(packets(NEW/f'04-{a}.mp4'))==b-a for a,b,j in pieces(4) if j); print('new Bell Foundry complete:',ok); sys.exit(not ok)" || { mv final/04n.mp4* final/04-*.mp4 unfinished/ 2>/dev/null; cp -p joins_r04/04-*.mp4 final/; echo "put back this afternoon's joins"; }
echo "over $(date -u +%T); renderers left $(pgrep -fc '^timeout .*vis-lab/p[0-9]+\.py')"
