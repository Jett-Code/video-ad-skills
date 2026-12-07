# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

In a one-take video the voices and the sounds of the place are already in the clip. What is left to add is the captions and the music, and the loudness has to be set.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the finished clip**, by running speech-to-text on the audio that will be in the video. Do not take them from the script: the performance never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product, the brand, the person. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
- **Then spell names the way their owners write them.** Speech-to-text writes what it hears ("pine and pebble"). The caption should show "Pine & Pebble".
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "If", "start": 0.20, "end": 0.31},
  {"word": "the", "start": 0.33, "end": 0.42}
]
```

## 2. Captions

The scenes themselves carry no text. The captions are the only words on screen, and they carry the speech for anyone watching with the sound off.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over any room |
| Weight | The heaviest your font has | Thin letters vanish on a phone |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 68% from the top | Where LocalAds puts them for this format |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

The script groups words for you: up to 3 words and 14 letters, never across a pause or the end of a sentence.

In this format the thing that changes is often low in the frame: a floor, a skirting board, the foot of a wall. Look at the frames after the cut. If the captions cover the change, move them for the whole video with `captions.top` (for example `0.45`, above the middle) rather than hiding the one thing the viewer came to see.

## 3. Music

The video comes with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second commercial.
Warm acoustic guitar and light percussion, calm at the start, lifting at the
reveal and ending bright.
Instrumental only, no vocals, no lyrics. Keep it quiet and simple so a voiceover
can sit on top.
About {seconds} seconds long.
```

- **"calm at the start, lifting at the reveal and ending bright"** follows the video's own shape: the problem, the change, the payoff.
- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Keep "quiet and simple so a voiceover can sit on top".**
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While someone speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | Generated clips are never silent, so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

Because the drop follows the words, the music rises by itself through any stretch of the change where nobody speaks.

## 4. The plan file

For a one-take video:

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

- **clips:** the one take. With no `seconds`, all of it is used. Add `from` to skip a slow start, or `seconds` to stop early.
- **voice:** leave it out. The voices are already in the clip. With no `voice`, the clip's own sound plays at full level.
- **words:** timed on the clip as made, before any speed-up. The script moves them when `speed` changes.
- **speed:** LocalAds plays this format at normal speed, and the script is written for that. If the finished video feels slow, 1.1 speeds picture and sound together and keeps the voices' pitch. Check that the person still moves naturally.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

### If you made it scene by scene

List every clip in order. If the narrator was recorded separately, add the recording as `voice` and set `clip_sound` so the room is heard under it:

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "clips/01-before.mp4", "seconds": 5.6},
    {"file": "clips/02-change.mp4", "seconds": 8.0},
    {"file": "clips/03-after.mp4", "seconds": 5.0},
    {"file": "clips/04-product.mp4", "seconds": 6.4}
  ],
  "voice": "narrator.wav",
  "clip_sound": 0.35,
  "words": "words.json",
  "music": "music.mp3",
  "captions": {"top": 0.68}
}
```

One limit to know: `clip_sound` turns down every clip by the same amount. If a person speaks on camera inside one of the clips, that line is turned down too. Either give that line to the narrator, or set `clip_sound` to 1.0 and turn down the clips with no speech yourself before running the script:

```
ffmpeg -i clips/01-before.mp4 -c:v copy -af "volume=0.35" clips/01-before-quiet.mp4
```

Use the quiet files in the plan for every clip where only the narrator is heard, and the untouched file for the clip where the person speaks.

Never trim or cut inside the change clip. It is one continuous shot, and it has to stay one.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
