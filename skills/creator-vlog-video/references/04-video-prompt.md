# The video prompt

One prompt makes the whole vlog, with its own jump cuts, the creator's voice and the room's sounds. This is how LocalAds makes this format: the face, the voice and the room stay the same from start to finish because it is one recording.

The look, in one sentence:

```
Real vlog filmed by the creator on their own smartphone.
```

## The paragraph that makes it read as a real phone

This goes into every prompt, word for word. It is what made LocalAds' reference video pass as a real phone vlog:

```
This video is the footage the creator's own phone records: we see exactly what
the phone's camera sees, never the phone. Real phone footage, not a film: an
ordinary smartphone camera with a natural wide view (no fisheye, no dark
corners); handheld sway and small shakes; auto exposure that shifts as they
move, windows and bright spots clipping to white; ordinary home light; real
skin, messy hair, an everyday look. The sound is the phone's own microphone: the
room's echo and the real sounds of what they do.
```

What each part does:

- **"we see exactly what the phone's camera sees, never the phone"** says whose eyes the viewer has. Without it the model shows a person holding a phone.
- **"not a film"** and **"no fisheye, no dark corners"** rule out a cinema look and an action-camera look.
- **"auto exposure that shifts", "windows clipping to white"** are what a phone camera really does indoors.
- **"the phone's own microphone: the room's echo"** asks for the sound of a room, not of a studio.

## The prompt

Attach the references in this order: the creator's picture, then each clean picture of the product. The model numbers them in the order given.

Write the prompt in this structure. It follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

### A worked example

The product is made up: Hillbrew single-serve drip coffee bags, which hang on a mug. Meera is made up too.

