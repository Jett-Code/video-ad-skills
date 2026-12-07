# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

The presenter's voice is the video model's own, already inside the clips. Nothing is recorded separately in this format.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the finished clip**, by running speech-to-text on the audio that will be in the video. Do not take them from the script: the performance never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product and the brand. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
- **Then spell names the way their owners write them.** Speech-to-text writes what it hears ("pine and pebble"). The caption should show "Pine & Pebble".
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "If", "start": 0.20, "end": 0.31},
  {"word": "your", "start": 0.33, "end": 0.48}
]
```

## 2. Captions

Most people watch with the sound off, so the captions are the explanation for them.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 at a time, 3 at most | A full sentence is unreadable at scrolling speed. LocalAds shows one word at a time |
| Case and colour | Upper case, white, thick black outline | Reads over any picture |
| Weight | The heaviest your font has | Thin letters vanish on a phone |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 68% from the top | Across the chest, under the face, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

A person talking to the camera fills the middle of the frame, so captions at the script's default height (60%) can land on a chin or on the product held beside the face. Set `captions.top` to 0.68.

## 3. Music

The clips come with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second talking-to-camera social video.
Soft, modern and light: muted electric piano, warm bass and a gentle beat.
Instrumental only, no vocals, no lyrics. Keep it very quiet and simple so the voice stays clear.
About {seconds} seconds long.
```

- **Describe the sound. Never name an artist, a studio or a brand.** Music models refuse those prompts.
- **Keep "very quiet and simple so the voice stays clear".** The viewer is following a list, and a missed word loses a point.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While the presenter speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | Generated clips are never silent, so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

## 4. The plan file

### One take

```json
{
  "out": "final.mp4",
  "clips": [{"file": "take.mp4"}],
  "words": "words.json",
  "music": "music.mp3",
  "speed": 1.0,
  "captions": {"top": 0.68, "max_words": 1}
}
```

- **No `voice`.** The voice is in the clip, and the script keeps the clip's own sound at full level when there is no separate voice.
- **Play the take whole.** It was paced as one piece. Use `from` only to skip a slow first half second: the hook has to be heard within 2 seconds.
- **words:** timed on the take itself.

### Shot by shot

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "clips/01-hook.mp4", "from": 0.1, "seconds": 3.6},
    {"file": "clips/02-mistake-one.mp4", "from": 0.2, "seconds": 3.7},
    {"file": "clips/03-mistake-two.mp4", "from": 0.1, "seconds": 3.8}
  ],
  "music": "music.mp3",
  "captions": {"top": 0.68, "max_words": 1}
}
```

- **Cut each clip to its speech.** Run speech-to-text on each clip, start it about 0.1 seconds before its first word and end it about 0.25 seconds after its last. A model fills spare seconds with a person standing in silence, and those silences are what make a talking video feel slow.
- **Two runs.** The captions need timings on the joined cut, not on the separate clips. Run the script once with no `words` and no `music`, run speech-to-text on that output, save it as `words.json`, then add `words` and `music` to the plan and run it again.
- **Never slow a clip down** to fill time. Slowed speech sounds wrong at once.

### The other settings

- **speed:** 1.0 is what LocalAds uses. Up to 1.15 if the video feels slow. It speeds picture and sound together and keeps the pitch of the voice.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
