# The cast

The cast is small on purpose: the customer, at most one other person the review mentions, the product, and the narrator.

## The customer

The review rarely says what its writer looks like. Choose something ordinary and tell the user what you chose. Do not make the customer a celebrity, a model type or a caricature. An ordinary adult is what makes the review believable.

Write one line of appearance and use the same line everywhere. Describe them as a hand-inked 2D cartoon character: age, build, hair, face, clothes.

```
Anika: a woman in her early thirties, medium build, black hair in a low ponytail,
round face with thick eyebrows, a mustard jumper and dark blue jeans.
```

### The character picture prompt

One image per person. Use this, with the appearance line filled in:

```
A character for a flat hand-inked 2D cartoon: bold black ink outlines, flat
colors in a limited warm palette and light paper grain: {appearance line}
An original character that does not resemble any existing cartoon or comic
character, or any real person.
One character, full body, facing the camera, on a plain light grey background. No text.
```

Check each picture before going on:

- bold black outlines, flat colours, no shading that makes it look 3D
- a warm, limited palette
- one adult, full body, facing the camera
- plain background, no text
- it does not look like a known cartoon character or a real person

Redraw a picture that fails. Do not hope the video model will fix it.

### The second person

Only if the review mentions one ("my husband", "my flatmate"). Give them their own line and their own picture, clearly different from the customer in hair and clothes so they cannot be mixed up at phone size.

### Feelings without speech

Nobody on screen speaks, so the body does the acting. Write feelings as what the body does:

- worry: frozen mid-reach, eyes wide, shoulders up
- relief: a long breath out, shoulders drop, a slow smile
- surprise: head tilts, eyebrows up, a second look
- pride: holds the product up, nods once

## The narrator

Not seen, and has no picture. See [the narrator's voice in 01-review-and-script.md](references/01-review-and-script.md).

## The product

The product appears two ways in one video, and both come from the same clean picture.

- **In the drawn shots** it is drawn in the same inked style, with its shape and colours kept.
- **In the last shot** it is the real product exactly as in its photos: a photo, not a drawing, alone on a plain warm paper-coloured background.

### One clean picture first

Make one clean studio picture of the product from its real photos, and use that picture as the product's reference everywhere:

```
A clean studio product photo of {product name} on a pure white background.
The product is centered and fills about 90% of the frame, in soft, even studio light.
Keep its shape, colors, label and text exactly as in the photos. Only the product, nothing else.
```

Why this step matters:

- **It removes people.** Product photos often include a model or a celebrity, and video models refuse real people's photos.
- **It removes clutter.** A listing's later photos are often infographics. Use the first photo, which is usually the product alone. If the image model refuses the full set, try the first photo by itself.
- **It gives one look.** With one reference, the product is the same in every shot.

If the story shows more than one side of the product (the front and the back of a pack), make one clean picture per side and keep them all.

Check each clean picture against the real photo: the shape, every colour, and every word on the label. If a word on the label changed, redo it. A wrong label is the fastest way to lose a buyer's trust.

### Write down how it really looks

Look at the clean picture and write one or two plain sentences of what is really there: the shape, the colours, what is printed and where. You will paste this into the video prompt.

- Describe it from the picture, never from memory and never from what the script calls it.
- Do not write "label facing the camera" for a product that has no label. The model will invent one.
- Nothing is ever added to the product: no label, logo, sticker or text that is not in its photos.
