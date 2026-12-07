# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast pictures

For each character:

- the material is plain to see (studs, stitches, paper grain, felt fuzz, marker lines, thick outlines)
- it does not look like a toy, or a character from a film or a show you can name
- one character, full body, facing the camera, plain background, no text

For the product: compare the clean picture with the real photo. Shape, every colour, every word on the label.

## After the take or each clip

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

Then run speech-to-text on it and compare the heard words with the script.

Redo it if you find any of these:

| What you find | Usual cause | What to change |
|---|---|---|
| The model refuses it as someone else's content | A toy, film or show named, or a figure too close to a known toy | Remove the name; describe the material; redraw the sheet with the "original design" line |
| The product has turned into paper, yarn, bricks or felt | The style rule lost its "except the product" half | Put the full rule back, at the end of the prompt |
| The product's label or colour changed | Described from the script, not the picture | Describe it from its clean picture; attach the picture |
| The world has gone back to an ordinary cartoon | The material was missing from the Scenes block | Describe each place in the material's words |
| The material changes from shot to shot | The look and the world were reworded | Use both phrases word for word, every time |
| A character is talking | The narrator was not named as off screen | Name the narrator in the Characters block; add "the characters never speak" |
| A cut inside a beat | Not asked for | "Each stage is one continuous shot with no cuts" |
| A character's colours or clothes changed | Its name was not tied to its image | "Name corresponds to @ImageN; the character exactly as drawn", and the "do not swap" line |
| Letters or gibberish on a sign | The prompt did not forbid it | "No subtitles or on-screen text" |
| Music under the clip | The model slipped past the "no music" line | See below |

About that last row: in our felt test, the raw clips had some music in them even with the full "no music" line. You cannot hear this yourself, so tell the user it can happen and ask them to listen once. A faint bed sits under the music you add and can stay. A clear tune fighting your music is a reason to retake.

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

1. **Look at one frame per second** of the final file. On each: is the caption readable, is it clear of faces, does the picture match the line being said?
2. **Compare the heard words with the script** on the final file. A dropped or changed word in a product claim is a real error. Fix it.
3. **Read the numbers `assemble.py` prints.** The length should be within a second of what was asked. The loudness should be near -14 LUFS.
4. **The first two seconds.** Is the problem already happening, in the material, from the first frame?
5. **The middle.** Is the real product on screen by the halfway point?
6. **The last beat.** Is it the real product, unchanged, with its name and the next step said?

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

## What to tell the user

Say what you did, what you saw, and what you could not judge. Do not write "looks great". Write what is there.

```
Style: Paper-craft.
Checked: 28 frames from the take, 28 from the final file, and a transcript of
the final audio against the script (word for word, no differences).
Length 28.1 s. Loudness -14.2 LUFS.
Not checked: how the voice and the music sound together, and whether the take
has music of its own under it. Please listen once before posting.
Retakes: one (the Shade Stick came back made of paper).
Still off: the towel has four stripes in stage 3 and three elsewhere.
Claims: "SPF fifty" and "pocket sized" are from the product page, first two lines.
```
