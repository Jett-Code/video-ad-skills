# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The look, in one sentence, used in both routes:

```
realistic social media video of a person talking straight to the camera, filmed
on a phone in natural light
```

The example below is for a made-up product, Clearboil, a kettle descaler. Its made-up product page says: "citric acid descaler", "one sachet per clean", "ready in 15 minutes", "rinse once after use", "box of 6 sachets". Leah is invented. The angle is mistakes people make.

## Route 1: one take

One prompt makes the whole video, with its own changes of framing and the presenter's voice. This is how LocalAds makes it now. The voice is the same from start to finish because it is one recording.

Attach the references in this order: the presenter, then the product's clean picture. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Leah corresponds to @Image1; use only the face, hair and build, not the clothes
in the image. A woman of about 34, heart-shaped face, wavy brown hair to the
collarbone, light skin with freckles, wearing a plain oatmeal jumper with the
sleeves pushed up. Voice: mid thirties, medium pitch, friendly and
matter-of-fact, neutral accent.

【Props】
The Clearboil box corresponds to @Image2. A small white card box, about the size
of a deck of cards, with a blue wave across the front and the word CLEARBOIL in
dark blue capitals. Keep its shape, colours, label and text exactly.

【Scenes】
Leah's kitchen: white tiles, a wooden worktop, a window on the left with
daylight coming in, a steel kettle and a small plant on the worktop behind her.
She films herself on a phone at eye level.

【Event Script】
Stage 1: Medium close shot, chest up. Leah holds an open steel kettle tilted
toward the camera, showing a pale crust inside, and looks into the lens.
Leah says plainly in English: {If your kettle's getting louder, you're
descaling it wrong.}
Stage 2: Cut to a medium shot, waist up, same spot. She has put the kettle down
and holds up one finger.
Leah says: {Mistake one. Scrubbing it. You just scratch the inside.}
Stage 3: Same medium shot. She holds up two fingers.
Leah says: {Two. Waiting till there are flakes in your tea.}
Stage 4: Cut to a close shot, shoulders up. She holds up three fingers, then
drops her hand and raises her eyebrows.
Leah says: {Three, the big one. Vinegar. It works, but your next cup tastes of
it.}
Stage 5: Cut to the medium close shot. She lifts the Clearboil box beside her
face, its front toward the lens, and taps it once.
Leah says: {So I use Clearboil. It's a citric acid descaler. One sachet per
clean.}
Stage 6: Same shot. She tears one sachet open over the kettle.
Leah says: {Ready in fifteen minutes. Then rinse once.}
Stage 7: Same shot. She holds the box at chest height and gives a small nod.
Leah says: {It's a box of six. The link's in the description.}

【Style】
Realistic social media video of a person talking straight to the camera, filmed
on a phone in natural light. Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the kitchen.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add these lines at the end, every time:

```
Leah is on screen and talking to the camera in every shot, in the same room,
outfit and light. Only how close the camera is and what she holds change.
There are no shots of the product alone: it is only ever in her hands.
It looks filmed on a phone: no studio lighting and no camera moves.
```

### Why each part is there

- **"Use only the face, hair and build, not the clothes."** A portrait from a library comes in its own clothes and its own background. The outfit and the room come from your words.
- **The room described once, in Scenes.** One description, one room. If each stage describes the kitchen, each stage gets a slightly different kitchen.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is to be said aloud. Anything outside them is direction.
- **"No shots of the product alone."** When a model cut away to a product shot, the voice came from the wrong place. It also stops looking like a person's own video.
- **The product described from its picture**, with its size against something familiar.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **Write the prompt in English** even when the presenter speaks another language. The spoken words inside the braces stay in that language.

### Before you send it

- every line of the approved script is inside braces, word for word
- the stages match the shots, in order
- every stage has the presenter on screen
- the room is described once, in the Scenes block
- nothing in the Characters block gives the presenter a title, a uniform or a workplace
- prices, numbers and symbols inside the braces are written the way they are said aloud
- the total length is within the model's longest take

## Route 2: shot by shot

Use this when the model makes only a few seconds at a time. LocalAds made videos this way before it moved to one take. One clip per shot, each with the presenter's picture and the product's picture as references.

```
A {seconds}-second shot from a realistic social media video of a person talking
straight to the camera, filmed on a phone in natural light.
Image 1 is Leah. Image 2 is the product, Clearboil. Keep its shape, colors and
label exactly.

{the shot: framing, what she holds, what she does, and the room in the same
words as every other shot}

Dialogue in English:
[0-6s] Leah (mid thirties, medium pitch, friendly and matter-of-fact, neutral
accent): "So I use Clearboil. It's a citric acid descaler. One sachet per clean."

Additional Instructions:
- Don't speak anything else apart from the Dialogues instructed above
- No music. No subtitles or text.
- Use the images as references, not as the first frame.
- This is one of multiple scenes being generated, don't try to put a video closure shot at the end
- One continuous shot with no cuts.
```

Why each line is there:

- **The voice description in front of every line**, word for word the same in every clip. It is the only thing holding the voice steady between clips.
- **"Don't speak anything else."** Without it, clips ended with the voice adding words of its own.
- **"Use the images as references, not as the first frame."** Otherwise every clip opens on the portrait's exact pose.
- **"Don't try to put a video closure shot at the end."** Video models learn from whole videos, so each clip tends to end on its own goodbye.
- **"One continuous shot with no cuts."** A model added cuts to product hero shots inside a clip, and then the voice came from the wrong place. The cutting is yours.
- **The room in the same words every time**, and the portrait taken in that room, so the kitchen holds from clip to clip.

On Seedance, the same clip prompt took a slightly different form:

- the length goes in the request, not in the prompt: "A shot from a realistic social media video...",
- each image is tied to one subject by its number: "Leah maps to @Image1; use only their face, hair and clothing, not the image's background.",
- then "Each character keeps the face, hair and clothing of their image in every frame, with no duplicates.",
- each line is written with whole seconds, the language and braces: `[0-6s] Leah (voice), in English: {So I use Clearboil.}`,
- the sound line, "Sound: only the dialogue and the natural sounds of the scene." followed by the full "no music" line, goes at the start and again at the end.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- a realistic face as a reference image, unless the service has approved that portrait
- real people's photos, and anyone famous
- a presenter telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names or presenters' names used to describe the style
