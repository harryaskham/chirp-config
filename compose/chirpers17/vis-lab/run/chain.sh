#!/usr/bin/env bash
# chain.sh UNTIL: when the running film.sh stops after its present song, draw what the film cannot do without, then The Bell Foundry if there is time for all of it.
cd /dev/shm/take1; . ./settings.sh; U=$1; E=$(( $(date -ud "$U" +%s)-60 )); G=/sys/class/drm/card0/device
( while [ $(date +%s) -lt $E ]; do echo "$(date +%s) $(( ($(cat $G/mem_info_vram_total)-$(cat $G/mem_info_vram_used))/1048576 ))"; sleep 1; done ) >> vram.log & V=$!
while pgrep -f '^bash (\./)?film\.sh' >/dev/null; do sleep .5; done; sleep 1.5
[ -s final/08n.mp4 ] || { echo "song 8 is missing"; kill $V; exit 1; }
JOBS=ends ./final.sh draw "$U"; left=$(( E-$(date +%s) )); echo "after the needed pieces: $left s left"
if [ $left -gt 560 ] && [ ! -e STOP ] && ! pgrep -f '^timeout .*vis-lab/p' >/dev/null; then
  mkdir -p aside; mv final/04-0.mp4 final/04-11520.mp4 aside/; JOBS="04:14:$((left-90)) ends" ./final.sh draw "$U"
  bash -c '. ./settings.sh; python3 -c "
from ends import *
import sys
ok=(NEW/\"04n.mp4\").exists() and len(packets(NEW/\"04n.mp4\"))==wants()[4] and all((NEW/f\"04-{a}.mp4\").exists() and len(packets(NEW/f\"04-{a}.mp4\"))==b-a for a,b,j in pieces(4) if j); print(\"new Bell Foundry complete:\",ok); sys.exit(not ok)"' || { mkdir -p unfinished; mv final/04n.mp4* final/04-*.mp4 unfinished/ 2>/dev/null; cp -p joins_r04/04-*.mp4 final/; }
fi; kill $V 2>/dev/null; echo "all drawing over $(date -u +%T); renderers left $(pgrep -fc '^timeout .*vis-lab/p[0-9]+\.py')"
