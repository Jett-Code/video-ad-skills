# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast pictures

For the hero:

- it looks like a photo, not a drawing or a 3D render
- the right animal or object, at a believable size
- nothing extra added
- does not look like a known character or mascot
- full body, plain background, no text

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

Redo the take if you see or hear any of these:

| What you see or hear | Usual cause | What to change |
|---|---|---|
| The video opens on the empty room, and the hero arrives later | Stage 1 did not say when | Say "from the first frame"; or trim the start with `from` in the plan |
| The hero looks like a cartoon or a 3D character | Extra clothes, a face on an object, or a thin Style line | Remove the extras; keep "photoreal" and "real phone footage" in the Style block |
| The hero looks surprised, mugs at the camera or reacts | "Played straight" missing | Add "played completely straight, as if it were normal"; describe the hero as calm |
| Fast cuts, moving camera, dramatic angles | "One continuous shot" missing from a stage | Say it in every stage, with "camera still" |
| The hero is the wrong size | Size not given | Give its real size in the Characters line |
| The product is not part of the impossible moment | The idea put it beside the joke | Rewrite the beat so the hero is using the product |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| A brand name appeared on something else in the room | Plain objects not described as plain | Describe them as blank or plain |
| The hero says the narrator's line, or someone mumbles | "Nobody speaks" missing | End each silent stage with "Nobody speaks"; name the narrator as off screen |
| The actions make no sound | The sounds were not named | Name each action's sound in its stage |
| Timestamps, "REC" marks or phone interface on screen | "Phone footage" taken too far | Add "No subtitles or on-screen text" |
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

With no words, skip the comparison of heard words and check instead that nobody speaks.

**The first second.** Pull the frame at 0.1 seconds. Is the impossible thing already there, and can you tell what it is without reading anything? This one frame decides whether the video works.

**Played straight.** Go through the frames again looking only at the hero. Does it stay calm in every one?

**The last three seconds.** Is the product sharp, unchanged and clearly in view, with the hero enjoying it?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 13 frames from the take, 26 frames from the final file, and a
transcript of the final audio (one line, word for word as written).
Length 26.2 s. Loudness -14.1 LUFS.
Not checked: whether each action has its sound, and how the effects sit over
the music. Please listen once before posting.
Retakes: one (the raccoon walked into an empty kitchen instead of being there
from the first frame).
Still off: the mug changes from white to cream in the third shot.
```

Do not write "looks great". Write what is there.
