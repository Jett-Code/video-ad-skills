# The cast and the product

Found footage is live action. The people have to look like real people of the right era and place, and the product has to be the real product.

## The people on camera

Write one appearance line per person: their look as a real person. Give the age, the face, the hair, and clothes that fit the era and place of the footage. Use the same line everywhere.

```
The studio host: a man in his 50s with a neat side parting, a thick moustache,
a brown suit with wide lapels and a wide striped tie.
The street host: a woman in her 30s with big permed hair, a bright blue blazer
with shoulder pads, holding a foam-covered microphone.
```

Then one voice line per person who speaks, so they sound the same in every scene: age, pitch, tone and accent.

```
The studio host's voice: 50s, low, smooth and a little amused, neutral accent.
```

### The cast picture prompt

One picture per person who is seen. Use this, with the appearance line filled in:

```
A realistic photo of a person: {appearance line}
An original person who does not resemble any real person or celebrity.
One person, full body, facing the camera, on a plain light grey background. No text.
```

Check each picture before going on:

- one person, full body, plain background, no text
- the hair and clothes belong to the era of the look
- the person is clearly an adult
- the face does not look like anyone famous

### When the video model refuses a face

Many video models refuse a reference picture that shows a realistic face, even an invented one. Seedance does. LocalAds gets past this by casting every person from a small set of portraits that its video provider has already approved.

If your model refuses your cast picture:

- **Check whether your provider has its own approved portraits** (some call them virtual people or an asset library). Pick the closest match in gender, age and look. Tell the prompt to take only the face, hair and build from the portrait, and write the clothes yourself, because the portrait's clothes will not fit a 1980s TV studio.
- **Or leave the picture out** and describe the person in the prompt, in the same words every time. Give each person one strong, different feature (a moustache, a yellow raincoat) so the model does not blend them.
- **Never send a real person's photo.**
- **Never attach a personal name to a picture.** A picture sent with a name like a real person's was refused every time. This is one more reason for role names.

The cast pictures are still worth making when the model refuses them: they are how you and the user agree on what each person looks like.

## The people who are only heard

The person filming (camcorder), the people in the car (dashcam) and the narrator (security camera, and every look's last scene) have no picture. Describe each voice once and reuse the words:

```
The person filming: off screen, never seen. A woman in her 30s, warm, laughing
easily, neutral accent.
Narrator: off screen, never seen. A calm adult voice, medium pitch, friendly and
plain.
```

Say "off screen, never seen" every time. Without it the model gives the voice to whoever is on screen.

## The product

It is the one thing in the video that must be exactly right.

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
- **It gives one look.** With one reference, the product is the same in every scene.

Check the clean picture against the real photo: the shape, every colour, and every word on the label. If a word on the label changed, redo it.

### In the footage and after it

- **In the footage, the product is seen in use.** In the TV show look, the people on the street wear, use or hold it.
- **Describe the product from its clean picture**, not from memory: what is actually printed on it, what colour the lid actually is.
- **Old footage and a new product is fine.** A product that did not exist in the 1980s in a 1980s TV show is part of the joke. Do not redraw the product to look old.
- **Do not write "label facing the camera" for a product that has no label.** The model will invent one.
- **The last scene shows the product alone**, on a simple background, clean and sharp. This is the frame the buyer remembers, so it is the frame to check hardest.
