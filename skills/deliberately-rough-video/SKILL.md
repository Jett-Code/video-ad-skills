---
name: deliberately-rough-video
description: Make a short, deliberately rough vertical ad (15 to 30 seconds, 9:16). It looks like cheap handheld phone footage that is plainly AI-made, but the product and what it does are impossible to miss. An odd everyday problem, the product held right up to the camera, an instant larger-than-life result, and a spoken call to action. Use it for a product whose result can be seen in one look. Covers the concept, the script, the cast pictures, the product's clean pictures, the shots, the video prompt, the captions, the music and the final cut.
---

# Deliberately Rough

A deliberately rough ad sells through instant understanding, not polish: one problem, one product, one result. It looks like someone's shaky phone video, it does not hide that it is AI-made, and within a few seconds the viewer knows what the product is and what it does.

What it looks and sounds like:

- **The pictures** are cheap handheld vertical phone video: an everyday place, flat daylight, slight shake.
- **It is short and fast:** quick shots, no slow build-up. The first shot opens in the middle of the problem.
- **Someone holds the product right up to the camera** so it fills the frame, then uses it or puts it on at once.
- **The result is instant, visible and bigger than life,** like an oddly satisfying before and after.
- **People talk like people in a phone video.** The person filming may speak from behind the camera.
- **It ends on the result,** with someone saying the product's name and one short call to action.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to run 26 to 30.

## Before you start

Ask for these, and do not guess them:

1. **The product page**, and the product's real photos.
2. **Who buys it.**
3. **How absurd it should be.** "A bit odd" unless told otherwise.
4. **The language** the people speak.
5. **The length.** 26 to 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model that makes speech and sound itself,** takes several reference images, and runs the whole length in one go.
- **An image model** that can draw a photoreal person, and can redraw a product from its photos.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

This is how LocalAds makes this format: one take, on Seedance 2.5, which runs up to 30 seconds and makes its own cuts. Other models with the same abilities should work, but we have not tested them, so check the first result before making more. If your model's longest take is shorter than the video, [references/04-video-prompt.md](references/04-video-prompt.md) says how to split it and what can go wrong.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, and every feature, claim, number and price, in the brand's exact words. Mark the features whose result a camera can see. The whole ad is built on one of them.

### 2. Write three concepts, then the script, and stop

Each concept shows one visible result, taken from one real feature on the page. Read [references/01-script.md](references/01-script.md) first. It holds the rules for the concept, what "absurd" may and may not mean, the word budget and how the people talk.

**Stop here.** Show the user the three concepts, your pick, the full script with seconds beside each shot, the word count, and the feature the result stands on. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make the cast pictures and the product's clean pictures

One full-body picture of each person, and one clean picture of the product for each side the video shows. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

Look at every picture before you go on. Everyone must be fully dressed in theirs.

### 4. Split the script into shots

Quick shots. One of them is the product held up close to the camera. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

Write one prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the cast pictures and the product's pictures as references.

### 6. Look at what came back

Pull frames from the take and look at them. Redo it only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the take, not from the script. Then run the bundled script, which trims the take, burns the captions, lays the music under the voices and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voices and music feel),
- the feature the result shows and every spoken fact, beside the line of the product page each came from,
- that the result on screen is exaggerated on purpose, so the user can decide whether to say so in the post text.

## Rules that never bend

- **One problem, one product, one result.**
- **The result shows only a feature that is on the product page.** It may be bigger than life. It may not be a different result.
- **Spoken lines state only facts from the page.**
- **Absurd means harmless and funny.** No weapons, police, fights, danger or children at risk.
- **Everyone is an adult and fully dressed in every shot.** Someone who puts on a worn product starts in a plain everyday top.
- **Show the problem through faces, props and comedy,** never by focusing on a body or on clothes clinging, tightening or stretching.
- **No words on screen** inside the generated video. The call to action is spoken.
- **Show the script before you make anything.**
