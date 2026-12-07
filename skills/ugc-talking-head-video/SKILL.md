---
name: ugc-talking-head-video
description: Make a short vertical UGC talking head ad (15 to 30 seconds, 9:16). It looks like a real person's phone video. One everyday creator films themselves and recommends a product to a friend, like a short review, with close-ups of the product in between. Use it for a product ad that should feel like an honest phone review. Covers the concept, the hook, the script and how a creator talks, the creator's picture, the product's clean pictures, the talking shots and cutaways, the video prompt, the captions, the music and the final cut.
---

# UGC Talking Head

A UGC talking head ad is one everyday person holding their phone at arm's length and telling a friend about a product, with the product in their hand from the first frame. It works because the first line is something a person would really say, and nothing in it sounds written.

What it looks and sounds like:

- **The pictures** are photoreal selfie video: handheld, natural light, the creator's own home.
- **The creator talks into the phone**, and their lips match the words. They are the only speaker.
- **Two kinds of shot:** a talking shot (a selfie take), and a cutaway (a close-up of the product or of hands using it, no face, while the creator keeps talking).
- **Short takes** of 5 to 8 seconds.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to run 26 to 30.

## Before you start

Ask for these, and do not guess them:

1. **The product page**, and the product's real photos.
2. **Who buys it.** The creator has to look like one of them.
3. **The language** they speak. A mix such as Hinglish is fine.
4. **Three choices,** or leave each to the concept: where they film, which kind of hook (a surprise, a dare, or the viewer's problem said out loud), and what the cutaways show (by default, product close-ups between talking shots).
5. **The length.** 26 to 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model that makes speech with matching lips,** takes several reference images, and runs the whole length in one go.
- **An image model** that can draw a photoreal person, and can redraw a product from its photos.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

This is how LocalAds makes this format: one take, on Seedance 2.5, which runs up to 30 seconds and makes its own cuts. Other models with the same abilities should work, but we have not tested them, so check the first result before making more. If your model's longest take is shorter than the video, [references/04-video-prompt.md](references/04-video-prompt.md) says how to split it and what can go wrong.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, and every claim, number and price, in the brand's exact words. These are the only product facts the creator may say.

### 2. Write three concepts, then the script, and stop

Read [references/01-script.md](references/01-script.md) first. It holds the rules for the concept, the three hooks, the honest-take rules (the creator is not a real customer, so they give opinions, never results), the word budget and how a real creator talks.

**Stop here.** Show the user the three concepts, your pick, the full script with seconds beside each shot, and the word count. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make the creator's picture and the product's clean pictures

One photoreal picture of the creator, and one clean picture of the product for each side the video shows. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

Look at every picture before you go on. A wrong word on the product's label will be wrong in every shot after this.

### 4. Split the script into talking shots and cutaways

Read [references/03-shots.md](references/03-shots.md). A talking shot is only as long as its line takes to say. Any longer and the model fills the rest with a person sitting there silent.

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

Write one prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the creator's picture and the product's pictures as references.

### 6. Look at what came back

Pull frames from the take and look at them, and compare the heard words with the script. Redo it only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the take, not from the script. Then run the bundled script, which trims the take, burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voice and music feel),
- every product claim the creator says, beside the line of the product page it came from,
- that the creator is a made-up person, not a customer.

## Rules that never bend

- **One creator and the product.** The creator is an original everyday person: never a celebrity, an influencer, a doctor, an expert or someone who works for the brand.
- **Opinions, never results.** They say what bugged them and what they like. They never claim a personal result or a before and after.
- **A number is said exactly as the page words it**, and credited to the brand: "they say".
- **The product is in hand in the first frame**, and the first line starts at second 0.
- **A cutaway has no face in it.** The creator speaks off-screen over it.
- **Same place, same outfit, every shot.**
- **No words on screen** inside the generated video. Captions go on in the cut.
- **It sounds like a person talking**, not like an ad. No slogans.
- **Show the script before you make anything.**
