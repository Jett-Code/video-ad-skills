# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the product's clean picture

Compare it with the real photo: the shape, every colour, every word on the label, and nothing in the picture but the product.

## After the finished-board picture

This is the cheapest place to catch a mistake. Check it hard.

- [ ] every word is spelled exactly as in the board plan, read letter by letter
- [ ] every number is the same as on the product page
- [ ] nothing is written that the plan did not ask for
- [ ] each part is in its own area, and nothing overlaps
- [ ] each word has its colour: black, green or red
- [ ] the board is full: about 15 to 25 short notes, little empty space
- [ ] it looks like a phone photo of a real board: a little tilted, a glare streak, uneven handwriting
- [ ] no people, no hands
- [ ] the product stands upright on the right end of the pen tray and matches its clean picture

Fix what fails by editing the picture, one instruction at a time, and check the whole board again after each edit.

## After the video is made

Pull one frame per second and find the end of each scene by eye. The model paces the take itself, so the scenes will not fall exactly where the script put them.

```
ffmpeg -v error -i take.mp4 -vf fps=1 take-%02d.jpg
```

Put the last frame beside the finished-board picture. They should show the same board.

Redo the video if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| The video opens on a board that is already full | The model took the board picture as the start | Say the board is empty in stage 1; keep "a hand draws it in the take, part by part, until it looks like this" |
| A word in the video differs from the board picture | The stage reworded the plan | Copy the plan's row into the stage word for word, in quotes |
| A part drawn earlier has changed or gone | The stage did not say it stays | Say what is still on the board at the start of every stage |
| Two parts overlap | Two scenes share an area | Give each scene its own area in the plan and redo the board picture |
| Two shots in a row from the same angle | The angle was only named | Write the angle out in full; check that neighbours differ |
| The hand changed (no ring, another sleeve) | Described differently, or not at all, in a later stage | Describe it once in stage 1, then "the same hand" |
| A face or a body is in the shot | The narrator was not named as off screen | Name the narrator as an off-screen voice, never seen |
| The product is missing from the tray in the wide shot, or looks different | Not in the Scenes block, or described from memory | Put it in the Scenes block; describe it from its clean picture |
| The voice talks to the last frame | The silence was not written into the last stage | Write that the last second and a half has no speech |
| The hand is still writing when the video ends | Too much in the last part | Shorten the last part of the board, or give the last scene more seconds |
| Extra scribbles in empty corners | The model filled the space | Keep "The only words on screen are the ones on the board, spelled exactly as in the picture" |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |
| Burned-in subtitles | Not forbidden | Keep "No subtitles" |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

The take's own handwriting may be less clear than the board picture's. If a note is hard to read in a close-up but matches the board in the wide shot, say so to the user and let them decide.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the caption readable against the writing behind it? Does it hide the note being written?
2. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped or changed word in a claim, a number or a price is a real error. Fix it.
3. **Compare what is said with what is written.** If the voice says a number, the board must show the same number.
4. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.
5. **The first 2 seconds.** Is the title being written at the top? Is the first caption up by half a second?
6. **The last 1.5 seconds.** No speech, no caption, the hand gone, the whole board in frame, the product on the tray.

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: the board picture against the plan (15 pieces of writing, all spelled
right after 1 edit), 30 frames from the take, 30 frames from the final file, and a
transcript of the final audio against the script (word for word, no differences).
Length 29.8 s. Loudness -14.0 LUFS. The last 1.6 s is silent.
Not checked: how the voice and the music sound together. Please listen once
before posting.
Retakes: one (stage 3 was shot from the same angle as stage 2).
Still off: in the low-angle shot, "CABLE INCLUDED" is hard to read. It is clear in
the wide shot at the end.
Facts: every number on the board is from the product page's specifications table
and price box.
```

Do not write "looks great". Write what is there.
