---
name: review-story-video
description: Make a short vertical ad (15 to 20 seconds, 9:16) that draws one real customer review as a hand-inked 2D cartoon while a narrator quotes the review word for word, opening on the review as a card and ending on the real product. Use it when someone has a real review and wants it turned into a video. Covers picking the quote, the script, the cast, the shots, the video prompt, the review card, the captions, the music and the final cut.
---

# Review Story

A Review Story draws one real customer review as a short cartoon while a narrator quotes it. It sells because it is proof told as a story: a real buyer's words, not the brand's.

What it looks and sounds like:

- **The look** is a flat hand-inked 2D cartoon: bold black ink outlines, flat colours in a limited warm palette and light paper grain.
- **The narrator** says "One customer wrote:" and then the review's own words. Nobody on screen speaks.
- **The first seconds** show the review itself as a card at the top of the frame, over the moment the review is about.
- **The ending** is the real product, as a photo and not a drawing, on a plain warm paper-coloured background.
- **The length** is 15 to 20 seconds, 9:16.

## Before you start

Ask for these, and do not guess them:

1. **The review, pasted exactly as the customer wrote it.** Typos and all. If there is no real review, stop. Never write one.
2. **The product page and its photos.**
3. **The reviewer's name and star rating, only if the customer gave them.** Neither is ever guessed from the review. With no name the card says "A real customer review". With no rating it shows no stars.
4. **The language** of the narration.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that can take several reference images, make a narrator's voice and scene sounds itself, and run 20 seconds in one go with its own cuts.
- **An image model** that accepts a reference image, for the character pictures and the clean product picture.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe**, and a browser that can run headless, to draw the review card.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more. We have no tested way to make it shot by shot.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the product's name exactly as the brand spells it and what it is. Keep the review in a file, untouched. Everything the video says and shows comes from these two.

### 2. Pick the quote, write the script, and stop

Read [references/01-review-and-script.md](references/01-review-and-script.md). It holds the rules for quoting (nothing added, changed or moved), the word budget, and what the narrator may say in their own words.

**Stop here.** Show the user the quote, the full script with seconds beside each line, the card text, and a list of anything you had to choose because the review does not say it. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Draw the cast

One picture for the customer, and one for the single other person if the review mentions one. Then one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

### 4. Split the script into beats

About three beats of 4 to 10 seconds. Read [references/03-shots.md](references/03-shots.md). It has the one rule that is easy to miss: keep the top third of the frame calm for the first 4 seconds, because the card goes there.

### 5. Make the take

Tell the user you are about to make one video take. Write a single prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the cast pictures and the product picture as references.

### 6. Look at what came back

Pull frames and check them against the list in [references/07-checks.md](references/07-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Lay the review card over the opening

Draw the card and lay it over the first 3.6 seconds. Read [references/05-review-card.md](references/05-review-card.md) for the card's text rules, a ready card file and the ffmpeg command.

### 8. Captions, music and the cut

Get the word timings from the finished take, not from the script. Then run the bundled script, which burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/06-sound-captions-cut.md](references/06-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 9. Check it and hand it over

Run the final checks in [references/07-checks.md](references/07-checks.md), above all the word-for-word comparison of the heard quote against the review.

Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear how the voice and music feel), the quote next to the review it came from, and everything you chose that the review does not say.

## Rules that never bend

- **The review is real.** Never write, improve or merge reviews.
- **The quoted words are the customer's, exactly.** No word added, changed or moved.
- **The narrator quotes the customer and never plays them.** A voice pretending to be the reviewer makes the review itself look fake.
- **Nothing happens on screen that the review does not say happened.** No extra result, number, place or event.
- **The characters never speak and their lips do not move.**
- **No words inside the generated video.** The card and the captions are added in the cut, where they are spelled right.
- **Nothing is added to the product.** No label, logo, sticker or text that is not in its photos.
- **Show the script before you make anything.**
