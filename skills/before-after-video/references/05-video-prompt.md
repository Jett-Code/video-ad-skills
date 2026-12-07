# The video prompt

LocalAds makes a Before / After as one take: a single prompt makes the whole video, up to 30 seconds, with its own cuts and all the voices in it. The model is given the two photos, so it knows what the place looks like at the start and at the end.

The look, in one sentence, used in the Style block:

```
realistic social media ad filmed on a phone in a real home, in natural light
```

## One take

Attach the references in this order. The model numbers them in the order given.

1. Each person's picture.
2. The product's clean picture.
3. The before photo.
4. The after photo.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

The example is a made-up product, the Cable Den: a box that holds a power strip and its cables.

```
【Characters】
Anika corresponds to @Image1; the character as drawn for this ad: a woman of
about 30 with shoulder-length black hair and a round, friendly face, wearing a
mustard yellow jumper and blue jeans. Her voice: an adult woman, medium pitch,
relaxed and a little amused, neutral accent.
Narrator: an off-screen voice, never seen. An adult woman, low to medium pitch,
calm and plain, neutral accent.

【Props】
The Cable Den corresponds to @Image2. A matte white rectangular box with rounded
corners, a flat white lid and an oval slot at each end, with "CABLE DEN" in small
grey letters on the front. Keep its shape, colours, label and text exactly.

【References】
@Image3 is the place before the product, from the camera the before shots use:
its space, light and problem.
@Image4 is the same place after the product, from the same camera.

【Scenes】
The desk corner: the corner of a small home office in a flat. A light wooden desk
against a white wall, a grey desk chair to its right, a pale wooden floor, soft
daylight from a window on the left. The fixed camera stands two metres back at
chest height, facing the desk square on.

【Event Script】
Stage 1: The desk corner from the fixed camera, exactly as in @Image3. Under the
desk a white power strip lies in a tangle of black and white cables. Nobody is in
the shot. The camera is still.
The narrator says plainly in English: {If the floor under your desk looks like
this, watch this.}
Stage 2: The desk corner from the same fixed camera, in one continuous shot with
no cuts, going from the place as in @Image3 to the place as in @Image4. Anika
walks in from the right, kneels by the desk, sets the Cable Den on the floor
under it, lays the power strip inside, feeds two cables out through the slot at
its left end and closes the lid. She does not speak. The shot ends with the place
exactly as in @Image4.
The narrator says: {One box. The power strip goes in, the cables come out the
ends, the lid goes on.}
Stage 3: The desk corner from the same fixed camera, exactly as in @Image4. Anika
sits down on the desk chair, stretches her legs out under the desk and glances
down at the clear floor with a small smile.
Anika says, a little amused: {I can finally vacuum under here.}
Stage 4: Cut to a close-up of the Cable Den on the floor under the desk, lid on,
two cables leaving through its left slot. The camera is still.
The narrator says: {The Cable Den fits a six-way power strip. The link is in the
description.}

【Style】
Realistic social media ad filmed on a phone in a real home, in natural light.
Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

With two people in the video, add this line at the end of the Characters block:

```
Do not swap the characters' appearances, clothing, actions, positions or dialogue.
```

### Why each part is there

- **Each photo with a sentence saying what it is.** "The place before the product, from the camera the before shots use" tells the model three things at once: this is the place, this is the state, this is the camera.
- **"exactly as in @Image3" and "exactly as in @Image4" in the stages.** Each stage is tied to the photo it opens on. That is what the Before, Change and After marks from the scenes file turn into.
- **The camera described once, in the Scenes block, and called "the same fixed camera" every time after.** One camera for the before, the change and the after is the format.
- **The change stage says where it starts, where it ends, and "one continuous shot with no cuts".** A cut inside the change breaks the proof: the viewer can no longer see that it is the same place.
- **"She does not speak" in the change.** The narrator is talking. One speaker at a time.
- **Whoever speaks on screen is named as speaking**, with how they say it. The narrator is named as off screen in the Characters block, so the model does not give that voice to the person.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud. Anything outside them is direction.
- **"lips match the words".** A person speaks on camera in this format.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** The scenes carry no text, and a model left to itself may burn in its own subtitles, misspelled.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **Write the prompt in English** even when the speech is in another language. The spoken words inside the braces stay in that language.
- **Prices, numbers and symbols inside the braces are written the way they are said aloud.**

### Before you send it

- every line of the approved script is inside braces, word for word, in order
- the stages match the scenes, in order
- the place and the camera are described once, in the Scenes block
- the before stage points to the before photo, the after stage to the after photo, and the change stage to both
- the change stage says one continuous shot with no cuts
- the product is named in speech only after the change
- no stage asks for words in the picture
- the references are attached in the order the prompt numbers them
- the total length is within the model's longest take

## If your model cannot do one take

LocalAds does not make this format scene by scene, so what follows is untested. The two photos make it possible.

1. **The before scene:** animate the before photo as the first frame. Almost nothing moves.
2. **The change scene:** use a model that takes a first frame and a last frame. Give it the before photo as the first and the after photo as the last, and describe the person putting the product in place. The person's picture and the product's picture go in as references if the model accepts them.
3. **The after scene:** animate the after photo as the first frame, with the person walking in and sitting down.
4. **The product close-up:** draw one close-up picture of the product in the place, with the after photo and the product's clean picture as references, and animate it.
5. **The voices:** record the narrator separately, in one go. The person's spoken line needs a video model that makes speech with matching lips; if yours cannot, give that line to the narrator and let the person only react.
6. **Cut the clips together** with `scripts/assemble.py`.

Every clip's prompt ends with: "The camera is locked off and does not move. No music. No text, letters or logos appear."

## What video models tend to refuse

Rewrite the scene instead of retrying the same prompt:

- real people's photos used as a reference, including a model in a product photo
- a character telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names, studio names or artists' names used to describe the style
