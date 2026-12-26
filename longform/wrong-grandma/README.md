# What If 9 Urban Legends Picked The WRONG Grandma?

15:13 minutes, horizontal story video (1920x1080, 30 fps, 361 shots), hand-drawn cartoon style. At midnight, a woman with a slit mouth asks your grandma: am I pretty? You're too thin, says Grandma, sit down. By Thursday, eight monsters sit in the kitchen in slippers. Then number nine knocks, and for the first time in your life you see your grandma afraid. One narrator, painted backgrounds, figures and all moving parts drawn by code, own music, real CC0 sound recordings. The nine legends (Kuchisake-onna, Aka Manto, Mary's phone calls, Bloody Mary, the vanishing hitchhiker, Hanako-san, La Llorona, the banshee, and Death who plays games) are real folklore; Grandma Rose, "you", the soup and the 468 Thursdays are our own story. Paintings, audio and models are not in the repo.

How it is built:

1. `film/script.py` holds the narration. It is spoken by Qwen3-TTS (Apache-2.0, same steps as in `../winter-1314`), `film/pick.py`, `film/nochmal.py`, `film/ende.py` and `film/align.py` choose the takes and store the word times, `film/join.py` joins the lines (the doll higher, Death deeper) and writes `web/timing.json`; `film/pausen.py` holds longer pauses where the picture needs time. `film/faketime.py` writes estimated times, so the shots can be drawn before the voice is ready.
2. `film/bgs.py` holds the prompts for the places, `film/voll.py` the prompts for the full paintings (FLUX.2 klein 4B, Apache-2.0). Small repairs are done by code instead of painting again: `flurnacht.py` and `schulnacht.py` turn the hallway and the school into night versions, `tagkueche.py` takes the painted rain out of the kitchen (lines from the evening painting, light and colours from the day painting, guided filter), `weiden.py`, `autofarbe.py` and `endebild.py` fix single spots. `film/upbg.py` with `film/upf.py` enlarges everything to 2560x1440 (Real-ESRGAN anime 6B, BSD-3).
3. `film/web/` draws the film on a canvas: `toon.js` (figures), `cast_o.js` (Grandma, you, the legends, the monsters), `dinge.js` and `dinge_o.js` (props), `hilf.js` and `hilf_o.js` (kitchen table with everybody, card game, car, camp fire, speech bubbles; `hilf_o.js` is built from `hilf_o.src.js` with `bau_hilf.py`), `capt.js` with `farben.js` (captions, word by word, with coloured words for each speaker), `kit.js` (labels, stamps, light), `engine.js` (camera, light, transitions), `shots1.js` to `shots5.js` (all shots, timed to spoken words).
4. The shots name their own sounds and the moment they happen; `node snds.js` collects them in `web/snds.json`, `film/mix.py` decides how each name sounds. `mix_amb.py` is the ambience per place, `mix_m.py` the music per scene, `mix_end.py` is the last bus (-14 LUFS). The music is written as MIDI and rendered with FluidSynth (FluidR3 GM); every legend has a small theme of its own, and all of them come back in the kitchen. The recordings are listed in `snd/sounds.txt`.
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
python3 grossblatt.py film.mp4 big .55 # the same in large, 24 per sheet: hands and props that sit wrong only show up here
python3 spruenge.py film.mp4      # single wrong frames, jumps inside shots, flicker (more than 3 flashes per second)
python3 spitze.py film.mp4        # loudest samples after the AAC encoder
python3 finalasr.py out.wav 0/4   # speech recognition on the finished mix, first of four parts
```

`timing.json` and `shots.json` are included, so the figures can be drawn without the voice models. Missing paintings show up as plain areas.
