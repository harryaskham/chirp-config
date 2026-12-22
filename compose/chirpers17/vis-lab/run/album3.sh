#!/usr/bin/env bash
# album.sh "NN SPP EST_SECONDS" ... : final renders, one song at a time, on the agreed terms (22 Dec, hard stop 14:10 GMT)
# Free VRAM is sampled once a second throughout. The last 60 s of a song serve as the next song's check; otherwise a fresh 60 s.
set -uo pipefail
cd /dev/shm/take1; . ./settings.sh; L=~/.config/chirp/compose/chirpers17/vis-lab; R=~/.local/state/chirp-video/rated/r04; G=/sys/class/drm/card0/device
END=$(date -ud '2026-12-22 14:09' +%s); mkdir -p final; exec 9>xtx.lock; flock -w 5000 9 || { echo "another run is active"; exit 1; }
free(){ echo $(( ($(cat $G/mem_info_vram_total)-$(cat $G/mem_info_vram_used))/1048576 )); }
( exec 9>&-; while :; do echo "$(date +%s) $(free)"; sleep 1; done ) >> vram.log & W=$!; trap 'kill $W 2>/dev/null' EXIT
ready(){ # the last 60 s are covered: every reading above 5120 MiB, no gap longer than 3 s, first reading at least 60 s old
  awk -v n="$(date +%s)" '{if($1<=n-60){p=$1;q=$2;next} if(p&&$1-p>3)bad=1; if($2<=5120)bad=1; p=$1} END{exit !(q>5120 && !bad && n-p<=3)}' vram.log; }
for job in "$@"; do set -- $job; n=$1; spp=$2; est=$3; o=final/$n${4:-}.mp4
  [ -e STOP ] && { echo "STOP file"; break; }
  [ -e "$o" ] && { echo "$n already rendered"; continue; }
  until ready; do [ -e STOP ] && break 2; sleep 1; (( $(date +%s) + est < END )) || break; done
  left=$(( END-$(date +%s) )); (( est < left )) || { echo "$n needs $est s, $left s left: not started"; continue; }
  (( $(free) > 5120 )) || { echo "$n: VRAM $(free) MiB at launch"; break; }
  (( $(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo) > 10 )) || { echo "RAM"; break; }
  (( $(du -sm . | cut -f1) < 3500 && $(df --output=avail -BM /dev/shm | tail -1 | tr -dc 0-9) > 4600 )) || { echo "tmpfs"; break; }
  export LAB_CPUS=$(cat cpus); s=$(date -u +%T)
  timeout -k 5 $left taskset -c "$LAB_CPUS" nice -n 18 chrt -i 0 env LD_PRELOAD=$PWD/stay.so python3 $L/p$n.py $R $o --device 0 --guard $G --width 1280 --spp "$spp" --budget $((left-40)) 2>&1 | grep --line-buffered -v EGL | awk 'NR<3||NR%15==0||/each|rror|budget/{print;fflush()}'
  e=${PIPESTATUS[0]}; m=$(awk -v t="$(date -ud "$s" +%s)" '$1>=t{if(!l||$2<l)l=$2}END{print l}' vram.log)
  echo "$s $(date -u +%T) exit=$e song $n${4:-} spp $spp minfree=${m}MiB $(stat -c %s $o 2>/dev/null) bytes" | tee -a xtx.log
  ffprobe -v error -show_entries stream=codec_type,nb_frames,duration -of csv=p=0 "$o"
  (( e == 0 )) || { mv "$o" "$o.bad"; break; }
done
