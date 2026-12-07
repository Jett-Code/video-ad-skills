---
name: before-after-video
description: Make a short vertical before and after video (15 to 30 seconds, 9:16). It shows one real-looking place in its problem state, then the same place from the same fixed camera once a product is in use, with the change shown in one continuous shot. Use it for a product that visibly changes a place in a home, such as a wall, a desk, a shelf or a sink. Covers the story, the people, the two photos the video is built on, the scenes, the video prompt, the captions, the music and the final cut.
---

# Before / After

A Before / After video shows one place twice: as it was, and once the product is in use. It works because the viewer sees for themselves that it is the same place. The proof comes first and the pitch comes second.

What it looks and sounds like:

- **One place, one camera.** The before, the change and the after are all seen from the same fixed camera, in the same light.
- **The change is one continuous shot**, from the before to the after, with no cuts. That shot is the reason the video is believed.
- **It looks real**: natural light, filmed on a phone, an ordinary home.
- **A voiceover** speaks over the place and the product. A person on screen speaks only in their own scene.
- **It ends** on a close-up of the product and a short call to action.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A product page or a pasted description, and its photos.
2. **The place and the problem.** Which place in the buyer's home the product changes, and what is wrong with it today. If the user does not know, take it from the product page.
3. **How the change happens.** If the user says nothing, someone puts the product in place. If this product changes the place another way, use the user's words.
4. **The language** of the speech.
5. **The length.** 30 seconds unless told otherwise. LocalAds writes this format to run 26 to 30 seconds.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that can make a clip of up to 30 seconds with its own cuts, speak the lines itself with lips that match, and take several reference images.
- **An image model** that accepts reference images and can edit a photo by instruction. It draws the before photo and then the after photo from it.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 8 needs both.

This is how LocalAds makes this format, on Seedance 2.5, as one take. Other models with the same abilities should work, but we have not tested them.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim, number and price on the page. Then write one more list: **what the product really changes in the place, and what it does not.** The after may show only the first list.

### 2. Write the story, and stop

Offer three ideas, each a different place or problem. When the user picks one, write the script. Read [references/01-story.md](references/01-story.md) first: it holds the four parts every script has, the hook line, the word budget and who may speak when.

**Stop here.** Show the user the script with seconds beside each line, and one sentence each for what the before photo and the after photo will show. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Draw the people and the product

One picture per person, and one clean picture of the real product. Read [references/02-cast-and-product.md](references/02-cast-and-product.md) for the exact prompts.

### 4. Make the two photos, and stop

Plan both photos, draw the before, then make the after by editing the before with the product's picture. Never draw the after from nothing. Read [references/03-two-photos.md](references/03-two-photos.md).

Put the two photos side by side and check that only the product's change differs.

**Stop again.** Show the user both photos. They are the before and the after the whole video stands on, and a fix here costs one image.

### 5. Plan the scenes

Read [references/04-scenes.md](references/04-scenes.md). Mark each scene as Before, Change, After or Other.

### 6. Make the video

Tell the user what you are about to make and what it costs. Then write one prompt in the structure in [references/05-video-prompt.md](references/05-video-prompt.md), with the people, the product and both photos as references.

### 7. Look at what came back

Pull frames from every scene and compare the place in them with the two photos. Redo the video only for a reason on the list in [references/07-checks.md](references/07-checks.md). Allow one retake, then tell the user what is still wrong.

### 8. Captions, music and the cut

Get the word timings from the finished clip, not from the script. Then run the bundled script, which burns the captions, lays the music under the voices and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/06-sound-captions-cut.md](references/06-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 9. Check it and hand it over

Run the checks in [references/07-checks.md](references/07-checks.md). Hand over the video with a short note: what you checked and how, what you could not check, where each claim came from on the product page, and a plain statement that the before and after are generated pictures, not photographs of a real home.

## Rules that never bend

- **The same place, the same fixed camera, the same light**, in the before, the change and the after.
- **The after shows only what the product really changes.** Nothing else in the place gets tidier, brighter or newer.
- **The change is one continuous shot with no cuts.**
- **The after photo is made by editing the before photo.**
- **No people and no text in the two photos.**
- **No on-screen text in the video.** Captions are added in the cut.
- **People are ordinary, original adults** who resemble no real person.
- **Every claim comes from the product page.**
- **The call to action names the next step.** Nobody tells the viewer to click, tap or swipe.
- **Show the script, then the two photos, before you make the video.**
