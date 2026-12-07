# The cast

Every later picture is made from these, so a mistake here shows up in every shot.

## The characters

Rules:

- **An original design, every time.** It must not look like any existing film or TV character, or any real person.
- **Described, never compared.** Do not write "in the style of" a studio, or "like" a known character. Write the shape, the face, the colours and the clothes.
- **Different shapes and colours from each other.** At phone size, the outline and the main colour are how a viewer tells them apart.
- **A face that can act.** Big eyes, brows and a mouth. These characters speak, so they need a mouth.

Write one line of appearance per character and use the same line everywhere:

```
Fern: a small fern with soft rounded green fronds, a round cream-coloured face
on its stem with big brown eyes and a small mouth, and two thin leaf arms.
```

### The character sheet prompt

One image per character. Use this, with the appearance line filled in:

```
A 3D animated feature-film character with soft rounded shapes and an expressive face: {appearance line}
An original character design that does not resemble any existing film or TV character.
One character, full body, facing the camera, on a plain light grey background. No text.
```

### Why the "original design" line is there

Two real failures stand behind it:

- **Naming a studio in a prompt.** Image and video models treat it as someone else's content and refuse. With a studio's name in the look, 2 of every 12 scenes failed, on every retry.
- **A character that came out too close to a famous one.** Without the "original design" line, the image model drew a small character near enough to a well-known film's characters that the video model refused every scene it was in. The sheet looked fine. The refusals came later, after the money was spent.

So check each sheet with that in mind before going on:

- does it remind you of a character from a film? If yes, redraw it with a different shape and colours
- one character, full body, facing the camera
- a clear face with a mouth
- plain background, no text

### The voices

Each speaking character gets one line, used word for word everywhere:

```
Fern's voice: sounds like a woman in her twenties, light and a little sleepy, neutral accent.
Crumble's voice: sounds like a man in his fifties, low and gravelly, slow, neutral accent.
```

Age, pitch, tone and accent. Leave the voice empty for anyone who never speaks.

## The product

The world is animated. The product is not redrawn: it stays the real product, with its shape, colours and label exact.

### One clean picture first

Make one clean studio picture of the product from its real photos, and use that picture as the product's reference everywhere:

```
A clean studio product photo of {product name} on a pure white background.
The product is centered and fills about 90% of the frame, in soft, even studio light.
Keep its shape, colors, label and text exactly as in the photos. Only the product, nothing else.
```

Why this step matters:

- **It removes people.** Product photos often include a model or a celebrity, and video models refuse real people's photos.
- **It removes clutter.** A listing's later photos are often infographics, and image models refuse some of those whole. If the full set is refused, try the first photo by itself. It is usually the product alone.
- **It gives one look.** With one reference, the product is the same in every shot.

If the story shows the product from more than one side (the front, then the back with the instructions), make one clean picture per side.

Check each clean picture against the real photo: the shape, every colour, and every word on the label. If a word changed, redo it. A wrong label is the fastest way to lose a buyer's trust.

### Write down how it really looks

Look at the clean picture and write two or three plain sentences: the shape, the colours, what is printed where. The video prompt describes the product from this note, never from the script's words. The script may call it "the little green bottle" when the real one is white with a green cap.

### What not to ask for

- Do not write "label facing the camera" for a product that has no label. The model will invent one.
- Do not describe the product from memory. Describe it from the clean picture.
- Do not ask for the product "as a 3D cartoon". It is the one real thing in the frame, and the buyer has to recognise it on the shelf.
