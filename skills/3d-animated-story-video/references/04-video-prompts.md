# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The look, in one sentence, used in both routes:

```
3D animated feature-film-quality commercial: soft rounded characters, expressive faces, warm cinematic lighting
```

That sentence describes the look without naming anyone who makes films like it. Keep it that way.

## Route 1: one take

One prompt makes the whole ad, with its own cuts and every voice. This is how LocalAds makes them: the characters keep the look of their sheets from start to finish, they say only the scripted lines, and their lips match.

Attach the references in this order: each character's sheet, then the product's clean picture or pictures. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Fern corresponds to @Image1; the character exactly as drawn for this ad: a small
fern with soft rounded green fronds, a round cream-coloured face with big brown
eyes and a small mouth, two thin leaf arms. Her voice sounds like a woman in her
twenties, light and a little sleepy, neutral accent.
Crumble corresponds to @Image2; the character exactly as drawn for this ad: a
cracked lump of dry grey soil the size of a fist, with small tired eyes, heavy
brows and a wide mouth. His voice sounds like a man in his fifties, low and
gravelly, slow, neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Sprout Sip pot corresponds to @Image3. A matte white round plant pot with a
clear upright water window on the front and a small green leaf mark above it;
"Sprout Sip" is printed in green under the window. Keep its shape, colours,
label and text exactly.

【Scenes】
The windowsill: a white wooden windowsill in warm morning sun, a sheer curtain
on the left, a blurred green garden outside, one cracked terracotta pot.

【Event Script】
Stage 1: Close shot of Fern in the cracked terracotta pot, camera still. Her
fronds hang low and she looks down at the dry soil.
Fern says with a tired sigh in English: {Day nine. Still no water.}
Stage 2: Medium two-shot at pot height, slow push in. Crumble pushes up out of
the dry soil beside Fern, shakes off dust and leans in close. Fern shrinks back.
Crumble says smugly in English: {Get used to it. She forgot again.}
Stage 3: Wide shot of the windowsill. A hand sets the Sprout Sip pot down in the
sun, then lifts Fern into it. Water rises slowly in the clear window. Fern looks
down at it, eyes widening.
Fern says softly in English: {Wait. What is that?}
Stage 4: Medium shot. Fern's fronds lift and turn bright green. Beside her,
Crumble darkens into soft damp soil and sinks, arms folded.
Fern says brightly in English: {Sprout Sip. Water for two weeks.}
Crumble says, grumbling, in English: {Fine. I'm leaving.}
Stage 5: Close hero shot of the Sprout Sip pot with Fern standing tall in it,
the water window and the green lettering clear, camera still. Fern smiles at
the camera.
Fern says warmly in English: {Sprout Sip. The link is in the description.}

【Style】
3D animated feature-film-quality commercial: soft rounded characters, expressive faces, warm cinematic lighting. Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

### Why each part is there

- **Each name tied to its image number.** The model numbers the reference images in the order you attach them. Tying "Name corresponds to @ImageN" stops looks from being swapped between characters.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Each place described once, in the Scenes block.** Changed words give a changed room.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise the model burns in its own, misspelled.
- **Write the prompt in English** even when the words are spoken in another language. The spoken words stay in that language.
- **Every spoken line in curly braces, word for word, in order, with who says it and how.** The braces mark what is said aloud. Anything outside them is direction. Nothing is added.
- **One speaker at a time, and whoever speaks is on screen.** If someone is meant to be heard from off screen, say so in that stage.
- **Each voice described in the Characters block.** That description is the only thing holding the voice steady.
- **"Lips match the words"** in the Style line. These characters talk, and a mouth that does not move with the words is the first thing a viewer notices.

### Before you send it

- every line of the approved script is inside braces, word for word, with its speaker
- the stages match the beats, in order
- each place is described once, in the Scenes block
- the product is described from its picture
- no studio, film, brand or character name anywhere in the prompt
- no stage asks for words in the picture
- the total length is within the model's longest take

## Route 2: shot by shot

Use this when the model cannot run long enough for one take. LocalAds made these shot by shot before it moved to one take. We give the outline here, not a prompt we have tested in this form.

One clip per beat, with the character sheets and the product picture attached to every clip:

```
A {seconds}-second shot from a 3D animated feature-film-quality commercial: soft rounded characters, expressive faces, warm cinematic lighting.
{the beat: the shot, the place in the same words every time, what happens}
{Name} is the character in image {n}, exactly as drawn. {the voice line, word for word}
{Name} says {how} in {language}: {the exact words}
Only the dialogue and the natural sounds of the scene. No music of any kind: no
background music, BGM, score, instrumental, melody, synth effects or ambient pad.
No subtitles or on-screen text.
```

What changes when you work this way:

- **Voices drift between clips.** Repeat each voice line word for word in every clip the character speaks in, and listen for the drift in the transcript check.
- **Looks drift too.** Attach the same sheets to every clip, and describe each place in the same words.
- **Each clip is cut to its speech.** A model given 6 seconds for a 3-second line fills the rest with a character standing still. Trim each clip to a little before its first word and a little after its last, with `from` and `seconds` in the plan file.

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names, studio names, toy names or artists' names used to describe the look

In this format the last one matters most. The moment a prompt says whose films it should look like, expect refusals.
