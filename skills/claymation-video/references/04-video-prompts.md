# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The look, in one sentence, used in both routes:

```
claymation commercial, with handmade plasticine characters and miniature sets, visible fingerprints and soft studio light
```

Do not rely on the video model for the stepped motion. Video models animate smoothly. The stop-motion step comes afterwards, in the cut.

## Route 1: one take

One prompt makes the whole ad, with its own cuts and the narrator's voice. This is how LocalAds makes them.

Attach the references in this order: each clay character's sheet, then the clay product model. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Omar corresponds to @Image1; the character exactly as drawn for this ad: a
round-shouldered clay man in his forties with a brown moustache, a mustard
cardigan over a white shirt, and blue trousers.
Scale corresponds to @Image2; the character exactly as drawn for this ad: a
crusty, chalk-white clay blob the size of a lemon, with a flaky surface, two
small grumpy eyes and a wide downturned mouth.
Narrator: an off-screen voice, never seen. A woman in her forties, warm and a
little amused, medium pitch, unhurried, neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Kettle Fizz tube corresponds to @Image3: the product as a clay model. A
short round tube in sky blue with a white screw cap; "Kettle Fizz" in white
letters on the front above a small white kettle mark. Keep its shape, colours,
label and text exactly.

【Scenes】
Inside the kettle: a miniature set of a round steel chamber, pale and chalky at
the bottom, lit softly from above.
The kitchen: a miniature set of a small kitchen counter in soft studio light,
cream tiles behind, a steel kettle and one yellow mug.

【Event Script】
Stage 1: Close, low shot inside the kettle, camera still. Scale sits on the
kettle floor like a king, pats the crust around him and settles in with a smug
wriggle.
The narrator says warmly in English: {Meet Scale. He lives in Omar's kettle.}
Stage 2: Medium shot in the kitchen, camera still. Omar sips from the yellow
mug, frowns at it and peers into the kettle.
The narrator says: {Every cup Omar makes tastes a bit like Scale.}
Stage 3: Close shot on the counter. Omar unscrews the Kettle Fizz tube and
drops one white tablet into the kettle.
The narrator says: {So Omar drops in one Kettle Fizz tablet.}
Stage 4: Close, low shot inside the kettle. The tablet lands, bubbles rise
around Scale, and he shrinks, flake by flake, until he is gone and the steel
shines.
The narrator says: {Ten minutes of fizz, and Scale moves out.}
Stage 5: Hero shot on the counter, slow push in. The Kettle Fizz tube stands
beside the shining kettle. Behind it, Omar sips and smiles.
The narrator says: {Kettle Fizz. The link is in the description.}

【Style】
claymation commercial, with handmade plasticine characters and miniature sets, visible fingerprints and soft studio light. Natural, realistic acting.

【Audio】
Only the narrator and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add this line at the end:

```
The characters never speak. They only act and react while the narrator talks.
Everyone is fully dressed.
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
- **The narrator named as off screen in the Characters block.** Otherwise the model gives the voice to a clay character.
- **The product bound to its clay model, and called a clay model.** If you attach the real photo instead, the model pastes a photo into a clay world.

If the characters speak instead of a narrator: drop the narrator line, give each speaker a voice in the Characters block, write "Omar says, puzzled, in English: {...}" in each stage, change the Style line to end "lips match the words", and remove the closing line that says the characters never speak.

### Before you send it

- every line of the approved script is inside braces, word for word
- the stages match the shots, in order
- each place is described once, in the Scenes block, as a miniature set
- the product is described from its clay model
- everyone is dressed, and no stage is in a shower or a bath
- no brand, film, toy or character name is used to describe the look
- the total length is within the model's longest take

## Route 2: shot by shot

Use this when the model can only animate one start picture for a few seconds. It is the same method in smaller pieces. We have not tested this route for this format.

### 2a. Record the narrator first

The cut follows the voice, never the other way round. Record the whole narration in one go with a voice model, with word timings if it offers them. Use the narrator line from the cast file as the voice direction. Measure each line's real length from the recording: those lengths are how long each clip has to be.

### 2b. Draw a start picture for every shot

One picture per shot, at 9:16, with the clay sheets and the clay product model attached as references:

```
Vertical 9:16 frame from a claymation commercial, with handmade plasticine characters and miniature sets, visible fingerprints and soft studio light.
{who is in it, from their appearance lines} {what they are doing, mid-action}
{the place, as a miniature set, in the same words as every other shot set there}
Everything is sculpted from matte plasticine with soft fingerprints and tool marks.
Keep the band about two thirds of the way down the frame visually calm.
No text, letters, numbers or logos anywhere except the product's own label.
```

Draw the first shot's picture first and get it right. Then give it to the image model as an extra reference for the others, so the light and the clay match.

### 2c. Animate each picture

One clip per shot, a little longer than its line, with the start picture as the first frame:

```
Animate this exact frame as handmade clay stop-motion. {what moves, in one or two sentences}
The clay figures keep their exact shapes, colours and fingerprints.
The camera is locked off and does not move.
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
- people who are not fully dressed, and any shower or bath scene, even in clay
