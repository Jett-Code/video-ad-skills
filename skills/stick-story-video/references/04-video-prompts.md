# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The look, in one sentence, used in both routes:

```
2D stick-figure animation in bright 3D sets: flat stick people with big round
solid-color heads and thin black limbs, in sunlit, toy-like 3D rooms and streets
with soft shadows.
```

## Route 1: one take

One prompt makes the whole video, with its own cuts and the narrator's voice. This is how we make them now: the voice is the same from start to finish because it is one recording, and the model paces the cuts to the words.

Attach the references in this order: each stick person's sheet, then the product's clean picture (ads only). The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Ravi corresponds to @Image1; the character exactly as drawn: a flat 2D stick
figure with a big round teal head, two dot eyes, no mouth, a navy security cap.
Meena corresponds to @Image2; the character exactly as drawn: a flat 2D stick
figure with a big round orange head, two dot eyes, no mouth, a yellow scarf.
Narrator: an off-screen voice, never seen. A young adult, medium pitch, dry and
flat, unhurried, neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】                                   (ads only)
The bottle corresponds to @Image3. A matte white bottle with a green cap and a
green leaf mark. Keep its shape, colours, label and text exactly.

【Scenes】
The guard cabin: a small glass-walled cabin at a building gate at night, one
desk, one chair, a warm lamp, a dark street outside.

【Event Script】
Stage 1: Wide shot of the guard cabin, camera still. Ravi sits at the desk
holding a phone, perfectly still, then leans slowly toward it.
The narrator says flatly in English: {It is 1 a.m. Ravi, a night guard, is on
episode 47.}
Stage 2: Close on Ravi and the phone, camera still. He taps the phone, then taps
again, leaning closer each time.
The narrator says: {So he taps next. And next.}
Stage 3: ...

【Style】
2D stick-figure animation in bright 3D sets: flat stick people with big round
solid-color heads and thin black limbs, in sunlit, toy-like 3D rooms and streets
with soft shadows. Natural, simple acting.

【Audio】
Only the narrator and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add these lines at the end, every time:

```
The stick people look exactly as in their images and stay flat and 2D in every
shot. They have no mouths and never speak.
Hold the camera still in about half of the shots, so the flat figures do not
slide on the 3D floor.
```

And for an ad:

```
The product is the real product, in 3D, its shape, colours and label exact, at a
size the stick people can hold.
```

### Why each part is there

- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is to be said aloud. Anything outside them is direction.
- **"One speaker at a time", and here there is only one.** Name the narrator as off screen in the Characters block, or the model gives the voice to a stick person.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **The product described from its picture.** Write what is really on the bottle, not what the script calls it.
- **Write the prompt in English** even when the narration is in another language. The spoken words inside the braces stay in that language.

### Before you send it

- every line of the approved script is inside braces, word for word
- the stages match the beats, in order
- each place is described once, in the Scenes block
- no stage asks for words in the picture
- the total length is within the model's longest take

## Route 2: shot by shot

Use this when the model can only animate one start picture for a few seconds.

### 2a. Record the narrator first

The cut follows the voice, never the other way round. Record the whole narration in one go with a voice model, with word timings if it offers them. Use the narrator description from the cast file as the voice direction.

Measure each line's real length from the recording. Those lengths, not the script's, are how long each clip has to be.

### 2b. Draw a start picture for every beat

One picture per beat, at 9:16, with the character sheets attached as references:

```
Vertical 9:16 frame from a fast animated story short.
Style: flat 2D stick-figure people with thin black line limbs and big perfectly
round heads in solid flat colours with two dot eyes and no mouth, placed inside a
bright, softly lit, toy-like 3D set. Bold, clean, readable shapes.
{who is in it, from their appearance lines} {what they are doing, mid-action}
{the place, in the same words as every other beat set there}
Compose so the characters' heads sit in the upper half of the frame and the band
just below the middle is visually calm.
No text, no letters, no numbers, no logos, no watermark; every phone screen,
card, poster and sign shows only abstract coloured shapes, bars and circles.
```

Draw the first beat's picture first and get it right. Then give it to the image model as an extra reference for the others, so the light and the set match.

Draw the picture mid-action, not before the action. A clip that starts from a neutral pose wastes its first second.

### 2c. Animate each picture

One clip per beat, a little longer than its line (4 or 5 seconds), with the start picture as the first frame:

```
Animate this exact frame as a 2D cartoon. {what moves, in one or two sentences}
The flat 2D characters keep their flat colours and simple shapes, and move with
snappy, simple cartoon motion that starts in the first half second.
The camera is locked off and does not move.     (or: The camera pushes in very slowly and smoothly.)
Sound: {two or three small real sounds of the place}.
No speech, no voices, no singing, no music. No text, letters or logos appear.
```

- **"Animate this exact frame"** stops the model from redrawing the scene in its own style.
- **"starts in the first half second"** stops the frozen first second.
- **Name the sounds.** Left to itself, the model adds music or mumbling.
- **Some video services only accept a start picture as a public web link**, not an attached file. If yours does, upload the pictures somewhere temporary and delete them afterwards.

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names, studio names or artists' names used to describe the style
