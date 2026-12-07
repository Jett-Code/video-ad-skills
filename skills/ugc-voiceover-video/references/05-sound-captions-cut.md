# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

## 1. Word timings

Captions and the music level both follow her words, so you need each word's start and end time.

- **Take the timings from the finished voice**, by running speech-to-text on the audio that will be in the video: the take itself on route 1, her recording on route 2. Do not take them from the script. The performance never matches it exactly.
- **Give the speech-to-text the names it cannot know:** the product and the brand. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
- **Then spell names the way their owners write them.** Speech-to-text writes what it hears ("pine and pebble"). The caption should show "Pine & Pebble".
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "So", "start": 0.00, "end": 0.16},
  {"word": "my", "start": 0.20, "end": 0.31}
]
```

## 2. Captions

Most people watch with the sound off, so the captions are the script for them.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over any picture |
| Weight | The heaviest your font has | Thin letters vanish on a phone |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 68% from the top | Under her face, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

LocalAds shows one word at a time at 68% from the top. The script's own defaults are up to 3 words at 60%, so set the height for this format, and set `max_words` to 1 if you want the same look:

```json
"captions": {"top": 0.68, "max_words": 1}
```

If her hands and the product sit where the captions go in most shots, move the captions with `captions.top` (0.55 to 0.72) and do not cover the product.

## 3. Music

The take comes with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second social media video.
A soft, warm acoustic beat: light guitar, gentle percussion and a round bass.
Instrumental only, no vocals, no lyrics. Keep it quiet and simple so a voice can
sit on top.
About {seconds} seconds long.
```

- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Keep "quiet and simple so a voice can sit on top".** She is talking the whole way through, and busy music fights her.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.
- **If the music cannot be made, ship without it.** The ad still works.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While she speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | Generated clips are never silent, so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

## 4. The plan file

### Route 1: one take

The voice is already in the clip, so there is no `voice`.

```json
{
  "out": "final.mp4",
  "clips": [{"file": "take.mp4"}],
  "words": "words.json",
  "music": "music.mp3",
  "speed": 1.0,
  "captions": {"top": 0.68}
}
```

- **clips:** the one take. Add `"from": 0.4` to skip a slow start, and `"seconds"` to stop before a bad ending. The script moves the word timings to match `from`.
- **words:** timed on the take as it came back, before any trim or speed-up.
- **speed:** 1.0 is the default. LocalAds also offers a faster cut at 1.25. The script takes 0.9 to 1.25, speeds picture and sound together, and keeps the voice's pitch.

### Route 2: voice and pictures apart

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "clips/01.mp4", "seconds": 4.6},
    {"file": "clips/02.mp4", "seconds": 4.9, "from": 0.3}
  ],
  "voice": "voice.wav",
  "clip_sound": 0.35,
  "words": "words.json",
  "music": "music.mp3",
  "captions": {"top": 0.68}
}
```

- **voice:** her recording. The words are timed on it.
- **clip_sound:** how loud the clips' own room sounds are under her voice.
- Each clip plays for as long as its line takes on the recording: start it about 0.1 seconds before the line's first word and end it about 0.25 seconds after the last. If a line is longer than its clip, split the line across two clips. Never slow a clip down.

Paths are relative to the plan file.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
