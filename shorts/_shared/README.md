# Shared files of the 3D story shorts

Everything the shorts in the neighbour folders have in common: characters, towns, props, renderer, sound functions. Each short only holds its own shots, texts, sounds and music.

To build a short, copy its folder and the files of this folder into one new folder (files of the short win), then:

```
npm install                                    # three.js and fonts
pip install numpy scipy onnxruntime phonemizer-fork espeakng-loader faster-whisper
cp world-winter.js world.js                    # only for shorts in the winter town (see their README)
python3 voice.py                               # voice.wav, timing.json (word times), env.json (mouth movement)
python3 mktpl.py && python3 build.py           # joins story.tpl.js, shots*.js and overlay.js to story.js
node err.js                                    # empty output = the page loads
node alle.js . 0 1 5                           # draws the whole short at a few frames per second and reports errors
node sheet.js 0.37 0.5                         # one preview picture per shot in shots/, writes shots.json
(cat _defs.py; echo; cat _ev.py) > sfx.py      # shorts without _ev.py bring their own sfx.py
python3 sfx.py && ./mix.sh                     # sound effects, then voice + effects at -14 LUFS (mix_final.wav)
python3 score.py && python3 klang.py           # music as MIDI, rendered with FluidSynth (FluidR3 GM); klang.py lists semitone clashes
python3 mixmus.py                              # adds the music, quieter under the voice (fertig.wav)
node render.js video 4 30                      # all frames, 4 workers
./finish.sh fertig.wav short.mp4               # encode
```

`timing.json`, `env.json` and `shots.json` are included in each short, so the pictures can be rendered without the voice models.

Not in the repo:
- `kokoro/`: `onnx/model.onnx`, `tokenizer.json` and the `af_*`, `am_*`, `bf_*`, `bm_*` voices from huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX, all placed flat in this folder (Apache-2.0)
- `whisper/`: files from huggingface.co/Systran/faster-whisper-base.en
- `../snd/raw/`: the CC0 recordings listed in `sounds.txt`

Files:
- `engine.js`: characters (drawn faces, hair, clothes), poses, numbers above heads, camera, light
- `world.js`, `world-winter.js`: the town in summer and at Christmas; `rooms.js`, `xrooms.js`: rooms
- `props.js` and `*props.js`: props, grouped by the short they were first made for
- `kit.js`: small 3D helpers
- `v2/`: newer versions of shared files with the same name; the README of a short says if it needs them (copy them over the older ones)
- `_defs.py`, `_mus.py`: sound and music functions
