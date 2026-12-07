# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The look, in one phrase, used in both routes:

```
real video podcast recording
```

The example below is for a made-up product, the Tuckbrew, a folding coffee cone. Its made-up product page says: "folds flat", "brews one cup in three minutes", "no paper filters", "needs only ground coffee and hot water". Nina and Tom are invented.

## Route 1: one take

One prompt makes the whole clip, with its own cuts and both voices. This is how LocalAds makes it now. The voices stay the same from start to finish because it is one recording, and the model paces the cuts to the words.

Attach the references in this order: the first person, the second person, then the product's clean picture if it is a physical product. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Nina corresponds to @Image1; use only the face, hair and build, not the clothes
in the image. A woman of about 31, round face, dark curly hair tied back, light
brown skin, wearing a plain green cardigan over a white tee. She sits on the
left and looks to the right, toward Tom. Voice: early thirties, medium pitch,
warm and quick, neutral accent.
Tom corresponds to @Image2; use only the face, hair and build, not the clothes
in the image. A man of about 35, long face, short sandy hair, stubble, fair
skin, wearing a plain brown jacket over a grey tee. He sits on the right and
looks to the left, toward Nina. Voice: mid thirties, low pitch, dry and
relaxed, neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Tuckbrew corresponds to @Image3. A matte black folding coffee cone with an
orange silicone ring, about the size of a fist. It has no label. Keep its shape
and colours exactly and add no text to it. It stands on the desk in front of Tom.

【Scenes】
The podcast room: a dark studio with a shelf of picture frames behind, a
boom-arm microphone in front of each person, a laptop at the desk, warm low
light. Two fixed close-up cameras, one on each person.

【Event Script】
Stage 1: Close-up of Nina, chest up, camera fixed. She leans toward her
microphone with her eyebrows up, looking at Tom, who is off camera.
Nina says in disbelief in English: {Wait. You knew the barista's dog's name?}
Stage 2: Cut to a close-up of Tom, chest up, camera fixed. He nods slowly,
looking at Nina off camera, and holds up two fingers.
Tom says flatly: {And its birthday. I was in there twice a day.}
Stage 3: Cut to Nina's close-up. She says nothing. Mouth closed, a slow blink,
a small shake of the head.
Stage 4: Still on Nina. She tilts her head.
Nina says: {So what changed?}
Stage 5: Cut to Tom's close-up. He taps the Tuckbrew on the desk with one finger.
Tom says: {This. It's a Tuckbrew. Folds flat, lives in my bag.}
Stage 6: Cut to Nina's close-up. She squints at the desk, doubtful.
Nina says: {And that makes actual coffee?}
Stage 7: Cut to Tom's close-up. He counts on his fingers, relaxed.
Tom says: {One cup in three minutes. No paper filters. Just ground coffee and
hot water.}
Stage 8: Cut to Nina's close-up. She leans back with a half smile.
Nina says: {And the dog?}
Stage 9: Cut to Tom's close-up. He shrugs, looking at Nina.
Tom says: {Misses me. The link's in the description.}

【Style】
Real video podcast recording. Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the room.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add these lines at the end, every time:

```
Every shot is a close-up of one person only; the other person never appears in
it. They look at the other person, who is off camera, and never into the lens.
The cameras are fixed and do not move.
It starts mid-conversation, with no greeting and no show intro, and it cuts fast
between the speaker and short reaction shots.
```

### Why each part is there

- **"Use only the face, hair and build, not the clothes."** A portrait from a library comes in its own clothes. Without this line the person wears them, and two characters cast from one library look like a catalogue.
- **Seat and eyeline in the Characters block.** Said once here, the model keeps left looking right and right looking left in every cut. If the two people look the same way, it stops reading as a conversation.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is to be said aloud. Anything outside them is direction.
- **One speaker per stage, and that speaker is the one on screen.** When a line belongs to someone who is not in the shot, the model gives the voice to whoever is.
- **A stage with no words says so.** "She says nothing. Mouth closed." Otherwise the model invents a line for the reaction shot.
- **The product described from its picture.** Write what is really on it, not what the script calls it. If it has no label, say so, or the model invents one.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **Write the prompt in English** even when the two people speak another language. The spoken words inside the braces stay in that language.

### Before you send it

- every line of the approved script is inside braces, word for word
- the stages match the close-ups, in order
- each stage has one person on screen
- the room is described once, in the Scenes block
- prices, numbers and symbols inside the braces are written the way they are said aloud
- the total length is within the model's longest take

## Route 2: shot by shot

Use this when the model animates one start picture for a few seconds and speaks the lines you give it. LocalAds made this format this way before it moved to one take. The room is a real photo, so it never looks drawn. The cost is more clips, and voices that can drift from clip to clip.

### 2a. Build the two camera stills

One still per seat, made from a real podcast photo with your person swapped in. The prompt and the rules are in the people and room file. Every close-up of a person starts from that person's still.

### 2b. Animate each close-up

One clip per close-up, with the person's still as the first frame. Refer to the person by their label, never by name:

```
A {seconds}-second clip from a real video podcast recording, filmed by a fixed camera.
Use the image as the starting frame. Keep its room, light, colour, grain and
framing: it is real camera footage, not a render. The camera doesn't move.

{how they say it or react, with the name replaced by the label} They talk to the
other person, who is off-camera, and never look into the lens.
Only this one person is ever in the shot; the other person never appears.

Dialogue in {language}:
[0-5s] the man in the brown jacket (on the right) (mid thirties, low pitch, dry
and relaxed, neutral accent): "And its birthday. I was in there twice a day."

Additional Instructions:
- Don't speak anything else apart from the Dialogues instructed above
- No music. No subtitles or text.
- One continuous shot, no cuts.
- This is one of multiple scenes being generated, don't try to put a video closure shot at the end
```

For a reaction shot, replace the dialogue block with:

```
No dialogue. They listen and react with small, natural movements, mouth closed.
```

Why each line is there:

- **"It is real camera footage, not a render."** Without it the model repaints the still in its own smoother style and the real room is lost.
- **The label, the seat and the voice in front of every line.** The model knows the person by how they look. The voice description, repeated word for word in every clip, is the only thing holding the voice steady between clips.
- **"Only this one person is ever in the shot."** A model once walked the second person into a close-up.
- **"Don't speak anything else."** Without it, clips ended with the voice adding words of its own.
- **"One continuous shot, no cuts."** The cutting is yours. A clip that cuts by itself moves the voice to the wrong mouth.
- **"Don't try to put a video closure shot at the end."** Video models learn from whole videos, so each clip tends to end on its own goodbye.
- **A close-up keeps only its own person's lines.** If a shot's script has a word from the other person, move that word to their close-up.

How you mark the picture as the first frame depends on the model. On Gemini Omni the prompt began with the line `[# Sources <FIRST_FRAME>@Image1]`.

### 2c. Cut each clip to its speech

A model fills spare seconds with a person sitting in silence. In the plan file, start each speaking clip just before its first word and end it just after its last. The sound and cut file says how.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- a realistic face as a reference image, unless the service has approved that portrait
- real people's photos, and anyone famous
- a person telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- show names, brand names or presenters' names used to describe the style
