# Checks

You cannot hear the song or watch the video the way a person does, so check both in pieces and say plainly that this is how it was checked.

## After the song

- [ ] the lyrics as sung match the approved lyrics for the product's name, every number, every claim and the call to action
- [ ] the timing has one entry per lyric line, none empty, and the times only go up
- [ ] the first sung word's start is known, and the offset worked out from it
- [ ] from the offset to its end, the song is at least as long as the video will be
- [ ] each line's start, less the offset, is within about half a second of its shot's planned start
- [ ] the user has heard it and said yes

## After the cast pictures

For each character: an original design, an adult, one character, full body, facing the camera, plain background, no text.

For the product: compare the clean picture with the real photo. Shape, every colour, every word on the label.

## After the silent take

Pull frames and look at each one. For a single long take, pull one frame per second:

```
ffmpeg -v error -i take.mp4 -vf fps=1 take-%02d.jpg
```

For separate clips, pull three from each (near the start, the middle, the end):

```
ffmpeg -v error -ss 0.3 -i clip.mp4 -frames:v 1 start.jpg
ffmpeg -v error -ss 2.0 -i clip.mp4 -frames:v 1 middle.jpg
ffmpeg -v error -sseof -0.3 -i clip.mp4 -frames:v 1 end.jpg
```

Then find where the cuts fell:

```
ffmpeg -v error -i take.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 | grep -o "pts_time:[0-9.]*"
```

Compare those times with the line starts (less the offset). The cuts should land close to the lines. LocalAds does not correct this: the song is asked to sing each line at its shot's start, and the take is asked for the shots in order. So look at how close they came, above all on the chorus line and the last line.

Redo the take if you find any of these:

| What you find | Usual cause | What to change |
|---|---|---|
| Someone is singing, or a mouth is moving as if singing | A stage did not say nobody sings, or the singer was named in the prompt | "Nobody speaks or sings" in every stage and in the Audio block; take the singer out |
| A voice or a tune in the take's own sound | The "no music" line was too short | Use the full line that names every kind of music |
| A cut lands more than a second away from its line | The model paced the stages its own way | One retake; if it is still off, cut shot by shot on the real line starts |
| A stage is missing, or two have merged | Too much in one stage | One action per stage; fewer words in each |
| The product is not in the last two shots | The stages did not name it | Name the product in those stages, and bind it to its picture |
| The product's label or colour changed | Described from the lyrics, not the picture | Describe it from its clean picture; attach the picture |
| A character's look changed partway | Its name was not tied to its image | "Name corresponds to @ImageN; the character exactly as drawn" |
| Lyrics or other letters appear in the picture | A lyric was pasted into the prompt, or text was not forbidden | No lyric in the prompt; "No subtitles or on-screen text" |
| The model refuses it as someone else's content | A film, artist or character named, or a sheet too close to a known one | Remove the name; redraw the sheet |

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

1. **Look at one frame per second** of the final file. On each: is the caption readable, is it clear of faces, and does the picture show what that caption's line is about?
2. **Check three captions against the song's clock.** Pick the first word, the first chorus word and the last word. Each should be on screen at its time less the offset.
3. **Read the numbers `assemble.py` prints.** The length should match the take. The loudness should be near -14 LUFS.
4. **The first second.** Is the first sung word's caption up, and is the hook's picture already in the middle of things?
5. **The last two shots.** Is the real product on screen, unchanged?
6. **The speed.** It is 1.0 in the plan.

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

## What to tell the user

Say what you did, what you saw, and what you could not judge. Do not write "looks great". Write what is there.

```
Song: catchy pop jingle, a woman singing. Sung lyrics match the approved ones
(one small change: "the train" was sung as "that train"; the captions follow it).
Singing starts at 0.84 s of the file, so the song is laid from 0.54 s.
Checked: 30 frames from the take, 30 from the final file, the cut times against
the line starts, and three captions against the song's clock.
Cuts: within 0.4 s of their lines, except shot 4, which starts 0.9 s late.
Length 30.0 s. Loudness -14.1 LUFS. Speed 1.0.
Not checked: how the song sounds, and whether the cuts feel on the beat.
Please watch it once with sound before posting.
Retakes: one (a passenger was singing in stage 2).
Claims: "six whole hours" is from the product page, first line.
```
