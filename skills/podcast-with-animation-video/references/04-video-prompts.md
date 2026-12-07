# Video prompts

Two routes. Pick by what your video model can do (see the table in SKILL.md).

The example below is for a made-up product, the Rinsewell, a shower filter. Its made-up product page says: "filters chlorine and limescale", "screws onto a standard shower arm", "one cartridge lasts up to three months". Maya and Dan are invented.

The two looks, used in both routes:

```
Bottom half: real video podcast recording

Top half: Glowing 3D explainer animation on a dark background, like a science
documentary: luminous shapes, slow camera moves, rich reds, ambers and cyans
```

## Route 1: one take

One prompt makes the whole split clip, with its own cuts and both voices. This is how LocalAds makes it now.

Attach the references in this order: the first person, the second person, then the product's clean picture.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Maya corresponds to @Image1; use only the face, hair and build, not the clothes
in the image. A woman of about 29, oval face, straight black hair to the
shoulders, brown skin, wearing a plain mustard sweater. She sits on the left
and looks to the right, toward Dan. Voice: late twenties, medium-high pitch,
bright and curious, neutral accent.
Dan corresponds to @Image2; use only the face, hair and build, not the clothes
in the image. A man of about 38, square face, short dark hair, trimmed beard,
olive skin, wearing a plain navy overshirt over a white tee. He sits on the
right and looks to the left, toward Maya. Voice: late thirties, low pitch, calm
and clear, neutral accent.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The Rinsewell corresponds to @Image3. A short chrome cylinder with a white band
around its middle and the word RINSEWELL printed small in grey on the band.
Keep its shape, colours, label and text exactly.

【Scenes】
The frame is split into two equal halves, one above the other, for the whole
video, with a clean straight line between them.
Bottom half, the podcast room: a small soundproofed booth with dark acoustic
foam, a desk microphone in front of each person, warm low light. Two fixed
close-up cameras, one on each person.
Top half, the animation: a dark background with glowing 3D shapes, like a
science documentary, in rich reds, ambers and cyans, with slow camera moves.

