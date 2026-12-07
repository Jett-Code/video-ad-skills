# The video prompt

LocalAds makes a Chalkboard Explainer as one take: a single prompt makes the whole video, up to 30 seconds, with the narrator's voice in it. The voice is the same from start to finish because it is one recording, and the model paces the drawing to the words.

The look, in three words, used in the Style block:

```
hand-drawn explainer ad
```

## One take

Attach one reference: the product's clean picture. It is @Image1. There are no character pictures, because the hand is not a character.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

The example is a made-up product, the Marka Bottle: a one-litre steel bottle with five time marks down its side.

```
【Characters】
Narrator: an off-screen voice, never seen. An adult woman, medium pitch, calm and
warm, unhurried, neutral accent. She sounds like a friend who knows the subject.

【Props】
The bottle corresponds to @Image1. A brushed steel bottle with a black screw cap
and five white time marks printed down one side: 8, 10, 12, 2, 4. Keep its shape,
colours, label and text exactly.

【Scenes】
The board: a green chalkboard lying flat fills the whole frame, filmed from
directly above by a fixed camera.

【Event Script】
Stage 1: The board is clean. One adult hand in a plain dark grey sleeve writes
"FORGOT WATER?" big at the top of the board in white chalk, in the first second.
Then it draws a simple empty glass under the words.
The narrator says calmly in English: {It is four p.m. How much water have you
had today?}
Stage 2: The board is clean. The same hand draws a simple clock face and a
question mark beside it in white chalk, then writes "NO REMINDER" under them in
yellow chalk.
The narrator says: {You do not skip water on purpose. Nothing reminds you.}
Stage 3: The board is clean. The same hand draws five short lines, one under the
other, in white chalk, with a small arrow pointing down beside them, then writes
"5 MARKS" beside the arrow in yellow chalk.
The narrator says: {The fix is small. Five marks, one for every two hours.}
Stage 4: The board is clean. The same hand draws the five short lines again in
white chalk and ticks each one with a red check mark, then writes "SIP TO LINE"
under them in white chalk.
The narrator says: {Drink down to the line. Then get on with your day.}
Stage 5: The board is clean. The same hand lays the real bottle from @Image1 in
the middle of the board, time marks facing up, then draws short rays around it in
yellow chalk. The bottle is not drawn. It is the real bottle.
The narrator says: {This is the Marka Bottle. The link is in the description.}

【Style】
Hand-drawn explainer ad. Natural, realistic hand movement.

【Audio】
Only the narrator and the natural sounds of the scenes: chalk scratching on the
board.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad.
```

Then add these lines at the end, every time. They win over anything above them:

```
A green chalkboard lying flat fills the whole frame, filmed from directly above by
a fixed camera in one continuous shot with no cuts.
One adult hand in a plain dark grey sleeve draws and writes fast in white chalk,
with yellow and red chalk for accents. Chalk scratching sounds.
No subtitles. The only words on screen are the ones the hand writes, spelled
exactly as quoted.
```

### Why each part is there

- **The narrator in the Characters block, named as off screen and never seen.** Only the hand may be on screen. An unnamed voice invites the model to show who is speaking.
- **No picture for the hand.** The hand is not a cast member. The sentence about the sleeve describes it, and it is repeated so the hand stays the same.
- **"The same hand" and "The board is clean" in every stage.** The model does not remember the stage before. Each stage has to say what it starts from.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud. Anything outside them is direction.
- **Every written word in double quotes.** The quotes mark what is written on the board. The last line of the prompt tells the model that nothing else may be written.
- **"No subtitles", not "no on-screen text".** The usual line for a video prompt forbids all text on screen. This format is built on a few written words, so forbid subtitles only, and say which words are allowed.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **The product described from its picture.** Write what is really on the bottle, not what the script calls it.
- **"The bottle is not drawn. It is the real bottle."** The product is never drawn. Say so in the last stage, because every stage before it was a drawing.
- **Write the prompt in English** even when the narration is in another language. The spoken words inside the braces stay in that language. The written words stay in English capitals.
- **Prices, numbers and symbols inside the braces are written the way they are said aloud.**

### Before you send it

- every line of the approved script is inside braces, word for word, in order
- every written word is inside double quotes, in capitals, exactly as approved
- no stage writes more than three words
- every stage says the board is clean and the hand is the same
- the product is in the last stage only, tied to @Image1
- the three closing lines are at the end
- the total length is within the model's longest take

## If your model cannot do one take

LocalAds does not make this format scene by scene, so what follows is untested. It is the same recipe cut into pieces, and it fits because every scene already starts on a clean board.

1. **Record the narrator first**, in one go, with a voice model. Use the same voice description as above. Measure each line's real length on the recording: those lengths are how long each clip has to be.
2. **Draw one start picture** and use it for every clip: the clean green chalkboard from directly above, filling a 9:16 frame, with nothing on it and no hand in it.
3. **Animate one clip for each scene** from that start picture, a second longer than its line. The prompt is the two board-and-hand sentences, then what the hand draws and writes in that scene, then "No speech, no voices, no music. No subtitles. The only words on screen are the ones the hand writes, spelled exactly as quoted."
4. **For the last scene**, attach the product's clean picture as well and say that the hand lays the real product on the board.
5. **Cut the clips to the voice** with `scripts/assemble.py`, with the recording as the plan's `voice`.

Read every written word in every clip before you cut them together.

## What video models tend to refuse

Rewrite the scene instead of retrying the same prompt:

- real people's photos used as a reference, including a model in a product photo
- a line that tells the viewer to click or tap, especially next to a price
- pain words, and drawings or shots that focus on a body
- anyone who could be read as a child
- brand names, studio names or artists' names used to describe the style
