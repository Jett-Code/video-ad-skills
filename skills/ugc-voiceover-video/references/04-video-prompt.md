# The video prompt

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The look, in one sentence, used in both routes:

```
Photoreal phone video of a real person's everyday life for social media,
handheld, in natural light.
```

## Route 1: one take

One prompt makes the whole video, with its own cuts between shots and her voice over them. This is how LocalAds makes this format: the voice is the same from start to finish because it is one recording, and the model paces the cuts to the words.

Attach the references in this order: her picture, then each clean picture of the product. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

### A worked example

The product is made up: the Dabbaloo three-tier steel lunch box. Its page says "leak-proof lids" and "keeps food warm for up to four hours". Asha is made up too.

```
【Characters】
Asha corresponds to @Image1; the character exactly as shown: a woman of 31 with
warm brown skin, shoulder-length black hair tied back loosely, a round face with
a small nose stud, wearing a plain mustard cotton kurta in every shot.
Asha's voice: a woman in her early thirties, medium pitch, warm and relaxed, a
little amused, light Indian English accent.

【Props】
The Dabbaloo lunch box corresponds to @Image2 (closed) and @Image3 (tiers apart).
Three round brushed-steel tiers stacked, held by two steel side clips, a flat
steel lid with a small black handle, the word DABBALOO stamped on the lid in
capitals. Keep its shape, colours, label and text exactly.

【Scenes】
Asha's kitchen: a small, lived-in home kitchen in daylight, a pale stone counter
under a window, a steel kettle and a jar of spoons by the wall, a canvas tote
bag on the counter.

【Event Script】
Stage 1: Handheld phone shot, chest up. Asha at the counter lifts the tote bag
toward the lens and looks inside it, nose wrinkled, mouth closed.
Asha says in voiceover, off-screen, in English: {So my bag smelled like dal for
a whole week.}
Stage 2: Close-up, handheld, from above: an old scratched plastic food box on
the counter with its lid half off and a yellow ring under it. No one in shot.
Asha says in voiceover: {My old lunch box just gave up, like, mid-commute.}
Stage 3: Handheld phone shot, waist up. Asha holds the Dabbaloo lunch box in
both hands near the lens so the lid can be read, turning it slightly, a small
closed-mouth smile.
Asha says in voiceover: {So I got this, the Dabbaloo three-tier steel one.}
Stage 4: Close-up of her hands and the lunch box, from above. She snaps both
clips shut and tips the lunch box on its side over the counter. Nothing drips.
Asha says in voiceover: {They say leak-proof lids, so obviously I tipped it
over.}
Stage 5: Handheld phone shot, chest up. Asha spoons hot rice into the top tier,
a little steam rising, then presses the lid on, lips pressed together.
Asha says in voiceover: {Keeps food warm for up to four hours, they say.}
Stage 6: Handheld phone shot, waist up. Asha slides the closed lunch box into
the tote bag, pats the bag twice and smiles with her mouth closed.
Asha says in voiceover: {Anyway, bag's safe now. Link's in the description.}

【Style】
Photoreal phone video of a real person's everyday life for social media,
handheld, in natural light. Natural, realistic acting.

【Audio】
Only Asha's voiceover and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add this line at the end, every time:

```
Every line is a voiceover laid over the footage, spoken by Asha off-screen:
no one on screen speaks or moves their lips to it.
```

### Why each part is there

- **The voiceover line at the end.** She is on screen and she is the speaker, so a video model will sync her lips to the words unless told not to. This line wins over everything else in the prompt. It is also why the Style line does not say "lips match the words".
- **Her mouth is given something to do in each stage** (closed, smiling, lips pressed). It backs up the voiceover line.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud. Anything outside them is direction. Add nothing.
- **Her outfit named in the Characters block.** The picture shows her face and build. The words say what she wears in this video.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **The place described once, in Scenes.** Every stage is in it.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **Write the prompt in English** even when she speaks another language. The words inside the braces stay in her language, with prices and numbers written the way they are said aloud.

### Before you send it

- every line of the approved script is inside braces, word for word
- every line is marked as voiceover
- the stages match the shots, in order
- no stage has her talking, mouthing or looking into the lens to speak
- no stage asks for words in the picture
- the total length is within the model's longest take

## Route 2: voice and pictures apart

Use this when the model only makes short clips, or cannot make a voice. LocalAds does not make this format this way, so treat the first result as a test.

### 2a. Record her voiceover first

Record the whole voiceover in one go with a voice model, using her voice line from the cast file as the direction. One recording keeps the voice the same from start to finish.

Measure each line's real length from the recording. Those lengths, not the script's, are how long each clip has to be.

### 2b. Make each shot as a silent clip

One clip per shot, with her picture and the product's pictures as references. If the model needs a start picture, draw one per shot first, with the same references.

```
A {seconds}-second shot from a photoreal phone video of a real person's everyday
life for social media, handheld, in natural light.
{who is in it, from the appearance line} {what she does, already under way}
{the place, in the same words as every other shot}
She does not speak: her mouth stays closed or smiling.
Sound: {two or three small real sounds of the place}.
No speech, no voices, no singing, no music. No subtitles or on-screen text.
```

- **"already under way"** stops a frozen first second.
- **"She does not speak"** matters more here than anywhere: a model left alone makes a person in a phone video talk.
- **Name the sounds.** Left to itself, the model adds music or mumbling.

Then cut the clips to the voice with the plan file in the sound file.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- real people's photos used as a reference, including a model in a product photo
- a person telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body or on clothes getting tighter or looser
- anyone who could be read as a child
- a person described as looking like a named celebrity
