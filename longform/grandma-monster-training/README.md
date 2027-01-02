# What If Your GRANDMA Was Secretly Training You to Fight MONSTERS for 10 YEARS?

15:47 minutes, horizontal story video (1920x1080, 30 fps, 409 shots), hand-drawn cartoon style. Shoes next to the bed, toes to the door. If somebody bows, you bow lower. You always thought your grandma was just a little weird. Then you have to walk through a forest with seven monsters, and you think they are just really nice people. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. The monsters and their weak points are from old folk tales (Kappa, hopping vampire, headless horseman, siren, Baba Yaga, troll, werewolf); Grandma, her brother and the kid are our own story. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `film/pick.py`, `film/nochmal.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines (single voices higher or deeper) and writes `web/timing.json`; `film/pausen.py` holds longer pauses where the picture needs time. `film/faketime.py` writes estimated times, so the shots can be drawn before the voice is ready.
2. `film/bgs.py` holds the prompts for the places, `film/voll.py` the prompts for the full paintings (FLUX.2 klein 4B, Apache-2.0). `film/upbg.py` with `film/upf.py` enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `cast_w.js` (you, Grandma, the seven monsters), `dinge.js`, `dinge_g.js` and `dinge_w.js` (props), `hilf.js` and `hilf_w.js` (rules, notes, forest, speech bubbles), `capt.js` with `farben.js` (captions, word by word, with coloured words for each speaker), `kit.js` (labels, stamps, light), `engine.js` (camera, light, transitions), `shots1.js` to `shots6.js` (all shots, timed to spoken words).
4. The shots name their own sounds and the moment they happen; `node snds.js` collects them in `web/snds.json`, `film/mix.py` decides how each name sounds. `mix_amb.py` is the ambience per place, `mix_m.py` the music per scene, `mix_end.py` is the last bus (-14 LUFS). The music (`musik7.py`) is written as MIDI and rendered with FluidSynth (FluidR3 GM). One song runs through the whole film: first badly played on a recorder, then as a weapon, then as a music box, and at the end by the whole orchestra. The recordings are listed in `snd/sounds.txt`.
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
