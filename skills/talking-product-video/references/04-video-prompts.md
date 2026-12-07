# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The look, in one sentence, used in both routes:

```
stylised 3D animated commercial: the real product as a small character with a
simple face and thin arms and legs, in a softly lit, slightly miniature 3D
version of an ordinary real place
```

The example below is for a made-up product, Leafwell, a liquid plant food. Its made-up product page says: "liquid feed for leafy house plants", "one capful in a litre of water", "every two weeks", "250 ml bottle".

## Route 1: one take

One prompt makes the whole video, with its own cuts and the product's voice. This is how LocalAds makes it. The voice is the same from start to finish because it is one recording.

Attach one reference: the character image. Nothing else. The real photo is not attached, because the character image already carries the real pack.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Leafwell corresponds to @Image1; keep it exactly as in the image. The real
Leafwell bottle as a small character: a squat dark green plastic bottle about
the height of a coffee mug, with a white screw cap and a cream label across its
upper half that reads LEAFWELL in dark green capitals over a small leaf
drawing. Two round eyes and a simple mouth on the plain green below the label.
Thin dark arms and legs with small rounded hands and feet. Voice: an adult, low
to medium pitch, dry and unhurried, a little sassy, like a flatmate who has
noticed. Neutral accent.

【Props】
None besides Leafwell itself, which is the product. Keep its shape, colours,
label and text exactly.

【Scenes】
A white wooden shelf beside a window, in soft morning light. A tired fern in a
terracotta pot stands to the left of the bottle and towers over it. A small
brass watering can stands to the right. Dust on the shelf around the bottle's
feet. Everything is a softly lit, slightly miniature 3D version of a real home.

【Event Script】
Stage 1: Wide shot at shelf level. Leafwell stands small between the fern and
the watering can, arms crossed, one eye half closed, already talking. On the
second sentence it glances up at the fern.
Leafwell says flatly in English: {I've been on this shelf since March. Next to
the fern.}
Stage 2: Cut to a medium shot at the bottle's eye level, the fern on the left.
An adult's hand comes in from the top right, lifts the watering can past
Leafwell and goes out of frame. Leafwell's eyes follow the can, then come back
to the lens.
Leafwell says: {You water it every Sunday. I watch. You've never once fed it.}
Stage 3: Cut to a medium close shot. Leafwell uncrosses its arms, taps its own
cap, then holds up two fingers. On the last two words it holds one hand out,
palm up.
Leafwell says: {One capful of me in a litre of water. Every two weeks. That's
it.}
Stage 4: Cut to a close shot. Leafwell leans a little toward the lens and looks
straight into it. It points a thumb at itself on its name, then crosses its
arms again.
Leafwell says: {Feed the fern. I'm Leafwell. I'm right here.}

【Style】
Stylised 3D animated commercial: the real product as a small character with a
simple face and thin arms and legs, in a softly lit, slightly miniature 3D
version of an ordinary real place. Natural, realistic acting; lips match the
words.

【Audio】
Only the dialogue and the natural sounds of the room.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add these lines at the end, every time. They are this format's own rules, and they win over anything above that seems to say otherwise:

```
Leafwell is the character in its image: the real product with a small face,
arms and legs. It speaks every line itself, its mouth moving with the words, and
it looks the same in every shot.
Its label, logo and text stay exactly as in its image, and are never covered,
redrawn or changed.
The camera sits at the product's own eye level, so the place around it looks
big.
```

If a hand reaches past the product anywhere in the video, add one more line. It is not part of LocalAds' own prompt. It restates the script rule that the hand is nobody:

```
The hand belongs to nobody: no face and no body are ever seen, and nobody else
is in the video.
```

### Why each part is there

- **The product is listed under Characters, not under Props.** In most formats the product is a prop that a person holds. Here it is the one who talks, so it goes where the speakers go.
- **It is listed once.** Listed a second time, as a prop or as another character, it can come back as two different things.
- **The hand is not in the Characters block.** Anything listed there is treated as a cast member, and a person in the cast gets a face. The hand is only an action inside a stage.
- **The place described once, in Scenes.** One description, one shelf. If each stage describes it again, each stage gets a slightly different shelf.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is to be said aloud. Anything outside them is direction.
- **"Its mouth moving with the words."** If the face stays still while the voice plays, it looks like a narrator is talking over a picture, and this format has no narrator.
- **"Never covered, redrawn or changed."** The label is the one thing the viewer must be able to recognise in a shop.
- **"At the product's own eye level."** Seen from above, it is a small object on a shelf. Seen from its own height, it is a character in a big place.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **Write the prompt in English** even when the product speaks another language. The spoken words inside the braces stay in that language.

### Before you send it

- every line of the approved script is inside braces, word for word
- the stages match the shots, in order
- the product speaks in every stage
- the product is in the Characters block once, and in no other block as a second thing
- no person is listed anywhere: the hand appears only inside a stage
- the place is described once, in the Scenes block
- prices, numbers and symbols inside the braces are written the way they are said aloud
- the total length is within the model's longest take

## Route 2: shot by shot

Use this when the model makes only a few seconds at a time. LocalAds has not made a Talking Product this way: the format was added after LocalAds moved every video to one take. The prompt below is the one LocalAds used for its other formats when it made videos shot by shot, filled in for this format. Treat it as a starting point and check the first clip closely.

One clip per shot, each with the character image as its reference.

```
A {seconds}-second shot from a stylised 3D animated commercial: the real product
as a small character with a simple face and thin arms and legs, in a softly lit,
slightly miniature 3D version of an ordinary real place.
Image 1 is Leafwell, the product as a character. Keep its shape, colors and
label exactly.

{the shot: framing from the product's own eye level, what it does, and the
place in the same words as every other shot}

Dialogue in English:
[0-6s] Leafwell (an adult, low to medium pitch, dry and unhurried, a little
sassy, neutral accent): "One capful of me in a litre of water. Every two weeks.
That's it."

Additional Instructions:
- Don't speak anything else apart from the Dialogues instructed above
- No music. No subtitles or text.
- Use the images as references, not as the first frame.
- This is one of multiple scenes being generated, don't try to put a video closure shot at the end
- Leafwell speaks the line itself, its mouth moving with the words.
- Its label, logo and text stay exactly as in its image.
```

The last two instructions are this format's own rules from Route 1, added by us to the older prompt.

Why each line is there:

- **The voice description in front of every line**, word for word the same in every clip. It is the only thing holding the voice steady between clips.
- **"Don't speak anything else."** Without it, clips ended with the voice adding words of its own.
- **"Use the images as references, not as the first frame."** Otherwise every clip opens on the character sheet's exact pose, on its grey background.
- **"Don't try to put a video closure shot at the end."** Video models learn from whole videos, so each clip tends to end on its own goodbye.
- **The place in the same words every time**, so the shelf holds from clip to clip.

The risk on this route is the voice. Each clip makes the voice anew, and this format is one character talking from start to finish. If the voice changes between clips after one retake, tell the user, and suggest a model that can make the whole video in one take.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- a real person's photo anywhere in the references (check the product photo for a model or a hand before you start)
- a character telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child, including a child's hand
- brand names, or the names of known characters and studios, used to describe the style
