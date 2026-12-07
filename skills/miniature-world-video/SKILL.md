---
name: miniature-world-video
description: Make a short vertical ad (15 to 30 seconds, 9:16) as a photoreal macro video where tiny people, about 2 cm tall, take on the real, full-size world around a product. An ordinary chore becomes an epic event, the product is the giant landmark, and the video ends by pulling back to the product at its real size. Use it for a product ad in the miniature or tiny-people style. Covers the idea, the script, the cast, the shots, the video prompt, the captions, the music and the final cut.
---

# Miniature World

A Miniature World video is a photoreal macro film where tiny people, about 2 cm tall, take on the real, full-size world around a product. It works because of scale: the viewer sees a cliff, then a second later sees that the cliff is a dish soap bottle.

What it looks and sounds like:

- **The look** is a photoreal macro-lens commercial: shallow depth of field, real light, real textures. Nothing looks like a cartoon or a toy set.
- **The people** are 1 to 3 real-looking adults about 2 cm tall, in bright gear so they can be seen.
- **The product** is the giant landmark the action is built around. The tiny people use it the way it is really used, which shows what it does.
- **The voice** is one off-screen narrator or sports commentator, or no voice at all.
- **The ending** pulls back to show the product at its real size in a real home.
- **The length** is 15 to 30 seconds, 9:16.

## Before you start

Ask for these, and do not guess them:

1. **The product page and its photos.** Every claim in the video comes from that page.
2. **What the tiny people do.** An extreme sport on the product, a tiny crew at work on it, or an epic quest to reach it. If they have no preference, offer one idea of each kind and let them choose.
3. **The voice.** A narrator (the usual choice), a sports commentator, or no voice, just sound effects.
4. **The language** of the voice.
5. **The length.** 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that can take several reference images, make a voice and scene sounds itself, and run up to 30 seconds in one go with its own cuts.
- **An image model** that accepts a reference image, for the tiny people's pictures and the clean product picture.
- **Speech-to-text with word timings**, for captions (not needed with no voice).
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more. We have no tested way to make it shot by shot.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, where it is really used, and every claim, number and price on the page. Pick the one real benefit the video will show.

### 2. Write the idea and the script, and stop

Read [references/01-story.md](references/01-story.md) first: it holds the scale hook, the three kinds of story, the voice options and the word budget.

**Stop here.** Show the user the idea in two sentences, the full script with seconds beside each beat, the word count and the benefit you are showing with where it is on the page. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Picture the cast

One picture per tiny person, and one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

### 4. Split the script into beats

About five beats of 4 to 10 seconds. Every beat says how giant the product or object is next to the people. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the take

Tell the user you are about to make one video take. Write a single prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the cast pictures and the product picture as references.

### 6. Look at what came back

Pull frames and check them against the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished take, not from the script. Then run the bundled script, which burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear how the voice and music feel), and the product facts with where each is on the page.

## Rules that never bend

- **It looks real.** Macro lens, shallow depth of field, real light. The people are about 2 cm tall and everything around them is a real, full-size object.
- **The product is in every beat,** as the giant landmark of the action.
- **The tiny people use the product the way it is really used,** and that shows one real benefit from the product page.
- **Set it where the product is really used.**
- **It ends on the pull-back:** the product at its real size, in a real home, with the tiny people on it.
- **Nothing is claimed that the product page does not say.**
- **No words inside the generated video.** Captions are added in the cut.
- **Show the script before you make anything.**
