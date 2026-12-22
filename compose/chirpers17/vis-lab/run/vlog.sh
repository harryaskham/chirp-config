#!/usr/bin/env bash
# vlog.sh SECONDS: free video memory, once a second, into vram.log
cd /dev/shm/take1; . ./settings.sh; G=/sys/class/drm/card0/device; e=$((SECONDS+$1)); while (( SECONDS < e )); do echo "$(date +%s) $(( ($(cat $G/mem_info_vram_total)-$(cat $G/mem_info_vram_used))/1048576 ))"; sleep 1; done >> vram.log
