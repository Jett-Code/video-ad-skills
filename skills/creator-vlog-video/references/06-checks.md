# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the pictures

The creator's picture:

- one adult, waist up, an ordinary unretouched face
- the plain outfit from the appearance line, nothing printed on it
- a plain light wall, no text anywhere, no phone in their hands
- they do not look like any real or famous person

The product: compare each clean picture with the real photo. Shape, every colour, every word on the label.

## After the take

Pull a frame from the middle of every shot, plus the first and last frame of the take, and look at each.

```
ffmpeg -v error -ss 0.2 -i take.mp4 -frames:v 1 first.jpg
ffmpeg -v error -ss 6.5 -i take.mp4 -frames:v 1 shot2.jpg
ffmpeg -v error -sseof -0.3 -i take.mp4 -frames:v 1 last.jpg
```

Then run speech-to-text on the take and compare it with the script.

Redo the take if you find any of these:

| What you find | The rule it breaks | What to change |
|---|---|---|
| A phone, a tripod or a recording screen in the shot | We see only what the phone records | Write the camera out in full ("the phone resting on the counter (the phone itself is never seen)"); keep the closing lines word for word |
| A hand holding a phone, or two arms reaching to the lens | Their hands never hold a phone | Use the full selfie wording: one arm reaching toward the lens and leaving the frame at its edge |
| It looks like a film: soft blurred background, perfect light | Real phone footage, not a film | Check the real-phone paragraph is in, word for word |
| A fisheye view or dark corners | An ordinary phone camera | Same paragraph: "no fisheye, no dark corners" |
| Music under the take | No music | Use the full line that names every kind of music, then retake. Music cannot be removed afterwards |
| A shot is silent where sounds were named | Name the real sounds | Name the sounds inside that stage, not only in the Audio block |
| The creator stands silent, staring, after a line | A shot with speech is as long as its lines | Shorten that shot, or trim the take in the cut |
| Words or logos on the clothes | A plain outfit | Say so in the Characters block; redo the creator's picture if it has any |
| A different outfit or a different room in one shot | Same outfit; each place described the same way | Name the outfit in Characters; describe each place once in Scenes |
| The routine is out of order | One stretch of the day, in order | Put the stages in order and give each one action |
| The product is held up to the lens, or talked about | It never turns into a pitch | Rewrite the stage as the product being used; cut the line |
| The product's name is said twice | Named once, casually | Cut one |
| The product's label, colour or shape changed | The product is the real one | Describe it from its clean picture; attach a picture of that side |
| Burned-in captions | No on-screen text | Add "No subtitles or on-screen text" |
| A second person | The cast is the creator and the product | Say nobody else is home |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

Then go through these:

1. **Every frame.** Does it look like a phone filmed it? Is there a phone, a tripod or a screen anywhere? If there are captions, are they readable and clear of the face and the product's name?
2. **The heard words.** Run speech-to-text on the final file and compare it with the script. Ad-libs may be missing from the transcript; real words should match.
3. **The length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.
4. **The first shot.** Is the routine already under way in the first frame?
5. **The product.** Is it in one or two shots, used the way it is really used, with its label unchanged?
6. **The last shot.** Is it the small, happy moment, with no call to action?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 9 frames from the take, 30 frames from the final file, and a transcript
of the final audio against the script (all five lines heard; "Mmm" was not
transcribed).
Length 29.8 s. Loudness -14.3 LUFS. No music, no captions (as asked).
Not checked: whether the room sounds are there and feel real, and how the voice
sounds. Please listen once before posting.
Retakes: one (a phone on a tripod appeared in shot 2).
Still off: the mug is white in shot 4 and cream in shot 7.
What she says about the product: its name, once. Meera is made up.
```

Do not write "looks great". Write what is there.
