# You Wake Up 20,000 Years Ago. A 6-Year-Old Keeps You Alive.

14:30 min horizontal story video (1920x1080, 30 fps, 265 shots), hand-drawn cartoon style. "You" wake up in the Ice Age in avocado pajamas, and a grumpy six-year-old girl (your 741 times great-grandmother) keeps you alive. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `film/pick.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines and writes `web/timing.json`.
2. `film/bgs.py` holds the prompts for the paintings (FLUX.2 klein 4B, Apache-2.0). `film/nacht.py` and `film/ersatz.py` make night, grey and closed-up versions out of finished paintings, `film/upov.py` enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3, as an OpenVINO network).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `fam.js` (the family), `zoo.js` and `stone.js` (animals), `props.js`, `kit.js` (labels, stamps, light), `globus.js` and `maps.js` (globe, maps), `engine.js` (camera, light, transitions), `shots1.js` to `shots5.js` (all shots, timed to spoken words).
4. `film/music.py` writes the music as MIDI and renders it with FluidSynth (FluidR3 GM). `film/mix.py` places about 1950 sounds and mixes voice, music and ambience to -14 LUFS. Bells and sparkles are moved into the key of the music that is playing at that moment. `film/stimmen.py` makes the invented Ice Age language: every syllable belongs to one sign in the speech bubbles. The recordings are listed in `snd/sounds.txt`.

```
cd film/web && npm install
node list.js                      # checks the timing, writes shots.json
node look.js out 620 3 h4@.5      # single frames, here shot h4 in the middle
node bgmiss.js 0 265              # shots that use a painting they did not ask for
node fehler.js 0 60 4             # draws shots 0 to 60 at 4 frames per second and reports errors
node video.js 4 alle              # renders every shot into seg/, unchanged shots are skipped
cd .. && python3 trig.py          # is every trigger inside its own shot?
python3 mix.py -stems && python3 mixcheck.py
python3 tonliste.py               # which recording plays under which spoken line
python3 finalasr.py               # speech recognition on the finished mix
./finish.sh ice-age.mp4           # joins the shots and adds the sound
python3 vcheck.py ice-age.mp4     # timestamps, decoding, black or frozen parts, loudness
python3 finalsheet.py ice-age.mp4 check   # one picture per shot out of the finished video
python3 spruenge.py ice-age.mp4   # single wrong frames, jumps inside shots, flicker (more than 3 flashes per second)
bash ersetze.sh ice-age.mp4 l5     # swap one changed scene in the finished film without encoding everything again
```

`timing.json`, `shots.json`, `map.json` and `globus.json` are included, so the figures can be drawn without the voice models. Missing paintings show up as plain areas.
