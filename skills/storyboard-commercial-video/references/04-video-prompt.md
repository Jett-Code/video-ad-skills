# The video prompt

One prompt makes the whole film as a single take with its own cuts between the seven shots. The narrator's voice is the video model's own, so it is one voice from start to finish.

## The references, in order

Attach the pictures in this order. The model numbers them in the order given:

1. the person's picture, if there is one
2. the product's clean picture (and one per extra side, if the film shows other sides)
3. the storyboard grid, only when nobody in the film is a person

## The structure

This structure follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
The narrator: an off-screen voice, never seen, and how they sound.
The model, if there is one: "<Name> corresponds to @ImageN;" what to take from
the picture, then how they look and what they wear in this film.

【Props】
"<Product> corresponds to @ImageN" for each of its pictures. Then how it really
looks, described from the clean pictures. Keep its shape, colours, label and
text exactly.

【References】
The storyboard grid, when attached: what it is and how the video uses it.

【Scenes】
The places, each described once, the same every time.

【Event Script】
Stage 1 to Stage 7, one per shot, in order, without timestamps. Each: the shot
(its frame, then its motion), and the narrator's exact words in curly braces on
the shots that have a line.

【Style】
cinematic, photoreal product commercial. Natural, realistic acting.

【Audio】
Only the narrator and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

## A worked example

A film with no person, for a made-up product: the Kettlewell stovetop kettle. The product page says it is brushed stainless steel, holds one and a half litres, has a solid oak handle that stays cool, whistles when the water boils, and works on gas and induction. Nothing else is claimed.

The pictures: @Image1 the kettle's clean picture, @Image2 the storyboard grid.

```
【Characters】
Narrator: an off-screen voice, never seen. A calm adult voice, low and
unhurried, warm, neutral accent.

【Props】
The kettle corresponds to @Image1. A brushed stainless steel stovetop kettle
with a curved solid oak handle, an oak knob on the lid and a brass whistle cap
on the spout. A small "Kettlewell" mark is stamped near the base. Keep its
shape, colours, parts and mark exactly.

【References】
@Image2 is a 3 by 3 storyboard grid, read left to right and top to bottom: the
shots' order and framing; take its compositions, not its frame borders.

【Scenes】
The kitchen: a dark stone counter beside a gas hob at dawn, a dark wall behind,
warm low light from one window on the left, deep soft shadow everywhere else.

【Event Script】
Stage 1: Extreme close-up of brushed steel in near darkness, one thin line of
warm light on it. The line of light sweeps slowly across the steel as the
camera slides to the right.
Stage 2: The whole kettle on the dark stone counter, lit from the left. The
camera orbits it slowly, a quarter turn.
The narrator says calmly in English: {Brushed stainless steel. One and a half
litres.}
Stage 3: Close-up of the brass whistle cap on the spout, sharp against the dark
wall. The camera pushes in slowly as the light catches the edge of the brass.
Stage 4: Close-up of the oak handle where it joins the steel, the grain of the
wood clear. The camera slides slowly along the handle.
The narrator says: {A solid oak handle that stays cool.}
Stage 5: The kettle on the lit gas hob, a first curl of steam at the spout. In
slow motion, steam rushes from the whistle cap as the camera pushes in.
The narrator says: {It whistles when the water boils.}
Stage 6: Looking down on the lid and its oak knob, thin steam drifting across.
The camera turns slowly above it.
Stage 7: The kettle alone, centred on the dark stone counter, the dark wall
behind, soft warm light from the left. The camera pushes in very slowly as a
last wisp of steam rises.
The narrator says: {Kettlewell. The link is in the description.}

【Style】
cinematic, photoreal product commercial. Natural, realistic acting.

【Audio】
Only the narrator and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

That is seven shots, 28 seconds, and 28 spoken words on four shots. Three shots are silent.

## Why each part is there

- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them. Seven stages in a 28-second take come out near four seconds each.
- **Each stage is the frame, then the motion.** The frame matches a frame of the grid. The motion says what happens from there.
- **One camera move per stage.** Two moves in one stage come out as a cut or a wobble.
- **Every spoken line in curly braces, word for word.** The braces mark what is said aloud. Anything outside them is direction.
- **The narrator named as off screen in the Characters block.** With nobody on screen to give the voice to, the model sometimes invents a person. Saying "never seen" stops that.
- **The product described from its picture.** Write what is really on it, not what the lines call it.
- **The grid's own line.** It tells the model to take order and framing, and not to draw the grid's borders.
- **The setting described once**, in the Scenes block, and not again in different words. Changed words give a changed room.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise the model burns its own, misspelled.
- **Write the prompt in English** even when the narration is in another language. The words inside the braces stay in that language.

## With a person

Add the model to the Characters block, tie them to their picture, and leave the grid and the References block out:

```
【Characters】
The model corresponds to @Image1; take the face, hair and build. A woman in her
30s with short dark curly hair, in a plain cream knit jumper and dark trousers.
She does not speak.
Narrator: an off-screen voice, never seen. A calm adult voice, low and
unhurried, warm, neutral accent.
```

In the stages she appears in, describe her face and what she does with the product. Never her body.

## Before you send it

- seven stages, in the shots' order
- each stage has one frame and one camera move
- every approved line is inside braces, word for word, on the right stage
- nobody on screen speaks
- the product is described from its clean picture
- the grid is attached only when no person is in the film
- no stage asks for words in the picture
- the total length is within the model's longest take

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- a reference picture of a realistic face, including a face drawn inside a storyboard grid
- real people's photos
- a line telling the viewer to click or tap, especially next to a price
- shots that focus on a body
- anyone who could be read as a child
- brand names, studio names or artists' names used to describe the look
