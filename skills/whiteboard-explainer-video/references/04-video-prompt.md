# The video prompt

LocalAds makes a Whiteboard Explainer as one take: a single prompt makes the whole video, up to 30 seconds, with its own cuts between angles and the narrator's voice in it. The model is given the finished board as a picture and draws its way to it.

The look, in one sentence, used in the Style block:

```
whiteboard explainer ad, filmed like a real phone video in a bright room
```

## One take

Attach the references in this order. The model numbers them in the order given.

1. The product's clean picture.
2. The finished-board picture.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

The example is a made-up product, the Pebble power bank, with the board plan from the board file.

```
【Characters】
Narrator: an off-screen voice, never seen. An adult man, medium pitch, friendly
and quick, neutral accent. He sounds like a friend talking a purchase through.

【Props】
The power bank corresponds to @Image1. A matte black pocket power bank with
rounded corners, the word "PEBBLE" in small grey letters on the front and four
white indicator dots. Keep its shape, colours, label and text exactly.

【References】
@Image2 is the finished whiteboard: a hand draws it in the take, part by part,
until it looks like this.

【Scenes】
The home office: a whiteboard on a wheeled stand in a real home office, with soft
daylight from a window on the left, a plain wall, the edge of a desk chair and a
plant behind it. The power bank stands upright on the right end of the pen tray.

【Event Script】
Stage 1: The board is empty. A close-up, straight on, framed on the top of the
board. A woman's right hand with a thin silver ring, a black smartwatch and a
light grey sweatshirt sleeve writes the title "PEBBLE POWER BANK" in black marker
at the top and underlines it in red, then writes two small notes under it in
black: "WHAT IT DOES?" and "WORTH IT?".
The narrator says in English, thinking out loud: {Okay, so the Pebble power bank:
what it does, what it costs, and is it worth it?}
Stage 2: Cut to a view from the left edge of the board, looking across its
surface at a sharp angle, with the middle left of the board in focus. The title
and notes from stage 1 are still on the board. The same hand writes the heading
"WHAT IT DOES" in green, then three notes under it in black: "10,000 MAH",
"2 PHONE CHARGES", "180 GRAMS". It draws a small battery icon in black and a red
arrow from the title down to the heading.
The narrator says: {Ten thousand milliamp hours. About two full phone charges, at
a hundred and eighty grams.}
Stage 3: Cut to a view from below, looking up at the board, framed on the middle
right of the board. Everything from stages 1 and 2 is still on the board. The
same hand writes the heading "WHAT IT COSTS" in green, then three notes under it
in black: "1,499 RUPEES", "CABLE INCLUDED", "1 YEAR WARRANTY". It draws a black
box around "1,499 RUPEES" and a green check beside "1 YEAR WARRANTY".
The narrator says: {It costs fourteen ninety-nine rupees, with a cable in the box
and a one-year warranty.}
Stage 4: Cut to a wide shot, straight on, the whole board in frame, with the
power bank on the pen tray. Everything from stages 1 to 3 is still on the board.
The same hand writes the heading "WORTH IT?" in red at the bottom, then two notes
in black: "PHONE DIES EARLY?" and "THEN YES", then the word "PEBBLE" in black
with a big green check, and a red arrow from "WHAT IT COSTS" down to "PEBBLE".
The narrator says: {If your phone dies before you get home, yes. The link is in
the description.}
The hand puts the marker down on the tray and leaves the frame. For the last
second and a half nobody speaks and nothing moves. The board now looks exactly
like @Image2.

【Style】
Whiteboard explainer ad, filmed like a real phone video in a bright room.
Natural, realistic hand movement.

【Audio】
Only the narrator and the natural sounds of the scenes: a marker squeaking on the
board.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad.
No subtitles. The only words on screen are the ones on the board, spelled exactly
as in @Image2.
```

### Why each part is there

- **The finished board as a reference, with those words.** "A hand draws it in the take, part by part, until it looks like this" tells the model the picture is where the video ends, not where it starts.
- **"The board is empty" in stage 1.** For the same reason.
- **"...is still on the board" in every later stage.** Everything drawn stays. Each stage has to say what it starts from.
- **"The same hand", and the hand described once in full.** So the ring, the watch and the sleeve do not change between angles.
- **Each angle written out, not just named.** "Low angle" alone can mean many things. "From below, looking up at the board, framed on the middle right" is one shot.
- **Every written word in double quotes, with its colour.** The quotes mark what is written. They are the same words, in the same order, as the board plan and the board picture.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **The silent second and a half, written into the last stage.** It gives the viewer time to read the finished board.
- **"No subtitles", not "no on-screen text".** The usual line for a video prompt forbids all text on screen. This format is made of written words, so forbid subtitles only and tie the allowed words to the board picture. (The wording of this last line is ours, borrowed from how LocalAds handles its chalkboard format.)
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **The product described from its picture.** Write what is really printed on it, not what the script calls it.
- **Write the prompt in English** even when the narration is in another language. The spoken words inside the braces stay in that language. The written words stay in English capitals.
- **Prices, numbers and symbols inside the braces are written the way they are said aloud.** On the board they are digits.

### Before you send it

- every line of the approved script is inside braces, word for word, in order
- every written word is inside double quotes with its colour, exactly as in the board plan
- stage 1 says the board is empty, and every later stage says what is still on it
- each stage has a different angle from the one before; the first is the close-up and the last is wide
- the last stage has the marker put down, the hand leaving and the silence
- both pictures are attached, product first, board second
- the total length is within the model's longest take

## The earlier way: frame by frame

Before one take, LocalAds made this format scene by scene, on a model that could only animate between a start picture and an end picture and could not remember the board. LocalAds no longer runs it this way, so treat it as a method in outline, not a tested recipe. It is here for anyone whose video model works from start and end frames.

Every frame is cut from the one finished-board picture, so the board cannot drift:

1. **Make the board's states.** For each scene, a picture of the board, straight on, with the later scenes' parts erased. The state before scene 1 is the empty board. The state after the last scene is the finished board itself.
2. **Give each scene a start frame and an end frame**: the state before its part and the state after its part, both seen from that scene's angle. Wide scenes use the states as they are.
3. **Animate from the start frame to the end frame**, with the hand drawing that scene's part.
4. **Record the narrator separately** and cut the clips to the voice with `scripts/assemble.py`.

The prompt that erases parts, with the finished board attached as image 1:

```
Image 1 is a photo of a whiteboard. Edit it: erase these drawings completely,
leaving that part of the board clean and white:
- {area}: {what was drawn there}
- {area}: {what was drawn there}
Keep everything else exactly the same: the same board, room, camera, framing and
light, and every other drawing and word stroke for stroke.
```

And for the empty board:

```
Image 1 is a photo of a whiteboard. Edit it: the board has nothing drawn or
written on it yet.
```

For the angle of each frame, use the descriptions in the angles table of the scenes file. The prompt that turned a state into an angled frame is not something we kept, so you will need to write and test your own.

Check each state against the finished board before using it: the parts that should remain must match stroke for stroke.

## What video models tend to refuse

Rewrite the scene instead of retrying the same prompt:

- real people's photos used as a reference, including a model in a product photo
- a line that tells the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names, studio names or artists' names used to describe the style
