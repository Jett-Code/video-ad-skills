# Sound, captions and the cut

`scripts/assemble.py` does the cut. For a vlog the cut is small: trim the take, add captions if the user wants them, set the loudness.

## 1. No music

A vlog has no score. The room's real sounds are what make it read as a real vlog: the kettle, the spoon, the tap, the creator's own voice with the room's echo on it.

- Do not add a music track, however quiet.
- Do not clean up the sound. A little room echo and handling noise belongs there.
- If the take came back with music in it, redo the take. You cannot take music out afterwards.

Leave `music` out of the plan file.

## 2. The voice

The creator's voice is the video model's own, recorded in the take with the room's sound. You do not record or add a voice.

## 3. Captions, if the user wants them

A vlog has few words, and some people post them without captions. Ask. If the answer is yes, the captions follow the same rules LocalAds uses for every video.

### Word timings

- **Take the timings from the take**, by running speech-to-text on it. Do not take them from the script.
- **Give the speech-to-text the product's name** as a key term, so it is not misheard. Then spell it the way the brand writes it.
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "Morning.", "start": 0.30, "end": 0.78},
  {"word": "I", "start": 1.05, "end": 1.12}
]
```

Ad-libs such as "Mmm" may not be heard as words. Leave them without a caption.

### The look

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over any picture |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 68% from the top | Below the chin in a selfie shot, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

LocalAds shows one word at a time at 68% from the top. The script's own defaults are up to 3 words at 60%, so set the height:

```json
"captions": {"top": 0.68, "max_words": 1}
```

## 4. The plan file

```json
{
  "out": "final.mp4",
  "clips": [{"file": "take.mp4"}],
  "words": "words.json",
  "speed": 1.0,
  "captions": {"top": 0.68}
}
```

- **clips:** the one take. Add `"from": 0.4` to skip a dead start, and `"seconds"` to stop before a dead ending. The script moves the word timings to match `from`.
- **voice:** leave it out. The voice is in the take.
- **music:** leave it out.
- **words** and **captions:** leave both out for a vlog with no captions.
- **speed:** 1.0 is the default. LocalAds also offers a faster cut at 1.25. The script takes 0.9 to 1.25, speeds picture and sound together, and keeps the voice's pitch.

Paths are relative to the plan file.

### Two or three takes

If you made the vlog in more than one take, list the clips in order with `from` and `seconds` to trim each. The script cannot move word timings clip by clip, so for captions do it in two passes:

1. Run the plan with no `words`. That gives the joined cut.
2. Run speech-to-text on that joined cut, save `words.json`, then run the plan again with `words` added and the same clips.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the vlog is neither quieter nor harsher than the videos around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
