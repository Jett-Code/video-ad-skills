# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the finished video's own sound**, by running speech-to-text on it. Do not take them from the script: the performance never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product, the brand, the characters. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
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
| Height | 68% from the top | Under the faces, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

LocalAds shows one word at a time. The script groups up to 3 words and 14 letters, never across a pause or the end of a sentence. For the one-word look, set `"max_words": 1` under `captions`.

If the action sits where the captions go, move them with `captions.top` rather than covering it.

## 3. Music

The take comes with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second animated commercial.
Light, playful and warm: pizzicato strings, soft marimba and gentle percussion,
building to a bright, hopeful ending.
Instrumental only, no vocals, no lyrics. Keep it quiet and simple so a voiceover
can sit on top.
About {seconds} seconds long.
```

The prompt describes instruments and a mood. It does not say "like the score of" anything, because music models refuse prompts that name a studio.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While anyone speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | Generated clips are never silent (room sound, effects), so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Change the mood words to fit the story**, but keep "quiet and simple so a voiceover can sit on top". Busy music fights the voice.
- **If the music fails, ship without it.** The ad still works. A library track is fine too: check its licence and put the credit in the post text when the licence asks for one.

## 4. The plan file

For a one-take ad, the voices are already in the clip:

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "take.mp4"}
  ],
  "words": "words.json",
  "music": "music.mp3",
  "speed": 1.0,
  "captions": {"top": 0.68}
}
```

- **clips:** in order. `seconds` is how much of a clip to use; `from` skips a slow start. For a single take, leave both out to use all of it.
- **words:** timed on the take's own sound, before any speed-up. The script moves them when `speed` changes or the take is trimmed at the start.
- **music:** the track from the prompt above. The script loops it if it is short, drops it under the voices and fades it out.
- **speed:** 1.0 by default, up to 1.25. It speeds picture and sound together and keeps the pitch of the voices.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.
- Leave out `voice` and `clip_sound`. They are for a narrator recorded separately, and this format has none.

Shot by shot, list one entry per beat, each trimmed to its speech:

```json
"clips": [
  {"file": "clips/01.mp4", "from": 0.4, "seconds": 3.6},
  {"file": "clips/02.mp4", "from": 0.2, "seconds": 4.9}
]
```

Then time the words on the joined cut, not on the separate clips, so the captions land where the words are.

Paths are relative to the plan file.

## 5. What comes out

A 1080 by 1920 file, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
