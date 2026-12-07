# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

The voices are the video model's own, recorded in the take. You do not record or add a voice.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the take**, by running speech-to-text on it. Do not take them from the script. The performance never matches it exactly.
- **Give the speech-to-text the names it cannot know:** the product and the brand. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
- **Then spell names the way their owners write them.** Speech-to-text writes what it hears ("pine and pebble"). The caption should show "Pine & Pebble". This matters most in the last line, where the product's name is the whole point.
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "He's", "start": 0.20, "end": 0.41},
  {"word": "been", "start": 0.44, "end": 0.60}
]
```

Compare the heard words with the script while you are here. A changed word in a product fact, or in the product's name, means a retake.

## 2. Captions

Most people watch with the sound off, and this format has no words on screen of its own, so the captions carry the product's name and the call to action.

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

LocalAds shows one word at a time at 68% from the top. The script's own defaults are up to 3 words at 60%, so set the height for this format, and set `max_words` to 1 if you want the same look:

```json
"captions": {"top": 0.68, "max_words": 1}
```

Look at the frames from the product shot. If a caption lands on the product's name while it fills the frame, move the captions with `captions.top` (0.60 to 0.76).

## 3. Music

The take comes with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second social media ad.
Cheap, punchy and upbeat: a simple drum machine beat, a bouncy bass line and a
short synth hook, like a phone video's backing track.
Instrumental only, no vocals, no lyrics. Keep it simple so voices sit on top.
About {seconds} seconds long.
```

- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Cheap on purpose.** The prompt asks for "a phone video's backing track" so the music matches the footage.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.
- **If the music cannot be made, ship without it.** The ad still works.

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

The voices are already in the clip, so there is no `voice`.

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

- **clips:** the one take. Add `"from": 0.4` to skip a slow start, so the first frame is already the problem, and `"seconds"` to stop before a dead ending. The script moves the word timings to match `from`.
- **words:** timed on the take as it came back, before any trim or speed-up.
- **speed:** 1.0 is the default. LocalAds also offers a faster cut at 1.25. The script takes 0.9 to 1.25, speeds picture and sound together, and keeps the voices' pitch.

Paths are relative to the plan file.

### Two takes

If you made the ad in two takes, each clip carries its own speech, and the script cannot move word timings clip by clip. So do it in two passes:

1. Run the plan with both clips trimmed (`from`, `seconds`) and no `words` and no `music`. That gives the joined cut.
2. Run speech-to-text on that joined cut, save `words.json`, then run the plan again with `words` and `music` added and the same clips.

Keep `speed` at 1.0 in the first pass. The word timings are always given at normal speed; the script moves them when `speed` changes.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the ad is neither quieter nor harsher than the videos around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
