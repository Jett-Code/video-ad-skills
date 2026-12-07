# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the pictures

The creator's picture:

- one adult, chest up, looking into the lens, real skin, an ordinary face
- the outfit from the appearance line, no words or logos
- no phone, no text, no second person
- they do not look like any famous person

The product: compare each clean picture with the real photo. Shape, every colour, every word on the label.

## After the take

Pull the first frame, a frame from the middle of every shot, and the last frame, and look at each.

```
ffmpeg -v error -ss 0.1 -i take.mp4 -frames:v 1 first.jpg
ffmpeg -v error -ss 8.5 -i take.mp4 -frames:v 1 shot2.jpg
ffmpeg -v error -sseof -0.3 -i take.mp4 -frames:v 1 last.jpg
```

To check a talking shot's lips, pull four frames a second from it and look at the mouth across them. It should open and close through the line and rest before and after.

```
ffmpeg -v error -ss 5 -t 7 -i take.mp4 -vf fps=4 lips-%02d.jpg
```

Then run speech-to-text on the take and compare it with the script, word for word.

Redo the take if you find any of these:

| What you find | The rule it breaks | What to change |
|---|---|---|
| The first frame has no product in it | Product in hand from the start | Say in stage 1 that the product is already held up beside the face |
| A face in a cutaway, talking | A cutaway has no face | Add "No face in shot" and "says off-screen" to that stage |
| The mouth is still while the voice talks, in a talking shot | Lips match the words | Keep "lips match the words" in Style; name the speaker in every stage |
| The creator sits silent, staring, for a second or more | A talking shot is as long as its line | Shorten the shot's length, or trim the silence in the cut |
| A phone in the hand or in the frame | The video is what the phone sees | Check the creator's picture has no phone; do not describe a phone as an object in any stage |
| A second person | One creator | Say nobody else is in the room |
| A different room or outfit in one shot | Same place, same outfit | Describe the place once in Scenes; name the outfit in Characters |
| The product's label, colour or shape changed | The product is the real one | Describe it from its clean picture; attach a picture of that side |
| The product shown from a side you have no picture of | The model makes up what it cannot see | Change the shot to a side you have, or get a photo |
| A word in a claim was changed, dropped or added | Claims are in the brand's exact words | Put the line in braces word for word; retake |
| Words or gibberish on a wall, screen or shirt | No words on screen | Add that there is no text anywhere but the product's own label |
| Burned-in captions | No subtitles | Add "No subtitles or on-screen text" |
| Music under the take | No music in the take | Use the full line that names every kind of music |
| It looks like a studio advert | Phone video, natural light | Say handheld and natural light; redo the creator's picture if it is too polished |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

Then go through these:

1. **Every frame.** Is the caption readable? Is it clear of the mouth and of the product's name? Does the picture match the line being said?
2. **The heard words.** Run speech-to-text on the final file and compare it with the script, word for word.
3. **The length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.
4. **The first two seconds.** Are the face and the product on screen from the first frame? Does the first word start within half a second? Is the first caption up with it?
5. **The last shot.** Is the real product next to the face, unchanged, while the call to action is said?
6. **The claims.** Read every line once more against the product page. Each claim is in the brand's words and credited to the brand. No line is a personal result.

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 7 frames from the take, 28 frames of shot 2 for lip movement,
30 frames from the final file, and a transcript of the final audio against the
script (word for word, no differences).
Length 29.4 s. Loudness -14.0 LUFS.
Not checked: how the voice sounds, and how it sits with the music. Please listen
once before posting.
Retakes: one (a face appeared in the second cutaway).
Still off: the glasses have a thicker frame in shot 5 than in shot 1.
Claims: "warm light that's easy on the eyes", from the product page.
Dev is made up and is not a customer.
```

Do not write "looks great". Write what is there.
