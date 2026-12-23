# How Did Medieval People Actually Survive Winter?

12:23 min horizontal story video (1920x1080, 30 fps, 223 shots) in a hand-drawn stick-figure style. One narrator, painted backgrounds, characters and all moving parts drawn by code, own music, real CC0 sound recordings. Paintings, audio and models are not in the repo.

How it is built:

1. `long/script.py` holds the narration, one entry per line. `ml/narr.py` speaks it (Qwen3-TTS, Apache-2.0), `long/align.py` checks every line with speech recognition and stores the word times, `long/join.py` joins the lines and writes `web/timing.json`.
2. `long/bgs.py` holds the prompts for the paintings. `ml/paint.py` paints them (FLUX.2 klein 4B, Apache-2.0, OpenVINO on CPU), `long/fixbg.py` removes chimneys and glass by hand, `long/viewfix.py` swaps the view in doors and windows for another season, `ml/up.py` enlarges them (Real-ESRGAN anime 6B, BSD-3).
3. `long/web/` draws the film on a canvas: `toon.js` (figures), `zoo.js` (cow, pig, hens, props), `kit.js` (labels, stamps, light), `pieces.js` (furniture, bed, hands), `maps.js`, `engine.js` (camera, light, transitions), `shots1.js` to `shots5.js` (all shots, timed to spoken words).
4. `long/music.py` writes the music as MIDI and renders it with FluidSynth (FluidR3 GM). `long/mix.py` places about 1100 sounds and mixes voice, music and ambience to -14 LUFS. The recordings are listed in `snd/sounds.txt`.

```
cd long/web && npm install
node list.js                      # checks the timing, writes shots.json
node sheet.js 0 20 preview        # contact sheet of shots 0 to 20
node look.js out 620 3 h4@.5      # single frames, here shot h4 in the middle
node video.js 4 alle              # renders every shot into seg/, unchanged shots are skipped
cd .. && python3 mix.py -stems && python3 mixcheck.py
./finish.sh winter.mp4            # joins the shots and adds the sound
KLEIN=26 ./finish.sh small.mp4    # same, but encoded again with CRF 26 for a smaller file
python3 tri.py check.jpg          # three frames of every finished shot, to look for mistakes
python3 vcheck.py winter.mp4      # timestamps, decoding, black or frozen parts, loudness
```

`timing.json`, `shots.json` and `map.json` are included, so the figures can be drawn without the voice models. Missing paintings show up as plain brown areas.
