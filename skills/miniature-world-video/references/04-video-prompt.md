# The video prompt

One prompt makes the whole video as a single take, with its own cuts between shots and the voice, if there is one.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more.

The look, in one sentence:

```
photoreal macro-lens commercial where tiny people, about 2 cm tall, move through
the real, full-size world
```

## The references, in order

Attach the images in this order. The model numbers them in the order given.

1. Each tiny person's picture.
2. The product's clean picture (and a second one if the story shows another side).

## The structure

It follows the Seedance prompting guide for long videos. For another model, keep the same order and content. Write the prompt in English even when the voice is in another language; the spoken words inside the braces stay in that language.

This example uses a made-up product, with a narrator.

```
【Characters】
Jo corresponds to @Image1; the person exactly as shown for this ad, about 2 cm
tall: a woman of about 30 in an orange work overall, a white safety helmet and
black boots.
Sam corresponds to @Image2; the person exactly as shown for this ad, about 2 cm
tall: a man of about 40 in a bright blue work overall and a yellow safety helmet,
a coiled rope over one shoulder.
Narrator: an off-screen voice, never seen. A man in his fifties, low pitch, calm
and grand, unhurried, neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Lemon Drop dish soap corresponds to @Image3. A clear yellow bottle about 25 cm
tall with a white flip cap and a white label with a lemon on it. It is a real,
full-size bottle. Keep its shape, colours, label and text exactly.

【Scenes】
The kitchen sink: a real stainless steel kitchen sink in daylight, a steel frying
pan lying in it with a film of brown grease, a window behind, softly out of focus.

【Event Script】
Stage 1: Tight macro shot at pan level, camera tracking fast. Jo and Sam, each
about 2 cm tall, sprint across the greasy steel pan, boots slipping, dragging a
rope. The pan stretches around them like an ice rink.
The narrator says calmly in English: {Day three on the pan. The grease is winning.}
Stage 2: Wider macro shot from pan level, slow tilt up. Behind them the yellow
dish soap bottle towers like a seven-storey building, its label facing the camera.
They haul on the rope and the white flip cap tips open far above them.
The narrator says: {So the crew calls in the big one.}
Stage 3: Macro shot looking up. One drop of yellow soap, as big as a boulder next
to them, falls and lands on the pan with a heavy splat. Jo and Sam dive aside.
The narrator says: {One drop. That is the whole delivery.}
Stage 4: Low tracking macro shot. Jo and Sam ride a sponge like a raft as water
runs across the pan. White foam spreads, and behind them the grease clears in a
bright clean stripe of steel.
The narrator says: {One drop of Lemon Drop cleans the full pan.}
Stage 5: The camera pulls back slowly and smoothly until the whole real kitchen
sink is in view: the clean pan shining on the rack, the dish soap bottle at its
real size beside it, and Jo and Sam, tiny, waving from the pan's rim.
The narrator says: {Lemon Drop dish soap. The link is in the description.}

【Style】
Photoreal macro-lens commercial where tiny people, about 2 cm tall, move through
the real, full-size world. Natural, realistic acting.

【Audio】
Only the narrator and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add this line at the end, every time. It is this format's own rule, and it wins over anything above that seems to disagree:

```
Macro lens, shallow depth of field, real light. The people are about 2 cm tall,
and the product and everything around them are real, full-size objects.
```

## With a sports commentator

Change the Characters line and the tone words. Everything else stays.

```
Commentator: an off-screen voice, never seen. A man in his forties, bright and
fast, excited, calling the action like a live sports broadcast.
```

## With no voice

- Leave the narrator out of the Characters block.
- End each stage with "Nobody speaks." in place of a spoken line.
- Name the sounds inside each stage: "a heavy splat", "boots squeaking on steel".
- Change the first Audio line to: "Only the natural sounds of the scenes; nobody speaks or sings."

## Why each part is there

- **"About 2 cm tall" in every character line, and "real, full-size" on the product.** Say the scale where each thing is introduced, then again in every stage as a comparison.
- **A size comparison in every stage** ("like a seven-storey building", "as big as a boulder next to them"). Give the model something it can picture, not only a number.
- **Each person tied to an image number.** The pictures are full-size people; the words "about 2 cm tall" make them small.
- **The product described from its picture, with its real height.** Write what is really on it, not what the script calls it.
- **One real place, described once.** The whole video is one sink, seen from very close.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is to be said aloud. Anything outside them is direction.
- **The narrator named as off screen.** Otherwise the model gives the voice to one of the tiny people.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.

## Before you send it

- every line of the approved script is inside braces, word for word
- every stage has a size comparison
- the product is in every stage
- one stage shows the label facing the camera, if the product has a label
- the last stage is the pull-back to the real room
- the format's own line about the macro lens and the 2 cm people is at the end
- the total length is within the model's longest take

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words ("wincing", "straining", "swollen"), and shots that focus on a body or on clothes getting tighter or looser
- anyone who could be read as a child
- existing film, TV, game or toy characters, mascots and celebrities
- brand names, studio names or artists' names used to describe the style
