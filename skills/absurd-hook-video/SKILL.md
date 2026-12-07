---
name: absurd-hook-video
description: Make a short vertical ad (15 to 30 seconds, 9:16) that looks like real phone footage, where something impossible happens in the first second and is played completely straight, with the product inside the impossible moment. The hero is an animal, an object or an original creature. Use it for a product ad built on one absurd image. Covers the idea, the script, the cast, the shots, the video prompt, the sound, the captions, the music and the final cut.
---

# Absurd Hook

An Absurd Hook is a short ad that looks like real footage, where something impossible happens in the first second. A raccoon froths its own milk. A toaster walks to the fridge. It works because the viewer has to look twice, and the product is the thing they are looking at.

What it looks and sounds like:

- **The look** is a photoreal social video that looks like real phone footage.
- **The hero** is an animal, an object or an original creature. Never a person.
- **The impossible thing is played completely straight,** as if it were normal, in continuous shots with a still or slow camera.
- **The product is in the absurd moment itself,** or is what the moment is about, so the joke and the product are remembered together.
- **Sound sells it:** a real sound effect for every action, and few or no words.
- **The length** is 15 to 30 seconds, 9:16.

## Before you start

Ask for these, and do not guess them:

1. **The product page and its photos.** Every claim in the video comes from that page.
2. **The impossible thing,** if they have one in mind: an animal using the product, an object coming alive, something the wrong size, or something stepping out of a screen. Otherwise you offer three, one of each of three kinds.
3. **The words.** None, only sound. One line at the end (the usual choice). Or the character talks.
4. **The language** of any words.
5. **The length.** 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that can take several reference images, make scene sounds and a voice itself, and run up to 30 seconds in one go with its own cuts.
- **An image model** that accepts a reference image, for the hero's picture and the clean product picture.
- **Speech-to-text with word timings**, for captions (not needed with no words).
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more. We have no tested way to make it shot by shot.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, how it is really used, and every claim, number and price on the page.

### 2. Write the idea and the script, and stop

Write three impossible images, pick the one a viewer gets instantly, then write the script. Read [references/01-idea-and-script.md](references/01-idea-and-script.md) first: it holds the kinds of impossible thing, the word options and what the idea may never be.

**Stop here.** Show the user the three images, the full script with seconds and sounds beside each beat, and the product facts you used. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Picture the cast

One picture of the hero (and of a second cast member, if there is one), and one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

### 4. Split the script into beats

About five beats of 4 to 10 seconds. Each is one continuous shot, and each names its sounds. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the take

Tell the user you are about to make one video take. Write a single prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the hero's picture and the product picture as references.

### 6. Look at what came back

Pull frames and check them against the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Run the bundled script, which burns the captions (if there are words), lays the music under the sound and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, any heard words against the script, the length and the loudness.

Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear whether the sound effects land), and the product facts with where each is on the page.

## Rules that never bend

- **The impossible thing is already happening in the first second.** No setup, no establishing shot.
- **It is played straight.** Nobody in the video reacts as if it were strange.
- **Each beat is one continuous shot with a still or slow camera,** like a real clip filmed on a phone.
- **Every character is an original creation.** Never an existing film, TV, game or toy character, a mascot, a celebrity, or a real brand other than this product.
- **Nothing pretends to be news, a leak or a real event.**
- **The last beat shows the product clearly,** as the payoff.
- **No words inside the generated video.** Captions are added in the cut.
- **Show the script before you make anything.**
