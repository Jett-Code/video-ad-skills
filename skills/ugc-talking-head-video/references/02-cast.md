# The cast

Two things are on screen: one creator and the product. Every shot is made from their pictures, so a mistake here shows up in every shot.

## The creator

Rules:

- **They match the people who buy the product.** Age, skin tone, hair and style are the buyers', not a model's.
- **They are an original person.** Never a celebrity, an influencer, or anyone who looks like a real public figure. Do not describe them as "like" anyone.
- **They are an adult.**
- **One outfit for the whole video.** Plain, with no words or logos on it.

Write one line of appearance and use the same line everywhere. Cover age, skin tone, hair, face and outfit:

```
Dev: a man of 27 with light brown skin, short curly black hair, a narrow face
with a trimmed beard and round wire glasses, wearing a plain grey crew-neck
T-shirt.
```

### The creator's picture

One image. Use this, with the appearance line filled in:

```
A photoreal photo of a person, as taken with a phone's front camera: {appearance line}
Chest up, looking into the camera, soft natural window light, softly blurred home
background. Real skin texture, no makeup filter. No phone in the picture.
An original person who does not resemble any celebrity or real public figure.
One person. No text.
```

Why each part is there:

- **"with a phone's front camera" and "looking into the camera".** The whole video is a selfie. A reference picture taken the same way gives the same face from the same angle.
- **"Real skin texture, no makeup filter."** A polished face makes the whole video read as an ad.
- **"No phone in the picture."** The video is what the phone sees, so the phone is never in it.
- **"does not resemble any celebrity or real public figure."** Video models refuse real people's faces, and you have no right to use one.

Check the picture before going on:

- one person, chest up, looking into the lens, an ordinary face with real skin
- the outfit from the appearance line, with no words or logos
- no phone, no text, no second person
- they look like the buyers, not like a model

Redraw a picture that fails. Do not hope the video model will fix it.

### The creator's voice

They speak in every shot, so describe the voice once and reuse the same words every time. Cover age, pitch, tone and accent:

```
Dev's voice: a man in his late twenties, medium-low pitch, quick and dry,
half laughing at himself, neutral Indian English accent.
```

## The product

The creator is generated. The product is not: it has to be the real one.

### One clean picture for each side the video shows

A video model can only show a product correctly from the sides it has a picture of. It makes up the rest. So list the views the video needs, and make one clean picture for each:

- the product as it is sold, when shoppers see the pack as part of it (a box, a jar, a pouch, a bottle),
- the product itself, out of the pack,
- the product in use, only when that looks different from the product alone (a light clipped onto a book, a tape on skin).

If no real photo shows a side, do not show that side in the video. Ask the user for a photo. This matters most in this format, because the product is held close to the lens and opened on camera.

For each view, make one clean studio picture from the real photos that show it:

```
A clean studio product photo of {product name} on a pure white background.
The product is centered and fills about 90% of the frame, in soft, even studio light.
Keep its shape, colors, label and text exactly as in the photos. Only the product, nothing else.
```

Why this step matters:

- **It removes people.** Product photos often include a model or a celebrity, and video models refuse real people's photos.
- **It removes clutter.** A listing's later photos are often infographics. If the image model refuses the full set, try the first photo by itself, which is usually the product alone.
- **It gives one look.** With one reference per view, the product is the same in every shot.

Check each clean picture against the real photo: the shape, every colour, and every word on the label. If a word changed, redo it. A wrong label is the fastest way to lose a buyer's trust.

### One line on how it really looks

For each view, write one line from the clean picture: what is actually printed, what colour each part actually is. The video prompt uses this line, never the words the script uses for the product.

```
Brightwick clip-on light: a matte white clip the width of two fingers, a short
bendy white neck, a flat oval lamp head, one round grey button on the clip, the
word brightwick in small grey lower-case letters along the neck.
```

### What not to ask for

- Do not write "label facing the camera" for a product that has no label. The model will invent one.
- Do not describe the product from memory. Describe it from the clean picture.
