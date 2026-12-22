#!/usr/bin/env bash
# soft.sh PIECE OUT args: software GL, one idle thread, small, no graphics card
cd /dev/shm/take1; . ./settings.sh; export LAB_CPUS=12 LP_NUM_THREADS=1; rm -rf out/$2 out/$2.jpg
timeout 230 taskset -c 12 nice -n 18 chrt -i 0 python3 ~/.config/chirp/compose/chirpers17/vis-lab/$1.py ~/.local/state/chirp-video/rated/r04 out/$2 "${@:3}" 2>&1 | grep -v EGL
