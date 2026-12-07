---
name: creator-vlog-video
description: Make a short vertical creator vlog (15 to 30 seconds, 9:16). It looks like a stretch of someone's day filmed on their own phone, with jump cuts through a routine, a few casual lines to the phone, real room sounds and no music. The product shows up once or twice the way it is really used and is never pitched. Use it for a product that belongs in a daily routine. Covers the concept, the script, the creator's picture, the product's clean pictures, the three phone camera set-ups, the video prompt, the captions and the final cut.
---

# Creator Vlog

A Creator Vlog is a short, natural phone vlog of one stretch of someone's day: waking up, coffee, cooking, getting ready, heading out. The product is part of the routine, shown the way it is really used, and named once. It works because nothing in it looks or sounds like an ad.

What it looks and sounds like:

- **The pictures** are what the creator's own phone records: a selfie at arm's length, the phone propped on a counter, or the back camera on their hands.
- **Jump cuts** of 5 or 6 seconds move through the routine in order.
- **The creator talks to the phone like to a friend:** short, casual, a bit self-mocking, with ad-libs, sighs and laughs. Some shots have only sounds.
- **No music.** The room's real sounds (a spoon on a mug, a pan sizzling, a crunch) are what make it feel real.
- **No pitch and no call to action.** It ends on a small, happy moment, like the first sip.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to run 26 to 30.

## Before you start

Ask for these, and do not guess them:

1. **The product page**, and the product's real photos.
2. **Who uses it,** and when in their day.
3. **The language** the creator speaks.
4. **The length.** 26 to 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model that makes speech and real room sound itself,** takes several reference images, and runs the whole length in one go.
- **An image model** that can draw a photoreal person, and can redraw a product from its photos.
- **Speech-to-text with word timings**, if the video will have captions.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

You do not need a music source. This format has none.

This is how LocalAds makes this format: one take, on Seedance 2.5, which runs up to 30 seconds and makes its own cuts. Other models with the same abilities should work, but we have not tested them, so check the first result before making more. If your model's longest take is shorter than the video, [references/04-video-prompt.md](references/04-video-prompt.md) says how to split it and what can go wrong.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, and how it is really used: where it lives in a home, what a person does with it, how long that takes. The vlog can only show and say what the page supports.

### 2. Write three concepts, then the script, and stop

Each concept is a different stretch of the creator's day with a different natural moment for the product. Read [references/01-script.md](references/01-script.md) first.

**Stop here.** Show the user the three concepts, your pick, and the full script with seconds beside each shot. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make the creator's picture and the product's clean pictures

One candid picture of the creator, and one clean picture of the product for each side the video shows. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

Look at every picture before you go on.

### 4. Split the script into shots

Every shot starts with its camera: a selfie at arm's length, the phone propped on the counter, or the back camera on their hands. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

Write one prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md). It includes the paragraph that makes the footage read as a real phone's, which must go in word for word.

### 6. Look at what came back

Pull frames from the take and look at them. The most common fault in this format is a phone, a tripod or a recording screen showing up in the shot. Redo the take only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. The cut

There is no music to add. Run the bundled script to trim the take, burn captions if the user wants them, and set the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear whether the room sounds feel real),
- what the creator says about the product, beside the line of the product page it rests on,
- that the creator is a made-up person.

## Rules that never bend

- **We see only what the phone records.** No phone, tablet, tripod or recording screen anywhere, and nobody holding one.
- **One creator and the product.** The creator is an original, everyday person, never a real or famous one.
- **The product is used in 1 or 2 shots and named once, casually.** It never turns into a pitch.
- **No narrator, no music, no words on screen.**
- **The same plain outfit in every shot,** with no text or logos.
- **One stretch of the day, in order,** at a time of day you would believe.
- **Use only facts from the product page.**
- **Show the script before you make anything.**
