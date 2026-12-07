# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## Before anything is made: the script

Read the approved script once more against these. One failure means the script goes back to the user.

- [ ] only the product speaks, and it speaks every line
- [ ] the cast list has one entry, the product
- [ ] the first line is a complaint, with no greeting in front of it
- [ ] the complaint teases a habit and is not mean about the viewer
- [ ] the benefit is one, and it is on the product page in those words
- [ ] the product's name is said once, in the last line, with the ask
- [ ] nobody is told to click, tap or swipe

## After the character image

Put it beside the real photo. The full list is in [02-character.md](02-character.md). The three that matter most:

- every word on the label is there, spelled the same, in the same place
- the face touches no label, logo or text
- it reads as 3D animation, not as a photo

## After each clip

Pull three frames (near the start, the middle, the end) and look at each. Then run speech-to-text on the clip and read what was really said.

```
ffmpeg -v error -ss 0.3 -i clip.mp4 -frames:v 1 start.jpg
ffmpeg -v error -ss 2.0 -i clip.mp4 -frames:v 1 middle.jpg
ffmpeg -v error -sseof -0.3 -i clip.mp4 -frames:v 1 end.jpg
```

For a one-take video, pull a frame every second instead, and note where each cut falls.

Redo the clip if you see or hear any of these:

| What you find | Usual cause | What to change |
|---|---|---|
| The label is misspelled, moved or redrawn | The product was described from memory, or the character image was wrong | Fix the character image first; describe the pack from that image |
| An arm, a hand or the face covers the label | The acting put it there | Change the action; restate that the label is never covered |
| The face has moved onto the label | Its place was not stated | Say where the face is ("on the plain green below the label") |
| Two products, or a second drawn copy of it | The product was listed twice | List it once, under Characters only |
| A person appears, or the hand grows an arm, a body or a face | A person was listed, or the hand was described as someone | Remove every person from the prompt; keep the hand as an action in one stage |
| The mouth does not move while the voice plays | The model treated the voice as narration | Restate that the product speaks every line itself, its mouth moving with the words |
| A second voice, or a narrator | The line was not tied to the character | Name the product as the speaker in front of every line |
| The camera looks down on the product from above | The eye level was not stated | Say the camera sits at the product's own eye level |
| The place changes between shots | The place was described more than once, or in different words | Describe it once, in the same words |
| It looks like a photo of a real pack with a face stuck on | The look sentence was dropped | Use the look sentence as written: stylised 3D animated |
| The character is angry: shouting, stamping, pointing | The direction used strong words | Use dry directions: arms crossed, a slow look, a flat voice |
| The character has changed shape or colour | No reference, or a different one | Use the same character image in every prompt |
| Extra words at the end of a line | The model kept talking | Add "Don't speak anything else apart from the Dialogues instructed above" |
| A line was changed or dropped | Too many words for the shot | Split the line across two shots |
| A long silence before the first line | The shot is longer than its words | Shorten the shot, or skip the silence with `from` in the plan |
| Text on another pack, a note or a wall | Not forbidden | Add "No subtitles or on-screen text"; ask for plain objects |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |
| A voice that changes between clips | Shot by shot, the voice is made anew each time | Repeat the voice line word for word in every clip, or move to one take |

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the product in every one? Is its label the real one in every one? Is the caption readable and clear of the face and the label?
2. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A changed number, a changed claim or a changed product name is a real error. Fix it.
3. **Measure the length and the loudness.** `assemble.py` prints both. The length should be between 15 and 20 seconds and within a second or two of what was asked. The loudness should be near -14 LUFS.
4. **The first second.** Is the product on screen in the first frame, in the place where it lives, and is the first word heard at once?
5. **The label, compared with the real photo.** Take the clearest frame of the pack and put it beside the real photo. Every word the same?
6. **The last shot.** Is the product looking straight at the viewer? Are its name and the ask the last things said? Does nobody tell the viewer to click or tap?
7. **Nobody else.** Does any frame show a face, a body or a second character?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: a frame every second of the take (20 frames), the label in the
clearest frame against the real photo (every word the same), and a transcript
of the final audio against the script (word for word, no differences).
Length 19.8 s. Loudness -14.1 LUFS.
Not checked: how the voice sounds, and whether the lines land as funny. Please
listen once before posting.
Retakes: one (in stage 3 an arm hung across the label for the whole shot).
Still off: the watering can is brass in stages 1 and 2 and silver in stage 4.
The benefit comes from the product page: "one capful in a litre of water",
"every two weeks".
```

Do not write "looks great". Write what is there.
