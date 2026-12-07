# Checks

You cannot watch the film the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the product picture

Compare the clean picture with the real photo, part by part:

- the shape and the proportions
- every colour and material
- every part: handle, lid, cap, strap, button
- every word or mark printed on it, letter by letter

If a casting photo was made: one adult, full body, plain background, no text, and a face that does not look like anyone famous.

## After the storyboard grid

- nine frames, three rows of three, all the same size
- no borders, gaps, numbers, captions or text
- the real product in every frame
- the same light and colours in every frame
- frames 1 to 7 match the seven shots, in order
- frames 8 and 9 are the product alone

## After the take

Pull one frame per second and look at each.

```
ffmpeg -v error -i take.mp4 -vf fps=1 take-%02d.jpg
```

Redo the take if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| Grid lines, frame borders or several frames on screen at once | The model copied the storyboard as a picture | Use the grid's full line: take its compositions, not its frame borders. Redraw a grid that has borders |
| Shot numbers or notes in the picture | The grid had numbers or text on it | Redraw the grid with no numbers, captions or text |
| The product changed: a different colour, a missing part, a new logo | Described from memory, or a side shown with no reference | Describe it from the clean picture; attach a picture of each side shown; drop a shot of a side you have no photo of |
| A detail that is not on the real product | The shot asked for something invented | Change the shot to a real detail from the photos |
| The light or the room changes between shots | The setting was described more than once, in different words | Describe it once in the Scenes block and nowhere else |
| A cut or two moves inside one shot | The stage asked for more than one move | One move per stage |
| A person appeared who is not in the film | The narrator was not marked off screen | "An off-screen voice, never seen" in the Characters block |
| Someone on screen is speaking | Not forbidden | Say the model does not speak; only the narrator does |
| Letters or gibberish on a wall, a box or a screen | The prompt did not forbid it | "No subtitles or on-screen text"; keep signs and packaging out of the setting |
| Music under the take | The "no music" line was too short | Use the full line that names every kind of music |
| Fewer than seven shots, or the order is wrong | Stages merged | Number the stages 1 to 7; check each matches a grid frame |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

Then check the product hardest in two places: the closest close-up, and the last shot. Compare both frames with the real photo.

Also listen with speech-to-text: run it on the take and compare the heard words with the approved lines, word for word. A changed product name, number or claim is a real error.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is each caption readable? Does any caption cover the product?
2. **Measure the length and the loudness.** `assemble.py` prints both. The length should be near 28 seconds. The loudness should be near -14 LUFS.
3. **The first 2 seconds.** Is the first frame already surprising, with something moving? Would you stop scrolling?
4. **The last shot.** Is the real product on screen, alone, unchanged, with its name and the next step said?
5. **One look.** Lay seven frames side by side, one from each shot. Do they look like one film?

To lay them side by side (one frame from the middle of each four-second shot):

```
ffmpeg -v error -i final.mp4 -vf "select='eq(n\,60)+eq(n\,180)+eq(n\,300)+eq(n\,420)+eq(n\,540)+eq(n\,660)+eq(n\,780)',scale=270:480,tile=7x1" -frames:v 1 -vsync vfr shots.jpg
```

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: the product picture against the listing photo, the storyboard grid,
28 frames from the take, 28 frames from the final file, and a transcript of the
final audio against the approved lines (word for word, no differences).
Length 28.1 s. Loudness -14.0 LUFS.
Not checked: how the narrator and the music sound together, and whether the
camera moves feel smooth. Please watch it once before posting.
Retakes: one (shot 3 had the storyboard's frame border in it).
Still off: the steam in shot 5 starts a beat late.
Facts used: brushed stainless steel, one and a half litres, oak handle stays
cool, whistles when boiled. All from the product page.
```

Do not write "looks great". Write what is there.
