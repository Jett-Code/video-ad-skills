# The character

There is one image to make in this format: the product as a character. Every shot is made from it, so a wrong label here is a wrong label in the whole video.

## What the character is

The real pack, exactly as it is, with three things added:

- a small face: two round eyes and a simple mouth,
- thin dark arms with small rounded hands,
- thin dark legs with small rounded feet.

Nothing else changes. It is drawn as stylised 3D animation, not as a photo, so the video reads as a cartoon and not as a strange real object.

## Which products this suits

- **Suits:** packaged goods with a blank spot on the pack. Bottles, tubes, jars, tins, boxes, cans, pouches, small appliances and gadgets.
- **Does not suit:** clothes, shoes, jewellery or anything worn. There is no pack, and a face on a shirt is a print, not a character.
- **Look for the blank spot first.** The face needs a patch of the pack with no label, no logo and no text. If the label wraps the whole pack and there is no plain cap, lid or shoulder to use, tell the user this format will not work well for this product.

## Start from a real photo

The character is made by editing the product's real photo. It is never drawn from a description.

- **Use the photo that shows the pack alone, from the front.** On a listing this is usually the first one. Later photos are often infographics.
- **If every photo has a person, a hand or clutter in it**, make one clean picture first, and use that as the photo:

```
A clean studio product photo of {product name} on a pure white background.
The product is centered and fills about 90% of the frame, in soft, even studio light.
Keep its shape, colors, label and text exactly as in the photos. Only the product, nothing else.
```

Why a photo and not words: an image model asked to draw "a green bottle of plant food" invents a bottle and a label. Asked to change a photo, it keeps the pack, its label and its words as the real ones.

## The character prompt

Give the image model the photo and this prompt, word for word, with the product's name filled in:

```
Turn this product into a character for a stylised 3D animated commercial: {product name}.
Keep the product itself exactly as in the photo: its shape, proportions, colors, label and every word printed on it.
Leave out everything in the photo that is not the product: words, badges and graphics around it, other objects and the background.
Add a small face (two round eyes and a simple mouth) on a blank part of the pack, never covering the label, the logo or any text. Add thin dark arms and legs with small rounded hands and feet.
It looks unimpressed: arms crossed, one eye half closed.
Only the character, full body, standing, centered, on a plain light grey background. No other text.
```

Why each line is there:

- **"Keep the product itself exactly as in the photo."** The viewer has to recognise the pack on a shop shelf afterwards. A redrawn label is a different product.
- **"Leave out everything in the photo that is not the product."** Listing photos carry badges, offer flashes and props. Without this line they become part of the character.
- **"On a blank part of the pack, never covering the label, the logo or any text."** A face over the label means the label gets redrawn around it, and redrawn text comes out misspelled.
- **"Two round eyes and a simple mouth."** This character speaks every line, so it needs a mouth. Keep the face that simple, so the pack stays the thing the viewer looks at.
- **"Thin dark arms and legs."** Thin limbs keep the pack as the body.
- **"Unimpressed: arms crossed, one eye half closed."** The character's whole manner in one pose: put out, not angry.
- **"A plain light grey background. No other text."** A clean reference, with nothing for the video model to copy except the character.

## Check the character against the photo

Put the two side by side and go through these before you make any video:

- [ ] the shape and proportions of the pack are the same
- [ ] every colour is the same
- [ ] every word on the label is there, spelled the same, in the same place
- [ ] the logo is unchanged
- [ ] the face is on a blank part and touches no label, logo or text
- [ ] two round eyes and a simple mouth, and no other features added
- [ ] thin dark arms and legs, small rounded hands and feet
- [ ] one character, full body, on a plain light grey background
- [ ] no badges, props or extra words carried over from the photo
- [ ] it looks like 3D animation, not a photo and not a flat drawing

Redo the image if any of these fail. Do not hope the video model will fix it. A wrong word on the label is the most common failure and the one that matters most.

Then show the user the character next to the real photo and wait for a yes.

## Describing the character in prompts

Write one description from the finished image, not from memory, and use the same words in every prompt:

```
Leafwell: the real Leafwell bottle as a small character. A squat dark green
plastic bottle about the height of a coffee mug, with a white screw cap and a
cream label across its upper half that reads LEAFWELL in dark green capitals
over a small leaf drawing. Two round eyes and a simple mouth on the plain green
below the label. Thin dark arms and legs with small rounded hands and feet.
```

- **Say what is really printed on it.** Do not write "label facing the camera" for a pack with no label. The model will invent one.
- **Give its real size against something familiar.** The size is what makes the place around it look big.
- **Say where the face is.** "On the plain green below the label" keeps it there.

## The voice

The product has one clear character voice that fits the product and the people who buy it. Dry and a little sassy. Describe it once and reuse the same words every time:

```
Voice: an adult, low to medium pitch, dry and unhurried, a little sassy, like a
flatmate who has noticed. Neutral accent.
```

- **Age, pitch, tone and accent.** Those four are what hold a voice steady from the first shot to the last.
- **Dry, never angry.** The feeling comes from the words and the pauses, not from volume.
- **Describe the sound.** Do not ask for the voice of a known actor or character. Video models refuse real names.

## The place

One place, the one where the product lives, drawn as a softly lit, slightly miniature 3D version of an ordinary real place. Write it once and use the same words in every prompt:

```
A white wooden shelf beside a window, in soft morning light. A tired fern in a
terracotta pot stands to the left of the bottle and towers over it. A small
brass watering can stands to the right. Dust on the shelf around the bottle's
feet. Everything is a softly lit, slightly miniature 3D version of a real home.
```

- **Ordinary, and a little neglected.** Dust, a forgotten receipt, the thing the owner uses instead.
- **Put the problem in the picture.** The fern that never gets fed stands right beside the bottle, so the product can look at it.
- **No readable text** on anything in the place: no other labels, no notes, no calendar. The only words in the picture are on the product.
- **No people.** At most, an adult's hand reaches past the product once.
