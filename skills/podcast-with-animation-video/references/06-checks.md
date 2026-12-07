# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the people and the room

For each person:

- an adult, in plain clothes with no logo
- nobody famous or recognisable
- no microphone, desk or text in the portrait

For each camera still (two clips per shot), next to the real photo it came from:

- the same room, light, colour and grain, with nothing added
- the person looks toward the other seat
- the face sits high in the picture, with the microphone near it
- no readable writing anywhere

For the product: compare its clean picture with the real photo. Shape, every colour, every word on the label.

## After each clip

Pull three frames (near the start, the middle, the end) and look at each. For a close-up, also run speech-to-text and read what was really said.

```
ffmpeg -v error -ss 0.3 -i clip.mp4 -frames:v 1 start.jpg
ffmpeg -v error -ss 2.0 -i clip.mp4 -frames:v 1 middle.jpg
ffmpeg -v error -sseof -0.3 -i clip.mp4 -frames:v 1 end.jpg
```

For a one-take video, pull a frame every second instead, and note where each cut falls.

Redo the clip if you see or hear any of these.

In the split (one take):

| What you find | Usual cause | What to change |
|---|---|---|
| The split vanishes for a stage | The split was only in the stages | Describe it once in Scenes and again in the closing lines |
| The halves swap, or are unequal | Top and bottom not named in each stage | Start each stage's directions with "Bottom half:" and "Top half:" |
| A person appears in the top half | The animation was not fenced off | Add "no people talking, no faces in close-up" for the top half |
| It still fails on the second try | The model cannot hold a split | Move to two clips per shot |

In the bottom half:

| What you find | Usual cause | What to change |
|---|---|---|
| Someone looks into the lens | The eyeline was not stated | Say they look at the other person, who is off camera |
| Both people in one frame | "Close-up" was not enough | Say only this one person is ever in the shot |
| A face changes between cuts | No face reference, or a refused one | Sort out the face question; cast from portraits the service accepts |
| The wrong person's mouth moves | Two speakers in one shot | One close-up, one speaker |
| Extra words at the end of a line | The model kept talking | Add "Don't speak anything else apart from the Dialogues instructed above" |
| The forehead is cut off after stacking | The face sat too high or too low in the close-up | Rebuild the still with the face a little below the top, or change the 0.12 in the stacking command |
| A voice that changes between clips | The voice is made anew for each clip | Repeat the voice line word for word in every clip, or move to one take |

In the top half:

| What you find | Usual cause | What to change |
|---|---|---|
| Letters, numbers or labels with arrows | Explainer animation pulls toward them | Add "No text, letters, numbers or logos anywhere" |
| The subject is cut off at the side | It was not in the middle of the wide frame | Add "The main subject stays in the middle of the frame" |
| The animation does not match the words | The top-half sentence was a mood, not a thing | Rewrite it as objects doing something |
| The look changes from shot to shot | The look line was reworded | Use the same look line, word for word, in every animation prompt |
| The product looks different above | No reference, or described from memory | Attach its clean picture to that shot and describe it from the picture |
| The product appears in shots that are not about it | Its picture was attached to every shot | Attach it only where the top half shows the product |
| A realistic wound or body | The sentence asked for it | Show the inside as shapes and light |

In either half: music under the clip (use the full "no music" line), or burned-in captions (add "No subtitles or on-screen text").

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the frame split in two equal halves? Is the caption on the seam and readable? Does the top half show what the caption says?
2. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped "up to", a changed number or a changed product name is a real error. Fix it.
3. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second or two of what was asked. The loudness should be near -14 LUFS.
4. **The first three seconds.** Is the question being asked by half a second in? Is something already moving in the top half? Is there any greeting?
5. **The product.** Does it come up about halfway? Does the top half show it working, with its label unchanged?
6. **The last three seconds.** Does it end on the one short line, with nothing after it?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: 3 frames from each of 16 clips (8 close-ups, 8 animations), 30 frames
from the final file, and a transcript of the final audio against the script
(word for word, no differences).
Length 30.2 s. Loudness -14.0 LUFS.
Not checked: how the two voices sound, and whether the explanation is easy to
follow at this speed. Please watch it once with the sound on before posting.
Retakes: shot 4's animation once (it drew letters on the kettle).
Still off: the crust is white in shot 2 and slightly yellow in shot 5.
Explanation checked against: (sources, one per sentence)
```

Do not write "looks great". Write what is there.
