#!/usr/bin/env bash
# final.sh check   : is r05 the approved soundtrack, and how long will drawing take?
# final.sh draw 'YYYY-MM-DD HH:MM' : draw everything on the XTX, watched, out by then. Only after fast-qwen says the card is clear.
cd /dev/shm/take1; . ./settings.sh; export REEL=$HOME/.local/state/chirp-video/rated/r05; unset LAB LAB_DRAFT LAB_AT; L=$HOME/.local/state/chirp-eco/rated/final-seed0.json
J="${JOBS:-01:12:620 08:10:480 04:14:470 ends}"
if [ "$1" = check ]; then taskset -c 13-15 chrt -i 0 nice -n 19 python3 lock.py $REEL $L || exit 1; DRY=1 taskset -c 13-15 chrt -i 0 nice -n 19 bash film.sh '2026-12-23 09:00' $J | tail -1; awk '{p+=$3-$2; n++} END{print n" shorter pieces, "p" pictures"}' album/jobs; exit; fi
[ "$1" = draw ] || exit 2; E=$(date -ud "$2" +%s); echo "start $(date -u +%T), out by $2"; cp $L final/approved.json
taskset -c 13-15 bash -c "exec python3 watch.py $E" & W=$!; sleep .3
bash film.sh "$2" $J; echo "film.sh exit $? at $(date -u +%T)"; wait $W; echo "drawing processes left: $(pgrep -fc '^timeout .*vis-lab/p[0-9]+\.py')"; grep -c "exit=0" <(tail -n 60 xtx.log); ls -la final/ | awk '$5>0{print $5,$9}' | grep mp4
