# Laying the song, the captions and the cut

`scripts/assemble.py` does the cut. The song takes the place a narrator's recording has in other formats. This file says what to prepare, what to put in the plan, and why.

## 1. Trim the song

The song must start at the offset you measured (0.3 seconds before the first sung word), run exactly as long as the video, and fade out at the end. The script cannot trim the start of a sound file, so do this first:

```
ffmpeg -v error -ss {offset} -i song.mp3 -t {video seconds} \
  -af "volume=0.7,afade=t=out:st={video seconds - fade}:d={fade}" song-cut.wav
```

- **offset:** from the song file. In the example, 0.54.
- **video seconds:** the real length of the silent take, from ffprobe. Not the planned length.
- **fade:** 2 seconds, or a quarter of the video if that is shorter.
- **volume=0.7:** a finished song is already as loud as a file can be. Adding the video's own sounds on top would push it past the limit and distort. LocalAds uses a limiter for this. The script has none, so turn the song down a little here. The last step of the script brings the whole mix back up to the right loudness.

## 2. Move the word timings

The timings you have are on the song's own clock. The video's clock starts at the offset. For every word:

```
new start = start - offset
new end   = end - offset, and never past the end of the video
```

Drop any word whose new start is below 0 or past the end of the video. Save the rest as `sung-words.json`:

```json
[
  {"word": "Maya's", "start": 0.30, "end": 0.71},
  {"word": "coffee", "start": 0.74, "end": 1.12}
]
```

## 3. The plan file

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "take.mp4"}
  ],
  "voice": "song-cut.wav",
  "clip_sound": 0.25,
  "words": "sung-words.json",
  "speed": 1.0,
  "captions": {"top": 0.68}
}
```

- **voice:** the trimmed song. The script plays it at full level over the clips.
- **clip_sound:** 0.25. The video's own sounds (the train, the lid) sit at a quarter of their level under the song. Enough to make the world feel real, not enough to fight the music.
- **words:** the sung words, already moved onto the video's clock. With a `voice` set, the script uses these times as they are.
- **speed:** 1.0, always. See below.
- **No `music`.** That slot is for a quiet background bed that the script turns down whenever someone speaks. Put the song there and it would play at a quarter of its level and dip on every word.

Shot by shot, list one clip per line, each trimmed to the length worked out from the line starts:

```json
"clips": [
  {"file": "clips/01.mp4", "seconds": 4.98},
  {"file": "clips/02.mp4", "seconds": 4.79},
  {"file": "clips/03.mp4", "seconds": 4.09}
]
```

Paths are relative to the plan file.

## 4. Never change the speed

Other formats can be sped up by a tenth or a quarter if they feel slow. This one cannot. The cut is timed to the music, and speeding up a song changes its beat and makes the singer sound rushed. If the video feels slow, the fix is in the lyrics or the shots, not here.

## 5. Captions

The captions are the sung words. Most people watch with the sound off, so for them the captions are the song.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full line is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over any picture |
| Weight | The heaviest your font has | Thin letters vanish on a phone |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 68% from the top | Under the faces, above the app's own text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | Held notes stay on screen while they are sung |
| Spelling | As sung, with the product's name as the brand writes it | The captions must match what is heard |

LocalAds shows one word at a time. The script groups up to 3 words and 14 letters, never across a pause. For the one-word look, which suits a song with a strong beat, set `"max_words": 1` under `captions`.

## 6. What comes out

A 1080 by 1920 file, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at, so the video is neither quieter nor harsher than the ones around it.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
