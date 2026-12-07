# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the people and the room

For each person:

- an adult, in plain clothes with no logo
- nobody famous or recognisable
- no microphone, desk or text in the portrait

For each camera still (shot by shot), next to the real photo it came from:

- the same room, light, colour and grain, with nothing added
- the person looks toward the other seat
- the face matches the portrait
- no readable writing anywhere

For a physical product: compare its clean picture, and its place on the desk, with the real photo. Shape, every colour, every word on the label.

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
| Someone looks into the lens | The eyeline was not stated | Say they look at the other person, who is off camera, never into the lens |
| Both people in one frame | "Close-up" was not enough | Say only this one person is ever in the shot |
| Both people look the same way | Seats not stated | Give each person a seat and a direction in the Characters block |
| A face changes between cuts | No face reference, or a refused one | Sort out the face question; cast from portraits the service accepts |
| A person wears the portrait's clothes | The portrait's clothes were copied | Add "use only the face, hair and build, not the clothes in the image" |
| The wrong person's mouth moves | Two speakers in one shot | One close-up, one speaker; move the other line to its own shot |
| Extra words at the end of a line | The model kept talking | Add "Don't speak anything else apart from the Dialogues instructed above" |
| A line was changed or dropped | Too many words for the shot | Split the line across two close-ups |
| A long silent stare before or after a line | The clip is longer than its words | Shorten the shot, or cut it to its speech in the plan |
| The room looks drawn or too clean | The room was invented | Start from a real photo, and say it is real camera footage, not a render |
| The camera drifts or zooms | Not forbidden | Say the camera is fixed and does not move |
| A greeting, a logo or a goodbye shot | The model made a whole show | Say it starts mid-conversation, and not to add a closure shot |
| The product's label or colour changed | Described from memory | Describe it from its clean picture; attach the picture |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |
| Burned-in captions or a name card | Not forbidden | Add "No subtitles or on-screen text" |
| A voice that changes between clips | Shot by shot, the voice is made anew each time | Repeat the voice line word for word in every clip, or move to one take |

One retake per clip. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the caption readable, is it clear of the face, is the person on screen the one whose words are in the caption?
2. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped "up to", a changed number or a changed product name is a real error. Fix it.
3. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second or two of what was asked. The loudness should be near -14 LUFS.
4. **The first three seconds.** Is a face on screen from the first frame? Is the hook being said by half a second in? Is there any greeting? Would you stop scrolling?
5. **The product.** Is its name said about halfway? Is every fact about it in the product page's wording?
6. **The last three seconds.** Does it end on the punchline or the next step, said to the other person? Does anyone tell the viewer to click or tap?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: a frame every second of the take (28 frames), and a transcript of the
final audio against the script (word for word, one difference: "It is a
Tuckbrew" was said as "It's a Tuckbrew").
Length 28.3 s. Loudness -14.1 LUFS.
Not checked: how the two voices sound, and whether they sound different enough
from each other. Please listen once before posting.
Retakes: one (Nina looked into the lens in stage 6).
Still off: the shelf behind Tom has four frames in stage 2 and three in stage 7.
```

Do not write "looks great". Write what is there.
