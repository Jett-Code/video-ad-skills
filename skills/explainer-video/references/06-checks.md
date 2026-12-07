# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## Before anything is made: the honesty check

Read the approved script once more against these. One failure means the script goes back to the user.

- [ ] the presenter has no title, no profession, no employer and no claimed years of experience
- [ ] nothing is called secret, leaked, hidden or "what they don't want you to know"
- [ ] every point about the problem is common knowledge, and you noted where you checked it
- [ ] every number and every fact about the product is on the product page, in its wording
- [ ] no benefit is stronger than the page states it, and nothing is added about health or results
- [ ] an offer is mentioned only if the page has it

## After the presenter and the product

The presenter:

- an adult, nobody famous or recognisable
- ordinary clothes: no lab coat, scrubs, stethoscope, uniform or badge
- an ordinary room, the one where the product is used
- no logos and no readable text

The product: compare its clean picture with the real photo. Shape, every colour, every word on the label.

## After each clip

Pull three frames (near the start, the middle, the end) and look at each. Then run speech-to-text on the clip and read what was really said.

```
ffmpeg -v error -ss 0.3 -i clip.mp4 -frames:v 1 start.jpg
ffmpeg -v error -ss 2.0 -i clip.mp4 -frames:v 1 middle.jpg
ffmpeg -v error -sseof -0.3 -i clip.mp4 -frames:v 1 end.jpg
```

For a one-take video, pull a frame every second instead, and note where each change of framing falls.

Redo the clip if you see or hear any of these:

| What you find | Usual cause | What to change |
|---|---|---|
| A shot of the product alone, with the voice over it | The model cut away | Say the presenter is on screen in every shot and the product is only ever in their hands |
| The voice seems to come from nowhere, or from a still face | A cut inside a clip | Add "One continuous shot with no cuts" (shot by shot) or remove the cutaway (one take) |
| The room or the outfit changes between shots | The room was described more than once, or in different words | Describe it once, in the same words; keep the same references |
| The face changes between shots | No face reference, or a refused one | Sort out the face question; cast from a portrait the service accepts |
| The presenter wears the portrait's clothes | The portrait's clothes were copied | Add "use only the face, hair and build, not the clothes in the image" |
| A lab coat, a badge or a clinic has appeared | The script or the look hinted at an expert | Remove every such word; state "ordinary clothes, at home" |
| The presenter looks away from the lens | The eyeline was not stated | Say they look into the lens and talk to the camera |
| It looks like a studio advert | The look sentence was dropped or dressed up | Use the look sentence as written: a phone, natural light |
| Extra words at the end of a line | The model kept talking | Add "Don't speak anything else apart from the Dialogues instructed above" |
| A line was changed or dropped | Too many words for the shot | Split the line across two shots |
| A long silence before or after a line | The shot is longer than its words | Shorten the shot, or cut it to its speech in the plan |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| The product is huge or tiny in the hand | No size given | State its size against a hand or a familiar object |
| Text on a wall, a screen or a note | Not forbidden | Add "No subtitles or on-screen text"; ask for plain objects |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |
| A voice that changes between clips | Shot by shot, the voice is made anew each time | Repeat the voice line word for word in every clip, or move to one take |

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the presenter in every one? Is the caption readable and clear of the face and of the product's label?
2. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A changed number, a changed claim or a changed product name is a real error. Fix it.
3. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second or two of what was asked. The loudness should be near -14 LUFS.
4. **The first two seconds.** Is the presenter on screen from the first frame, holding the problem or the product? Is the hook being said by half a second in?
5. **The product.** Is it in the presenter's hands, with its label unchanged, when its name is said?
6. **The last three seconds.** One plain next step, and nobody tells the viewer to click or tap?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: a frame every second of the take (30 frames), and a transcript of the
final audio against the script (word for word, no differences).
Length 29.6 s. Loudness -14.2 LUFS.
Not checked: how the voice sounds, and whether the pace feels natural. Please
listen once before posting.
Retakes: one (stage 5 cut to the box alone on the worktop).
Still off: the plant behind her is on the left in stages 1 to 4 and on the
right in stage 6.
Sources: 3 points about the problem (checked, links below), 5 product facts
(all from the product page).
```

Do not write "looks great". Write what is there.
