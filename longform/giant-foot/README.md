# What If a Giant Foot Was Your Mom? (Wash It Every Night)

12:03 minutes, horizontal story video (1920x1080, 30 fps, 314 shots), hand-drawn cartoon style. Every night at eight o'clock, your mom's foot comes through the kitchen ceiling, and a voice says: wash it. You have ten minutes. You have never seen her face. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. Ashiarai Yashiki ("the foot-washing house"), one of the Seven Wonders of Honjo in old Tokyo, is a real Japanese legend, and so is Daidarabotchi, the giant whose footprints turned into lakes; your dad, Mister Sato, the cow, the man from the insurance, the sock and the tower in the other foot are our own story. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `film/pick.py`, `film/nochmal.py`, `film/ende.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines (mom's lines deeper and slower) and writes `web/timing.json`; `film/pausen.py` holds longer pauses where the picture needs time. `film/faketime.py` writes estimated times, so the shots can be drawn before the voice is ready.
2. `film/bgs.py` holds the prompts for the places, `film/voll.py` and `film/platte.py` the prompts for the full paintings (FLUX.2 klein 4B, Apache-2.0). The painter can't draw a giant foot, so `platte.py` paints the rooms without it and the foot is always drawn by code: it looks the same in every shot and can move. `film/upbg.py` with `film/upf.py` enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `cast_f.js` (the family, the neighbours, the roofers), `dinge.js` and `dinge_f.js` (the foot, the sock, the tower, props), `hilf.js` and `hilf_f.js` (kitchen with the hole, writing on the foot, map, album; `hilf_f.js` is built from `hilf_f.src.js` with `bau_hilf.py`), `capt.js` with `farben.js` (captions, word by word, with coloured words), `kit.js` (labels, stamps, light), `engine.js` (camera, light, transitions), `shots1.js` to `shots5.js` (all shots, timed to spoken words).
4. The shots name their own sounds and the moment they happen; `node snds.js` collects them in `web/snds.json`, `film/mix.py` decides how each name sounds. `mix_amb.py` is the ambience per place, `mix_m.py` the music per scene, `mix_end.py` is the last bus (-14 LUFS). `film/musik4.py` writes the music as MIDI and renders it with FluidSynth (FluidR3 GM): one waltz ("Is the water too hot?") returns in every part of the story, and the roofers' polka turns into a march that ends exactly on the pop. The recordings are listed in `snd/sounds.txt`.
5. `film/srt.py` writes the subtitles.

```
cd film/web && npm install
node list.js                      # checks the timing, writes shots.json
node sheet.js 0 60 out .3,.8      # contact sheets: shots 0 to 60, at 30 % and 80 % of each shot
node look.js out 620 3 h4@.5      # single frames, here shot h4 in the middle
node fehler.js 0 60 1             # draws shots 0 to 60 at 1 frame per second and reports errors
node bgmiss.js 0 90               # does a shot use a painting it has not announced?
node snds.js                      # collects all sounds of the shots
node daumen.js thumb.png          # the thumbnail picture, same foot as in the film
node video.js 4 alle              # renders every shot into seg/, unchanged shots are skipped
cd .. && python3 mix.py -stems && python3 mixcheck.py   # mix, then list words that are covered by a sound
./finish.sh film.mp4              # joins the shots and adds the sound (KLEIN=22 makes a smaller file)
python3 finalsheet.py film.mp4 check   # one picture per shot out of the finished video
python3 spruenge.py film.mp4      # single wrong frames, jumps inside shots, flicker (more than 3 flashes per second)
python3 spitze.py film.mp4        # loudest samples after the AAC encoder
python3 finalasr.py out.wav 0/4   # speech recognition on the finished mix, first of four parts
```

`timing.json` and `shots.json` are included, so the figures can be drawn without the voice models. Missing paintings show up as plain areas.
