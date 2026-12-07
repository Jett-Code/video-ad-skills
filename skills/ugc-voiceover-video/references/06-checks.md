# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the pictures

Her picture:

- one adult, chest up, real skin, an ordinary face
- the outfit from her appearance line, no words or logos
- no phone, no text, no second person
- she does not look like any famous person

The product: compare each clean picture with the real photo. Shape, every colour, every word on the label.

## After the take

Pull a frame from the middle of every shot, plus the first and last frame of the take, and look at each.

```
ffmpeg -v error -ss 0.2 -i take.mp4 -frames:v 1 first.jpg
ffmpeg -v error -ss 7.5 -i take.mp4 -frames:v 1 shot2.jpg
ffmpeg -v error -sseof -0.3 -i take.mp4 -frames:v 1 last.jpg
```

To catch moving lips, pull four frames a second from one shot she is in and look at her mouth across them:

```
ffmpeg -v error -ss 0 -t 5 -i take.mp4 -vf fps=4 lips-%02d.jpg
```

Redo the take if you see any of these:

| What you see | The rule it breaks | What to change |
|---|---|---|
| Her lips move with the words | Every line is voiceover | Put the voiceover line last in the prompt; give her mouth something to do in each stage |
| She looks into the lens and talks | She never talks into the camera | Say what she is looking at in that stage: the bag, the lid, the window |
| A phone in her hand or in the frame | The video is what her phone sees | Check her picture has no phone; do not mention a phone in any stage |
| A different room or outfit in one shot | Same place, same outfit | Describe the place once in Scenes; name her outfit in Characters |
| A different woman in one shot | One creator | Tie her name to her picture's number; attach the picture first |
| The product's label, colour or shape changed | The product is the real one | Describe it from its clean picture; attach a picture of that side |
| The product shown from a side you have no picture of | The model makes up what it cannot see | Change the shot to a side you have, or get a photo |
| Words or gibberish on a wall, screen or shirt | No words on screen | Add that there is no text anywhere but the product's own label |
| Burned-in captions | No subtitles | Add "No subtitles or on-screen text" |
| Music under the take | No music in the take | Use the full line that names every kind of music |
| It looks like a studio advert | Phone video, natural light | Say handheld and natural light in each stage; redo her picture if it is too polished |

Then run speech-to-text on the take and compare it with the script, word for word. A changed word inside a product claim is a real error.

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

Then go through these:

1. **Every frame.** Is the caption readable, is it clear of her face and the product's name, does the picture match the line being said?
2. **The heard words.** Run speech-to-text on the final file and compare it with the script, word for word.
3. **The length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.
4. **The first two seconds.** Is the hook shot on screen from the first frame? Is the first caption up by half a second? Would you stop scrolling?
5. **The last shot.** Is she on screen with the real product, unchanged, while the call to action is said?
6. **The claims.** Read every line she says once more against the product page. Each claim is in the brand's words. No line is a personal result.

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 8 frames from the take, 20 frames of one shot for lip movement,
30 frames from the final file, and a transcript of the final audio against the
script (word for word, no differences).
Length 29.6 s. Loudness -14.1 LUFS.
Not checked: how her voice and the music sound together. Please listen once
before posting.
Retakes: one (her lips moved in shot 3).
Still off: the kettle is on the left in shot 5; it is on the right elsewhere.
Claims: "leak-proof lids" and "keeps food warm for up to four hours", both from
the product page. Asha is made up and is not a customer.
```

Do not write "looks great". Write what is there.
