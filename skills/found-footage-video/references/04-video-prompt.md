# The video prompt

One prompt makes the whole video as a single take with its own cuts between scenes. The voices are the video model's own, so the lips match and each person sounds the same from start to finish.

## Split the script into stages first

Each scene of the approved script becomes one stage. Before you write the prompt:

- **Keep every spoken line word for word, in order.** Splitting is not editing.
- **Each stage is one continuous shot of 4 to 10 seconds.** No cut inside a stage.
- **Say the shot**: the framing, and what the camera does. In the dashcam and security looks the camera does not move, in any stage.
- **Something is already happening in the first stage.** The odd moment is in the first 2 seconds.
- **The seconds add up** to the length the user approved, and to no more than the model's longest take.

## The references, in order

Attach the pictures in this order. The model numbers them in the order given:

1. each person who is seen, in the order they appear
2. the product's clean picture

People who are only heard have no picture.

## The structure

This structure follows the Seedance prompting guide for long videos. For another model, keep the same order and content.

```
【Characters】
One line per person with a picture: "<Role> corresponds to @ImageN;" then what to
take from the picture, then how they look and what they wear in this ad.
One line per person who is only heard: off screen, never seen, and how they sound.
With more than one person: "Do not swap the characters' appearances, clothing,
actions, positions or dialogue."

【Props】
"<Product> corresponds to @ImageN." Then how it really looks, described from the
clean picture. Keep its shape, colours, label and text exactly.

【Scenes】
The places, each described once, the same every time.

【Event Script】
Stage 1, Stage 2 and so on, one per scene, in order, without timestamps. Each:
the shot (framing, camera), what happens, who speaks and their exact words in
curly braces.

【Style】
found-footage video. Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.
```

Then add the look as the last line, every time. It is the look's style sentence from the looks file, then the exception for the last stage:

```
The look is {the look's style sentence}, except the last stage, which is a clean,
modern product commercial: sharp, bright and simple.
```

This line wins over the structure above. If the two disagree, follow the look.

## A worked example

A Retro TV show ad for a made-up product, the Harbor Lane lunch box. The product page says three things: it keeps food hot for six hours, the lid does not leak, and it fits a backpack's side pocket. Nothing else is claimed.

The pictures: @Image1 the studio host, @Image2 the street host, @Image3 the office worker, @Image4 the courier, @Image5 the lunch box.

```
【Characters】
The studio host corresponds to @Image1; take the face, hair and build. A man in
his 50s with a neat side parting and a thick moustache, in a brown suit with wide
lapels and a wide striped tie. He speaks in a low, smooth, slightly amused voice.
The street host corresponds to @Image2; take the face, hair and build. A woman in
her 30s with big permed hair, in a bright blue blazer with shoulder pads, holding
a foam-covered microphone. She speaks in a bright, quick, curious voice.
The office worker corresponds to @Image3; take the face, hair and build. A woman
in her 40s with a feathered bob, in a cream blouse with a bow at the neck. She
speaks in a calm, matter-of-fact voice.
The courier corresponds to @Image4; take the face, hair and build. A man in his
20s with curly hair under a cycling cap, in a red windbreaker. He speaks in a
fast, cheerful voice.
Narrator: an off-screen voice, never seen. A calm adult voice, medium pitch,
friendly and plain.
Do not swap the characters' appearances, clothing, actions, positions or dialogue.

【Props】
The lunch box corresponds to @Image5. A round steel lunch box with a dark green
screw lid and a small white wave mark on the side. Keep its shape, colours and
mark exactly.

【Scenes】
The studio: a small 1980s local TV studio, a wood-panelled desk, an orange
curtain behind it, one potted plant.
The park: a city park at midday, wooden benches along a path, office buildings
behind the trees.
The product set: a plain pale grey tabletop against a plain pale grey wall, in
soft, even light.

【Event Script】
Stage 1: Medium shot of the studio host at the desk, camera still. He is already
leaning toward the camera with one eyebrow raised.
The studio host says in English: {Something strange is happening at lunch
downtown.}
Stage 2: Medium shot in the park, handheld. The street host walks backwards along
the path, microphone in hand, past benches full of people eating from steel
lunch boxes.
The street host says: {I'm in the park. Everyone brought lunch.}
Stage 3: Medium close shot at a bench, camera still. The office worker sits
holding the open lunch box, steam rising from it. The street host's microphone
reaches in from the side of the frame.
The office worker says: {Harbor Lane. My soup stays hot six hours.}
Stage 4: Medium shot on the path, camera still. The courier stands beside a
bicycle, turns the closed lunch box upside down and shakes it. Nothing spills.
The courier says: {No leaks. I ride with it.}
Stage 5: Close shot, camera still. The courier slides the lunch box into the side
pocket of a backpack and pats it.
The courier says: {Fits the side pocket.}
Stage 6: Medium shot of the studio host at the desk, camera still. He shakes his
head slowly and looks down at a sad sandwich on a plate.
The studio host says: {Twenty years of queuing. Nobody told me.}
Stage 7: The product set. A clean, sharp, modern shot of the lunch box alone on
the pale grey tabletop, the wave mark toward the camera, a slow push in.
The narrator says: {Harbor Lane lunch box. The link is in the description.}

【Style】
found-footage video. Natural, realistic acting; lips match the words.

【Audio】
Only the dialogue and the natural sounds of the scenes.
No music of any kind: no background music, BGM, score, instrumental, melody,
synth effects or ambient pad. No subtitles or on-screen text.

The look is 1980s local TV show recorded on VHS tape: soft focus, warm faded
colors, 1980s hair and clothes. One continuous shot with no cuts, except the last
stage, which is a clean, modern product commercial: sharp, bright and simple.
```

