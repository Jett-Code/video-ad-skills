# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast pictures

For each character:

- it does not look like a character from any film or show you can name
- one character, full body, facing the camera, plain background, no text
- a clear face with eyes, brows and a mouth
- its shape and main colour are different from every other character's

For the product: compare the clean picture with the real photo. Shape, every colour, every word on the label.

## After the take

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
| The model refuses the prompt as someone else's content | A studio, film or character named, or a sheet too close to a known character | Remove every such name; redraw the sheet with a different shape and colours and the "original design" line |
| A character's look or outfit changed partway | Its name was not tied to its image | "Name corresponds to @ImageN; the character exactly as drawn", and the "do not swap" line |
| Two characters swapped looks or lines | Same cause | Same fix, and one speaker per sentence in each stage |
| A line was spoken by the wrong character | The stage did not say who speaks | Name the speaker before every braced line |
| Words were added, dropped or changed | The line was outside the braces, or too long for its beat | Every line inside braces; shorten or split the beat |
| The mouth does not move with the words | The Style line lost "lips match the words" | Put it back |
| The product's label or colour changed | Described from the script, not the picture | Describe it from its clean picture; attach the picture |
| Letters or gibberish on a sign or screen | The prompt did not forbid it | "No subtitles or on-screen text", and plain shapes on any sign |
| Burned-in captions | Same | Same |
| A faint musical swell under the take | The model slipped past the "no music" line | See below |

About that last row: even with the full "no music" line, one of our three test takes came back with a faint synth swell. You cannot hear this yourself, so tell the user it can happen and ask them to listen once. A faint swell sits under the music you add and can stay. A clear tune under the voices is a reason to retake.

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

1. **Look at one frame per second** of the final file.
2. **Compare the heard words with the script** again, on the final file. A dropped or changed word in a product claim is a real error. Fix it.
3. **Read the numbers `assemble.py` prints.** The length should be within a second of what was asked. The loudness should be near -14 LUFS.
4. **The first two seconds.** Is the hero on screen and in trouble from the first frame? Is the first caption up by half a second?
5. **The last three seconds.** Is the real product on screen, unchanged, with the benefit and the next step said?

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

## What to tell the user

Say what you did, what you saw, and what you could not judge. Do not write "looks great". Write what is there.

```
Checked: 29 frames from the take, 29 from the final file, and a transcript of
the final audio against the script (word for word, no differences).
Length 29.2 s. Loudness -14.1 LUFS.
Not checked: how the voices and the music sound together, and whether the lips
look right in motion. Please watch it once with sound before posting.
Retakes: one (Crumble said Fern's last line).
Still off: the curtain is on the right in stage 4; it is on the left elsewhere.
Claims: "water for two weeks" is from the product page, second line.
```
