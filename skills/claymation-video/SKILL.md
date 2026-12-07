---
name: claymation-video
description: Make a short vertical claymation ad (15 to 30 seconds, 9:16) that looks like handmade stop-motion clay animation. The problem becomes an original clay villain, a warm narrator tells the story over quick shots, and the product, remade in clay, beats the villain in one simple ritual. Covers the three ideas, the screenplay, the clay character sheets, the clay product model, the beats, the video prompt, the stop-motion step, the captions, the music and the final cut.
---

# Claymation

A Claymation ad is a short story that looks handmade: plasticine figures with fingerprints on them, on small built sets, moving in the stepped way of stop-motion. It works because the problem is shown big and visual in the first two seconds, usually as a clay villain the viewer enjoys watching lose.

What it looks and sounds like:

- **Everything is clay**, including the product, which is remade as a clay model so it sits with the other figures instead of looking pasted in.
- **The villain** is the problem or the worse alternative, made into an original clay creature: a grime monster, a crusty mineral blob, a gloomy slump cloud.
- **A warm narrator** tells the story in short, punchy lines over quick single shots. The characters act it out and do not speak. (The characters can speak instead, if the user asks.)
- **The motion is stepped**: 12 pictures a second, added after the video is made.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to fill 26 to 30 seconds, in shots of mostly 5 or 6 seconds.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A link to its page, and its real photos.
2. **Who buys it**, if the page does not make that plain.
3. **The language** of the narration.
4. **Who speaks.** A narrator tells the story unless the user wants the characters to talk.
5. **The length.** 26 to 30 seconds unless told otherwise. 30 at most for one take.

Then check what you have to work with, and say plainly what is missing:

- **A video model.** Which one decides your route (below).
- **An image model** that accepts a reference image, for the character sheets and the clay product model.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The stop-motion step and the cut both need them.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images, make speech and sound itself, and run 15 seconds or more in one go | **One take** | One prompt makes the whole ad with its own cuts and the narrator's voice. The voice is the same from start to finish because it is one recording. |
| Only animate one start image for a few seconds | **Shot by shot** | You record the narrator first, draw a start picture for every shot, animate each one, and cut them to the voice. More steps, more control. |

This is how LocalAds makes this format, on Seedance 2.5: one take of up to 30 seconds that makes its own cuts. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

- Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim, number and price on the page. These are the only product facts you may use.
- Write down who buys it, and the one problem or wish that brings them to it. Every idea is built on that.

### 2. Write three ideas, then the script, and stop

Read [references/01-story.md](references/01-story.md) first: it holds what makes this format sell, the cast it needs, the word budget and the rules every line must pass.

**Stop twice.** Show the three ideas and wait for a pick. Then show the full script with seconds beside each line, the word count, and the facts each claim came from. Make nothing until the user says yes. Every later step costs money and these do not.

### 3. Sculpt the cast and the product

One picture per clay character, and one picture of the product remade in clay. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

Look at every picture before you go on, and read every word on the clay product's label against the real one.

### 4. Split the script into shots

Shots of mostly 5 or 6 seconds, each one action in one place. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

- **One take:** write a single prompt in the structure in [references/04-video-prompts.md](references/04-video-prompts.md), with the clay pictures as references.
- **Shot by shot:** record the narration, draw a start picture per shot, then animate each one. The same file has the prompts.

### 6. Look at what came back

Pull frames and look at them, then compare the heard words with the script. Redo a clip only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Stop-motion, captions, music and the cut

First drop every clip to 12 pictures a second. Video models animate smoothly, and smooth clay looks like plastic. Then get the word timings from the finished voice and run the bundled script:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the stop-motion command, the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md). Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear how the voice and music feel), and which line of the product page each claim came from.

## Rules that never bend

- **Everyone is fully dressed, and there are no shower or bath scenes.** Video models block them, even in clay.
- **Every character is an original design** that does not look like any existing film, TV or toy character, or any real person.
- **The clay product keeps its exact shape, proportions, colours, label and text.**
- **When the narrator speaks, the characters only act and react.**
- **The last shot is a hero shot of the product with the call to action.**
- **No words inside a generated picture**, except the product's own label.
- **Only facts from the product page.**
- **Show the ideas and the script before you make anything.**
