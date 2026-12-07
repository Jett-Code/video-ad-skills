# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast pictures

For each tiny person:

- one adult, full body, photoreal
- one bright colour, different from the others' and from the product's
- the gear from the appearance line is there
- plain background, no text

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

Redo the take if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| The people are doll-sized or hand-sized, not 2 cm | Scale said once, at the top | Say "about 2 cm tall" on each character and add a size comparison to every stage |
| The product has shrunk to the people's size | "Real, full-size" missing from the product | Add its real height and "a real, full-size" to the Props block |
| It looks like a toy set, a cartoon or a model railway | The macro line is missing | Add the line about macro lens, shallow depth of field and real light |
| Everything is in sharp focus and the scale reads as normal | No depth of field | Ask for shallow depth of field and a softly blurred background in each stage |
| The video opens on a wide shot of the kitchen | Stage 1 was not tight | Open stage 1 as a tight macro shot, mid-action |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| The product is missing from a shot | The stage did not name it | Name the product in every stage |
| The product is used in a way it is not really used | The idea bent the product | Rewrite the beat so the product does its real job |
| There is no pull-back at the end | The last stage was another macro shot | Describe the pull-back and the whole real room |
| A tiny person speaks the narrator's line | Narrator not named as off screen | Name the narrator as off screen under Characters |
| The two people swapped overalls | References not tied to names | Tie each name to its image number; add the "do not swap" line |
| Letters or gibberish on a sign or flag | The prompt did not forbid it | Add "No subtitles or on-screen text"; remove the sign from the beat |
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

With no voice, skip the comparison of heard words and check instead that nobody speaks.

**The first three seconds.** Look at the frames from 0 to 3 seconds again. Is it tight action from the first frame, and has the reveal happened by about second 6? Would you stop scrolling?

**The product.** In which frames can you read what the product is? There should be at least one where the label, or the whole product, is sharp and facing the camera.

**The last three seconds.** Is the product at its real size in a real room, unchanged, with its name and the next step said?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 14 frames from the take, 28 frames from the final file, and a
transcript of the final audio against the script (word for word, no differences).
Length 28.1 s. Loudness -14.2 LUFS.
Not checked: how the voice and the music sound together. Please listen once
before posting.
Retakes: one (the bottle had shrunk to the crew's height in stage 2).
Still off: Sam's rope is missing in the last shot.
```

Do not write "looks great". Write what is there.
