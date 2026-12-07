# The tape look, the sound and the cut

The order matters:

1. the take, as the video model made it
2. the tape look and the on-screen text, with ffmpeg (this file, part 1)
3. word timings from the take
4. the music
5. `scripts/assemble.py`, which burns the captions, lays the music under the voices and sets the loudness

The tape look goes on before the captions so the captions stay sharp on top of the grain. `assemble.py` does not add the tape look. That step is by hand, with the commands below.

## 1. The tape look and the on-screen text

The video model films the scenes in the look's style. What makes it read as a found recording is added here: the grain and colour of the equipment, and the text the equipment would show.

LocalAds lays both over the whole take, the clean product shot included. That is what the commands below do.

### Every look carries one honest line

Small, at the top centre of every frame:

```
DRAMATIZATION · AI-GENERATED
```

Keep it. The ad is staged, and it should say so in the picture, where a screenshot or a repost cannot lose it.

### Set up once

The commands were tested with ffmpeg 6.1. They work on a 720 by 1280 frame, which is the size the grain and the text sizes were tuned for. `assemble.py` brings the result up to 1080 by 1920 afterwards.

```
TAKE=take.mp4
FONT="fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BASE="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1"
TAG="drawtext=$FONT:text='DRAMATIZATION · AI-GENERATED':fontsize=17:fontcolor=white@0.75:shadowcolor=black:shadowx=1:shadowy=1:x=(w-text_w)/2:y=16"
T="fontcolor=white:shadowcolor=black@0.8:shadowx=2:shadowy=2:fontsize=33"
START=$((16*3600 + 42*60 + 7))
OUT="-c:v libx264 -preset veryfast -crf 20 -c:a copy -movflags +faststart"
```

- **FONT** is the path to any bold font file on your machine. Find one with `fc-match -f '%{file}' 'sans:bold'`.
- **START** is the clock's start time in seconds since midnight. The example is 16:42:07. The clock then runs with the video.
- **Write all on-screen text in capitals**, and keep an apostrophe, a colon or a percent sign out of it. Those characters have special meaning inside an ffmpeg filter.

### Retro TV show (VHS)

A channel name in a blue box with a red edge at the top left, and a headline in a blue bar with a red top edge low on the screen. No clock.

```
CHANNEL="CH 6"
HEADLINE="NOBODY QUEUES FOR LUNCH"
ffmpeg -y -v error -i "$TAKE" -vf "$BASE,scale=trunc(iw/4)*2:trunc(ih/4)*2,scale=iw*2:ih*2:flags=bilinear,rgbashift=rh=2:bh=-2,eq=saturation=0.9:contrast=1.05,colorbalance=rm=0.04:bm=-0.04,noise=alls=6:allf=t,vignette=PI/5,format=yuv420p,$TAG,drawbox=x=36:y=43:w=12:h=52:color=0xd32222:t=fill,drawtext=$FONT:text='$CHANNEL':fontsize=32:fontcolor=white:x=64:y=53:box=1:boxcolor=0x1d3f8f@0.92:boxborderw=16,drawbox=x=29:y=982:w=662:h=80:color=0x1c4291@0.94:t=fill,drawbox=x=29:y=976:w=662:h=6:color=0xd32222:t=fill,drawtext=$FONT:text='$HEADLINE':fontsize=32:fontcolor=white:x=46:y=1006" $OUT taped.mp4
```

What the filters do: the picture is halved and blown back up (soft focus), the red and blue are pulled apart by two pixels (the colour fringe of tape), the colours are faded and warmed, moving grain is added, and the corners darken.

The headline bar holds about 26 letters at this size. For a longer headline, lower `fontsize` on the last `drawtext` until it fits inside the bar. Look at a frame to check.

### Home camcorder

A red dot and REC at the top left, a running clock at the bottom left, the date at the bottom right.

```
DATE="JUN 14 1997"
ffmpeg -y -v error -i "$TAKE" -vf "$BASE,rgbashift=rh=1,eq=saturation=1.15:contrast=1.08,noise=alls=5:allf=t,unsharp=5:5:0.5,format=yuv420p,$TAG,drawtext=$FONT:text='●':fontsize=33:fontcolor=0xff2a2a:x=43:y=43,drawtext=$FONT:text='REC':$T:x=80:y=43,drawtext=$FONT:text='%{pts\:gmtime\:$START\:%H\\\\\:%M\\\\\:%S}':$T:x=43:y=1062-text_h,drawtext=$FONT:text='$DATE':$T:x=w-43-text_w:y=1062-text_h" $OUT taped.mp4
```

What the filters do: a slight colour fringe, colours pushed too bright, grain, and the hard edge sharpening of a cheap lens.

### Dashcam

The date and a running clock together at the bottom left, the camera name at the bottom right.

```
DATE="2025/06/14"
CAMERA="FRONT CAM"
ffmpeg -y -v error -i "$TAKE" -vf "$BASE,eq=contrast=1.1:saturation=0.85,noise=alls=4:allf=t,vignette=PI/4,format=yuv420p,$TAG,drawtext=$FONT:text='$DATE  %{pts\:gmtime\:$START\:%H\\\\\:%M\\\\\:%S}':$T:x=36:y=1062-text_h,drawtext=$FONT:text='$CAMERA':$T:x=w-36-text_w:y=1062-text_h" $OUT taped.mp4
```

