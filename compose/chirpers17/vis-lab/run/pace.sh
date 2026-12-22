#!/usr/bin/env bash
# pace.sh: pictures handed to the encoder so far, and the speed over the last few seconds
p=$(pgrep -f '^ffmpeg .*rawvideo.*libx264' | head -1); a=$(awk '/rchar/{print $2}' /proc/$p/io); sleep ${1:-8}; b=$(awk '/rchar/{print $2}' /proc/$p/io)
echo "$(date -u +%T) $(tr '\0' ' ' < /proc/$p/cmdline | grep -o '[0-9n-]*\.mp4' | tail -1) pictures $((b/3686400)), $(awk -v d=$((b-a)) -v s=${1:-8} 'BEGIN{n=d/3686400; printf "%.1f ms each", n?s*1000/n:0}')"
