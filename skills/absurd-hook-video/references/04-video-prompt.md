# The video prompt

One prompt makes the whole video as a single take, with its own cuts between the beats, the sounds, and the one line if there is one.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more.

The look, in one sentence:

```
photoreal social video ad that looks like real phone footage
```

## The references, in order

Attach the images in this order. The model numbers them in the order given.

1. The hero's picture (then the second cast member's, if there is one).
2. The product's clean picture (and a second one if the story shows another side).

## The structure

It follows the Seedance prompting guide for long videos. For another model, keep the same order and content. Write the prompt in English even when the words are in another language; the spoken words inside the braces stay in that language.

This example uses a made-up product, with one line at the end.

```
【Characters】
The raccoon corresponds to @Image1; the character exactly as shown for this ad:
a photoreal adult raccoon the size of a house cat, thick grey-brown fur, a black
mask across the eyes, a ringed tail, small dark hands. It wears nothing.
Narrator: an off-screen voice, never seen. A woman in her thirties, low and dry,
unhurried, neutral accent.

【Props】
The Froth milk frother corresponds to @Image2. A handheld milk frother with a
matte black handle, a thin steel shaft and a small steel whisk, with the word
FROTH in small white letters on the handle. Keep its shape, colours, label and
text exactly.

【Scenes】
The kitchen counter: an ordinary home kitchen in morning daylight, a pale wooden
counter with a white mug, a glass of black coffee and a milk carton with a plain
blank side, a window behind.

【Event Script】
Stage 1: One continuous shot of the kitchen counter, camera still, as if a phone
were propped on the counter. From the first frame the raccoon is standing on its
hind legs at the counter, holding the frother upright in the mug of milk. The
whisk spins and foam rises in the mug. The raccoon watches it calmly. Sounds: a
steady whirr, a light ceramic rattle, fridge hum. Nobody speaks.
Stage 2: One continuous shot, a little closer, camera still. The raccoon lifts
the frother out, taps it twice on the rim and sets it down, then pours the
foamed milk into the glass of coffee with both hands. Sounds: the whirr stops,
two clinks of steel on ceramic, a soft pour, the fizz of foam. Nobody speaks.
Stage 3: One continuous shot, a slow push in. The raccoon holds the glass in
both hands and takes a long sip. Foam stays on its whiskers. It gives a small,
satisfied chirr. Sounds: a quiet slurp, the chirr, fridge hum. Nobody speaks.
Stage 4: One continuous shot, camera still. The raccoon slides the frother
toward the camera until it stands upright in the foreground, sharp and clearly
in view, the word FROTH facing the camera. Behind it the raccoon sips again.
Nobody on screen talks.
The narrator says dryly in English: {Froth. Foam in fifteen seconds.}

【Style】
Photoreal social video ad that looks like real phone footage. Natural, realistic
movement; everything is played completely straight, as if it were normal.

【Audio】
Only the natural sounds of the scenes, and the narrator's one line in the last stage.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

## With no words

- Leave the narrator out of the Characters block.
- End every stage with "Nobody speaks."
- Change the first Audio line to: "Only the natural sounds of the scenes; nobody speaks or sings."

## When the character talks

- Give the hero's voice in its Characters line: "Its voice: a tired man in his forties, low, flat, neutral accent."
- Write each line in its stage: The raccoon says flatly in English: {Two sugars. Always.}
- At most 6 words in each line, one line in a stage.
- Add "its mouth matches the words" to the Style block.

## Why each part is there

- **The hero tied to an image number, with its real size.** The picture gives the look; the words keep the size.
- **The product described from its picture.** Write what is really printed on it, not what the script calls it.
- **One ordinary place, described once.** Plain things in the room are described as plain ("a milk carton with a plain blank side"), so the model does not invent a brand for them.
- **"From the first frame" in stage 1.** The impossible thing has to be on screen before anything else. An empty kitchen that the hero then walks into is a setup, and the hook is gone.
- **"One continuous shot, camera still" in every stage.** It is what makes the take look like a clip somebody filmed, not a commercial.
- **The sounds named in every stage.** They are the script of this format.
- **"Nobody speaks" in the silent stages.** So the quiet stays quiet, and the one line stays the narrator's.
- **The one line in curly braces, word for word.** The braces mark what is to be said aloud.
- **"Played completely straight" in the Style block.** It keeps the hero calm and stops reaction faces.
- **Stages without timestamps.** Give the order and let the model pace it.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune, and in this format the sound effects are everything. Name every kind. The music goes on later, quietly.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.

## Before you send it

- stage 1 has the impossible thing on screen from the first frame
- every stage says one continuous shot, and what the camera does
- every stage names its sounds
- the words are only where the chosen option allows, inside braces, word for word
- the last stage shows the product sharp and clearly in view
- nothing in the prompt names an existing character, mascot, celebrity or another brand
- the total length is within the model's longest take

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words ("wincing", "straining", "swollen"), and shots that focus on a body or on clothes getting tighter or looser
- anyone who could be read as a child
- existing film, TV, game or toy characters, mascots and celebrities
- brand names, studio names or artists' names used to describe the style
