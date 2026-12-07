# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the portraits

For each actor:

- one adult, clearly an adult
- does not look like a real or famous person, or a known film or TV character
- matches the appearance line: age, hair, skin tone, clothes
- no jewellery or accessories you did not ask for
- waist up, plain background, no text

For the product: compare the clean picture with the real photo. Shape, every colour, every word on the label.

## After the take

Pull frames from the take and look at them. One every two seconds is enough to see every beat:

```
ffmpeg -v error -i take.mp4 -vf fps=0.5 take-%02d.jpg
```

Also pull the very first frame and the very last:

```
ffmpeg -v error -ss 0.1 -i take.mp4 -frames:v 1 first.jpg
ffmpeg -v error -sseof -0.3 -i take.mp4 -frames:v 1 last.jpg
```

Then transcribe the take and read who said what.

Redo the take if you see or hear any of these:

| What you see or hear | Usual cause | What to change |
|---|---|---|
| The first line starts after the first second | A slow opening shot | Start stage 1 on the speaker; or trim the start with `from` in the plan |
| A line is said by the wrong person | Names not tied to images | Tie each name to its image number; add the "do not swap" line |
| A line is heard but the speaker is not on screen | The stage's shot did not show them | Name the cut that shows the speaker |
| Lips do not match the words | Missing from the Style block | Add "lips match the words" |
| Two people talk over each other | Two lines given to one moment | One speaker at a time; split the exchange across two stages |
| A line is missing or reworded | Too many cuts or lines in the stage | At most 3 cuts and 6 lines; give the stage fewer |
| Someone stands silent for seconds | The beat is longer than its lines | Shorten the beat to its lines plus one second |
| An actor's face or clothes change between shots | Portrait not used as reference, or the place described twice | Check the image order; describe each place once |
| The product is blurred, tiny or half out of frame at the twist | No shot of its own | Give it a close-up as its own cut |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| Burned-in subtitles | Not forbidden | Add "No subtitles or on-screen text" |
| Music under the take | The "no music" line was too short | Use the full line that names every kind of music |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. A take is the most expensive thing in this skill.

## After the cut

**Look at one frame per second** of the final file.

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

On each: is the caption readable, is it clear of faces, does the picture match the line being said?

**Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped or changed word in a product claim is a real error. Fix it.

**Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second or two of what was asked. The loudness should be near -14 LUFS.

**The first two seconds.** Look at the frames from 0 to 2 seconds again. Is the conflict on screen from the first frame, and is the first caption up within a second? Would you stop scrolling?

**The turning point.** Find the product's close-up. Is it sharp, unchanged, and on screen long enough to recognise?

**The last beat.** Is the product's name heard, spelled right in the caption, and said the way a person would say it?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 14 frames from the take, 28 frames from the final file, and a
transcript of the final audio against the script (word for word, no
differences; every line by the right speaker).
Length 28.3 s. Loudness -14.0 LUFS.
Not checked: how the acting and the music feel. Please watch once with sound
before posting.
Retakes: one (Vikram's second line came out in Tara's voice).
Still off: Meera's cardigan is a shade darker in the last shot.
```

Do not write "looks great". Write what is there.
