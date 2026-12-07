# The presenter and the product

The whole video is one person in one room holding one product. Get these three right once and every shot inherits them.

## The presenter

Write these once and use the same words everywhere:

- **Appearance:** their look as a real person (age, face, hair, clothes) and the room they film in.
- **Voice:** age, pitch, tone and accent, so they sound the same from the first shot to the last.

```
Leah: a woman of about 34, heart-shaped face, wavy brown hair to the collarbone,
light skin with freckles, a plain oatmeal jumper with the sleeves pushed up.
She films in her kitchen: white tiles, a wooden worktop, a window on the left
with daylight coming in, a kettle and a plant behind her.
Voice: mid thirties, medium pitch, friendly and matter-of-fact, neutral accent.
```

Rules for the look:

- **Ordinary clothes.** Never a lab coat, scrubs, a stethoscope, a uniform or a name badge.
- **An ordinary room.** By default, the room where the product is used: a kitchen for a kettle descaler, a bathroom for a face wash, a desk for an app. Never a clinic, a lab or a studio set.
- **No logos and no readable text** on clothes or walls.
- **An adult**, original, who does not resemble any real person or celebrity.

## The face question

Sort this out before you draw anyone. It decides whether your clips get made at all.

Many video models refuse a reference image that shows a realistic face. Seedance refused every realistic face we gave it unless the portrait was already registered in the provider's own asset library. So LocalAds does not draw the presenter. It keeps a small set of portraits in that library and casts the presenter from it.

How LocalAds picks a portrait:

- the same gender as the script's presenter,
- within about 10 years of their age,
- the same ethnicity or region when the script states one, and otherwise someone who looks like a typical customer in the countries the brand sells in,
- a look that suits someone explaining this product.

The prompt then tells the model to use only the face, hair and build from the portrait, not the clothes. The clothes and the room come from the appearance line.

What you can do, in the order to try:

1. **Your video service's own people.** If it has a library of approved portraits or lets you register your own, cast from there with the rules above.
2. **A real adult who has agreed.** A photo of a person who gave written permission, where the service's rules allow it.
3. **A portrait you generate.** Use the prompt below. Some models accept a generated face as a reference. Seedance did not accept ours.
4. **No picture at all.** Describe the presenter in words only. Inside one take the model usually keeps a described person the same from shot to shot. Shot by shot it will not, so this option is for the one-take route only. We have not tested it.

Never use a photo of a celebrity or of anyone who has not agreed.

### The portrait prompt

```
A realistic photo of a person, taken on a phone in natural light: {appearance line}
An original person who does not resemble any real person or celebrity.
Chest up, in their room, looking straight at the camera. No text.
```

The portrait shows the person in their room, because the room is part of the look in this format: every shot is filmed there.

Check the portrait: an adult, ordinary clothes, an ordinary room, no uniform, no text, nobody recognisable.

## The product

The product is the real one, and it is always in the presenter's hands.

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

Check the clean picture against the real photo: the shape, every colour, and every word on the label. If a word on the label changed, redo it. In this format the product is held up close to the camera, so a wrong label is seen at once.

### How it is described in prompts

Describe the product from its clean picture, not from memory: what is actually printed on it, what colour the cap actually is, how big it is in a hand.

```
The Clearboil box: a small white card box, about the size of a deck of cards,
with a blue wave across the front and the word CLEARBOIL in dark blue capitals.
```

- Do not write "label facing the camera" for a product that has no label. The model will invent one.
- State its size against a hand or a familiar object, so it is held at its real size.

### How it is used on screen

Only what the product page describes:

- **Held up to the camera**, label toward the lens.
- **A little applied or used**: a sachet torn open over the kettle, a pump of lotion on the back of a hand, the app open on a phone in their hand.

Never show a result the page does not promise, and never a before-and-after of a body.

For an app or a service there is nothing to hold except a phone or a laptop. The screen shows plain coloured shapes, never readable text: models spell it wrong. If the real screen matters, it is added in the edit, not generated.
