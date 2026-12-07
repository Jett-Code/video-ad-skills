# The two people and the room

The bottom half only works if it could be mistaken for real podcast footage. Two things give a fake away: a face that changes between cuts, and a room that looks drawn.

## The two people

Write these for each person, and use the same words everywhere:

- **Appearance:** age, face, hair, skin tone, and plain, everyday clothes with no logos, as a real person at a podcast desk would wear.
- **Voice:** age, pitch, tone and accent, so they sound the same in every shot.
- **Label:** a short way to point them out on screen by how they look, different for each: "the woman in the mustard sweater", "the man in the navy overshirt".
- **Seat:** the first person sits on the left, the second on the right. The left seat looks right, the right seat looks left, toward each other.

```
Maya: a woman of about 29, oval face, straight black hair to the shoulders,
brown skin, a plain mustard sweater.
Voice: late twenties, medium-high pitch, bright and curious, neutral accent.
Label: the woman in the mustard sweater. Seat: left.

Dan: a man of about 38, square face, short dark hair, trimmed beard, olive skin,
a plain navy overshirt over a white tee.
Voice: late thirties, low pitch, calm and clear, neutral accent.
Label: the man in the navy overshirt. Seat: right.
```

Why the label: when a clip is made from a picture, the model knows people by how they look, not by name. "Dan nods" means nothing to it. "The man in the navy overshirt nods" does.

## The face question

Sort this out before you draw anyone. It decides whether your clips get made at all.

Many video models refuse a reference image that shows a realistic face. Seedance refused every realistic face we gave it unless the portrait was already registered in the provider's own asset library. So LocalAds does not draw the people in this format. It keeps a small set of portraits in that library and casts each character from it.

How LocalAds picks a portrait for a character:

- the same gender,
- within about 10 years of the character's age,
- the same ethnicity or region when the script states one, and otherwise someone who looks like a typical customer in the countries the brand sells in,
- a look that suits the role,
- each portrait plays at most one person in a video.

The prompt then tells the model to use only the face, hair and build from the portrait, not the clothes. The clothes come from the appearance line.

What you can do, in the order to try:

1. **Your video service's own people.** If it has a library of approved portraits or lets you register your own, cast from there with the rules above.
2. **A real adult who has agreed.** A photo of a person who gave written permission, where the service's rules allow it.
3. **A portrait you generate.** Use the prompt below. Some models accept a generated face as a reference. Seedance did not accept ours.
4. **No picture at all.** Describe each person in words only. Inside one take the model usually keeps a described person the same from cut to cut. Shot by shot it will not, so this option is for the one-take route only. We have not tested it.

Never use a photo of a celebrity or of anyone who has not agreed.

### The portrait prompt

One image per person:

```
A candid, realistic photo of an everyday person: {appearance line}
An original person who does not resemble any real or famous person.
Waist up, facing the camera, in soft daylight, on a plain light grey background.
Only the person: no microphone, desk or other props. No text or logos.
```

Only the person, with no microphone or desk, so that when the person is placed into the room they bring no props of their own.

Check each portrait: an adult, plain clothes with no logo, no text, nobody recognisable.

## The room

Pick one room to suit the people and the story. These seven read as real podcasts:

| Room | What is in it |
|---|---|
| Bright room | Daylight, a wooden screen, desk mics on stands, mugs and notes on the desk |
| Dark shelf | Dark studio, boom-arm mic, a shelf with frames behind, a laptop at the desk |
| Soundproof booth | Small booth with dark acoustic foam, a desk mic, a monitor in the foreground |
| Blue foam | Studio with blue acoustic foam, boom-arm mic, headphones on |
| Dark table | Dark, minimal studio: armchair at a black table, a plant, a camera on a tripod in view |
| Brick corner | Home corner with a white brick wall, a ring of soft light, a boom-arm mic, sitting relaxed |
| Creator desk | A white desk at home with a laptop and a big condenser mic, headphones, pinned notes behind |

Describe the room once and reuse the same words in every prompt. Changed words give a changed room.

### One take

Describe the room in the prompt's Scenes block and let the model build it.

### Shot by shot: start from a real photo

Rooms that an image model invents always looked AI-made to us. What worked was starting each camera from a real podcast photo and changing only the person.

1. **Find one or two real photos** of a single person at a podcast microphone in the room you picked. Use a stock library whose licence allows this, or the user's own photos. Pick photos with no readable writing in them.
2. **Check which way the person looks.** The left seat must look right and the right seat must look left. If you have one photo for both seats, mirror it for one of them. If the person looks straight ahead, use it as it is for both.
3. **Swap your person in**, one still per seat, with the real photo first and the portrait second:

```
Image 1 is a real photo from a podcast recording. Image 2 is a person.
Replace the person in image 1 with the person in image 2: their face, hair,
skin tone and build, and the clothes they wear in image 2, not the clothes in
image 1. Keep the pose, the gesture and where they look exactly as in image 1.
Change nothing else: the same room, microphone, objects, framing, light, colour,
grain and focus. The result must look like the same untouched real photo, not a
render. No text.
```

These two stills are the first frame of every close-up, so the room, the seats, the light and the faces hold from cut to cut.

Only the upper part of each close-up is kept, because it fills just the bottom half of the finished frame. Choose photos where the face sits high in the picture and the microphone is close to it, so both survive the crop.

Check each still next to the real photo: the same grain and light, no new objects, the person looking toward the other seat, and a face that matches the portrait.

## The product

The product can appear in both halves:

- **Below, on the desk.** A physical product someone would bring along stands on the desk in front of the person on the right, at its real size. An app, software or a service is never on the desk.
- **Above, in the animation.** When a top-half sentence shows the product working, the animation gets the product's clean picture as its reference.

For a physical product, make one clean picture first and use it as the product's reference everywhere:

```
A clean studio product photo of {product name} on a pure white background.
The product is centered and fills about 90% of the frame, in soft, even studio light.
Keep its shape, colors, label and text exactly as in the photos. Only the product, nothing else.
```

This removes people and clutter from the listing photos, which video models refuse or copy. If the image model refuses the full set of photos, try the first photo alone: later photos are often infographics.

Shot by shot, add the product to the right seat's still by giving the clean picture as a third image and adding these lines to the swap prompt:

```
Image 3 is the product, {product name}.
The product from image 3 stands on the desk in front of them, at its real size,
looking exactly as in image 3.
```

Check the label on the desk against the real photo, word by word. A wrong label is the fastest way to lose a buyer's trust.
