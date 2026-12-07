---
name: chalkboard-explainer-video
description: Make a short vertical chalkboard explainer video (15 to 30 seconds, 9:16). One hand draws simple chalk icons and writes a few words on a green chalkboard filmed from above, while a calm off-screen voice explains a problem, why it happens and how a product fixes it. Use it for a product that needs explaining, as a myth to bust, a hidden cause, a comparison or a short list. Covers the lesson script, the words on the board, the product picture, the video prompt, the captions, the music and the final cut.
---

# Chalkboard Explainer

A Chalkboard Explainer is a short lesson that happens to end on a product. A hand draws and writes on a board while a voice explains. It sells because it feels like a lesson, not an ad, and it makes the product's benefit easy to see.

What it looks and sounds like:

- **The board** is a green chalkboard lying flat, filling the whole frame, filmed from directly above by a camera that never moves.
- **The hand** is one adult hand in a plain dark grey sleeve. It draws and writes fast in white chalk, with yellow and red chalk for accents. Only the hand is seen, never a face.
- **The narrator** is off screen and sounds like a calm friend who knows the subject.
- **The words on the board** are few: at most three short words in each scene, in capitals.
- **The product** is the real product, not a drawing. It appears only at the end, laid on the board with chalk rays drawn around it.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A product page or a pasted description, and its photos.
2. **Who it is for** and the problem they have. If the user does not know, take it from the product page.
3. **The language** of the narration. The words on the board stay in English capitals.
4. **The length.** 30 seconds unless told otherwise. LocalAds writes this format to run 26 to 30 seconds.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that can make a clip of up to 30 seconds with its own cuts, speak the narrator's lines itself, and take a reference image of the product.
- **An image model** that accepts a reference image, for the product's clean picture.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

This is how LocalAds makes this format, on Seedance 2.5, as one take. Other models with the same abilities should work, but we have not tested them. If your model can only make short clips, [references/04-video-prompt.md](references/04-video-prompt.md) has a scene-by-scene way that we have not tested.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim, number and price on the page. These are the only facts the voice may say and the hand may write.

Note whether the page explains why the problem happens. If it does not, the lesson teaches a habit or a swap, not a cause. [references/01-lesson.md](references/01-lesson.md) explains the difference.

### 2. Write the lesson, and stop

Offer three ideas, each with a different teaching angle and its own hook word. When the user picks one, write the script. Read [references/01-lesson.md](references/01-lesson.md) first: it holds the four angles, the hook, the word budget and the rules for the ending.

**Stop here.** Show the user the script with seconds beside each line, the exact words the hand will write in each scene, and the word count. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make the product's clean picture

One clean studio picture of the real product, made from its photos. Read [references/02-board-and-product.md](references/02-board-and-product.md) for the prompt, and for the rules on what the hand may write and draw.

Compare the clean picture with the real photo before you go on. A wrong label here is wrong in the finished video.

### 4. Plan the scenes

One scene for each idea, about 6 seconds each. Each scene starts on a clean board. Read [references/03-scenes.md](references/03-scenes.md).

### 5. Make the video

Tell the user what you are about to make and what it costs before you spend anything. Then write one prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the product's clean picture as the reference.

### 6. Look at what came back

Pull a frame from the end of every scene and read every word the hand wrote, letter by letter. Redo the video only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished clip, not from the script. Then run the bundled script, which burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the written words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voice and music feel),
- where each claim and number came from on the product page.

## Rules that never bend

- **Only the hand is seen.** No face, no body, no second hand.
- **At most three short words on the board in each scene**, in English capitals, spelled exactly as in the script. Video models misspell long text.
- **The hook is on the board in the first second**: one big word or question about the viewer's problem.
- **Every cause, claim and number comes from the product page.** No invented science, statistics, studies or experts.
- **The product is never drawn.** It is the real product, laid on the board in the last scene only.
- **One narrator, one voice, start to finish.** The narrator speaks in every scene.
- **The call to action names the next step.** It never tells the viewer to click, tap or swipe.
- **Show the script before you make anything.**
