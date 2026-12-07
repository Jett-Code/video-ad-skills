# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast and product pictures

For each person:

- one adult, full body, plain background, no text
- hair and clothes that belong to the look's era and place
- does not look like anyone famous

For the product: compare the clean picture with the real photo. Shape, every colour, every word on the label.

## After the take

Pull one frame per second and look at each.

```
ffmpeg -v error -i take.mp4 -vf fps=1 take-%02d.jpg
```

Redo the take if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| Letters or gibberish on the screen: a logo, a caption, a clock | The model drew its own on-screen text | Say again: no subtitles or on-screen text; remove words like "channel" and "headline" from the stages |
| A cut inside a scene | The stage described two shots | One continuous shot per stage; split it into two stages if it needs both |
| The camera moves in a dashcam or security scene | The stage named a camera move | Write "camera fixed, same framing" in every stage but the last |
| Someone is seen who should only be heard | They were not marked off screen | "Off screen, never seen" in the Characters block |
| Someone looks up at the security camera | Not forbidden | Add "nobody looks at the camera" |
| Two people's faces or clothes swapped | References not tied to roles | Tie each role to its image number; add the "do not swap" line |
| Modern clothes or a modern phone in a 1980s scene | The appearance line did not set the era | Put the era in each person's clothes and in the Scenes block |
| It looks like a news report | News words in the prompt | Remove "news", "anchor", "reporter", "breaking"; say it is a light local TV show |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| The last stage is still grainy or in the old style | The exception was not stated | Add the line that the last stage is a clean, modern product commercial |
| Music under the take | The "no music" line was too short | Use the full line that names every kind of music |
| The take was refused | A realistic face picture, a personal name, or something that reads as news or harm | See the list at the end of the video prompt file; rewrite, do not retry |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

Also listen with speech-to-text: run it on the take and compare the heard words with the script, word for word. A changed product name or a changed claim is a real error.

## After the tape look

Look at one frame from the footage and one from the last scene.

```
ffmpeg -v error -ss 3 -i taped.mp4 -frames:v 1 taped-footage.jpg
ffmpeg -v error -sseof -2 -i taped.mp4 -frames:v 1 taped-product.jpg
```

- the honest line is at the top centre and can be read
- the channel name, headline, date or camera name is spelled as approved
- the headline fits inside its bar
- the clock shows the start time plus the seconds played
- no text covers a face or the product
- the product can still be recognised under the grain in the last scene

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the caption readable, is it clear of faces and of the on-screen text, does the picture match the line being said?
2. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second of what was approved. The loudness should be near -14 LUFS.
3. **The first 2 seconds.** Is the odd moment already happening in the first frame? Would you stop scrolling?
4. **The last scene.** Is the real product on screen, alone, unchanged, with its name and the next step said?
5. **Read the whole thing as a stranger would.** Could anyone take it for a real recording of a real event? If yes, it has gone too far. The honest line must be there, and the story must be plainly a joke.

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 30 frames from the take, 2 frames after the tape look, 30 frames from
the final file, and a transcript of the final audio against the script (word for
word, no differences).
Length 29.8 s. Loudness -14.1 LUFS.
Not checked: how the voices and the music sound together, and whether the lips
match the words. Please watch it once before posting.
Retakes: one (the model drew its own channel logo).
Still off: the courier's windbreaker is red in stage 4 and orange in stage 5.
Facts used: hot for six hours, leak-proof lid, fits a side pocket. All from the
product page.
```

Do not write "looks great". Write what is there.
