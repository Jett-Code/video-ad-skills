# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

In this format the look is not one fixed sentence. It is the chosen style's two phrases, the look and the world, from the style file. They go into one rule that every prompt carries:

```
The look is {look}. Everything on screen is {world}, except the product, which
stays a real product in the styled world, its shape, colors and label exact.
```

## Route 1: one take

One prompt makes the whole ad, with its own cuts and the narrator's voice. This is how LocalAds makes them.

Attach the references in this order: each character's sheet, then the product's clean picture or pictures. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Lena corresponds to @Image1; the character exactly as drawn for this ad: a paper
woman cut from peach card, with a bob of dark brown paper hair, a folded yellow
paper sundress and round paper sunglasses.
The Sun corresponds to @Image2; the character exactly as drawn for this ad: a
big round sun cut from orange and yellow paper, with long folded paper rays and
a wide, pleased face.
Narrator: an off-screen voice, never seen. A woman in her thirties, bright and
friendly, medium pitch, unhurried, neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Shade Stick corresponds to @Image3. A short white twist-up stick with an
orange cap; "Shade Stick" in orange capital letters down the side, and "SPF 50"
in a small orange circle under it. Keep its shape, colours, label and text exactly.

【Scenes】
The paper beach: a diorama of layered cut paper, pale yellow paper sand in
front, three strips of blue paper sea behind it, a flat light blue paper sky,
and one striped paper towel on the sand.

【Event Script】
Stage 1: Wide shot of the paper beach, camera still. The Sun hangs huge above
Lena, who stands on the sand as the edges of her paper arms and dress curl
slowly upward.
The narrator says brightly in English: {By noon, Lena starts to curl at the edges.}
Stage 2: Medium shot. Lena holds up a tiny paper umbrella. It curls up too. The
Sun leans closer, pleased.
The narrator says: {A hat, an umbrella. The sun finds her anyway.}
Stage 3: Close shot on Lena's arm, camera still. She picks the Shade Stick up
from the striped towel, its label facing the camera, and swipes it down her
arm. Where it passes, the curled paper edge lies flat.
The narrator says: {Then she tries Shade Stick. One swipe, SPF fifty.}
Stage 4: Wide shot. Lena, flat and crisp, strolls along the paper sand. The Sun
pouts and slides back behind a white paper cloud.
The narrator says: {Flat, crisp, and back on the beach.}
Stage 5: Close hero shot of the Shade Stick standing on the paper sand, label
facing the camera, slow push in, the paper sea behind it.
The narrator says: {Shade Stick, pocket sized. The link is in the description.}

【Style】
stylized animated commercial. Natural, realistic acting.

【Audio】
Only the narrator and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add the style rule at the end, filled in, and say that it wins over anything above it:

```
This format's own rule (it wins over the structure above):
The look is stop-motion animation made of layered cut paper and card, like a
handmade diorama. Everything on screen is made of cut and folded colored paper,
with visible paper grain, crisp edges and soft shadows between layers, except
the product, which stays a real product in the styled world, its shape, colors
and label exact.
The characters never speak. Each stage is one continuous shot with no cuts.
```

### Why each part is there

- **Each name tied to its image number.** The model numbers the reference images in the order you attach them. Tying "Name corresponds to @ImageN" stops looks from being swapped between characters.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Each place described once, in the Scenes block.** Changed words give a changed room.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise the model burns in its own, misspelled.
- **Write the prompt in English** even when the words are spoken in another language. The spoken words stay in that language.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud. Anything outside them is direction.
- **The narrator named as off screen in the Characters block.** Otherwise the model gives the voice to a character.
- **The style rule stated last, as a rule that wins.** The Style line is deliberately plain, and the rule carries the material. Stated last and stated as winning, it also covers the product: without the "except the product" half, the model is free to make a paper sunscreen with a paper label nobody can read.
- **The material named again in the Scenes block.** A place described without its material comes back as a normal cartoon beach.

### Before you send it

- every line of the approved script is inside braces, word for word
- the stages match the beats, in order
- each place is described once, in the Scenes block, in the material's words
- the style rule is at the end, with the look and the world word for word
- the product is described from its picture, and is not made of the material
- no toy, film or show is named anywhere
- the total length is within the model's longest take

## Route 2: shot by shot

Use this when the model can only animate one start picture for a few seconds. It is the same method in smaller pieces. We have not tested this route for this format.

### 2a. Record the narrator first

The cut follows the voice, never the other way round. Record the whole narration in one go with a voice model, with word timings if it offers them. Use the narrator line from the cast file as the voice direction. Measure each line's real length from the recording: those lengths are how long each clip has to be.

### 2b. Draw a start picture for every beat

One picture per beat, at 9:16, with the character sheets and the product picture attached as references:

```
Vertical 9:16 frame from a {look}.
{who is in it, from their appearance lines} {what they are doing, mid-action}
{the place, in the material's words, the same as every other beat set there}
Everything is {world}, except the product, which stays the real product, its
shape, colors and label exact.
Keep the band about two thirds of the way down the frame visually calm.
No text, letters, numbers or logos anywhere except the product's own label.
```

Draw the first beat's picture first and get it right. Then give it to the image model as an extra reference for the others, so the light and the material match.

### 2c. Animate each picture

One clip per beat, a little longer than its line, with the start picture as the first frame:

```
Animate this exact frame as a {look}. {what moves, in one or two sentences}
Everything keeps its material: {world}. The product stays real and unchanged.
One continuous shot with no cuts. The camera is locked off and does not move.
Sound: {two or three small real sounds of the place}.
No speech, no voices, no singing, no music. No text, letters or logos appear.
```

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names, studio names, toy names or artists' names used to describe the look

In this format the last one is the usual cause. A toy's name is the fastest way to a refusal.
