# The video prompt

One prompt makes the whole video, with its own cuts between talking shots and cutaways and the creator's voice all the way through. This is how LocalAds makes this format: the voice and the face stay the same from start to finish because it is one recording, and the model paces the cuts to the words.

The look, in one sentence:

```
Photoreal phone video that a creator filmed of themselves for social media,
handheld, in natural light.
```

## The prompt

Attach the references in this order: the creator's picture, then each clean picture of the product. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

### A worked example

The product is made up: the Brightwick clip-on reading light. Its page says it "clips onto any book", has three brightness levels, and gives a "warm light that's easy on the eyes". Dev is made up too.

```
【Characters】
Dev corresponds to @Image1; the character exactly as shown: a man of 27 with
light brown skin, short curly black hair, a narrow face with a trimmed beard and
round wire glasses, wearing a plain grey crew-neck T-shirt in every shot.
Dev's voice: a man in his late twenties, medium-low pitch, quick and dry, half
laughing at himself, neutral Indian English accent.

【Props】
The Brightwick clip-on light corresponds to @Image2 (by itself) and @Image3
(clipped onto a book). A matte white clip the width of two fingers, a short bendy
white neck, a flat oval lamp head, one round grey button on the clip, the word
brightwick in small grey lower-case letters along the neck. Keep its shape,
colours, label and text exactly.

【Scenes】
Dev's bed at night: a double bed with a plain dark blue duvet against a white
wall, one bedside lamp switched off, the room dim, a paperback book on the
duvet.

【Event Script】
Stage 1: Selfie talking shot at arm's length, chest up, handheld. Dev sits
against the headboard holding the Brightwick light up beside his face, eyebrows
raised.
Dev says quickly in English: {Okay I did not expect a tiny light to fix this.}
Stage 2: The same selfie talking shot. Dev lowers the light, tips his head
toward the dark side of the bed and pulls a face.
Dev says: {So I read at night and my partner's asleep, and the big lamp was,
yeah, not great.}
Stage 3: Cutaway, close-up from above of two hands and the open paperback on the
duvet. One hand clips the light onto the top of the book's back cover and
presses the button. A warm light falls on the page. No face in shot.
Dev says off-screen: {This is the Brightwick clip-on one, it just clips onto the
book.}
Stage 4: Cutaway, close-up of the lit page and the lamp head. A finger presses
the button twice and the light steps brighter each time. No face in shot.
Dev says off-screen: {They say it's a warm light that's easy on the eyes.}
Stage 5: Selfie talking shot at arm's length, chest up. Dev holds the light up
beside his cheek, glances at it, looks back at the lens with a half smile and
shrugs.
Dev says: {Honestly, way better than I expected. Link's in the description if
you read in bed too.}

【Style】
Photoreal phone video that a creator filmed of themselves for social media,
handheld, in natural light. Natural, realistic acting; lips match the words.

【Audio】
Only Dev's voice and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

### Why each part is there

- **"Dev says off-screen" in every cutaway, and "No face in shot".** Whoever speaks is on screen unless you say otherwise. Name the speaker as off-screen in a cutaway, or the model puts a face in the shot to carry the voice.
- **"lips match the words"** in Style. The creator speaks on camera, so say it.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud. Anything outside them is direction. Add nothing.
- **One speaker at a time.** Here there is only one, so the voice description appears once and never changes.
- **The outfit named in the Characters block.** The picture shows the face and build. The words say what they wear in this video.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **The place described once, in Scenes.** Every stage is in it.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **Write the prompt in English** even when the creator speaks another language. The words inside the braces stay in their language, with prices and numbers written the way they are said aloud.

### Before you send it

- every line of the approved script is inside braces, word for word
- stage 1 has the face and the product in it from the start
- every cutaway says "off-screen" and "No face in shot"
- the stages match the shots, in order
- no stage asks for words in the picture
- the total length is within the model's longest take

## If your model's longest take is shorter than the video

LocalAds makes the whole video in one take, so this is a workaround we have not tested for this format.

- Split the script into two or three takes of whole shots. Split where the picture cuts anyway: between a talking shot and a cutaway.
- Use the same references, the same Characters, Props and Scenes blocks, and the same voice description, word for word, in every take.
- Give each take only the stages it covers.
- Join the takes with the plan file in the sound file.

What can go wrong: the voice can differ a little from take to take, and so can the light in the room. Look for the second in the frames. You cannot hear the first, so ask the user to listen across the joins.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- real people's photos used as a reference, including a model in a product photo
- a person telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body or on clothes getting tighter or looser
- anyone who could be read as a child
- a person described as looking like a named celebrity
