---
name: 3d-animated-story-video
description: Make a short vertical 3D animated story ad (15 to 30 seconds, 9:16) in the look of an animated feature film. The buyer's problem gets a face and feelings, an enemy stands in its way, and the real product is the turning point. The characters speak their own lines on screen. Covers the three ideas, the screenplay, the character sheets, the product picture, the beats, the video prompt, the captions, the music and the final cut.
---

# 3D Animated Story

A 3D Animated Story is a short ad that looks like a scene from an animated feature film. It works because the viewer's own problem is turned into a small character they feel for in the first two seconds, and the product is what changes that character's day.

What it looks and sounds like:

- **The hero** is usually the buyer's problem given a face and feelings (a crying tooth, a tired liver, a falling strand of hair), or a person like the buyer, drawn as a cartoon.
- **The enemy** is clear: the problem itself, a bad habit, or the worse alternative.
- **The product** is the real product, unchanged, and it is the turning point. The hero visibly changes after it.
- **The characters speak** their own lines, on screen, with their lips matching the words.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to fill 26 to 30 seconds in about 5 beats.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A link to its page, and its real photos.
2. **Who buys it**, if the page does not make that plain.
3. **The language** the characters speak.
4. **The length.** 26 to 30 seconds unless told otherwise. 30 at most for one take.

Then check what you have to work with, and say plainly what is missing:

- **A video model.** Which one decides your route (below).
- **An image model** that accepts a reference image, for the character sheets and the clean product picture.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images, make speech with matching lips, and run 15 seconds or more in one go | **One take** | One prompt makes the whole ad with its own cuts and every voice. Looks and voices stay the same because it is one video. |
| Only make a few seconds at a time | **Shot by shot** | One clip per beat, each speaking its own line, cut together afterwards. More steps, and the voices can drift between clips. |

This is how LocalAds makes this format, on Seedance 2.5: one take of up to 30 seconds that makes its own cuts. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest. LocalAds made these shot by shot before it moved to one take.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

- Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim, number and price on the page. These are the only product facts you may use.
- Write down who buys it, and the one problem or wish that brings them to it. Every idea is built on that.

### 2. Write three ideas, then the script, and stop

Read [references/01-story.md](references/01-story.md) first: it holds what makes this format sell, the shape of the story, the word budget and the rules every line must pass.

**Stop twice.** Show the three ideas and wait for a pick. Then show the full script with seconds beside each line, the word count, and the facts each claim came from. Make nothing until the user says yes. Every later step costs money and these do not.

### 3. Draw the cast and the product picture

One picture per character, and one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts and why the characters must be described, never compared to a film.

Look at every picture before you go on. A character that looks like a known film character will get every scene with it refused.

### 4. Split the script into beats

About 5 beats of 4 to 10 seconds, each one moment in one place. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

- **One take:** write a single prompt in the structure in [references/04-video-prompts.md](references/04-video-prompts.md), with the cast pictures and the product picture as references.
- **Shot by shot:** one clip per beat. The same file has the outline.

### 6. Look at what came back

Pull one frame for every second of the take and look at them, then compare the heard words with the script. Redo it only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished take, not from the script. Then run the bundled script, which burns the captions, lays the music under the voices and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md). Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear how the voices and music feel), and which line of the product page each claim came from.

## Rules that never bend

- **Never name a studio, a film or a known character**, in any prompt, to describe the look. Describe the look in plain words. Image, video and music models all refuse those prompts.
- **Every character is an original design** that does not look like any existing film or TV character or any real person.
- **The product is never redrawn.** Its shape, colours, label and text stay exact.
- **Only facts from the product page.**
- **No words inside a generated picture.** Models spell them wrong. The product's own label, from its picture, is the one exception.
- **Every line of the script is spoken word for word, in order, with nothing added.**
- **Show the ideas and the script before you make anything.**
