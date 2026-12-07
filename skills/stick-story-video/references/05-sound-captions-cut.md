# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the finished voice**, by running speech-to-text on the audio that will be in the video. Do not take them from the script: the performance never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product, the brand, the person. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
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
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over any picture |
| Weight | The heaviest your font has | Thin letters vanish on a phone |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 55% to 68% from the top (default 60%) | Under the faces, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

The script groups words for you: up to 3 words and 14 letters, never across a pause or the end of a sentence.

If a split-screen or a low subject sits where the captions go, move them with `captions.top` rather than covering the action.

## 3. Music

The video clips come with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second animated short.
Light and quirky: a plucked bass, a toy glockenspiel and finger snaps, steady and
a little mischievous.
Instrumental only, no vocals, no lyrics. Keep it quiet and simple so a voiceover
can sit on top.
About {seconds} seconds long.
```

- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Change the mood words to fit the story**, but keep "quiet and simple so a voiceover can sit on top". Busy music fights the narrator.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While the narrator speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | Generated clips are never silent, so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

## 4. The plan file

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "clips/01.mp4", "seconds": 4.2},
    {"file": "clips/02.mp4", "seconds": 4.8, "from": 0.3}
  ],
  "voice": "voice.wav",
  "clip_sound": 0.35,
  "words": "words.json",
  "music": "music.mp3",
  "speed": 1.0,
  "captions": {"top": 0.60}
}
```

- **clips:** in order. `seconds` is how much of the clip to use; `from` skips a slow start.
- **voice:** the narrator's recording, for the shot-by-shot route. Leave it out for a one-take video, whose voice is already in the clip.
- **clip_sound:** how loud the clips' own sounds are under a separate voice. Ignored when there is no `voice`.
- **words:** timed on the voice as recorded, before any speed-up. The script moves them when `speed` changes.
- **speed:** 1.0 to 1.15. It speeds picture and sound together and keeps the voice's pitch.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

### Cutting clips to the voice (shot by shot)

Each clip plays for as long as its line takes, measured on the recording:

- start a clip about 0.1 seconds before its first word,
- end it about 0.25 seconds after its last word,
- if a line is longer than its clip, split the line across two clips. Never slow a clip down: slowed animation looks broken.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
