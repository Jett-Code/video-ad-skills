# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

The voices are the video model's own, already inside the clips. Nothing is recorded separately in this format.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the finished clip**, by running speech-to-text on the audio that will be in the video. Do not take them from the script: the performance never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product and the brand. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
- **Then spell names the way their owners write them.** Speech-to-text writes what it hears ("pine and pebble"). The caption should show "Pine & Pebble".
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "Okay,", "start": 0.20, "end": 0.55},
  {"word": "what", "start": 0.70, "end": 0.86}
]
```

## 2. Captions

Most people watch with the sound off, so the captions are the explanation for them. In this format they have one fixed place: the line between the two halves.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 at a time, 3 at most | A full sentence is unreadable at scrolling speed. LocalAds shows one word at a time |
| Case and colour | Upper case, white, thick black outline | Reads over any picture |
| Weight | The heaviest your font has | Thin letters vanish on a phone |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 50% from the top, on the seam | It covers neither the animation's subject nor the face, and it ties the two halves together |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

The script's default height is 60%, which would put the words on the speaker's forehead. Set `captions.top` to 0.50.

## 3. Music

The clips come with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second explainer clip from a video podcast.
A low, subtle cinematic drone with soft pulses, building curiosity, minimal instruments.
Instrumental only, no vocals, no lyrics. Keep it very quiet so two voices can sit on top.
About {seconds} seconds long.
```

- **Describe the sound. Never name an artist, a show, a studio or a brand.** Music models refuse those prompts.
- **Keep "very quiet so two voices can sit on top".** Two voices leave less room than one, and the viewer is also following a picture.
- **A drone, not a beat.** The music builds curiosity under an explanation. A busy beat competes with it.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While someone speaks | Drops to 30% of that | The voices have to win |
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
  "captions": {"top": 0.50, "max_words": 1}
}
```

- **No `voice`.** The voices are in the clip, and the script keeps the clip's own sound at full level when there is no separate voice.
- **Play the take whole.** It was paced as one piece, silent reaction shots included. Use `from` only to skip a slow first half second.
- **words:** timed on the take itself.

### Two clips per shot

Stack each shot first, with the command in the video prompts file. The script cannot stack. Then give it the stacked clips:

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "stacked/shot-01.mp4", "from": 0.1, "seconds": 3.9},
    {"file": "stacked/shot-02.mp4", "from": 0.2, "seconds": 5.6},
    {"file": "stacked/shot-03.mp4", "from": 0.1, "seconds": 2.4}
  ],
  "music": "music.mp3",
  "captions": {"top": 0.50, "max_words": 1}
}
```

- **Cut each stacked clip to its speech.** Run speech-to-text on each one, start it about 0.1 seconds before its first word and end it about 0.25 seconds after its last. Both halves are trimmed together, so the animation stays in step with the words.
- **A reaction clip** keeps its best 2 seconds.
- **Two runs.** The captions need timings on the joined cut, not on the separate clips. Run the script once with no `words` and no `music`, run speech-to-text on that output, save it as `words.json`, then add `words` and `music` to the plan and run it again.
- **Never slow a clip down** to fill time. Slowed speech sounds wrong at once.

### The other settings

- **speed:** 1.0 is what LocalAds uses. Up to 1.15 if the clip feels slow. It speeds picture and sound together and keeps the pitch of the voices.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
