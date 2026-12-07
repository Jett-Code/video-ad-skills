---
name: talking-product-video
description: Make a short vertical animated ad where the product itself is the character (15 to 20 seconds, 9:16). The real pack gets a small face and thin arms and legs, and complains to the viewer in its own dry voice from the place where it really lives, such as a bathroom shelf or the back of a cupboard. Covers the script, the character image prompt, the shots, the video prompts, the captions, the music and the final cut.
---

# Talking Product

A Talking Product video makes the product the only character. It is the real pack with a small face and thin arms and legs, drawn as stylised 3D animation, and it complains to the viewer in its own voice.

It sells for two reasons: the product is on screen from the first second, and the viewer recognises their own habit in the complaint.

What it looks and sounds like:

- **It opens in the middle of a complaint, in the first second**, from where the product really lives: "I've been in here since July."
- **The complaint is the viewer's own habit or problem, seen from the product's side.** Dry and a little sassy. Never angry, and never mean about the viewer.
- **Three beats:** the complaint, what the product has watched happen from where it sits, then the ask.
- **One real benefit** from the product page, said the way a fed-up friend would say it.
- **It ends with the product looking straight at the viewer**, with one short ask and its own name.
- **Nobody else is in it.** No other character and no narrator. At most, a hand reaches past the product.
- **The length** is 15 to 20 seconds, 9:16.

It suits packaged goods with a blank spot on the pack where a face can go: bottles, tubes, jars, boxes, cans, small appliances and gadgets. It does not suit clothes or anything worn, and it does not suit software or services, because there is no pack to give a face to.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A product page or a written brief, and at least one real photo of the pack. Every fact about the product comes from the page.
2. **Where the product lives** in the buyer's home, and what the buyer does instead of using it. If the user does not know, offer three complaints and let them pick.
3. **The language.**
4. **The length.** 20 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **An image model that can edit a photo**, to turn the real pack into the character.
- **A video model that makes a character speak**, with the mouth moving. Which one decides your route (below).
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take a reference image, make speech itself, and run 15 seconds or more in one go | **One take** | One prompt makes the whole video with its own cuts. The voice cannot drift, because it is one recording. |
| Make a few seconds at a time, with speech | **Shot by shot** | One clip per shot, cut together. The voice and the character must be held steady by hand. |

This is how LocalAds makes this format, on Seedance 2.5, as one take. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest. LocalAds has never made this format shot by shot.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, how it is used, and every claim and number on the page, in the page's own words. Then work out where the product sits in a real home and what the buyer does instead of using it.

### 2. Write the script, and stop

Write three complaints, each built on a different habit, then write the script for the best one. Read [references/01-script.md](references/01-script.md) first: it holds the three beats, the voice, the word budget and the rule that only the product is in it.

**Stop here.** Show the user the three opening lines, the full script with seconds beside each line, the word count, and the product page line behind the benefit. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make the character

One image: the real pack, unchanged, with a face on a blank part of it and thin arms and legs. Read [references/02-character.md](references/02-character.md) for the prompt, word for word, and the checks on the label.

**Show the user the character** next to the real photo before you go on. The label has to be the real one.

### 4. Split the script into shots

Three or four shots, all in the place where the product lives, all seen from the product's own height. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

- **One take:** write a single prompt in the structure in [references/04-video-prompts.md](references/04-video-prompts.md).
- **Shot by shot:** one clip per shot. The same file has the prompt.

### 6. Look at what came back

Pull frames from every clip and look at them, and transcribe the speech. Redo a clip only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake per clip, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished clip, not from the script. Then run the bundled script, which joins the clips, burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voice and music feel),
- the product page line behind the benefit.

## Rules that never bend

- **Only the product is in it, and it is the one who talks.** No other character, no narrator, no owner. A hand may reach past it, but the hand is nobody.
- **The pack is the real pack.** Its shape, colours, label and every printed word stay exactly as in the photo, and are never covered, redrawn or changed. The face goes on a blank part.
- **Stylised 3D, not photoreal**, so it reads as animation.
- **The first line starts at 0 seconds, already mid-complaint.**
- **Dry and a little sassy. Never angry, never mean about the viewer.**
- **The benefit is one real one from the product page.**
- **It says its own name once, in the last line, with the ask.**
- **Every shot is in the place where the product lives, from the product's own height.**
- **No words in the picture** except the pack's own label.
- **Nobody tells the viewer to click, tap or swipe.**
- **Show the script before you make anything.**
