# The video prompt

One prompt makes the whole ad as a single take with its own cuts. The narrator's voice is the video model's own, so it is one voice from start to finish.

## The look, in one sentence

```
cinematic TV commercial, filmed with anamorphic lenses, shallow depth of field
and a rich color grade
```

Use these words. Do not write "shot on 35mm film". When LocalAds used that phrase, a video model drew film-strip borders and sprocket holes around some shots.

## The references, in order

Attach the pictures in this order. The model numbers them in the order given:

1. each person, in the order they appear
2. the product's clean picture

## The structure

This structure follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
One line per person: "<Name> corresponds to @ImageN;" what to take from the
picture, then how they look and what they wear in this ad.
The narrator: an off-screen voice, never seen, and how they sound.
With more than one person: "Do not swap the characters' appearances, clothing,
actions, positions or dialogue."

【Props】
"<Product> corresponds to @ImageN." Then how it really looks, described from the
clean picture. Keep its shape, colours, label and text exactly.

【Scenes】
The places, each described once, the same every time.

【Event Script】
Stage 1, Stage 2 and so on, one per scene, in order, without timestamps. Each
stage lists its shots in order (framing, camera move, what we see), then the
narrator's exact words in curly braces.

【Style】
cinematic TV commercial, filmed with anamorphic lenses, shallow depth of field
and a rich color grade. Natural, realistic acting.

【Audio】
Only the narrator and the natural sounds of the scenes. Nobody on screen speaks.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Your scene notes have seconds on every shot. Leave them out here. Keep the order of the shots and let the model pace them.

## A worked example

A warm, emotional ad for a made-up product: Tallow Lane candles. The product page says the candle is hand-poured, scented with cedar and orange, has a cotton wick and burns for forty hours. Nothing else is claimed.

The pictures: @Image1 Mira, @Image2 Jon, @Image3 the candle's clean picture.

```
【Characters】
Mira corresponds to @Image1; take the face, hair and build. A woman in her early
30s, slim, with a tired kind face and dark hair in a loose low bun, in a wet
grey raincoat over pale blue hospital scrubs. She does not speak.
Jon corresponds to @Image2; take the face, hair and build. A man in his mid 30s,
tall, with a short beard and warm eyes, in a dark green jacket and a wool hat.
He does not speak.
Narrator: an off-screen voice, never seen. A woman in her 40s, warm and
unhurried, low, with a soft neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The candle corresponds to @Image3. A clear glass jar of cream wax with one
cotton wick. A cream paper label on the front reads "Tallow Lane" above "Cedar &
Orange". Keep its shape, colours, label and text exactly.

【Scenes】
The hallway: the narrow, dark entrance hall of a small city flat at night, a
front door with a frosted glass panel, rain running down the glass, a small
wooden shelf with a bowl on it.
The living room: a small, plain living room in the same flat, a grey sofa, a low
wooden table, one tall window with rain on it and street light behind.

【Event Script】
Stage 1: In the hallway. An extreme close-up, camera still, of a key turning in
the lock, seen from inside, rain on the frosted glass. Then a wide shot with a
slow push-in as Mira steps into the dark hall in her wet raincoat, shoulders
low. Then a close-up, camera still, as her hand drops the keys into the bowl.
The narrator says slowly and warmly in English: {Some days follow you home.}
Stage 2: In the living room, dark. A close-up on Mira's hands with a slow
push-in as she strikes a match. Then a macro insert, camera still, as the flame
touches the cotton wick of the candle on the low table, its cream label clear in
the new light. Then a close-up on her face with a slow push-in as warm light
rises on it and her shoulders loosen.
The narrator says: {Tallow Lane. Cedar and orange, poured by hand.}
Stage 3: In the living room, now glowing warm from the candle. A wide shot,
slowly tracking sideways, of Mira on the sofa under a blanket with a book, rain
still on the window. Then a medium shot, camera still, as Jon comes in from the
hall shaking rain from his hat, stops, and smiles at the room. Then a close-up
with a slow push-in as he sits beside her and she leans her head on his
shoulder, the candle soft in the foreground.
The narrator says: {Forty hours of this.}
Stage 4: One shot, no people. The candle alone on the low wooden table by the
rainy window, its flame moving, warm light shifting across the glass jar, tiny
dust motes drifting in the glow and raindrops sliding down the window behind.
The camera pushes in very slowly and ends with the front of the label facing the
camera.
The narrator says: {Tallow Lane candles. Come home.}

【Style】
cinematic TV commercial, filmed with anamorphic lenses, shallow depth of field
and a rich color grade. Natural, realistic acting.

【Audio】
Only the narrator and the natural sounds of the scenes. Nobody on screen speaks.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

That is 28 seconds in four scenes (6, 8, 8, 6) and 22 spoken words. The product is not in stage 1, appears close up in stage 2, and is alone in stage 4.

## Why each part is there

- **One stage per scene, its shots listed in order.** The model makes its own cuts. Listing the shots tells it where to cut and what each side of the cut shows.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every voiceover line in curly braces, word for word.** The braces mark what is said aloud. Anything outside them is direction.
- **"Slowly" on the narrator.** The voiceover is written for about 1.5 words a second. Say so, or the model may read it at talking speed and leave the rest of the scene with no voice.
- **"She does not speak" on each person, and "Nobody on screen speaks" in Audio.** A model that hears a voice wants to give it a mouth.
- **"Off screen, never seen" on the narrator.** For the same reason.
- **Each name tied to its picture number, and the "do not swap" line.** With two people, the model gives one person's coat or action to the other unless told not to.
- **The product described from its picture**, with the words on the label written out. The hero shot holds on that label.
- **Each place described once**, in the Scenes block, and named in the stages. Changed words give a changed room.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The score goes on later, where you control how it builds.
- **"No subtitles or on-screen text."** Otherwise the model burns its own, misspelled.
- **Write the prompt in English** even when the voiceover is in another language. The words inside the braces stay in that language.

## Before you send it

- every approved voiceover line is inside braces, word for word, on the right stage
- one stage per scene, shots in order, no timestamps
- the product is not in stage 1
- the last stage is one shot with no people
- nobody on screen is given a line
- the product is described from its clean picture
- the style sentence is the one above, with no "35mm film"
- no stage asks for words in the picture, apart from the product's own label
- the total length is within the model's longest take

## What video models tend to refuse

Rewrite the scene instead of retrying the same prompt:

- a reference picture of a realistic face (see the cast file)
- real people's photos, and people described as looking like someone famous
- a line telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names, film titles, studios or directors used to describe the look