What the filters do: harder contrast, duller colour, light grain and dark corners, like a small wide lens behind glass.

### Security camera

The camera name at the top left, the date and a running clock together at the top right.

```
DATE="2025-06-14"
CAMERA="CAM 03"
ffmpeg -y -v error -i "$TAKE" -vf "$BASE,fps=12,hue=s=0.5,eq=contrast=1.15,noise=alls=7:allf=t,gblur=sigma=0.6,format=yuv420p,$TAG,drawtext=$FONT:text='$CAMERA':$T:x=36:y=43,drawtext=$FONT:text='$DATE %{pts\:gmtime\:$START\:%H\\\\\:%M\\\\\:%S}':$T:x=w-36-text_w:y=43" $OUT taped.mp4
```

What the filters do: 12 frames a second (the stutter of a cheap recorder), half the colour, hard contrast, heavy grain and a slight blur.

### Where the text sits, and why

- **The low text sits 17% up from the bottom**, not at the edge. The bottom of a short-video screen is covered by the app's own caption and buttons.
- **The top text sits just below the top edge**, under the honest line.
- **Type the backslashes exactly as shown.** They stop ffmpeg from reading the colons in the clock as the end of a setting.

After the command, pull a frame and look at it before going on:

```
ffmpeg -v error -ss 3 -i taped.mp4 -frames:v 1 taped-check.jpg
```

## 2. Word timings

Captions and the music level both follow the words, so you need each word's start and end time.

- **Take the timings from the take itself**, by running speech-to-text on its audio. The voices are the video model's performance, and it never matches the script to the tenth of a second.
- **Give the speech-to-text the names it cannot know**: the product and the brand. Most services call these key terms. Without them a name like "Harbor Lane" can come back as "Harborlane".
- **Then spell names the way their owners write them.**
- **For Hindi and Hinglish**, a multi-language model usually times words better than a Hindi-only one, which tends to stretch the last word of a clip.

Save them as `words.json`:

```json
[
  {"word": "Something", "start": 0.20, "end": 0.58},
  {"word": "strange", "start": 0.62, "end": 1.02}
]
```

## 3. Captions

Most people watch with the sound off, so the captions are the script for them.

| Setting | Value | Why |
|---|---|---|
| Words on screen | 1 to 3 at a time | A full sentence is unreadable at scrolling speed |
| Case and colour | Upper case, white, thick black outline | Reads over grain and over any picture |
| Size | About one tenth of the frame's width | Big by default, smaller only for a long word |
| Width | Never wider than 86% of the frame | The app's buttons cover the edges |
| Height | 60% to 68% from the top | Under the faces, above the low on-screen text |
| Timing | Each stays until the next starts, plus a quarter second at a pause | No flicker, no gaps |

Keep the captions above 72% from the top. Below that they run into the headline bar or the clock.

## 4. Music

The take comes with no music on purpose, so you choose the level.

### The prompt

Use the look's own music line from the looks file as the second line:

```
Instrumental background music for a {seconds}-second video.
{the look's music line}
Instrumental only, no vocals, no lyrics. Keep it quiet and simple so voices can
sit on top.
About {seconds} seconds long.
```

- **Describe the sound. Never name an artist, a studio, a show or a brand.** Music models refuse those prompts. "A 1980s TV show theme" is a description. A named show's theme is not.
- **If you use a library track instead**, check its licence and put the credit in the post text when the licence asks for one.

### The level

| Setting | Value | Why |
|---|---|---|
| Music level | 25% | A bed, not a song |
| While someone speaks | Drops to 30% of that | The voices have to win |
| What triggers the drop | The word timings | A generated take is never silent, so a drop that listens to the audio never recovers |
| Speed of the drop | 0.15 seconds | Fast enough to hear the first word, slow enough not to pump |
| Fade in | 0.4 seconds | |
| Fade out | 2 seconds, or a quarter of the video if shorter | |

## 5. The plan file

```json
{
  "out": "final.mp4",
  "clips": [
    {"file": "taped.mp4"}
  ],
  "words": "words.json",
  "music": "music.mp3",
  "speed": 1.0,
  "captions": {"top": 0.62}
}
```

- **clips:** one clip, the taped take. Add `"from": 0.3` to skip a slow start, and `"seconds"` to use less than the whole clip.
- **No `voice`.** The voices are already in the take.
- **words:** timed on the take. The script moves them if you trim the start or change the speed.
- **speed:** leave it at 1.0. The script is written to land on its length at normal speed.
- **captions:** `top`, `max_words`, `max_chars`, `size`, `font`. All optional.

Paths are relative to the plan file.

## 6. What comes out

A 1080 by 1920 file at 30 frames a second, H.264 with AAC sound, at -14 LUFS. That loudness is what short-video apps play at.

The script prints the length, the number of captions and the measured loudness. Read those numbers; do not assume them.
