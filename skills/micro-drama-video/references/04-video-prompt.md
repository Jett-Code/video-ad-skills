# The video prompt

One prompt makes the whole drama as a single take, with its own cuts between shots and every line of dialogue. One take is what keeps each actor's face and voice the same from the first line to the last.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more.

The look, in one sentence:

```
photorealistic vertical short drama, cinematic lighting, shallow depth of field
```

## The references, in order

Attach the images in this order. The model numbers them in the order given.

1. Each actor's portrait.
2. The product's clean picture (and a second one if the story shows another side).

## The structure

It follows the Seedance prompting guide for long videos. For another model, keep the same order and content. Write the prompt in English even when the dialogue is in another language; the spoken words inside the braces stay in that language.

This example uses a made-up product.

```
【Characters】
Tara corresponds to @Image1; the character exactly as shown for this ad: a woman
of 26, slim, light brown skin, shoulder-length black hair, a pale blue cotton
shirt and grey trousers. Her voice: mid-twenties, medium pitch, quick and a
little breathless, Indian English accent.
Vikram corresponds to @Image2; the character exactly as shown for this ad: a man
of 38, tall, short dark hair greying at the temples, a trimmed beard, a charcoal
jacket over a white shirt. His voice: late thirties, low pitch, dry and mocking,
Indian English accent.
Meera corresponds to @Image3; the character exactly as shown for this ad: a woman
of 45, black hair in a low bun, a mustard cardigan over a cream blouse. Her
voice: mid-forties, low and warm, amused, Indian English accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Blot stain pen corresponds to @Image4. A white pen the length of a hand, with
an orange cap and the word BLOT in orange capitals along its side. Keep its
shape, colours, label and text exactly.

【Scenes】
The corridor: a bright office corridor outside a glass-walled meeting room, grey
carpet, a row of framed prints on a white wall.

【Event Script】
Stage 1: The corridor. Close-up of a fresh coffee stain on the front of Tara's
pale blue shirt, then Vikram's face, smirking.
Vikram says dryly in English: {You are presenting in that?}
Stage 2: Medium two-shot, then a close-up of Tara. She dabs at the stain with a
tissue, frowning. Vikram glances at his watch and holds out a hand for her laptop.
Vikram says: {Two minutes. I can take your slides.}
Tara says quickly: {No. They are mine.}
Stage 3: Meera steps in between them and holds something out. Close-up of the
Blot stain pen in her hand, sharp and clearly in view, exactly as in its image.
Meera says warmly: {Stop rubbing. Use this.}
Tara says: {A pen?}
Stage 4: Close-up of Tara pressing the pen's tip onto the stain. The brown mark
begins to lift from the cotton. Cut to Vikram, whose smirk fades.
Meera says: {Give it a minute.}
Stage 5: Tara, her shirt clean, stands at the glass door with her laptop. She
presses the crumpled tissue into Vikram's hand. Meera smiles.
Tara says: {What is this thing?}
Meera says: {Blot. A stain pen. Keep it.}

【Style】
Photorealistic vertical short drama, cinematic lighting, shallow depth of field.
Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

## Why each part is there

- **Each actor tied to an image number, with what to take from the image.** For a portrait made for this ad, write "the character exactly as shown for this ad". If the reference is a picture of the person in other clothes, write "use only the face, hair and build, not the clothes in the image", then say what they wear.
- **Each voice described in the Characters block.** The model casts the voice from these words. Without them two characters often get the same voice.
- **"Do not swap the characters' appearances, clothing, actions, positions or dialogue."** With three people in quick cuts, the model otherwise gives one person's line to another.
- **The product described from its picture.** Write what is really printed on it, not what the script calls it.
- **Each place once, in the Scenes block.**
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order, with who says it.** The braces mark what is to be said aloud. Anything outside them is direction. One speaker at a time.
- **Whoever speaks is on screen.** If a stage's shot does not show the speaker, the model plays the line off screen. Name the cut that shows them.
- **"Lips match the words."** In the Style block, every time.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.

## Before you send it

- every line of the approved script is inside braces, word for word, with its speaker
- the first line is in stage 1 and nothing delays it
- the stages match the beats, in order
- each place is described once, in the Scenes block
- the product's close-up is its own shot in the turning-point stage
- no stage asks for words in the picture
- the total length is within the model's longest take

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words ("wincing", "straining", "swollen"), and shots that focus on a body or on clothes getting tighter or looser
- anyone who could be read as a child
- existing film, TV, game or toy characters, mascots and celebrities
- brand names, studio names or artists' names used to describe the style
