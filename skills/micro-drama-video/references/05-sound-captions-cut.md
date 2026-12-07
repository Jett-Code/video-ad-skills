# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

The take already carries the dialogue and the sounds of the scenes. The voices are the video model's own. The cut adds three things: captions, music, and the right loudness.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the finished take**, by running speech-to-text on the video the model made. Do not take them from the script: the performance never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product, the brand, the people. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
- **Then spell names the way their owners write them.** Speech-to-text writes what it hears ("pine and pebble"). The caption should show "Pine & Pebble".
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "It", "start": 0.00, "end": 0.14},
  {"word": "is", "start": 0.18, "end": 0.30}
]
```

## 2. Captions

Most people watch with the sound off, so the captions are the script for them.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 at a time | One word is the easiest thing to read at scrolling speed. The script allows up to 3 if you prefer |
| Case and colour | Upper case, white, thick black outline | Reads over any picture |
| Weight | The heaviest your font has | Thin letters vanish on a phone |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 68% from the top | A little below the middle: under the faces, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

The script never lets a caption cross a pause or the end of a sentence.

Fast dialogue between three people is hard to follow without them, so check that every line shows.

## 3. Music

The take comes with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second short drama.
Tense and emotional at first: low strings, a soft pulsing piano and light
percussion, rising, then turning warm and triumphant near the end.
Instrumental only, no vocals, no lyrics. Keep it quiet and simple so dialogue can
sit on top.
About {seconds} seconds long.
```

The music has the same shape as the story: tense, then a turn, then warm. If your twist lands early or late, say where in the prompt ("turning warm about two thirds of the way through").

- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Change the mood words to fit the story**, but keep the last instruction about staying simple. Busy music fights the voice.
- **If the music fails or is refused, ship without it.** The video still works.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While someone speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | Generated clips are never silent (room tone, effects), so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

The script sets all of these. You only give it the music file and the word timings.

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
  "captions": {"top": 0.68, "max_words": 1}
}
```

- **clips:** one clip, the take. Leave `seconds` out to use all of it. Use `from` to skip a dead half second at the start, so the first line lands in the first second.
- **voice:** leave it out. The dialogue is already in the take, and the script then plays the take's own sound at full level.
- **words:** timed on the take as made, before any trim or speed-up. The script moves them for you.
- **speed:** 1.0 to 1.25. The script is written to land on its length at normal speed. If the finished drama drags, 1.1 to 1.25 tightens it and keeps the voices' pitch.
- **captions:** `top` is how far down they sit, `max_words` how many show at once. Raise `max_words` to 3 if you prefer short phrases.

Paths are relative to the plan file.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
