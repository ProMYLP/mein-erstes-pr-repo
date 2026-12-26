#!/bin/bash
# Alle Bilder fuer Film 3 malen: erst Orte, dann die Vollbilder
cd "$(dirname "$0")"; PY=${PY:-python3}; mkdir -p voll bg
ORTE="garten haus flur flur_nacht kueche stube stube_nacht kueche_nacht garten_nacht garten_meer weg huette zimmer bahnhof kyoto dorf_meer bad haus_winter park park_kirsch strand wald amt restaurant bus arzt strasse fest garten_mai garten_tomaten"
for i in 1 2; do F=""; for n in $ORTE; do [ -f bg/$n.png ] || F="$F $n"; done; [ -n "$F" ] && $PY paint.py $F; sleep 4; done
for i in 1 2; do [ "$(ls voll/*_7.png 2>/dev/null | wc -l)" -ge 11 ] || $PY voll.py; sleep 4; done
echo "ALLES GEMALT $(ls bg/*.png | wc -l) Orte $(ls voll/*.png | wc -l) Vollbilder"
