# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

The take already holds the picture, the narrator and the small real sounds of the shots (steam, a flame, cloth). The cut adds the captions and the music, and sets the loudness.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the take itself**, by running speech-to-text on its audio. Do not take them from the script: the narrator's pacing never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product and the brand. Most services call these key terms. Without them a name like "Kettlewell" can come back as "kettle well".
- **Then spell names the way their owners write them.**
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "Brushed", "start": 4.30, "end": 4.72},
  {"word": "stainless", "start": 4.76, "end": 5.30}
]
```

## 2. Captions

Most people watch with the sound off. This film has only a few lines, so each caption carries a lot.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over a dark shot and a bright one |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 60% to 68% from the top | Above the app's own text, below the middle of the frame |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |

In a product film the product often sits right where the captions go. After the cut, look at the frames with captions on them. If a caption covers the product, move the captions with `captions.top` (try 0.72) rather than cover the thing you are selling.

## 3. Music

The take comes with no music on purpose, so you choose the track and its level. In this format the music does a lot of the work: three of the seven shots have no words at all.

### The prompt

```
Instrumental music for a {seconds}-second cinematic product commercial.
Sleek and modern: a deep pulse, soft synth pads and crisp percussion, building to
a confident hit at the end.
Instrumental only, no vocals, no lyrics. Keep it simple so a voiceover can sit on
top.
About {seconds} seconds long.
```

- **"Building to a confident hit at the end"** lands on the clean hero shot. Ask for the track at the film's real length so the hit arrives on shot 7 and not after it.
- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Change the mood words to fit the product**, but keep "simple so a voiceover can sit on top".
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | Under the picture's own sounds, not over them |
| While the narrator speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | A generated take is never silent, so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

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
- **speed:** leave it at 1.0. The shots are written to land on 28 seconds at normal speed, and sped-up slow motion is no longer slow motion.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
