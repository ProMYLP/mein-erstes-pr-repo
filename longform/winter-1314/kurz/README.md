# Three portrait shorts out of the winter film

1080x1920, 30 fps, about one minute each: Christmas 1314 (`a`), a cow as a heater (`b`), sleeping twice (`c`). They reuse the narrator lines, figures and recordings of the long film (`../long`, `../snd`) and add a few new lines and tall paintings.

```
python3 sprich.py && python3 waehl.py    # new narrator lines (zeilen.py), keeps the best take
python3 bau.py                           # voice_<k>.wav and web/timing_<k>.json from old and new lines
python3 malen.py && python3 hoch.py      # tall paintings (bgs.py), enlarged to 1440x2560
python3 tisch.py                         # more wood around the Christmas table
cd web && node sheet.js && ./alle.sh     # previews, then all shots of the three shorts
cd .. && python3 ton.py a                # sounds (ton_a.py), music and voice, -14 LUFS
python3 fertig.py a short-a.mp4          # joins the shots and adds the sound
python3 pruef.py a short-a.mp4           # frozen or black parts, jumps, loudness
```

Paintings, audio and models are not in the repo.