That script is 30 seconds (4, 4, 5, 4, 4, 4, 5) and 49 spoken words. Each person on the street answers a different doubt: does it keep food hot, does it leak, will it fit my bag.

## Why each part is there

- **Stages without timestamps.** Give the order and let the model pace it. Timestamps make it rush or stall to hit them.
- **Every spoken line in curly braces, word for word.** The braces mark what is said aloud. Anything outside them is direction.
- **Each role tied to its picture number, and the "do not swap" line.** With four people, the model gives one person's line or jacket to another unless told not to.
- **"Take the face, hair and build", then the clothes in words.** Use this when the picture is a provider's approved portrait, whose clothes do not fit the footage. The picture decides who the person is and the prompt decides what they wear. When the picture is one you drew for this ad, in the right clothes, write "the character exactly as in the image" instead.
- **"Off screen, never seen" for anyone only heard.** Otherwise the voice lands on whoever is in the shot.
- **The long "no music" line.** Naming only "no background music" is not enough: the model turns sound effects into a tune. Name every kind. The music goes on later, where you control its level.
- **"No subtitles or on-screen text."** The channel name, the headline and the clock are added in the cut, spelled right.
- **The product described from its picture.** Write what is really on it, not what the script calls it.
- **The look as the last line.** It is the one thing every stage but the last must share.
- **Write the prompt in English** even when the speech is in another language. The words inside the braces stay in that language.

## Notes for each look

- **Retro TV show:** the hosts look at the camera, because TV hosts do. The people on the street look at the street host. Do not write "news", "anchor", "reporter" or "breaking" anywhere in the prompt.
- **Home camcorder:** every stage is seen through the camcorder, so write "handheld, slightly shaky" in each one. The person on screen looks at the person filming, just beside the lens.
- **Dashcam:** every stage before the last has the same framing: through the windshield, wide, camera fixed. Write it in the Scenes block once and say "same fixed framing" in each stage. The voices come from inside the car, off screen.
- **Security camera:** every stage before the last has the same high corner framing, camera fixed. Nobody on screen speaks and nobody looks up at the camera. Only the narrator's lines are in braces.

## Before you send it

- every line of the approved script is inside braces, word for word
- the stages are in the script's order, one continuous shot each
- nobody is called by a personal name, in the direction or in the braces
- no stage asks for words in the picture
- nothing in it is a crime, an accident or news
- the last stage is the clean product shot
- the total length is within the model's longest take

## What video models tend to refuse

Rewrite the scene instead of retrying the same prompt:

- a reference picture of a realistic face (see the cast file)
- a personal name attached to a person
- anything that reads as news footage
- a character telling the viewer to click or tap, especially next to a price
- pain words, and shots that focus on a body
- anyone who could be read as a child
- real brands, channels, shows or people
