# Portrait Shorts cut from the long films

Eleven vertical story Shorts (1080x1920, 30 fps, 65 to 82 seconds), each made from one of the long films in `../longform`. They are not cropped videos: every shot is drawn again for the tall picture with its own camera, a new first line, a funny subscribe line in the middle and a last line that points to the full film. Paintings, audio and models are not in the repo.

| Folder | Short | Film |
| --- | --- | --- |
| `e1` | There's A Woman In Your Freezer. Don't Worry, It's Just Mom. | `icicle-mom` |
| `e2` | Mom Is Outside Your Window. So Who's Touching Your Shoulder? | `icicle-mom` |
| `f1` | A Giant Foot Comes Through Your Ceiling Every Night. It's Your Mom. | `giant-foot` |
| `f2` | You Told Everyone Your Mom Is A Pilot. Then Her Foot Landed. | `giant-foot` |
| `g1` | Your Dad Is DEATH. Your Mom Is MOTHER NATURE. Never Clap. | `death-and-nature` |
| `g2` | Death Came To Career Day. He Practiced For Three Weeks. | `death-and-nature` |
| `w1` | Your Grandma Has Weird Rules. Every One Of Them Stops A Monster. | `grandma-monster-training` |
| `w2` | The Boogeyman Took Grandma's Brother. Tonight He's Back. | `grandma-monster-training` |
| `s1` | Your Mom Wears A Paper Bag. Because If You See Her Face, You Turn To Stone. | `medusa-and-invisible-man` |
| `s2` | Your Dad Is Invisible. And By Friday, You Have To Draw Him. | `medusa-and-invisible-man` |
| `s3` | Your Mom Is 8 Feet Tall. Your Dad Is 1 Inch Tall. Today She Put On Her Left Shoe. | `eight-feet-one-inch` |

How it is built:

1. `zeilen.py` holds the new spoken lines, `plan.py` says which lines of the film and which new lines make up a Short, and how long the pauses are. `waehl.py` compares the takes of the new lines (speech recognition, speed, pitch) and stores the word times.
2. `python3 bau.py s1` joins the voice and writes `s1/web/timing.json`. The word numbers of the film lines stay the same, so shots can be reused.
3. `python3 mach.py s1 medusa-and-invisible-man` copies the drawing code of the film and changes its engine: the world stays 1920x1080, the canvas becomes 1080x1920, zoom 1 shows the full height. The files in `vor/` replace the ones of the film: `abo.js` (subscribe button, film card, arrows at the end), `capt.js` (big captions), `page.html` and the test programs.
4. `<short>/shots1.js` holds the shots; copy it to `<short>/web/shots1.js`. `prompts.json` holds the prompts of the painted pictures (FLUX.2 klein 4B, Apache-2.0), `hochhk.py` enlarges them to 1440x2560 (Real-ESRGAN anime 6B, BSD-3). `flick.py` and `flick_schuh.py` repair painting mistakes by hand: the head of the invisible dad, a stranger in the flour cloud, tiny letters, a shoe in the wrong colour.
5. `tonbau.py` or `tonbau2.py` takes over the sound programs of the film; `<short>/mix_m.py` (music), `mix_ort.py` (ambience of the new pictures), `mix_abo.py` and `mix_neu.py` (new sounds) belong to the Short. `musikpruef.py` looks for gaps and overlaps in the music.

```
cd s1/web
F=1 node list.js                     # checks the timing, writes shots.json
F=1 node sheet.js 0 40 out .35,.85   # contact sheets
F=1 node look.js out 470 4 s3@.5     # single frames, here shot s3 in the middle
F=1 node fehler.js 0 99 2            # draws every shot at 2 frames per second and reports errors
F=1 node bgmiss.js 0 99              # does a shot use a painting it has not announced?
node snds.js                         # collects all sounds of the shots
cd .. && python3 mix.py -stems       # mix, -14 LUFS
cd .. && python3 mixcheck.py s1 -k   # lists words that are covered by a sound
cd s1/web && node video.js 4 alle    # renders every shot into seg/, unchanged shots are skipped
cd ../.. && python3 fertig.py s1 s1.mp4 && python3 pruef.py s1 s1.mp4   # joins and checks the video
```

`timing.json` of every Short is included, so the figures can be drawn without the voice models. Missing paintings show up as plain areas.
