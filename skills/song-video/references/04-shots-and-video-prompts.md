# Shots and the video prompt

The video is made silent. Nobody speaks, nobody sings, and no mouth moves in time with anything. The song goes on afterwards.

The look, in one sentence:

```
3D animated music video for a commercial, like an animated feature film
```

## One shot per line

You already have the list from the lyrics step: a shot of 4 to 6 seconds for every line, the last one 6. Now write each shot fully.

```
Shot 3   4 seconds   starts at 0:10
Line sung over it: "Hush Cup, Hush Cup, keeps it hot"
Place:   the train carriage (same as shot 1)
Shot:    close on Maya's hands, camera still
Action:  Maya lifts a Hush Cup out of her tote bag and turns it so its name
         faces the camera. Steam curls from under the lid.
On screen: Maya, the product
Sound:   the train's hum, a soft click of the lid
```

- **One single shot per line.** No cuts inside it, and no montage of several moments. A line is too short to carry more than one picture.
- **Act out the line.** If the line says the coffee went cold, the picture shows the sip and the face. Do not illustrate around it.
- **Start the action at once.** The line is sung from the first moment of the shot, so the picture has to be in the middle of things from its first frame.
- **Place:** describe each place once, and use the same words every time it returns.
- **Shot:** the framing and what the camera does.
- **Sound:** the small real sounds of the place. They sit quietly under the song and make the world feel real. Never music, and never a voice.
- **The product is in at least the last two shots**, and the last shot is its hero shot.

### Composing for captions and for phones

- **Keep the band about two thirds of the way down calm.** The sung words appear there.
- **Faces above that band.**
- **Keep the bottom fifth and the right edge free of anything that matters.** The app's own buttons and caption text cover them.

### Words inside the picture

None, on any sign, screen or cup sleeve. The one exception is the real product's own label, which comes from its picture and must not change.

## Route 1: one take

One prompt makes the whole silent video with its own cuts. This is how LocalAds makes them.

Attach the references in this order: each character's sheet, then the product's clean picture or pictures. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
Maya corresponds to @Image1; the character exactly as drawn for this ad: a woman
in her early thirties with warm brown skin, shoulder-length curly black hair, a
slim build, a mustard raincoat over a grey jumper, and a canvas tote bag.

【Props】
The Hush Cup corresponds to @Image2. A tall matte navy travel mug with a copper
lid; "Hush Cup" in small copper letters near the base. Keep its shape, colours,
label and text exactly.

【Scenes】
The train carriage: a busy morning commuter train, blue seats, grey light
through the windows, people standing close.
The office desk: a tidy white desk by a window in morning sun, a laptop and a
small plant.

【Event Script】
Stage 1: Medium shot of Maya standing in the train carriage, camera still. She
sips from a paper cup and her face falls. Nobody speaks or sings.
Stage 2: Close on Maya by the window of the train carriage, camera still. She
looks into the paper cup, sips again and frowns again, shoulders dropping.
Nobody speaks or sings.
Stage 3: Close on Maya's hands in the train carriage, camera still. She lifts
the Hush Cup out of her tote bag and turns it so its name faces the camera.
Steam curls from under the lid. Nobody speaks or sings.
Stage 4: Medium shot at the office desk. Sunlight slides across the desk as
the morning passes. Maya picks up the Hush Cup, sips, and her eyebrows go up in
happy surprise. Nobody speaks or sings.
Stage 5: Wide shot of the train carriage, now in warm evening light. Maya sits
by the window, holding the Hush Cup in both hands, and smiles. Nobody speaks or
sings.
Stage 6: Close hero shot of the Hush Cup on the office desk in morning sun, its
name facing the camera, slow push in, steam rising. Nobody speaks or sings.

【Style】
3D animated music video for a commercial, like an animated feature film. Natural, realistic acting.

【Audio】
Only the natural sounds of the scenes; nobody speaks or sings.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

### Why each part is there

- **"Nobody speaks or sings", in every stage and again in the Audio block.** A video model given a music video will make someone sing. Its made-up singing will not match the real song, and a moving mouth under a different voice is the worst thing this format can show.
- **No singer in the Characters block.** The video does not need to know there is one.
- **The Style line stops at "acting".** In talking formats it ends "lips match the words". Here there are no words.
- **Each name tied to its image number**, so looks are not swapped.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them. The price is that the cuts land near the lines, not exactly on them, which is why you check them afterwards.
- **The long "no music" line.** The model turns sound effects into a tune unless every kind of music is named. Any tune it adds will clash with the song.
- **"No subtitles or on-screen text."** Otherwise it burns in its own.
- **The product described from its picture**, not from the lyrics.
- **Write the prompt in English**, whatever language the song is in.

### Before you send it

- one stage for every sung line, in the same order
- every stage says nobody speaks or sings
- no lyric appears anywhere in the prompt
- the product is in at least the last two stages
- each place is described once, in the Scenes block
- the length asked for is the sum of the shots, and within the model's longest take

## Route 2: shot by shot

Use this when the model cannot run long enough for one take, or when the lines must land exactly on the cuts. We have not tested this route for this format.

Here the song decides the lengths. For each line, the clip runs from that line's real start to the next line's real start, both measured on the song:

```
clip 1 length = line 2 start - offset
clip 2 length = line 3 start - line 2 start
...
last clip     = video end - last line start
```

Make each clip a little longer than that, and trim it in the plan file.

One silent clip per line, with the character sheets and the product picture attached:

```
A {seconds}-second shot from a 3D animated music video for a commercial, like an animated feature film.
{the shot: the framing, the place in the same words every time, what happens}
{Name} is the character in image {n}, exactly as drawn.
The action starts in the first half second.
Only the natural sounds of the scene; nobody speaks or sings. No music of any
kind: no background music, BGM, score, instrumental, melody, synth effects or
ambient pad. No subtitles or on-screen text.
```

## What video models tend to refuse

Rewrite the beat instead of retrying the same prompt:

- real people's photos used as a reference
- a character telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- brand names, studio names, toy names or artists' names used to describe the look
