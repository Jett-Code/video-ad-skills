# The video prompt

One prompt makes the whole ad, with its own cuts between shots and everyone's voices. This is how LocalAds makes this format: the people, the room and the voices stay the same from start to finish because it is one recording.

The look, in one sentence:

```
Cheap AI-made ad filmed like a handheld vertical phone video: everyday location,
flat daylight, slight shake.
```

Do not try to make it look better than this. The rough look is the format. The product and the result are the only things that have to be right.

## The prompt

Attach the references in this order: each person's picture, then each clean picture of the product. The model numbers them in the order given. The person filming has no picture.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

### A worked example

The product is made up: the Gripzy rubber jar opener. Its page says it "opens stuck lids with one twist". Raj and Kiran are made up too. How absurd: a bit odd.

```
【Characters】
Raj corresponds to @Image1; the character exactly as shown: a man of 45 with a
stocky build, a round face with a thick black moustache, short greying hair,
wearing a blue and white checked short-sleeved shirt and dark trousers in every
shot.
Raj's voice: a man in his mid-forties, low pitch, stubborn and a little out of
breath, Indian English accent.
Kiran: the person filming, a voice from behind the camera, never seen. A woman
in her forties, medium pitch, dry and unimpressed, Indian English accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Gripzy jar opener corresponds to @Image2. A flat, round, bright orange
rubber pad the size of a saucer, a pattern of small raised dots on one side, the
word GRIPZY pressed into the middle in capitals. Keep its shape, colours, label
and text exactly.

【Scenes】
Raj's kitchen: an ordinary home kitchen in flat daylight, a speckled grey
counter, a row of five glass jars with metal lids against the wall, a tea towel,
a steel spoon.

【Event Script】
Stage 1: Handheld phone shot, waist up, already mid-action. Raj grips a glass
jar of pickle through a tea towel and twists the lid with both hands. The towel
slips off. He stares at the jar, frowning.
Kiran says flatly from behind the camera, in English: {He's been at this jar for
ten minutes.}
Stage 2: Handheld phone shot, a little closer. Raj taps all round the lid with
the steel spoon, tries the lid again, and the jar just slides across the
counter.
Raj says stubbornly: {It's nearly there. I can feel it.}
Stage 3: Handheld phone shot. Raj picks up the Gripzy opener and holds it right
up to the camera so it fills most of the frame, dotted side toward the lens,
then slaps it onto the jar's lid.
Kiran says from behind the camera: {Try this one. It says one twist.}
Stage 4: Handheld phone shot, waist up. Raj gives one small twist. At once the
lid comes off with a loud pop and spins on the counter like a coin. His eyebrows
shoot up. He grabs the next jar and pops it open the same way, grinning.
Raj says, amazed: {Oh. That's it? That's all it took?}
Stage 5: Handheld phone shot, chest up. Raj holds an open jar in one hand and
the Gripzy opener in the other, toward the camera. Behind him every jar on the
counter is now open.
Raj says: {Gripzy jar opener. Link's in the description.}

【Style】
Cheap AI-made ad filmed like a handheld vertical phone video: everyday location,
flat daylight, slight shake. Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the scenes: the towel slipping, the
spoon on the lid, the rubber slap, the pop of the lid.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

### Why each part is there

- **The person filming is named as "a voice from behind the camera, never seen".** Whoever speaks is put on screen unless you say otherwise. Without this line the model adds a second person to the room to carry the voice.
- **"Do not swap the characters' appearances, clothing, actions, positions or dialogue."** Add it whenever there is more than one character.
- **"already mid-action" in stage 1.** No one walks in, no one says hello. The first frame is the problem.
- **"right up to the camera so it fills most of the frame", with the side named.** This is the shot where the viewer reads the product, so say which side faces the lens, and make it a side you have a picture of.
- **"At once" in the result stage.** The result has to happen inside the shot, in the same breath as the product being used.
- **The exaggeration is in the action, not in the words.** By the last shot every jar on the counter is open. Nobody says the product does anything the page does not say.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud. Anything outside them is direction. Add nothing. One speaker at a time.
- **Each person's clothes named in the Characters block.** The picture shows the face and build. The words say what they wear, and that they wear it in every shot.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **Write the prompt in English** even when the people speak another language. The words inside the braces stay in their language, with prices and numbers written the way they are said aloud.

### Before you send it

- every line of the approved script is inside braces, word for word
- stage 1 starts in the middle of the problem
- one stage has the product filling most of the frame, then being used
- the result happens "at once", inside a stage
- nobody says anything about the product that is not on its page
- everyone is fully dressed in every stage
- no stage asks for words in the picture
- the total length is within the model's longest take

## If your model's longest take is shorter than the video

LocalAds makes the whole ad in one take, so this is a workaround we have not tested for this format.

- Split the script into two takes of whole shots. Keep the product shot and the result shot in the same take: the result has to follow the product without a join.
- Use the same references, the same Characters, Props and Scenes blocks and the same voice descriptions, word for word, in both takes.
- Give each take only the stages it covers.
- Join the takes with the plan file in the sound file.

What can go wrong: the light and the voices can differ a little between takes. Look for the first in the frames. You cannot hear the second, so ask the user to listen across the join.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- real people's photos used as a reference, including a model in a product photo
- a shirtless or barely dressed person, in a reference picture or in a shot
- shots that dwell on a body, or on clothes clinging, tightening or stretching
- pain words such as "wincing", "straining" or "swollen"
- weapons, fights, danger, police
- anyone who could be read as a child
- a person telling the viewer to click or tap, especially next to a price
