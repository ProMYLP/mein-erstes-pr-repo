# What If the GRIM REAPER Was Your Dad and MOTHER NATURE Was Your Mom?

12:50 minutes, horizontal story video (1920x1080, 30 fps, 303 shots), hand-drawn cartoon style. Everything your right hand touches grows. Everything your left hand touches grew. In your house there is only one rule: never clap. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. Death as a skeleton, the immortal jellyfish and apple seeds that need a winter are real; the family, Mrs. Pepper and her dog are our own story. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `film/pick.py`, `film/nochmal.py`, `film/ende.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines (single voices higher or deeper) and writes `web/timing.json`; `film/pausen.py` holds longer pauses where the picture needs time. `film/faketime.py` writes estimated times, so the shots can be drawn before the voice is ready.
2. `film/bgs.py` holds the prompts for the places, `film/voll.py` the prompts for the full paintings (FLUX.2 klein 4B, Apache-2.0). Small repairs are done by code instead of painting again: `gold.py`, `gruen.py` and `alt.py` recolour finished paintings. `film/upbg.py` with `film/upf.py` enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `cast_g.js` (you, Mom, Dad, school, animals, plants), `dinge.js` and `dinge_g.js` (props), `hilf.js` and `hilf_g.js` (table, class, things that sprout or crumble, speech bubbles), `capt.js` with `farben.js` (captions, word by word, with coloured words for each speaker), `kit.js` (labels, stamps, light), `engine.js` (camera, light, transitions), `shots1.js` to `shots5.js` (all shots, timed to spoken words).
4. The shots name their own sounds and the moment they happen; `node snds.js` collects them in `web/snds.json`, `film/mix.py` decides how each name sounds. `mix_amb.py` is the ambience per place, `mix_m.py` the music per scene, `mix_end.py` is the last bus (-14 LUFS). The music is written as MIDI and rendered with FluidSynth (FluidR3 GM); Mom and Dad each have a theme, and both are played together at the end. The recordings are listed in `snd/sounds.txt`.
5. `film/srt.py` writes the subtitles.

```
cd film/web && npm install
node list.js                      # checks the timing, writes shots.json
node sheet.js 0 60 out .3,.8      # contact sheets: shots 0 to 60, at 30 % and 80 % of each shot
node look.js out 620 3 h4@.5      # single frames, here shot h4 in the middle
node fehler.js 0 60 1             # draws shots 0 to 60 at 1 frame per second and reports errors
node bgmiss.js 0 90               # does a shot use a painting it has not announced?
node snds.js                      # collects all sounds of the shots
node video.js 4 alle              # renders every shot into seg/, unchanged shots are skipped
cd .. && python3 mix.py -stems && python3 mixcheck.py   # mix, then list words that are covered by a sound
./finish.sh film.mp4              # joins the shots and adds the sound (KLEIN=23 makes a smaller file)
python3 finalsheet.py film.mp4 check   # one picture per shot out of the finished video
python3 spruenge.py film.mp4      # single wrong frames, jumps inside shots, flicker (more than 3 flashes per second)
python3 spitze.py film.mp4        # loudest samples after the AAC encoder
python3 finalasr.py out.wav 0/4   # speech recognition on the finished mix, first of four parts
```

`timing.json` and `shots.json` are included, so the figures can be drawn without the voice models. Missing paintings show up as plain areas.
