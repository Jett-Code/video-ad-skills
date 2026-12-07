# The cast and the product

This format is live action. The people have to look like real people, and the product has to be the real product.

## The people

Write one appearance line per person: their look as a real person. Give the age, the build, the face, the hair and the clothes. Use the same line everywhere.

```
Mira: a woman in her early 30s, slim, with a tired kind face, dark hair in a
loose low bun, in a wet grey raincoat over pale blue hospital scrubs.
Jon: a man in his mid 30s, tall, with a short beard and warm eyes, in a dark
green jacket and a wool hat.
```

- **Give each person something that sets them apart at a glance**: a coat colour, a beard, a hat. In a wide shot in low light, a face is not enough.
- **Dress them for the story.** The scrubs under the raincoat say "long shift" without a word of voiceover.
- **They have no voice line.** Nobody on screen talks.

### The casting photo prompt

One picture per person. Use this, with the appearance line filled in:

```
A casting photo of an actor for a live-action TV commercial: {appearance line}
Photorealistic, natural skin, soft studio light. An original person who does not resemble any real or famous person.
One person, full body, facing the camera, on a plain light grey background. No text.
```

Check each picture before going on:

- one adult, full body, plain background, no text
- natural skin, not waxy or airbrushed
- the clothes match the appearance line
- the face does not look like anyone famous

### When the video model refuses a face

Many video models refuse a reference picture that shows a realistic face, even an invented one. Seedance does. LocalAds gets past this by casting every person from a small set of portraits that its video provider has already approved.

If your model refuses your casting photo:

- **Check whether your provider has its own approved portraits** (some call them virtual people or an asset library). Pick the closest match in gender, age and look. Tell the prompt to take only the face, hair and build from the portrait, and write the clothes yourself, because the portrait's clothes will not be the ones your story needs.
- **Or leave the picture out** and describe the person in the prompt, in the same words every time.
- **Never send a real person's photo.**

The casting photos are still worth making when the model refuses them: they are how you and the user agree on who these people are.

## The narrator

Not seen, and has no picture. Describe the voice once (age, tone, pace, accent) and reuse the same words:

```
Narrator: an off-screen voice, never seen. A woman in her 40s, warm and
unhurried, low, with a soft neutral accent.
```

Say "off screen, never seen" every time. Without it the model gives the voice to someone on screen, and then a person in your silent film is talking.

## The product

### One clean picture first

Make one clean studio picture of the product from its real photos, and use that picture as the product's reference:

```
A clean studio product photo of {product name} on a pure white background.
The product is centered and fills about 90% of the frame, in soft, even studio light.
Keep its shape, colors, label and text exactly as in the photos. Only the product, nothing else.
```

Why this step matters:

- **It removes people.** Product photos often include a model, and video models refuse real people's photos.
- **It removes clutter.** A listing's later photos are often infographics. Use the first photo, which is usually the product alone. If the image model refuses the full set, try the first photo by itself.
- **It gives one look.** With one reference, the product is the same in the macro insert and in the hero shot.

Check the clean picture against the real photo: the shape, every colour, and every word on the label. If a word on the label changed, redo it. The hero shot holds on that label for five seconds.

### Describe it from the picture

Write one description from what the clean picture actually shows, and use it everywhere:

```
The candle: a clear glass jar of cream wax with one cotton wick and a matte
black lid. A cream paper label on the front reads "Tallow Lane" above "Cedar &
Orange".
```

- **From the picture, not from memory or the script.**
- **Do not write "the front of the label facing the camera" for a product that has no label.** The model will invent one. For a product with no label, end the hero shot on its best-known side.
- **The product stays the real product.** Cinematic light is allowed. A different jar, a different colour of wax or a prettier label is not.

## The order of the pictures

When you attach pictures, the model numbers them in the order given. Use this order every time:

1. each person, in the order they appear
2. the product's clean picture
