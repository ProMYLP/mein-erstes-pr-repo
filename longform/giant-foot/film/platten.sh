#!/bin/bash
# Bild-Aenderungen einzeln malen (ein Prozess pro Bild, sonst reicht der Speicher nicht)
cd "$(dirname "$0")"; PY=${PY:-python3}
for n in "$@"; do for i in 1 2; do [ -s voll/p_${n}_7.png ] && break; MALLOC_ARENA_MAX=1 $PY platte.py $n; sleep 2; done; done
echo "ALLE $(ls voll/p_*_7.png | wc -l)"
