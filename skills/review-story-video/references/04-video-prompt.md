# The video prompt

One prompt makes the whole video as a single take, with its own cuts between shots and the narrator's voice. The voice is the same from start to finish because it is one recording, and the model paces the cuts to the words.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more.

The look, in one sentence:

```
flat hand-inked 2D cartoon: bold black ink outlines, flat colors in a limited
warm palette and light paper grain
```

## The references, in order

Attach the images in this order. The model numbers them in the order given.

1. Each character's picture.
2. The product's clean picture (and a second one if the story shows another side).

## The structure

It follows the Seedance prompting guide for long videos. For another model, keep the same order and content. Write the prompt in English even when the narration is in another language; the spoken words inside the braces stay in that language.

This example uses a made-up product and a made-up review, to show the shape. A real video needs a real review.

```
【Characters】
Anika corresponds to @Image1; the character exactly as drawn for this ad: a woman
in her early thirties, medium build, black hair in a low ponytail, a mustard
jumper and dark blue jeans.
Narrator: an off-screen voice, never seen. An adult in their thirties, medium
pitch, warm and clear, unhurried, neutral accent.

【Props】
The Loop travel mug corresponds to @Image2. A teal steel travel mug with a black
screw lid and a small white ring mark on its side. Keep its shape, colours, label
and text exactly.

【Scenes】
The train seat: a window seat on a morning train, pale sky outside the window,
an open grey backpack on the seat.
The paper background: a plain warm paper-coloured background, nothing else.

【Event Script】
Stage 1: Close on the open backpack on the train seat, camera still. For the
first 4 seconds the top third of the frame shows only the plain window and pale
sky, with no faces and no action in it. Inside the bag the mug tips upside down
onto a laptop. Anika's hand freezes mid-reach above it.
The narrator says warmly in English: {One customer wrote: I have dropped this
mug in my bag upside down three times now.}
Stage 2: Medium shot of Anika on the train seat. She lifts the mug out, turns
it over and shakes it once. The laptop under it is dry. She breathes out and her
shoulders drop.
The narrator says: {Not one drop on my laptop.}
Stage 3: The real Loop travel mug alone, exactly as in its image, a photo and
not a drawing, standing on the plain warm paper-coloured background. Camera still.
The narrator says: {The Loop travel mug. The link is in the description.}

【Style】
Flat hand-inked 2D cartoon: bold black ink outlines, flat colors in a limited
warm palette and light paper grain. Natural, simple acting.

【Audio】
Only the narrator and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add these lines at the end, every time. They are this format's own rules, and they win over anything above that seems to disagree:

```
Inside the drawn shots the product is drawn in the same inked style, its shape
and colours kept. The last stage shows the real product exactly as in its
images (a photo, not a drawing) on a plain warm paper-coloured background.
Nothing is added to the product in any shot: no label, logo, sticker or text
that is not in its images.
For the first 4 seconds the top third of the frame stays calm, with no faces and
no action in it: a card is laid over it afterwards.
The characters never speak and their lips do not move: the narrator is the only voice.
```

With two characters, also add under Characters:

```
Do not swap the characters' appearances, clothing, actions, positions or dialogue.
```

## Why each part is there

- **Each character tied to an image number.** Say what to take from the image ("the character exactly as drawn for this ad"), or the model redraws them.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **Each place once, in the Scenes block.** The same words every time give the same room.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is to be said aloud. Anything outside them is direction. Nothing is added to the quote.
- **The narrator named as off screen in the Characters block.** Otherwise the model gives the voice to the customer, which is exactly what this format must not do.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **No "label facing the camera" in the last stage.** That wording got a label invented for a bottle that has none. Say "exactly as in its image" instead.

## Before you send it

- every line of the approved script is inside braces, word for word
- the quote inside the braces matches the review, character for character
- the stages match the beats, in order
- stage 1 says the top third stays calm for the first 4 seconds
- the last stage is the real product alone on the warm paper-coloured background
- the total length is within the model's longest take

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words ("wincing", "straining", "swollen"), and shots that focus on a body or on clothes getting tighter or looser
- anyone who could be read as a child
- existing film, TV, game or toy characters, mascots and celebrities
- brand names, studio names or artists' names used to describe the style
