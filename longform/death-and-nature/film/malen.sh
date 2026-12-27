#!/bin/bash
# Alle Bilder fuer Film 6 malen, die wichtigsten zuerst: Orte, dann Aenderungen (einzeln und kleiner, sonst reicht der Speicher nicht), dann die Vollbilder
cd "$(dirname "$0")"; PY=${PY:-python3}; mkdir -p voll bg
ORTE="kueche haus veranda urwelt weg huegel strand keller"; AEND="laden_dschungel laden_gold strasse_schnee haus_dschungel haus_gold huegel_gold haus_schnee"
for i in 1 2; do F=""; for n in $ORTE; do [ -s bg/$n.png ] || F="$F $n"; done; [ -n "$F" ] && $PY paint.py $F; sleep 2; done
for i in 1 2; do $PY voll.py t_a v_klatsch v_hund v_tanz v_weizen v_welle v_schluss v_urzeit v_hamster v_sommer; sleep 2; done
for n in $AEND; do for i in 1 2; do [ -s bg/$n.png ] && break; W=1024 H=576 MALLOC_ARENA_MAX=1 $PY paint.py $n; sleep 2; done; done
$PY voll.py t_b t_a:21 t_b:21
echo "ALLES GEMALT $(ls bg/*.png | wc -l) Orte $(ls voll/*.png | wc -l) Vollbilder"
