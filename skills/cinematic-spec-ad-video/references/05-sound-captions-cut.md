# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

The take already holds the picture, the narrator and the small real sounds of the scenes (rain, a match, a door). The cut adds the score and the captions, and sets the loudness.

## 1. Word timings

Captions and the score's level both follow the words, so you need each word's start and end time.

- **Take the timings from the take itself**, by running speech-to-text on its audio. Do not take them from the script: a slow read drifts further from the script than a fast one.
- **Give the speech-to-text the names it cannot know**: the product and the brand. Most services call these key terms. Without them a name like "Tallow Lane" can come back as "tallow lain".
- **Then spell names the way their owners write them.**
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "Some", "start": 2.10, "end": 2.48},
  {"word": "days", "start": 2.60, "end": 3.05}
]
```

## 2. The score

In this format the music carries the emotion. The take comes with none on purpose, so the score is yours to shape.

### The prompt

```
Instrumental score for a {seconds}-second cinematic TV commercial: warm piano,
soft strings and a gentle pulse.
It starts sparse, builds through the middle and swells to its peak in the last
{hero seconds} seconds, then resolves on a clean final chord.
Instrumental only, no vocals, no lyrics. Leave room for a voiceover.
About {seconds} seconds long.
```

- **{seconds}** is the finished video's real length, measured, not the script's.
- **{hero seconds}** is the length of the last scene, the hero shot: usually 5 or 6. The score peaks while the product is alone on screen and the narrator says its name.
- **"Starts sparse, builds, swells, resolves"** is the shape of the story. A track that is loud from the first second leaves the ending nowhere to go.
- **"Warm piano, soft strings and a gentle pulse"** is the sound of the warm and emotional mood. For another mood, change these words and keep the rest.
- **Describe the sound. Never name an artist, a composer, a film or a brand.** Music models refuse those prompts.
- **If you use a library track instead**, check its licence, put the credit in the post text when the licence asks for one, and pick a track that builds. A flat loop will not carry the ending.

### Check the build before you cut

A score that peaks too early or too late spoils the hero shot. Measure how loud the track is second by second and see where the peak falls:

```
ffmpeg -v error -i music.mp3 -af "aresample=48000,asetnsamples=48000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=-" -f null - | grep RMS_level | awk -F= '{printf "%d s  %s dB\n", NR-1, $2}'
```

The loudest seconds should be the last five or six. If they are not, make the track again.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | Under the scenes' own sounds and the voice |
| While the narrator speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | A generated take is never silent, so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

The voiceover is sparse, so the score is at its full level for most of the ad. That is intended.

## 3. Captions

Most people watch with the sound off. With so few words, every caption matters.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over a dark room and a bright window |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 60% to 68% from the top | Under the faces, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |

In the hero shot the product may sit where the captions go. Look at those frames after the cut. If a caption covers the label, move the captions with `captions.top` (try 0.74) rather than cover the name of the thing you are selling.

## 4. The plan file

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "take.mp4"}
  ],
  "words": "words.json",
  "music": "music.mp3",
  "speed": 1.0,
  "captions": {"top": 0.62}
}
```

- **clips:** one clip, the take. Add `"from": 0.3` to skip a slow start, and `"seconds"` to use less than the whole clip.
- **No `voice`.** The narrator is already in the take.
- **words:** timed on the take. The script moves them if you trim the start or change the speed.
- **speed:** leave it at 1.0. The slow read and the slow camera are the format. Sped up, it stops sounding like a commercial.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
