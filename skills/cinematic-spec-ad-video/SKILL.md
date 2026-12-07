---
name: cinematic-spec-ad-video
description: Make a short vertical ad (15 to 30 seconds, 9:16) that looks and sounds like a polished TV commercial. It sells a feeling, not a list of features. A short story arc with real-looking people who never speak, a sparse off-screen voiceover read slowly, music that builds to the end, and a final hero shot of the product alone while the voice says its name. Use it when the brand wants emotion and polish. Covers the mood, the story, the shot list, the cast, the video prompt, the captions, the score and the final cut.
---

# Cinematic Spec Ad

A Cinematic Spec Ad looks and sounds like a polished TV commercial. It sells a feeling (relief, pride, belonging, wonder), not a list of features.

What makes it this format:

- **A short story arc.** A relatable moment or problem, the product as the turning point, then the payoff.
- **The first 2 seconds hook** with a striking image or a small moment of tension, before the product appears.
- **Cinematic camera language.** Wide establishing shots, close-ups on faces and hands, macro inserts of the product, slow push-ins and tracking shots, beautiful light.
- **A sparse voiceover carries the message.** The people on screen never talk.
- **Music carries the emotion** and builds to the end.
- **It ends on a product hero shot**: the product alone, beautifully lit, while the voiceover says its name and a closing line.

## Before you start

Ask for these, and do not guess them:

1. **The product page and its photos.**
2. **The mood.** "Warm and emotional" unless told otherwise. The mood decides the story, the light, the narrator's voice and the music.
3. **The language** of the voiceover.
4. **The length.** 28 seconds unless told otherwise. 30 at most.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that takes several reference pictures, makes a narrator's voice, and runs up to 30 seconds in one go with its own cuts.
- **An image model** that accepts a reference picture, for the cast and the clean product picture.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe**, for the cut.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before spending more.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim and number on the page, in the page's own words. These are the only product facts you may use.

### 2. Write the story, and stop

Pick the feeling, then write the story and the voiceover. Read [references/01-story.md](references/01-story.md) first: it holds the arc, the hook, the voiceover's word budget (it is read slowly, so it is much smaller than you expect) and what must never be promised.

**Stop here.** Show the user the feeling, the story in three sentences, the voiceover with its word count and the narrator's voice. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Cast it

One casting photo per person, and one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts, and for what to do when a video model refuses a picture of a face.

### 4. Write the scenes and their shots

Split the story into scenes of 5 to 10 seconds, each holding 2 or 3 shots, and end on the hero shot. Read [references/03-scenes-and-shots.md](references/03-scenes-and-shots.md) for how to write a shot line and what the hero shot needs.

### 5. Write the video prompt and make the take

One prompt makes the whole ad. Tell the user what you are about to make before you send it. Read [references/04-video-prompt.md](references/04-video-prompt.md) for the structure and a full worked example.

### 6. Look at what came back

Pull one frame per second and look at each. Redo the take only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, the score and the cut

Get the word timings from the take, then run the bundled script, which burns the captions, lays the score under the voiceover and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the score's prompt and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md) and hand over the video with a short note: what you checked and how, what you could not check, and which facts came from the product page.

## Rules that never bend

- **Nobody on screen talks.** Only the narrator speaks.
- **The voiceover is sparse and slow**: 1 or 2 short lines per scene, at about 1.5 words a second.
- **The first scene has no product in it.** The hook comes first.
- **The last scene is the product alone**, with no people, and the narrator's last line names it.
- **No health promises beyond the product page's own words.**
- **People and places are original.** No real people, celebrities, other brands or film characters.
- **No on-screen text, logos or captions in the generated picture.**
- **Only facts from the product page.**
- **Everyone in it is an adult.**
- **Show the story before you make anything.**
