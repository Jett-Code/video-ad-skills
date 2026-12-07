# Sound, captions and the cut

`scripts/assemble.py` does the cut. This file says what to give it and why each setting has the value it has.

In a one-take video the narrator's voice and the marker sounds are already in the clip. What is left to add is the captions and the music, and the loudness has to be set.

## 1. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the finished clip**, by running speech-to-text on the audio that will be in the video. Do not take them from the script: the performance never matches it exactly.
- **Give the speech-to-text the names it cannot know**: the product and the brand. Most services call these key terms. Without them "Pine & Pebble" comes back as "Pinenpebble".
- **Then spell names the way their owners write them.** Speech-to-text writes what it hears ("pine and pebble"). The caption should show "Pine & Pebble".
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "Okay", "start": 0.10, "end": 0.42},
  {"word": "so", "start": 0.48, "end": 0.60}
]
```

## 2. Captions

The captions carry the narrator's words for anyone watching with the sound off. The board is not a replacement for them: it shows the notes, the narrator says the sentences.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | The outline is what separates a caption from the marker writing behind it |
| Weight | The heaviest your font has | Thin letters vanish on a phone, and here they would be lost among the notes |
| Size | About one tenth of the frame's width | Much bigger than the board's small writing, so the two are never confused |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 68% from the top | Where LocalAds puts them for this format |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |
| Punctuation | Drop the trailing comma or full stop | One word with a comma looks like a mistake |

The script groups words for you: up to 3 words and 14 letters, never across a pause or the end of a sentence.

On this format the captions sit on top of a board full of writing. Look at the frames after the cut. If the captions hide the note being written in most scenes, move them for the whole video with `captions.top`.

The last second and a half has no speech, so it has no caption. That is on purpose: the finished board is shown clean.

## 3. Music

The video comes with no music on purpose, so you choose the level.

### The prompt

```
Instrumental background music for a {seconds}-second commercial.
Soft, upbeat modern electronic beat with light synths, steady and friendly.
Instrumental only, no vocals, no lyrics. Keep it quiet and simple so a voiceover
can sit on top.
About {seconds} seconds long.
```

- **Describe the sound. Never name an artist, a studio, a film or a brand.** Music models refuse those prompts.
- **Keep "quiet and simple so a voiceover can sit on top".** Busy music fights the narrator, and this format is a voice explaining.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While the narrator speaks | Drops to 30% of that | The voice has to win |
| What triggers the drop | The word timings | Generated clips are never silent (the marker squeaks all the way through), so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

Because the drop follows the words, the music comes back up by itself in the silent second and a half at the end, and then fades out.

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

- **clips:** the one take. With no `seconds`, all of it is used. Add `from` to skip a slow start, or `seconds` to stop early. Do not cut off the silent ending.
- **voice:** leave it out. The narrator is already in the clip. With no `voice`, the clip's own sound plays at full level.
- **words:** timed on the clip as made, before any speed-up. The script moves them when `speed` changes.
- **speed:** LocalAds plays this format at normal speed, and the script is written for that. If the finished video feels slow, 1.1 speeds picture and sound together and keeps the voice's pitch. Check that the hand still looks natural.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

### If you made it frame by frame

List every clip in order, add the narrator's recording as `voice`, and set `clip_sound` so the marker is heard under the voice:

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "clips/01.mp4", "seconds": 7.6},
    {"file": "clips/02.mp4", "seconds": 6.9}
  ],
  "voice": "voice.wav",
  "clip_sound": 0.35,
  "words": "words.json",
  "music": "music.mp3",
  "captions": {"top": 0.68}
}
```

Each clip plays for as long as its line takes on the recording. Give the last clip its line plus 1.5 seconds. Never slow a clip down to fill time: a slowed hand looks wrong.

## 5. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