```
【Characters】
Meera corresponds to @Image1; the character exactly as shown: a woman of 29 with
medium brown skin, long dark brown hair in a loose, slept-on bun, a soft oval
face with faint under-eye shadows, wearing a plain oversized sage-green T-shirt
and grey cotton shorts in every shot.
Meera's voice: a woman in her late twenties, medium pitch, low-energy and a
little croaky in the morning, dry and amused, light Indian English accent.

【Props】
The Hillbrew drip bag corresponds to @Image2 (sealed) and @Image3 (open on a
mug). Sealed: a flat matte kraft-brown sachet the size of a palm, a dark green
band across the middle with the word HILLBREW in cream capitals. Open: a white
paper filter pouch held open by two folded card arms that hook over a mug's rim.
Keep its shape, colours, label and text exactly.

【Scenes】
The hallway: a narrow flat hallway in grey early-morning light, a white wall, a
coat hook with one jacket.
The kitchen counter: a small home kitchen in the same early light, a pale
counter with a steel kettle on its base, a dish rack with two plates, a window
with the blind half up.
The window: the kitchen window from inside, the blind half up, a pale sky
outside, bright enough to clip to white.

【Event Script】
Stage 1: A front-camera selfie recording seen from the phone itself, held at
arm's length toward her face in the hallway, so we see her face and one arm
reaching toward the lens and leaving the frame at its edge. Meera squints, hair
falling out of its bun.
Meera says flatly in English: {Morning. I need coffee badly.}
Stage 2: The phone resting on the kitchen counter (the phone itself is never
seen). Meera fills the steel kettle at the tap, sets it on its base and flicks
the switch, then leans on the counter. Sounds: the tap running, the kettle
clicking on. Nobody speaks.
Stage 3: The phone resting on the kitchen counter. Meera stares at the kettle,
drumming her fingers on the counter, and yawns. Sounds: the kettle starting to
rumble, fingers tapping.
Meera says: {Come on. Come on.}
Stage 4: The phone's back camera pointing at her hands at the kitchen counter.
Her hands tear open a Hillbrew drip bag, pull its two card arms apart and hook
it over the rim of a white mug. Sounds: paper tearing, card clicking on the rim.
Meera says: {Okay. Hillbrew drip bag, because I'm lazy.}
Stage 5: The phone's back camera pointing at her hands. One hand pours hot water
from the kettle slowly over the drip bag; coffee drips into the mug. Sounds:
water pouring, slow dripping.
Meera says: {Barista right here.}
Stage 6: The phone resting on the kitchen counter. Meera lifts the drip bag off
the mug, drops it into a small bowl and stirs the coffee. Sounds: a spoon on the
mug. Nobody speaks.
Stage 7: A front-camera selfie recording seen from the phone itself, held at
arm's length, at the window. Meera takes the first sip, closes her eyes, then
looks at the lens with a small smile.
Meera says: {Mmm. Okay. Now we can talk.}

【Style】
Real vlog filmed by the creator on their own smartphone. Natural, realistic
acting; lips match the words.

【Audio】
Only Meera's voice and the real sounds of the room and what she does.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add these lines at the end, every time. They win over everything above them:

```
This video is the footage the creator's own phone records: we see exactly what
the phone's camera sees, never the phone. Real phone footage, not a film: an
ordinary smartphone camera with a natural wide view (no fisheye, no dark
corners); handheld sway and small shakes; auto exposure that shifts as they
move, windows and bright spots clipping to white; ordinary home light; real
skin, messy hair, an everyday look. The sound is the phone's own microphone: the
room's echo and the real sounds of what they do.
We see only what the phone records: no phone, tablet, tripod or recording screen
anywhere, and no one holding one.
Only the real sounds of the room and what they do.
```

### Write each camera out in full

The script's short labels are for you. In the prompt, write each one out:

| The script says | The prompt says |
|---|---|
| Selfie, arm's length: | A front-camera selfie recording seen from the phone itself, held at arm's length toward their face, so we see their face and one arm reaching toward the lens and leaving the frame at its edge. |
| Phone propped on the counter: | The phone resting on the counter (the phone itself is never seen). |
| Back camera, their hands: | The phone's back camera pointing at their hands. |

The words "phone propped on the counter" in a prompt made the model draw a phone on a tripod, showing its recording screen. "The phone resting on the counter (the phone itself is never seen)" does not.

### Why the rest is there

- **Sounds named in every stage.** With no music, the sounds are the soundtrack, and the model only makes the ones you name.
- **"Nobody speaks" in the silent stages.** Otherwise the model fills the quiet with mumbling.
- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word, in order.** The braces mark what is said aloud. Anything outside them is direction. Add nothing.
- **The outfit named in the Characters block.** The picture shows the face and build. The words say what they wear.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **Each place described once, in Scenes,** and named the same way in every stage.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. This format never gets music at all, so a tune in the take cannot be covered up later.
- **"No subtitles or on-screen text."** Otherwise it burns its own, misspelled.
- **Write the prompt in English** even when the creator speaks another language. The words inside the braces stay in their language.

### Before you send it

- every line of the approved script is inside braces, word for word
- every stage starts with its camera, written out in full
- every stage names its sounds; every silent stage says nobody speaks
- the real-phone paragraph and the two lines after it are at the end, word for word
- no stage mentions a phone as a thing in the room, a tripod or a screen
- the total length is within the model's longest take

## If your model's longest take is shorter than the video

LocalAds makes the whole vlog in one take, so this is a workaround we have not tested for this format.

- Split the script into two or three takes of whole shots. A vlog is jump cuts already, so any shot boundary will do.
- Use the same references, the same Characters, Props and Scenes blocks, the same voice description and the same closing lines, word for word, in every take.
- Give each take only the stages it covers.
- Join the takes with the plan file in the sound file.

What can go wrong: the light, the voice and the room's sound can differ a little from take to take. Look for the first in the frames. You cannot hear the others, so ask the user to listen across the joins.

## What video models tend to refuse

Rewrite the shot instead of retrying the same prompt:

- real people's photos used as a reference, including a model in a product photo
- pain words, and shots that focus on a body
- anyone who could be read as a child
- a person described as looking like a named person