【Event Script】
Stage 1: Bottom half: close-up of Maya, camera fixed, leaning toward her
microphone, looking at Dan off camera. Top half: a chrome shower head glows
softly in the dark with a pale crust around its holes; the camera drifts closer.
Maya says with curiosity in English: {Okay, what is the white crust on my
shower head?}
Stage 2: Bottom half: cut to a close-up of Dan, camera fixed, pinching the air
as if holding a grain. Top half: clear water flows through a glowing pipe
carrying tiny bright specks; the pipe warms to amber and the specks clump into
a pale crust on its wall.
Dan says calmly: {Limescale. Your water carries dissolved rock. Heat it, and
the rock comes back out.}
Stage 3: Bottom half: cut to Maya's close-up, eyebrows up. Top half: droplets
fall from the shower head, each carrying a few bright specks.
Maya says: {Wait. I'm showering in rock?}
Stage 4: Bottom half: cut to Dan's close-up, a small nod. Top half: the same
pale crust grows over the heating coil inside a kettle.
Dan says: {Every day. It's the same stuff that furs up your kettle.}
Stage 5: Bottom half: cut to Maya's close-up, head tilted. Top half: the
crusted shower head turns slowly in the dark.
Maya says: {So how do you stop it?}
Stage 6: Bottom half: cut to Dan's close-up, turning one hand as if tightening
something. Top half: the Rinsewell turns onto a shower arm and sits between the
arm and the shower head.
Dan says: {I screwed a Rinsewell onto the shower arm.}
Stage 7: Bottom half: still on Dan. Top half: water full of bright specks flows
into the Rinsewell and comes out the other side clear.
Dan says: {It filters chlorine and limescale before the water reaches you.}
Stage 8: Bottom half: still on Dan, a small shrug. Top half: the Rinsewell
opens and a fresh white cartridge slides into it.
Dan says: {One cartridge lasts up to three months.}

【Style】
Bottom half: real video podcast recording. Natural, realistic acting; lips match
the words. Top half: glowing 3D explainer animation on a dark background.

【Audio】
Only the dialogue and the natural sounds of the room.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add these lines at the end, every time:

```
The frame stays split into the same two equal halves from the first frame to
the last. The bottom half is always a close-up of one person only, looking at
the other person off camera, never into the lens. The top half is always
animation that shows what is being said: no people talking, no faces in
close-up, and no text, letters, numbers or logos anywhere.
The space along the line between the halves stays clear.
It ends on the last line, with no closing shot.
```

### Why each part is there

- **The split described once, in Scenes, and again at the end.** If it is only inside the stages, the model drops the split for a stage and goes full frame.
- **"Bottom half" and "Top half" in every stage.** Each spoken line is tied to the picture that explains it.
- **"Use only the face, hair and build, not the clothes."** A portrait from a library comes in its own clothes.
- **Seat and eyeline in the Characters block.** Left looks right and right looks left in every cut.
- **Stages without timestamps.** Give the order and let the model pace it.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud.
- **One speaker per stage, and that speaker is the one on screen.**
- **"No text, letters, numbers or logos anywhere."** Explainer animation pulls a model toward labels and arrows with words on them. They come out misspelled.
- **The space along the seam stays clear.** The captions go there.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune.
- **Write the prompt in English** even when the two people speak another language. The words inside the braces stay in that language.

### Before you trust it

Look at the first take frame by frame before you plan around this route. If the split wanders, the halves swap, or a face shows up above, go to route 2 instead of retrying.

## Route 2: two clips per shot

LocalAds made this format this way before it moved to one take. Each shot is two clips, made separately and stacked. The room is a real photo, and each half is exactly what you asked for. The cost is twice the clips, and voices that can drift from clip to clip.

### 2a. Build the two camera stills

One still per seat, made from a real podcast photo with your person swapped in. The prompt and the rules are in the people and room file.

### 2b. The close-up clip (9:16, with speech)

One per shot, with the person's still as the first frame. Refer to the person by their label, never by name:

```
A {seconds}-second clip from a real video podcast recording, filmed by a fixed camera.
Use the image as the starting frame. Keep its room, light, colour, grain and
framing: it is real camera footage, not a render. The camera doesn't move.

{how they say it or react, with the name replaced by the label} They talk to the
other person, who is off-camera, and never look into the lens.
Only this one person is ever in the shot; the other person never appears.

Dialogue in {language}:
[0-6s] the man in the navy overshirt (on the right) (late thirties, low pitch,
calm and clear, neutral accent): "Limescale. Your water carries dissolved rock.
Heat it, and the rock comes back out."

Additional Instructions:
- Don't speak anything else apart from the Dialogues instructed above
- No music. No subtitles or text.
- One continuous shot, no cuts.
- This is one of multiple scenes being generated, don't try to put a video closure shot at the end
```

For a reaction shot, replace the dialogue block with:

```
No dialogue. They listen and react with small, natural movements, mouth closed.
```

Leave the "Top half:" sentence out of this prompt. It belongs to the animation.

### 2c. The animation clip (16:9, silent)

One per shot, the same length as its close-up, made wide:

```
A {seconds}-second animation for the top half of an explainer video. Glowing 3D
explainer animation on a dark background, like a science documentary: luminous
shapes, slow camera moves, rich reds, ambers and cyans.

{the shot's top-half sentence}

Additional Instructions:
- No people talking, no faces in close-up, no speech. Only quiet ambient sound.
- No text, letters, numbers or logos anywhere.
- The main subject stays in the middle of the frame.
- One continuous shot, no cuts.
```

When the top half shows the product, attach its clean picture and add this line after the first:

```
The image is the product, {product name}. Keep its shape, colors and label exactly.
```

Attach the picture only for shots that show the product. A product picture attached to every shot puts the product in every shot.

### 2d. Stack the two clips

For each shot, put the animation on top and the close-up below. Replace 6 with the shot's length in seconds:

```
ffmpeg -v error -y -i top.mp4 -i talk.mp4 -filter_complex "[0:v]scale=1080:960:force_original_aspect_ratio=increase,crop=1080:960,setsar=1,fps=24,tpad=stop_mode=clone:stop_duration=6,trim=duration=6[t];[1:v]scale=1080:-2,crop=1080:960:0:'min(ih-960,ih*0.12)',setsar=1,fps=24[b];[t][b]vstack=inputs=2,format=yuv420p[v]" -map "[v]" -map "1:a?" -t 6 -c:v libx264 -preset veryfast -crf 20 -c:a aac -movflags +faststart shot-02.mp4
```

What it does:

- **Top:** the wide animation is scaled to fill 1080 by 960 and its sides are trimmed. If it is shorter than the shot, its last frame is held.
- **Bottom:** the close-up is scaled to 1080 wide, and a 960-tall slice is kept, starting 12% from its top. That slice keeps the face and the microphone and drops the desk.
- **Sound:** only the close-up's. The animation's sound is thrown away.

`scripts/assemble.py` cannot stack. Stack each shot with this command first, then give the stacked clips to the script.

### Why the lines in these prompts are there

- **"It is real camera footage, not a render."** Without it the model repaints the still in its own smoother style.
- **The label, the seat and the voice in front of every line.** The voice description, repeated word for word, is what holds the voice steady between clips.
- **"Only this one person is ever in the shot."** A model once walked the second person into a close-up.
- **"Don't speak anything else."** Without it, clips ended with the voice adding words of its own.
- **"Don't try to put a video closure shot at the end."** Each clip otherwise ends on its own goodbye.
- **"No people talking, no faces in close-up" in the animation.** A second face above pulls the eye from the speaker, and a mouth that moves above will not match the voice below.
- **"The main subject stays in the middle."** The sides are trimmed in the stack.

How you mark a picture as the first frame or as a reference depends on the model. On Gemini Omni the close-up prompt began with `[# Sources <FIRST_FRAME>@Image1]` and the animation prompt with `[# References <IMAGE_REF_0>@Image1]`.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- a realistic face as a reference image, unless the service has approved that portrait
- real people's photos, and anyone famous
- a person telling the viewer to click or tap, especially next to a price
- pain words, realistic wounds, and shots that focus on a body
- anyone who could be read as a child
- show names, brand names or presenters' names used to describe the style
