# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

The look is meant to be rough. Do not redo a take because it looks cheap, shaky or AI-made. Redo it when the product is wrong, the result is unclear, or a rule is broken.

## After the pictures

Each person's picture:

- one adult, full body, fully dressed
- the clothes from the appearance line, nothing printed on them
- a plain light grey background, no text
- they do not look like any real person, celebrity or film character

The product: compare each clean picture with the real photo. Shape, every colour, every word on the label.

## After the take

Pull the first frame, a frame from the middle of every shot, and the last frame, and look at each.

```
ffmpeg -v error -ss 0.1 -i take.mp4 -frames:v 1 first.jpg
ffmpeg -v error -ss 7.5 -i take.mp4 -frames:v 1 shot2.jpg
ffmpeg -v error -sseof -0.3 -i take.mp4 -frames:v 1 last.jpg
```

For the product shot and the result shot, pull four frames a second, because both happen fast:

```
ffmpeg -v error -ss 10 -t 12 -i take.mp4 -vf fps=4 fast-%02d.jpg
```

Then run speech-to-text on the take and compare it with the script, word for word.

Redo the take if you find any of these:

| What you find | The rule it breaks | What to change |
|---|---|---|
| The first frames are someone walking in or standing still | Shot 1 opens mid-action on the problem | Write "already mid-action" in stage 1; or trim the start in the cut |
| The product never fills the frame | One shot holds it up close to the camera | Say "right up to the camera so it fills most of the frame" and name the side facing the lens |
| The product's label, colour or shape changed | The product is the real one | Describe it from its clean picture; attach a picture of that side |
| The product shown from a side you have no picture of | The model makes up what it cannot see | Turn it to a side you have, or get a photo |
| The result happens between shots, or cannot be seen | The result shows on screen at once | Put the use and the result in one stage; write "at once" |
| The result is something the page does not promise | It only shows a feature from the page | Rewrite the result as that feature, made bigger |
| A spoken fact was changed, or one was added | Spoken lines state only facts from the page | Put the line in braces word for word; retake |
| The person filming is on screen | They are a voice from behind the camera | Name them as "never seen" in the Characters block |
| Two people have swapped clothes or faces | Each person looks the same throughout | Tie each name to its picture's number; add the "do not swap" line |
| Someone is shirtless or barely dressed | Everyone is fully dressed | Name their clothes in the Characters block; start a worn product over a plain top |
| A close shot dwelling on a body or tight clothes | Show the problem through faces, props and comedy | Rewrite the shot around a face or a prop |
| Words, prices or gibberish on screen | No on-screen text | Add that there is no text anywhere but the product's own label |
| Burned-in captions | No subtitles | Add "No subtitles or on-screen text" |
| Music under the take | No music in the take | Use the full line that names every kind of music |
| The last shot has no result in it, or no name is said | It ends on the result, the name and the call to action | Rewrite the last stage; put the name inside the braces |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

Then go through these:

1. **Every frame.** Is the caption readable? Is it clear of faces and of the product's name? Does the picture match the line being said?
2. **The heard words.** Run speech-to-text on the final file and compare it with the script, word for word. Check the product's name is spelled in the caption the way the brand writes it.
3. **The length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.
4. **The first two seconds.** Is the problem on screen from the first frame, plain to see with the sound off?
5. **The product shot.** Can you read the product's name in at least one frame?
6. **The result.** Looking only at the frames, with no words, can you tell what the product did?
7. **The last shot.** Is the result still on screen while the name and the call to action are said?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 7 frames from the take, 48 frames of the product and result shots,
27 frames from the final file, and a transcript of the final audio against the
script (word for word, no differences).
Length 27.2 s. Loudness -14.1 LUFS.
Not checked: how the voices and the music sound together. Please listen once
before posting.
Retakes: one (the opener was blue in shot 3; it is orange).
Still off: Raj's shirt has long sleeves in shot 5 and short sleeves elsewhere.
The result on screen: jar lids coming off in one twist, made bigger than life.
It stands on: "opens stuck lids with one twist" (product page).
Spoken facts: the product's name, and "one twist".
```

Do not write "looks great". Write what is there.
