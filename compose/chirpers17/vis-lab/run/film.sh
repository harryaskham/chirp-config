#!/usr/bin/env bash
# film.sh UNTIL JOB...   e.g. film.sh '2026-12-22 21:00' 01:12:620 08:10:480 04:14:470 ends
# One song at a time on the XTX; NN:SPP:SECONDS draws a whole song to final/NNn.mp4, `ends` draws every opening, ending and changed moment, `joins` only the openings and endings. REEL=…/r05 draws to the newer notes. UNTIL is the hard stop agreed with fast-qwen.
# Terms: >5 GiB free for 60 s before the first job and through each one before the next; each job starts only if it can finish; threads stay on the cores in ./cpus.
set -uo pipefail
cd /dev/shm/take1; . ./settings.sh; L=${LAB:-$HOME/.config/chirp/compose/chirpers17/vis-lab}; R=${REEL:-$HOME/.local/state/chirp-video/rated/r04}; G=/sys/class/drm/card0/device
END=$(( $(date -ud "$1" +%s) - 60 )); shift; [ -n "${DRY:-}" ] || { exec 9>xtx.lock; flock -n 9 || { echo "another run is active"; exit 1; }; rm -f STOP; }
free(){ echo $(( ($(cat $G/mem_info_vram_total)-$(cat $G/mem_info_vram_used))/1048576 )); }
[ -n "${DRY:-}" ] || { ( exec 9>&-; while :; do echo "$(date +%s) $(free)"; sleep 1; done ) >> vram.log & W=$!; trap 'kill $W 2>/dev/null' EXIT; }
ready(){ awk -v keep=${KEEP:-5120} -v n="$(date +%s)" '{if($1<=n-60){p=$1;q=$2;next} if(p&&$1-p>3)bad=1; if($2<=keep)bad=1; p=$1} END{exit !(q>keep && !bad && n-p<=3)}' vram.log; }
job(){ # name, piece, seconds, spp, out, rest
  local name=$1 piece=$2 est=$3 spp=$4 o=$5; shift 5
  [ -s "$o" ] && { echo "$name already drawn"; return 0; }
  [ -n "${DRY:-}" ] && { echo "$name  $est s at most  -> $o  $*"; TOT=$((${TOT:-0}+est)); return 0; }
  until ready; do [ -e STOP ] && return 1; sleep 1; (( $(date +%s)+est < END )) || break; done
  [ -e STOP ] && return 1; local left=$(( END-$(date +%s) )); (( est < left )) || { echo "$name needs $est s, $left s left: not started"; return 0; }
  (( $(free) > ${KEEP:-5120} )) || { echo "$name: too little VRAM"; return 1; }
  (( $(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo) > 10 && $(du -sm . | cut -f1) < 3500 && $(df --output=avail -BM /dev/shm | tail -1 | tr -dc 0-9) > 4600 )) || { echo "$name: memory"; return 1; }
  export LAB_CPUS=$(cat cpus); local s=$(date -u +%T)
  timeout -k 5 $left taskset -c "$LAB_CPUS" nice -n 18 chrt -i 0 env LD_PRELOAD=$PWD/stay.so python3 $L/p$piece.py $R $o --device 0 --guard $G --width 1280 --spp $spp --budget $((left-20)) "$@" 2>&1 | grep --line-buffered "each\|rror\|budget"
  local e=${PIPESTATUS[0]}; echo "$s $(date -u +%T) exit=$e $name $(stat -c %s $o 2>/dev/null) bytes" | tee -a xtx.log; (( e == 0 )) || { mv -f "$o" "$o.bad"; return 1; }; }
SPP=(0 12 12 12 14 48 16 12 10 12 12)
for j in "$@"; do
  if [ "$j" = ends ] || [ "$j" = joins ]; then # ends: joins and every moment whose notes changed; joins: only the joins
    python3 ends.py jobs $([ "$j" = joins ] && echo plain) > album/jobs || exit 1
    while read -r n a b est w <&3; do [ "$w" = - ] && w=; job "$n from $a $w" $n $est ${SPP[10#$n]} final/$n-$a.mp4 --span $a $b --join $w || exit 1; done 3< album/jobs
  else IFS=: read -r n spp est <<< "$j"; job "$n whole" $n $est $spp final/${n}n.mp4 --keys $(python3 ends.py keys $n) || exit 1; fi
done; [ -n "${DRY:-}" ] && echo "at most $((TOT/60)) min in all" || echo "all jobs done $(date -u +%T)"
