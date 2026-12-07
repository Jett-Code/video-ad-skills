# Talking shots and cutaways

Split the approved script into shots before you write the video prompt. There are only two kinds.

## Talking shot

The creator holds the phone at arm's length and talks into it. One continuous selfie take.

- **Framing:** chest up, face in the upper half, looking into the lens, the phone held at arm's length. Handheld, so the frame moves a little.
- **The product is in their other hand** whenever the line is about it, held up near their face or chest where its name can be read.
- **Length: as long as the line, and no longer.** Use `words / 2.8 + 0.6` seconds, rounded, between 4 and 10. A video model fills the rest of a longer shot with a person sitting there silent, staring at the lens.
- **The lips match the words.**

## Cutaway

A close-up of the product, or of hands using it. No face.

- **Framing:** the product fills most of the frame, on a table or in the hands.
- **The creator keeps talking, off-screen.** List only the product as on screen. If the creator is not listed as on screen, the video model does not look for a mouth to put the voice on.
- **One action:** open it, clip it on, press the button, pour it, spread it.
- **Length:** what you write for it, usually 5 or 6 seconds. Its line runs at about 2.5 words a second with a quiet second at the end, so 6 seconds holds at most 12 words.

## The order

1. **Shot 1 is a talking shot with the product in hand.** The first line starts at second 0. The first frame already has the face and the product in it.
2. **The problem,** on a talking shot, in the creator's own words.
3. **Cutaways** that show the product up close, opened and used.
4. **The last shot is a talking shot with the call to action,** the product held next to the face.

Follow the user's choice for cutaways. The default is product close-ups between talking shots. For 30 seconds, one order that fits is: talk, talk, cutaway, cutaway, talk.

## Rules for splitting

- **Short takes: 5 to 8 seconds.** No shot is shorter than 4 seconds or longer than 10. A 26 to 30 second video is about 5 shots.
- **Keep every spoken line word for word, in order.** Splitting is not editing. Split a long speech between shots at a natural pause.
- **One speaker at a time,** and here there is only one.
- **The seconds add up** to the length the user asked for.
- **Every shot is in the same place, in the same outfit.**

## What to write for each shot

```
Shot 3   6 seconds   Cutaway
Place:   Dev's bed at night (same as shot 1)
Shot:    Close-up from above of two hands and an open paperback on a duvet
Action:  One hand clips the Brightwick light onto the top of the book's back
         cover and presses the button. A warm light falls on the page.
On screen: the product
Line:    Dev (off-screen): "This is the Brightwick clip-on one, it just clips onto the book."   (starts at 0.2 s)
Sound:   a small plastic click, a page rustling
```

```
Shot 5   6 seconds   Talking shot
Place:   Dev's bed at night (same as shot 1)
Shot:    Selfie at arm's length, chest up, handheld
Action:  Dev holds the light up beside his cheek, glances at it, then back at
         the lens with a half smile, and gives a small shrug.
On screen: Dev, the product
Line:    Dev: "Honestly, way better than I expected. Link's in the description if you read in bed too."   (starts at 0.2 s)
Sound:   the quiet room, a duvet rustling
```

- **Place:** describe it once, and use the same words every time. Changed words give a changed room.
- **Action:** what moves. It should start at once.
- **Line:** mark every cutaway line as off-screen.
- **Sound:** the small real sounds of the place. Never music here.

## Composing for captions and for phones

- **The face in the upper half of the frame.**
- **Keep the band about two thirds of the way down calm:** a plain T-shirt, a duvet, a table top. The captions sit there, below the chin.
- **Do not hold the product in that band.** Hold it beside the face, or above the chest.
- **Keep the bottom fifth and the right edge free of anything that matters.** The app's own buttons and text cover them.

## Words inside the picture

None, except the product's own label, which comes from its reference picture and must not change. No signs, no phone screens with text, no words on clothes. Captions are added in the cut, where they are spelled right.

## A check before you move on

- [ ] every script line appears, word for word, in exactly one shot
- [ ] every shot is a talking shot or a cutaway
- [ ] shot 1 is a talking shot with the product in hand, and its line starts at second 0
- [ ] the last shot is a talking shot with the call to action and the product next to the face
- [ ] every talking shot is as long as its line (words / 2.8 + 0.6), no longer
- [ ] every cutaway lists only the product as on screen, and its line is marked off-screen
- [ ] the seconds add up to the asked length
- [ ] every shot is in the same place and outfit, described in the same words
- [ ] no shot asks for words in the picture
