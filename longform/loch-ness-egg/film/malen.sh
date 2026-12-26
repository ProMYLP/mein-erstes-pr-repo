#!/bin/bash
# Alle Bilder fuer Film 2 malen: erst Orte, dann die Vollbilder, dann die Varianten vom Steg (kleiner, damit der Speicher reicht)
cd "$(dirname "$0")"; PY=${PY:-python3}; mkdir -p voll bg
ORTE="steg_seite steg strand strand_nacht strand_morgen dorf dorf_nacht saal hof stube teich see tief strasse autofenster lager hotel museum jaeger werkbank laden laden_aussen boot see_oben dachboden"
for i in 1 2; do F=""; for n in $ORTE; do [ -f bg/$n.png ] || F="$F $n"; done; [ -n "$F" ] && $PY paint.py $F; sleep 4; done
for i in 1 2; do [ "$(ls voll/*_7.png 2>/dev/null | wc -l)" -ge 10 ] || $PY voll.py; sleep 4; done
for g in "1152 640" "1024 576" "1024 576" "960 544"; do set -- $g; F=""; for n in steg_tag steg_winter steg_alt steg_licht; do [ -f bg/$n.png ] || F="$F $n"; done; [ -z "$F" ] && break; echo "Groesse $1x$2:$F"; W=$1 H=$2 $PY paint.py $F; sleep 5; done
echo "ALLES GEMALT $(ls bg/*.png | wc -l) Orte $(ls voll/*.png | wc -l) Vollbilder"
