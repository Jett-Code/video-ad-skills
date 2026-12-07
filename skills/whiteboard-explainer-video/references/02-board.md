# The board

The finished board is drawn first, as one picture, before any video is made. The video then shows a hand drawing its way to that picture.

Why it is done in this order:

- **A video model does not remember the board from one shot to the next.** Given a picture of the finished board, it has something fixed to draw towards.
- **A picture can be fixed. A video cannot.** A misspelled word on the board picture costs one edit. The same word in the video costs a whole retake.
- **The user can judge the video before it exists.** The board is what the video ends on. If the board is right, most of the video is right.

## Plan the whole board first

The finished board is a tidy one-page summary with nothing overlapping. That only happens if every scene is given its own area before anything is drawn.

### Areas

Use plain names: top, top left, top right, middle left, middle, middle right, bottom left, bottom, bottom right. One scene, one area. For four scenes a layout that works is:

| Scene | Area | Holds |
|---|---|---|
| 1 | top | the title and one or two small notes |
| 2 | middle left | the first question's answer |
| 3 | middle right | the second question's answer |
| 4 | bottom | the verdict: the product's name with a green check, or the call to action |

### What goes in each part

- **A heading of 1 to 3 words.**
- **2 to 4 short notes of at most 4 words each**: numbers, facts, a tiny list.
- **1 to 3 simple doodles**: arrows linking to earlier parts, checks, crosses, boxes, small icons, a mini chart.
- **Scene 1 is the exception**: the title (the topic in 1 to 3 words) at the top, with 1 or 2 small notes under it.

The rules for every word:

- **In quotes, in the plan and in every prompt.** What is not in quotes is not written.
- **In English capitals**, even when the narration is in another language.
- **Each with its colour**: black, green or red. Three markers, no more. A simple habit: black for notes, green for headings and anything good, red for emphasis and warnings.
- **Numbers only from the product page.**

### How full

The board ends up dense, like a full page of study notes: about 15 to 25 short notes in all, in small writing, filling the board. A board with four lonely headings looks like a slide, not like someone thinking.

If you are short of notes, look at the product page again for facts you left out. Do not pad with opinions or invented numbers.

### Write the plan as a table

One row per scene, in order. This table is used three times: in the board picture, in the video prompt, and in the checks.

```
| Scene | Angle                    | Area         | What the hand draws there |
|-------|--------------------------|--------------|---------------------------|
| 1     | Close-up                 | top          | The title "PEBBLE POWER BANK" in black, underlined in red. Under it, two small notes in black: "WHAT IT DOES?" and "WORTH IT?" |
| 2     | Side angle from the left | middle left  | The heading "WHAT IT DOES" in green. Three notes in black: "10,000 MAH", "2 PHONE CHARGES", "180 GRAMS". A small battery icon in black. A red arrow from the title down to the heading. |
| 3     | Low angle                | middle right | The heading "WHAT IT COSTS" in green. Three notes in black: "1,499 RUPEES", "CABLE INCLUDED", "1 YEAR WARRANTY". A black box around "1,499 RUPEES". A green check beside "1 YEAR WARRANTY". |
| 4     | Wide                     | bottom       | The heading "WORTH IT?" in red. Two notes in black: "PHONE DIES EARLY?" and "THEN YES". The word "PEBBLE" in black with a big green check. A red arrow from "WHAT IT COSTS" down to "PEBBLE". |
```

The angles are explained in the scenes file. The last scene's angle is always Wide.

Choose words a model can spell: short and common. "CABLE INCLUDED" is safer than "USB-C CABLE INSIDE".

## The product's clean picture

Make one clean studio picture of the product from its real photos. It goes into the board picture and into the video prompt.

```
A clean studio product photo of {product name} on a pure white background.
The product is centered and fills about 90% of the frame, in soft, even studio light.
Keep its shape, colors, label and text exactly as in the photos. Only the product, nothing else.
```

- **It removes people.** Product photos often include a model or a celebrity, and video models refuse real people's photos.
- **It removes clutter.** A listing's later photos are often infographics. Use the first photo. If the image model refuses the full set, try the first photo by itself.
- **It gives one look.** The product is the same on the board picture and in the video.

Check it against the real photo: shape, every colour, every word on the label.

## The finished-board picture

One image, 9:16, with the product's clean picture attached as image 1. Use this prompt, with the plan filled in. This wording was picked from a side-by-side of five versions because it looked the most like a real photo.

```
Image 1 is the product, {product name}.
A candid, unedited photo taken on a smartphone, vertical 9:16, of a whiteboard on a
wheeled stand in a real home office. Shot from standing height, slightly off-center
and a little tilted, the whole board in frame.
Soft daylight from a window on the left makes a gentle glare streak across the
glossy board. Behind it: a plain wall, the edge of a desk chair and a plant. The
board's aluminium frame has small scuffs; faint grey ghost marks of old erased
writing show on the surface.
The board is densely filled, edge to edge, with small hand-drawn dry-erase marker
notes in black, green and red, like a full page of study notes: little empty space,
small writing, arrows linking related notes. The handwriting is a real person's
quick marker writing: uneven letter sizes, slight slant, strokes that thin and
streak where the marker runs dry. Doodles are quick and a little wobbly.
What is on the board, by area:
- {area of scene 1}: {what the hand draws there}
- {area of scene 2}: {what the hand draws there}
- {area of scene 3}: {what the hand draws there}
- {area of scene 4}: {what the hand draws there}
Every word is spelled exactly as written above. Nothing else is written. No people,
no hands. No other text or logos.
The product from image 1 stands upright on the right end of the pen tray, at its
real size, looking exactly as in image 1. Markers and a worn felt eraser lie on the
tray.
```

If there is no product picture, leave out the first line and the sentence about the pen tray, and keep "Markers and a worn felt eraser lie on the tray."

What the details are for:

- **"candid, unedited photo taken on a smartphone", "slightly off-center and a little tilted".** A perfectly square, evenly lit board reads as a graphic. This format has to look filmed.
- **The glare streak, the scuffs, the ghost marks of old writing.** These are what a real whiteboard has and a drawn one does not.
- **"uneven letter sizes, slight slant, strokes that thin and streak".** Without it the model prints a neat font.
- **"Every word is spelled exactly as written above. Nothing else is written."** So the model adds no notes of its own to fill a corner.
- **"No people, no hands."** The hand belongs to the video.
- **The product on the pen tray, at its real size.** It is in the last, wide shot without anyone having to bring it in.

### Check the board, then fix it by editing

Read every word on the picture, letter by letter, against the plan. Then check:

- each part is in its own area and nothing overlaps
- each word has the colour the plan gives it
- no extra words, logos or scribbles
- the product is on the right end of the pen tray, upright, and matches its clean picture

Fix a mistake by editing the picture, not by drawing it again from nothing. A new board would move everything else. Give the board picture to the image model with:

```
Edit this image: {what to change, for example: in the middle right, the note reads
"1 YEAR WARANTY"; change it to "1 YEAR WARRANTY" in the same black handwriting}
Keep everything else exactly the same.
```

One instruction per edit. Check the whole board again after each one, because an edit can disturb a neighbour.

Then show the board to the user and wait for a yes.

## The hand

The hand is not a cast member and has no picture. Describe it once and use the same words in every stage of the video prompt, so it does not change between shots. A description LocalAds has used:

```
a woman's right hand with a thin silver ring, a black smartwatch and a light grey
sweatshirt sleeve
```

The ring, the watch and the sleeve are there on purpose: three small fixed details give the model something to keep the same.

## The narrator

Not seen, and has no picture. The script file shows how to describe the voice once and reuse the same words.
