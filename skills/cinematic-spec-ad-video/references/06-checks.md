# Checks

You cannot watch the ad the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the casting photos and the product picture

For each person:

- one adult, full body, plain background, no text
- natural skin, clothes as in the appearance line
- a face that does not look like anyone famous

For the product: compare the clean picture with the real photo. Shape, every colour, every word on the label, letter by letter.

## After the take

Pull one frame per second and look at each.

```
ffmpeg -v error -i take.mp4 -vf fps=1 take-%02d.jpg
```

Redo the take if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| Someone on screen is talking | The model gave the narrator's voice a mouth | "She does not speak" on each person; "off screen, never seen" on the narrator; "Nobody on screen speaks" in Audio |
| Film-strip borders or sprocket holes around a shot | The prompt said "35mm film" | Use the style sentence as written, with no mention of film stock |
| The product is in the first scene | A stage placed it in the room too early | Take it out of stage 1 and out of that place's description |
| A hand or a person in the hero shot | The last stage did not forbid it | "One shot, no people. The product alone." |
| The hero shot does not end on the front of the product | The ending was not stated | End the stage with the front of the label facing the camera |
| An invented label on a product that has none | The prompt said "label" | Describe the real side to end on, and remove the word |
| The product's label, colour or shape changed | Described from memory | Describe it from its clean picture; write out the words on the label; attach the picture |
| Two people's coats or faces swapped | References not tied to names | Tie each name to its image number; add the "do not swap" line |
| The room changes between scenes | The place was described twice, in different words | Describe it once in the Scenes block |
| One long shot where there should be three | The stage did not list its shots | List each shot with its framing and camera move, joined by "Then" |
| Shaky, fast or zooming camera | The move was not named | Name one slow move per shot |
| Letters or gibberish on a sign or a screen | The prompt did not forbid it | "No subtitles or on-screen text"; keep signs and screens out of the places |
| Music under the take | The "no music" line was too short | Use the full line that names every kind of music |
| The voiceover is fast and ends early | Pace not stated | "Says slowly"; check the line fits its scene at 1.5 words a second |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

Also listen with speech-to-text: run it on the take and compare the heard words with the approved voiceover, word for word. A changed product name or a changed claim is a real error. Then look at the word timings: is there speech in a scene that should have none, or a voice that is not the narrator's?

## After the score

Before the cut, check that the score builds (the command is in the sound file). The loudest seconds should be the last five or six.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is each caption readable, and clear of faces and of the product's label?
2. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second of what was approved. The loudness should be near -14 LUFS.
3. **The first 2 seconds.** Is the first frame a striking image, with no product in it? Would you stop scrolling?
4. **The turning point.** Is there a frame where the product fills the screen, sharp and correct?
5. **The last scene.** Is the real product on screen, alone, with the front toward the camera at the end, while its name is said?
6. **Every line against the product page.** Read the voiceover once more and mark where each fact comes from. Anything that reads as a health promise the page does not make comes out.

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 28 frames from the take, 28 frames from the final file, the score's
level second by second (it peaks in the last 6 seconds), and a transcript of
the final audio against the approved voiceover (word for word, no differences).
Length 28.3 s. Loudness -14.1 LUFS.
Not checked: how the score feels against the pictures, whether the acting
reads as real, and whether the cuts feel right. Please watch it once with the
sound on before posting.
Retakes: one (Jon was mouthing words in scene 3).
Still off: the candle's flame is on the left of the wick in scene 2 and
centred in scene 4.
Facts used: hand-poured, cedar and orange, burns for forty hours. All from
the product page.
```

Do not write "looks great". Write what is there.
