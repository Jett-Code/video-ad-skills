# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the cast pictures

For each person:

- bold black ink outlines and flat colours, in the warm palette
- one adult, full body, plain background, no text
- different enough from the other person to tell apart at phone size
- does not look like a known cartoon character or a real person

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
| A face or the main action in the top third during the first 4 seconds | The calm-top rule was only in the notes | Say it inside stage 1 as well, and name what fills the top third |
| A character's lips move, or a character speaks | The narrator was not named as off screen | Name the narrator as off screen under Characters; repeat that characters never speak |
| The narrator speaks as the customer, in a character voice | The line was written as dialogue | Start the line with "The narrator says"; keep "One customer wrote:" inside the braces |
| A word of the quote is missing or changed in the audio | The model paraphrased | Retake; shorten the stage's action so the line has room |
| The product has a label, logo or text it does not have | "Label facing the camera", or a description from memory | Describe it from its clean picture; add the "nothing is added to the product" line |
| The last shot's product is a drawing | The last stage did not say photo | Say "the real product exactly as in its image, a photo and not a drawing" |
| The drawn shots look 3D or shaded | The style line was too short | Use the full look sentence in the Style block |
| Something happens that the review does not say | The beat added an event | Cut it from the beat and the stage |
| Two characters swapped clothes or hair | References not tied to names | Tie each name to its image number; add the "do not swap" line |
| Letters or gibberish on a screen or sign | The prompt did not forbid it | Add "No subtitles or on-screen text"; ask for plain shapes on screens |
| Music under the take | The "no music" line was too short | Use the full line that names every kind of music |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. A take is the most expensive thing in this skill.

## After the card

- the card is on screen from the first frame to about 3.6 seconds, then gone
- it covers no face and no action
- the quote on it is in the review, character for character
- the name and stars are there only if the customer gave them

## After the cut

**Look at one frame per second** of the final file.

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

On each: is the caption readable, is it clear of faces, does the picture match the line being said?

**Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped or changed word in a product claim is a real error. Fix it.

**Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second or two of what was asked. The loudness should be near -14 LUFS.

**The quote, one more time.** Put three things side by side: the review, the words the narrator is heard saying after "One customer wrote:", and the card. All three must match the review. This is the check that matters most in this format.

**The first three seconds.** Is the moment on screen from the first frame? Is the card readable? Is the first caption up by half a second?

**The last three seconds.** Is the real product on screen, unchanged, on the plain background, with its name and the next step said?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 10 frames from the take, 18 frames from the final file, and a
transcript of the final audio against the script (word for word, no differences).
The quote heard, the quote on the card and the review match.
Length 18.2 s. Loudness -14.1 LUFS.
Not checked: how the voice and the music sound together. Please listen once
before posting.
Retakes: one (a face was under the card).
Chosen by me, not in the review: the customer is a woman in her thirties, on a train.
```

Do not write "looks great". Write what is there.
