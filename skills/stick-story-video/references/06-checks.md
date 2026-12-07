# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast pictures

For each stick person:

- one flat head colour, different from everyone else's
- two dot eyes, no mouth, no nose
- thin line limbs, no shading
- exactly one accessory
- plain background, no text

For the product (ads): compare the clean picture with the real photo. Shape, every colour, every word on the label.

## After each clip

Pull three frames (near the start, the middle, the end) and look at each.

```
ffmpeg -v error -ss 0.3 -i clip.mp4 -frames:v 1 start.jpg
ffmpeg -v error -ss 2.0 -i clip.mp4 -frames:v 1 middle.jpg
ffmpeg -v error -sseof -0.3 -i clip.mp4 -frames:v 1 end.jpg
```

Redo the clip if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| A stick person has grown a mouth | The model heard speech | Say again: no mouths, they never speak; name the narrator as off screen |
| A figure has become round and shaded | Camera moved around it | Hold the camera still for that beat |
| Head colours swapped between two people | References not tied to names | Tie each name to its image number; add the "do not swap" line |
| Extra arm, missing leg, melted hand | Too much action in one beat | Split the beat; ask for one action |
| Letters or gibberish on a screen or sign | The prompt did not forbid it | Add the line about plain coloured shapes |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| Figures sliding across the floor | Camera move on flat figures | Still camera |
| Nothing moves for the first second | Start picture was a neutral pose | Redraw it mid-action; add "starts in the first half second" |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |
| Burned-in captions | Not forbidden | Add "No subtitles or on-screen text" |

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

1. **Look at one frame per second** of the final file.

   ```
   ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
   ```

   On each: is the caption readable, is it clear of faces, does the picture match the line being said?

2. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped or changed word in a quote or a product claim is a real error. Fix it.

3. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.

4. **The first three seconds.** Look at the frames from 0 to 3 seconds again. Is the person on screen from the first frame? Is the first caption up by half a second? Would you stop scrolling?

5. **The last three seconds.** In an ad: is the real product on screen, unchanged, with the benefit and the next step said?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 3 frames from each of 5 clips, 20 frames from the final file, and a
transcript of the final audio against the script (word for word, no differences).
Length 20.4 s. Loudness -14.2 LUFS.
Not checked: how the voice and the music sound together. Please listen once
before posting.
Retakes: beat 3 once (Ravi grew a mouth).
Still off: in beat 5 the lamp is on the left; it is on the right everywhere else.
```

Do not write "looks great". Write what is there.
