#!/usr/bin/env bash
# final.sh N SPP: one whole song. Needs an allowance: LAB_UNTIL="YYYY-mm-dd HH:MM" (UTC) and LAB_CPUS.
set -euo pipefail
cd /dev/shm/take1; . ./settings.sh; export LAB_CPUS=${CPUS:?cores}; n=$(printf %02d "$1"); o=final/$n.mp4; L=~/.config/chirp/compose/chirpers17/vis-lab
stop=$(date -ud "${LAB_UNTIL:?end of the allowance, UTC}" +%s); left=$((stop-$(date +%s))); (( left > 60 )) || { echo "allowance over"; exit 1; }
exec 9>xtx.lock; flock -n 9 || { echo "another run is active"; exit 1; }
G=/sys/class/drm/card0/device
for _ in $(seq 60); do (( ($(cat $G/mem_info_vram_total)-$(cat $G/mem_info_vram_used))/1048576 > 5120 )) || { echo "VRAM"; exit 1; }; sleep 1; done
(( $(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo) > 10 && $(df --output=avail -BG /dev/shm | tail -1 | tr -dc 0-9) > 4 )) || { echo "memory"; exit 1; }
mkdir -p final; [ ! -e "$o" ] || { echo "$o exists"; exit 1; }
s=$(date -u +%T); set +e
timeout -k 5 $((left-30)) taskset -c "$LAB_CPUS" nice -n 18 chrt -i 0 python3 $L/p$n.py ~/.local/state/chirp-video/rated/r04 $o --device 0 --guard $G --width 1280 --spp "$2" --budget $((left-60)) 2>&1 | grep -v EGL; e=${PIPESTATUS[0]}
echo "$s $(date -u +%T) exit=$e final $n spp $2" | tee -a xtx.log
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration,width,height -of csv=p=0 "$o"; exit "$e"
