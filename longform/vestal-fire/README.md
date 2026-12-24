# What Rome Did To Girls Who Let This Fire Go Out

15:25 minutes, horizontal story video (1920x1080, 30 fps, 233 shots), hand-drawn cartoon style. "You" are seven years old and one of the six Vestals who guard the holy fire of Rome. It is three in the morning, and you just closed your eyes. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `film/pick.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines and writes `web/timing.json`. `film/chk.py` checks that every cue in the shots points at an existing word.
2. `film/bgs.py` holds the prompts for the paintings (FLUX.2 klein 4B, Apache-2.0). `film/flick.py` repairs small painting mistakes by calculation (light switches, door handles, a church tower in ancient Rome) and cuts the ladder out of its room. `film/upbg.py` with `film/upf.py` enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `rome.js` (Romans, the goose, dogs, props), `rk.js` (temple, fire, vase pictures, gauge), `kit.js` (labels, stamps, light), `engine.js` (camera, light, transitions), `shots1.js` to `shots5.js` (all shots, timed to spoken words).
4. `film/music.py` writes the music as MIDI and renders it with FluidSynth (FluidR3 GM). The lullaby "I'll watch" returns four times and grows each time. `film/mix.py` places the sounds (`mix_a.py` to `mix_d.py` per chapter, `mix_amb.py` ambience per place, `mix_m.py` music per scene) and mixes to -14 LUFS. Bells and sparkles are moved into the key of the music that is playing at that moment. The recordings are listed in `snd/sounds.txt`.
5. `film/srt.py` writes the subtitles.

The commands are the same as in `../ice-age-boss`.

`timing.json` and `shots.json` are included, so the figures can be drawn without the voice models. Missing paintings show up as plain areas.
