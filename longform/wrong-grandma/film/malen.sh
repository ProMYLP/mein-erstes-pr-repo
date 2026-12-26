#!/bin/bash
# Alle Bilder fuer Film 5 malen: erst Orte, dann Aenderungen (einzeln und kleiner, sonst reicht der Speicher nicht), dann die Vollbilder
cd "$(dirname "$0")"; PY=${PY:-python3}; mkdir -p voll bg
ORTE="$(python3 -c 'from bgs import B; print(*[n for n in B if isinstance(B[n],str)])')"; AEND="$(python3 -c 'from bgs import B; print(*[n for n in B if not isinstance(B[n],str)])')"
for i in 1 2; do F=""; for n in $ORTE; do [ -s bg/$n.png ] || F="$F $n"; done; [ -n "$F" ] && $PY paint.py $F; sleep 3; done
for n in $AEND; do for i in 1 2; do [ -s bg/$n.png ] && break; W=1024 H=576 MALLOC_ARENA_MAX=1 $PY paint.py $n; sleep 3; done; done
for i in 1 2; do [ "$(ls voll/*_7.png 2>/dev/null | wc -l)" -ge 10 ] || $PY voll.py; sleep 3; done
echo "ALLES GEMALT $(ls bg/*.png | wc -l) Orte $(ls voll/*.png | wc -l) Vollbilder"
