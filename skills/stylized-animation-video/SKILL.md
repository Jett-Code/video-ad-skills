---
name: stylized-animation-video
description: Make a short vertical product ad (15 to 30 seconds, 9:16) in one handmade-looking animation style, chosen first: toy bricks, crochet, paper-craft, felt, marker stickman or bold 2D cartoon. A familiar problem is rebuilt in that material, an off-screen narrator tells it, and the real product fixes it. Covers picking the style, the three ideas, the screenplay, the character sheets, the product picture, the beats, the video prompt, the captions, the music and the final cut.
---

# Stylized Animation

A Stylized Animation ad tells a short product story in one handmade-looking style. The look is the scroll stopper: a familiar problem rebuilt in an unexpected material makes people stop and watch. A paper sun that curls the edges of everything. Yarn hair that frizzes.

What it looks and sounds like:

- **One style for the whole ad**, picked before the story: toy bricks, crochet, paper-craft, felt, stickman or 2D cartoon.
- **Everything on screen is made of that material**, except the product, which stays the real product.
- **The problem and the fix are shown through the material itself.** This is what separates a good one from a filter.
- **One off-screen narrator speaks every line.** The characters act and never speak.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to fill 26 to 30 seconds in about 5 beats.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A link to its page, and its real photos.
2. **The style.** One of the six. Show the list in [references/01-style-and-story.md](references/01-style-and-story.md) and let the user pick. If they have no view, use 2D cartoon.
3. **Who buys it**, if the page does not make that plain.
4. **The language** of the narration.
5. **The length.** 26 to 30 seconds unless told otherwise. 30 at most for one take.

Then check what you have to work with, and say plainly what is missing:

- **A video model.** Which one decides your route (below).
- **An image model** that accepts a reference image, for the character sheets and the clean product picture.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images, make speech and sound itself, and run 15 seconds or more in one go | **One take** | One prompt makes the whole ad with its own cuts and the narrator's voice. The voice is the same from start to finish because it is one recording. |
| Only animate one start image for a few seconds | **Shot by shot** | You record the narrator first, draw a start picture for every beat, animate each one, and cut them to the voice. More steps, more control. |

This is how LocalAds makes this format, on Seedance 2.5: one take of up to 30 seconds that makes its own cuts. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts and the style

- Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim, number and price on the page. These are the only product facts you may use.
- Write down who buys it, and the one problem or wish that brings them to it. Every idea is built on that.
- Settle the style now. The ideas are written for the material, so the style comes before the story, not after.

### 2. Write three ideas, then the script, and stop

Read [references/01-style-and-story.md](references/01-style-and-story.md) first: it holds the six styles in the exact words to use, what makes this format sell, the word budget and the rules every line must pass.

**Stop twice.** Show the three ideas and wait for a pick. Then show the full script with seconds beside each line, the word count, and the facts each claim came from. Make nothing until the user says yes. Every later step costs money and these do not.

### 3. Draw the cast and the product picture

One picture per character, in the style's material, and one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

Look at every picture before you go on.

### 4. Split the script into beats

About 5 beats of 4 to 10 seconds, each one continuous shot. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

- **One take:** write a single prompt in the structure in [references/04-video-prompts.md](references/04-video-prompts.md), with the cast pictures and the product picture as references.
- **Shot by shot:** record the narration, draw a start picture per beat, then animate each one. The same file has the prompts.

### 6. Look at what came back

Pull frames and look at them, then compare the heard words with the script. Redo a clip only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished voice, not from the script. Then run the bundled script, which burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, each style's music and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md). Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear how the voice and music feel), and which line of the product page each claim came from.

## Rules that never bend

- **Never name a toy, film or TV brand, its characters, or a toy brand's kind of figure.** Describe the material. Video models refuse anything that reads as someone else's content.
- **Every character is an original design.**
- **Everything is the material, except the product.** The product stays real, its shape, colours and label exact.
- **Exactly one off-screen narrator speaks every line. The characters never speak.**
- **The first beat opens on the problem already happening.**
- **The product is on screen by the middle, and the last beat is its hero shot.**
- **No words inside a generated picture**, except the product's own label.
- **Only facts from the product page.**
- **Show the ideas and the script before you make anything.**
