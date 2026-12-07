# The storyboard grid

All nine frames are drawn in one image. That is the point of the format: an image model asked for nine separate pictures gives nine slightly different kettles in nine slightly different rooms. Asked for one picture holding nine frames, it gives one kettle in one room, nine times.

## What the grid holds

A 3 by 3 grid, read left to right, top to bottom:

- **Frames 1 to 7** are the first frames of your seven shots, in order.
- **Frames 8 and 9** are clean shots of the product alone. They fill the grid, and they give the video model two more looks at the real product.

Each frame is a vertical 9:16 still. Nine of those in a 3 by 3 grid make an image that is itself 9:16, so ask for a 9:16 image.

## The prompt

Attach the product's clean picture as the first reference. Then use this, with each shot's Frame text (not its Motion) filled in:

```
A storyboard for a cinematic, photoreal product commercial: a 3 by 3 grid of 9
frames, read left to right, top to bottom.
Every frame is a vertical 9:16 still of the same size, edge to edge, with no
borders, gaps, numbers, captions or text.
Photoreal. The same light, colors and product in every frame.
Image 1 is the product, {product name}. Keep its shape, colors and details exactly.

1. {the Frame of shot 1}
2. {the Frame of shot 2}
3. {the Frame of shot 3}
4. {the Frame of shot 4}
5. {the Frame of shot 5}
6. {the Frame of shot 6}
7. {the Frame of shot 7}
Frames 8 to 9 are clean shots of the product alone.
```

Why each line is there:

- **"Read left to right, top to bottom."** It fixes the order, so frame 4 is the start of the second row and not somewhere else.
- **"Edge to edge, with no borders, gaps, numbers, captions or text."** Left alone, an image model draws a storyboard the way a storyboard artist would: boxes, shot numbers and notes. The video model then copies those boxes and numbers into the film.
- **"The same light, colors and product in every frame."** This is the one-look rule, stated to the model.
- **"Keep its shape, colors and details exactly."** The grid is small. Without this line the product gets simplified.
- **Only the Frame text.** A still cannot show motion. Motion words in a frame give you blur.

## Check the grid

Look at it at full size before going on:

- nine frames, in three rows of three, all the same size
- no borders, no gaps, no numbers, no captions, no text between or inside the frames
- the product is the real product in every frame: shape, colours, parts, printed mark
- the light comes from the same side and has the same colour in every frame
- the setting is one kind of place
- each frame matches the shot it stands for, in the right position
- frames 8 and 9 are the product alone

Redraw a grid that fails. The take copies what it sees here, mistakes included.

**Show the grid to the user.** It is the first time they see the film's look, and changing it now costs one image. Changing it after the take costs a take.

## How the grid is used

The grid goes to the video model as a reference picture, with this line telling it what the picture is for:

```
A 3 by 3 storyboard grid, read left to right and top to bottom: the shots' order
and framing; take its compositions, not its frame borders.
```

- **"The shots' order and framing"** says what to take from it.
- **"Not its frame borders"** stops the model from making a film of a grid.

The take has seven stages, for the seven shots. Frames 8 and 9 are not shots.

## When not to use the grid

Do not attach the grid when a person is in the film. The grid would hold a drawn realistic face, and video models refuse a reference picture like that. LocalAds draws and attaches the grid only when nobody in the film is a person.

Without the grid, the take is directed by the written shots alone. Make the Frame text of each shot more exact to make up for it: say where the light comes from and what the background is, in every shot, in the same words.
