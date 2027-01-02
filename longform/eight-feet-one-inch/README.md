# What If Your MOM Was 8 FEET TALL and Your DAD Was 1 INCH TALL?

11:51 minutes, horizontal story video (1920x1080, 30 fps, 276 shots), hand-drawn cartoon style. Mom bumps into every lamp, Dad lives in a tea cup, and there is one magic hammer with one wish left. Dad secretly wants to be as tall as Mom. Mom secretly wants to be as small as Dad. Both tell you: don't tell. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. The tall woman (Taka-onna, drawn in 1776), the one-inch boy (Issun-boshi) and his magic hammer are real Japanese folklore; the family is our own story. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `../medusa-and-invisible-man/film/pick.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines (single voices higher or deeper) and writes `web/timing.json`; `film/pausen.py` holds longer pauses where the picture needs time.
2. `film/bgs.py` holds the prompts for the places, `film/voll.py` the prompts for the full paintings (FLUX.2 klein 4B, Apache-2.0). `film/upbg.py` (with `upf.py` from `../death-and-nature/film`) enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `cast_t.js` (you, tall Mom, tiny Dad, the ogre, neighbours), `dinge.js` and `dinge_t.js` (props), `hilf.js` and `hilf_t.js` (rooms seen from very high and very low, close-ups of painted places, measuring tape, speech bubbles), `capt.js` with `farben.js` (captions, word by word, with coloured words for each speaker), `kit.js` (labels, stamps, light), `engine.js` (camera, light, transitions), `shots1.js` to `shots6.js` (all shots, timed to spoken words).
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
