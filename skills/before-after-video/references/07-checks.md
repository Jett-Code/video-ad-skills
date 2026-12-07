# Checks

You cannot watch the video the way a person does, so check it in pieces and say plainly that this is how it was checked.

## After the people and the product

For each person:

- one person, full body, facing the camera, on a plain light grey background
- the age, hair and clothes match the appearance line
- clearly an adult, and does not look like anyone famous
- no text

For the product: compare the clean picture with the real photo. Shape, every colour, every word on it.

## After the two photos

Put them side by side. This is the check the whole video depends on.

- [ ] the walls, floor, furniture and window are in the same places in both
- [ ] the camera height, angle and framing are the same
- [ ] the light comes from the same side and is as bright
- [ ] the only difference is what the plan says the product changes
- [ ] nothing else got tidier, cleaner, newer or brighter
- [ ] the product matches its clean picture and is a believable size
- [ ] no people and no text in either
- [ ] the problem in the before is plain to see at phone size
- [ ] both look like phone photos of an ordinary home

If the two differ in anything the product does not do, fix the after. Showing a change the product cannot make is a false claim, however it came about.

## After the video is made

Pull one frame per second and find each scene by eye. The model paces the take itself, so the scenes will not fall exactly where the script put them.

```
ffmpeg -v error -i take.mp4 -vf fps=1 take-%02d.jpg
```

For the change scene, pull more: four frames a second across the whole shot. You are looking for a cut.

```
ffmpeg -v error -ss 6 -t 9 -i take.mp4 -vf fps=4 change-%02d.jpg
```

Redo the video if you see any of these:

| What you see | Usual cause | What to change |
|---|---|---|
| The after is a different room (a wall, the floor or the window changed) | The after stage was not tied to the after photo | Say "exactly as in" the after photo; attach both photos; describe the place once and reuse the words |
| The camera angle changes between the before and the after | The camera was described twice in different words | Describe it once in the Scenes block, then "the same fixed camera" |
| A cut inside the change (the frame jumps, the person skips position) | "One continuous shot" was missing, or the action was too long | Say one continuous shot with no cuts; give the scene 8 to 10 seconds; simplify the action |
| The change does not finish, or the scene does not end as the after photo | The end state was not written | Write the end state into the stage: "The shot ends with the place exactly as in" the after photo |
| The after is better in ways the product does not cause | The model improved the room | Go back to the after photo and fix it there; say "exactly as in" the after photo |
| The product's shape, colour or label changed | Described from memory | Describe it from its clean picture; attach the picture |
| The product is too big or too small | Not said | The after photo fixes its size; point the stage at the after photo |
| The person looks different from their picture | Reference not tied to the name | Tie the name to its image number |
| The person mouths the narrator's words | The narrator was not named as off screen, or the stage did not say the person is silent | Name the narrator as an off-screen voice; write "She does not speak" |
| Two voices sound alike | The voice lines are too similar | Give the narrator and the person a different pitch |
| Words on screen (labels, a price, "BEFORE") | Not forbidden | Keep "No subtitles or on-screen text" |
| Music under the clip | The "no music" line was too short | Use the full line that names every kind of music |
| A person in the before shot who should not be there | The stage did not say | Write "Nobody is in the shot" |

One retake. If it still fails, tell the user what is wrong and what you would change, and let them decide. Retakes cost money.

## After the cut

Pull one frame per second of the final file:

```
ffmpeg -v error -i final.mp4 -vf fps=1 check-%02d.jpg
```

1. **Look at every frame.** Is the caption readable? Does it cover the thing that changes? Does it cover a face?
2. **Compare the first frame of the before with the last frame of the after.** Same place, same camera, one difference.
3. **Compare the heard words with the script.** Run speech-to-text on the final file and compare word for word. A dropped or changed word in a product claim is a real error. Fix it.
4. **Check the order of the pitch.** The product's name and benefits are first heard after the change, not before.
5. **Measure the length and the loudness.** `assemble.py` prints both. The length should be within a second of what was asked. The loudness should be near -14 LUFS.
6. **The first 2 seconds.** Is the before on screen from the first frame? Is the first caption up by half a second?
7. **The last scene.** Is the real product on screen in close-up, unchanged, with the benefit and the next step said?

## What to tell the user

Say what you did, what you saw, and what you could not judge:

```
Checked: the two photos side by side (same room and camera, one difference), 26
frames from the take, 36 frames across the change shot (no cut found), 26 frames
from the final file, and a transcript of the final audio against the script (word
for word, no differences).
Length 26.3 s. Loudness -14.2 LUFS.
Not checked: how the voices and the music sound together, and whether the change
reads as one smooth movement at full speed. Please watch and listen once before
posting.
Retakes: one (the first take cut away in the middle of the change).
Still off: in the after, the chair is a little further left than in the before.
Facts: "fits a six-way power strip" is from the product page.
Note: the before and after are generated pictures of a made-up home, not photos
of a real one. Say so if the place you post it asks for that.
```

Do not write "looks great". Write what is there.
