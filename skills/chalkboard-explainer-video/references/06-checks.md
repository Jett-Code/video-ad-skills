# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the product's clean picture

Compare it with the real photo:

- the shape
- every colour
- every word on the label, letter by letter
- nothing in the picture but the product

## After the video is made

Pull one frame near the end of each scene, when the hand has finished writing, and one frame from the middle of each scene.

```
ffmpeg -v error -ss 5.5 -i take.mp4 -frames:v 1 scene1-end.jpg
ffmpeg -v error -ss 3.0 -i take.mp4 -frames:v 1 scene1-middle.jpg
```

For a 30-second take with scenes of 6 seconds, the ends are near 5.5, 11.5, 17.5, 23.5 and 29.5 seconds. The model paces the take itself, so if a frame shows the wrong scene, pull one frame per second and find the scenes by eye:

```
ffmpeg -v error -i take.mp4 -vf fps=1 take-%02d.jpg
```

### Read the board first

On each end-of-scene frame, read every word on the board letter by letter and compare it with the script. This is the check that matters most on this format: one misspelled word in chalk and the whole lesson looks careless.

- Is each word spelled exactly as in the script?
- Is anything written that the script did not ask for?
- Is every number the same as on the product page?

### Then the rest

Redo the video if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| A word on the board is misspelled | Too many words, or a long or unusual word | Cut to fewer and shorter words; quote them exactly; keep the line "spelled exactly as quoted" |
| Extra words or scribbled letters | The model filled the board | Keep the line "The only words on screen are the ones the hand writes"; give the hand a drawing to do in the empty space |
| The grey sleeve is gone, or the hand has changed | The stage did not say which hand | Say "the same hand" in every stage, and keep the board-and-hand sentences at the end |
| A face, a body or a second hand | The narrator was not named as off screen | Name the narrator as an off-screen voice, never seen; say only the hand is seen |
| The board is on a wall, or the camera moved | The board sentence was shortened | Use the full sentence: lying flat, from directly above, fixed camera |
| The last scene's drawing from before is still on the board | The stage did not say the board is clean | Start every stage with "The board is clean" |
| The product is drawn in chalk | Not said | Say the hand lays the real product on the board and that it is not drawn |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| The product appears before the last scene | It was named in an earlier stage | Mention the product only in the last stage |
| The hand runs out of time and the drawing is half done | Too much to draw in one scene | One icon and up to three words in each scene; ask for less |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |
| Burned-in subtitles | Not forbidden | Keep "No subtitles" in the closing lines |
| The narrator's voice changes between scenes | Described more than once, in different words | Describe the voice once, in the Characters block only |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

If only one word is wrong and everything else is right, say so. The user may prefer a retake of the whole take, or may accept a simpler word in that scene.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the caption readable, does it cover a word the hand wrote, does the drawing match the line being said?
2. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped or changed word in a product claim or a number is a real error. Fix it.
3. **Compare the written words with the script again**, on the final file. The captions are now on top of the board.
4. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.
5. **The first second.** Look at the frame at half a second and at one second. Is the hook word on the board, or at least being written? Is the first caption up?
6. **The last scene.** Is the real product on the board, unchanged, with the rays around it? Did the narrator name it and say the next step?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 2 frames from each of 5 scenes, 30 frames from the final file, every
written word against the script (5 scenes, 9 words, all spelled right), and a
transcript of the final audio against the script (word for word, no differences).
Length 29.6 s. Loudness -14.1 LUFS.
Not checked: how the voice and the music sound together. Please listen once
before posting.
Retakes: one (scene 3 wrote "5 MAKRS").
Still off: in scene 4 the sleeve looks black, not dark grey.
Facts: "one litre" and "five time marks" are from the product page.
```

Do not write "looks great". Write what is there.
