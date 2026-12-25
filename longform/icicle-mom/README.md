# What If Tsurara-onna Was Your Mom? (She Melts Every Spring)

10:57 minutes, horizontal story video (1920x1080, 30 fps, 229 shots), hand-drawn cartoon style. A lonely man in the snowy north of Japan falls in love with the last icicle on his roof. "You" are their son. Every spring your mom melts, and what is left of her stays in the freezer. Then the power goes out. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. The old legend is the Japanese folk tale of Tsurara-onna, the icicle woman; the family, the comb and the toaster are our own story. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `film/pick.py`, `film/nochmal.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines and writes `web/timing.json`.
2. `film/bgs.py` holds the prompts for the backgrounds, `film/fotos.py` the prompts for the pictures in the family album (FLUX.2 klein 4B, Apache-2.0). `film/fixfoto.py`, `film/flick.py` and `film/sommer.py` repair small painting mistakes by calculation (wrong eye colour, snow inside a room, winter colours in summer). `film/upbg.py` with `film/upf.py` enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `cast.js` (the family), `ice.js` (icicles, melting, frost), `dinge.js` (props), `hilf.js` (album pages, places), `capt.js` (captions, word by word), `kit.js` (labels, stamps, light), `engine.js` (camera, light, transitions), `shots1.js` to `shots5.js` (all shots, timed to spoken words).
4. The shots name their own sounds and the moment they happen; `node snds.js` collects them in `web/snds.json`, `film/mix.py` decides how each name sounds. `mix_amb.py` is the ambience per place, `mix_m.py` the music per scene, `mix_end.py` the last bus (-14 LUFS). `film/music.py` writes the music as MIDI and renders it with FluidSynth (FluidR3 GM). The recordings are listed in `snd/sounds.txt`.
5. `film/srt.py` writes the subtitles.

```
cd film/web && npm install
node list.js                      # checks the timing, writes shots.json
node look.js out 620 3 h4@.5      # single frames, here shot h4 in the middle
node fehler.js 0 60 4             # draws shots 0 to 60 at 4 frames per second and reports errors
node snds.js                      # collects all sounds of the shots
node video.js 4 alle              # renders every shot into seg/, unchanged shots are skipped
cd .. && python3 mix.py -stems && python3 mixcheck.py
./finish.sh icicle-mom.mp4        # joins the shots and adds the sound
python3 finalsheet.py icicle-mom.mp4 check   # one picture per shot out of the finished video
python3 spruenge.py icicle-mom.mp4   # single wrong frames, jumps inside shots, flicker (more than 3 flashes per second)
python3 finalasr.py out.wav 0/4   # speech recognition on the finished mix, first of four parts
```

`timing.json` and `shots.json` are included, so the figures can be drawn without the voice models. Missing paintings show up as plain areas.
