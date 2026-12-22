#!/usr/bin/env bash
# stop.sh [--dry]: end every take 1 renderer and runner. timeout gives the renderer its own process group, so killing the runner's group is not enough.
me=(kill --); [ "${1:-}" = --dry ] && me=(echo would kill --) || touch /dev/shm/take1/STOP
for p in $(pgrep -f '^bash \./album[23]\.sh' ) $(pgrep -f '^timeout .*chirpers17/vis-lab/p[0-9]+\.py'); do
  g=$(ps -o pgid= -p "$p" | tr -d ' '); [ -n "$g" ] && echo "$g"; done | sort -u | while read -r g; do "${me[@]}" "-$g"; done
