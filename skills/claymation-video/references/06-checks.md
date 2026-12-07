# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast pictures

For each clay character:

- matte plasticine, with fingerprints or tool marks you can see
- it does not look like a character from any film, show or toy you can name
- every person is fully dressed
- one character, full body, facing the camera, plain background, no text

For the clay product: put it beside the real photo. Shape and proportions, every colour, every word on the label letter by letter, nothing added.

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
| The model blocks the scene as harmful | Someone undressed, or a shower or bath | Dress them; move the scene to a sink or a mirror |
| The model refuses it as someone else's content | A film, toy or character named, or a sheet too close to a known one | Remove the name; redraw the sheet with the "original design" line |
| A clay character is talking | The narrator was not named as off screen | Name the narrator in the Characters block; add the line that the characters never speak |
| The product is a photo pasted into a clay world | The real photo was attached | Attach the clay model, and call it a clay model in the Props block |
| The clay product's label changed | Described from the script, or a bad clay model | Check the clay model first; describe the product from it |
| Figures look smooth and glossy, like plastic | The look sentence was shortened | Use the full look sentence; say "matte plasticine, fingerprints, tool marks" |
| A character's clothes or colours changed | Its name was not tied to its image | "Name corresponds to @ImageN; the character exactly as drawn", and the "do not swap" line |
| The set changed between shots | The place was described twice in different words | One description per place, in the Scenes block |
| Letters or gibberish on a jar or sign | The prompt did not forbid it | "No subtitles or on-screen text" |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the stop-motion step

Pull ten frames in a row from one second of a stepped clip. You should see each pose twice in a 24 frames a second file, then a small jump to the next. If every frame is different, the step did not run on that clip.

```
ffmpeg -v error -ss 3 -i final.mp4 -frames:v 10 step-%02d.jpg
```

## After the cut

1. **Look at one frame per second** of the final file. On each: is the caption readable, is it clear of faces, does the picture match the line being said?
2. **Compare the heard words with the script** on the final file. A dropped or changed word in a product claim is a real error. Fix it.
3. **Read the numbers `assemble.py` prints.** The length should be within a second of what was asked. The loudness should be near -14 LUFS.
4. **The first two seconds.** Is the problem on screen, big, from the first frame?
5. **The last shot.** Is it the clay product, label right, with the call to action said?

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

## What to tell the user

Say what you did, what you saw, and what you could not judge. Do not write "looks great". Write what is there.

```
Checked: 28 frames from the take, 28 from the final file, 10 frames in a row for
the stop-motion step, and a transcript of the final audio against the script
(word for word, no differences).
Length 28.3 s. Loudness -14.0 LUFS.
Not checked: how the voice and the music sound together, and how the stepped
motion feels. Please watch it once with sound before posting.
Retakes: one (the kettle changed colour in stage 4).
Still off: Omar's cardigan is a shade lighter in the last shot.
Claims: "ten minutes" is from the product page, under How to use.
```
