---
name: whiteboard-explainer-video
description: Make a short vertical whiteboard explainer video (15 to 30 seconds, 9:16). One hand fills a single whiteboard with headings, short notes and quick doodles in black, green and red while an off-screen voice explains, and every shot sees the board from a new angle until it is a full one-page summary with the product beside it. Use it for a product that raises questions, as a myth, a list or a "how it works". Covers the hook, the script, the plan of the board, the finished-board picture, the video prompt, the captions, the music and the final cut.
---

# Whiteboard Explainer

A Whiteboard Explainer builds one whiteboard over the whole video while a voice explains. Nothing is wiped: the board fills up into a dense page of notes that answers the questions the first line asked.

What it looks and sounds like:

- **One board, one hand.** Only a hand is seen. In each shot it draws one cluster of the board: a short heading, a few small notes and quick doodles (arrows, boxes, checks, crosses, a timeline, a gauge) in black, green and red.
- **Everything stays.** What was drawn in shot 1 is still there in shot 4.
- **A new angle in every shot**: close-up, side angle, low angle, wide. That keeps the eye busy while the content is only writing.
- **The narrator** is off screen and speaks in every shot.
- **It looks like a real phone video** in a bright room, not an animation.
- **It ends wide** on the finished board, with the real product standing on the pen tray.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A product page or a pasted description, and its photos.
2. **Who it is for**, and what they want to know before buying.
3. **The language** of the narration. The words on the board stay in English capitals.
4. **The length.** 30 seconds unless told otherwise. LocalAds writes this format to run 26 to 30 seconds.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that can make a clip of up to 30 seconds with its own cuts, speak the narrator's lines itself, and take several reference images.
- **An image model** that accepts reference images and can edit a picture by instruction. It draws the finished board, which is the heart of this format.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 8 needs both.

This is how LocalAds makes this format, on Seedance 2.5, as one take. Other models with the same abilities should work, but we have not tested them.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, the name as a person would say it, what the product is, and every claim, number and price on the page. These are the only facts the voice may say and the hand may write.

### 2. Pick the hook, and stop

Offer three ideas, each with a different hook: a different question or angle on what this audience wants or struggles with. Read [references/01-script.md](references/01-script.md) for the shape of the hook. Show the three and let the user pick.

### 3. Write the script and plan the board, and stop

Write the script, then plan the whole board before anything is drawn: which area each scene fills, and every word in it. Read [references/01-script.md](references/01-script.md) for the word budget and [references/02-board.md](references/02-board.md) for how a board is planned.

**Stop here.** Show the user the script with seconds beside each line, and the board plan as a table. Make nothing until they say yes. Every later step costs money and this one does not.

### 4. Draw the finished board, and stop

Make the product's clean picture, then one photo of the finished board with the product on its pen tray. [references/02-board.md](references/02-board.md) has both prompts, word for word.

Read every word on the board picture, letter by letter. Fix mistakes by editing the picture, not by hoping the video will correct them.

**Stop again.** Show the user the board. This picture is what the video will end on, and a fix here costs one image.

### 5. Plan the scenes

One scene for each part of the board, about 8 seconds each, each from a different angle. Read [references/03-scenes.md](references/03-scenes.md).

### 6. Make the video

Tell the user what you are about to make and what it costs. Then write one prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the product's clean picture and the finished board as references.

### 7. Look at what came back

Pull a frame from the end of every scene and compare the board in it with the finished-board picture. Redo the video only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 8. Captions, music and the cut

Get the word timings from the finished clip, not from the script. Then run the bundled script, which burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 9. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md). Hand over the video with a short note: what you checked and how, what you could not check, and where each claim and number came from on the product page.

## Rules that never bend

- **Plan the whole board first.** Every scene has its own area, and nothing overlaps.
- **Earlier parts stay.** Nothing is wiped during the video.
- **Every word on the board is in the plan, in quotes, in English capitals, with its colour.** Nothing else is written.
- **Every cause, claim and number on the board comes from the product page.**
- **Every scene uses a different angle from the scene before it.** The first is a close-up, the last is wide.
- **Only a hand is seen.** No face, no body.
- **The last second and a half is silent**: the hand puts the marker down and leaves, and the viewer reads the board.
- **The call to action names the next step.** It never tells the viewer to click, tap or swipe.
- **Show the script and the board before you make the video.**
