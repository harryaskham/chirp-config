#!/usr/bin/env bash
# guarded.sh SECONDS CORES CMD...: run on those cores at idle class; stop it if the music's reserve drops under 60 s, the playback log goes quiet, or time is up.
cd /dev/shm/take1; . ./settings.sh; S=$(ls -t ~/.local/state/chirp-eco/sampler/groove-sample-*.log | head -1); T=$((SECONDS+$1)); C=$2; shift 2; low=999; echo "start $(date -u +%T)"
setsid taskset -c $C chrt -i 0 nice -n 19 "$@" & M=$!
while kill -0 $M 2>/dev/null; do b=$(tail -n1 "$S" | awk '{print int($4)}'); age=$(( $(date +%s)-$(stat -c %Y "$S") )); (( b < low )) && low=$b
  (( b < 60 || age > 20 || SECONDS > T )) && { echo "stopping: reserve $b s, log age $age s, time left $((T-SECONDS)) s"; kill -- -$M; for p in $(pgrep -f "^timeout .*vis-lab/p[0-9]+\.py"); do kill -- "-$p"; done; break; }; sleep 1; done
wait $M; echo "exit $? at $(date -u +%T), lowest reserve $low s"
