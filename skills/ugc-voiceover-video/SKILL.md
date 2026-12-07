---
name: ugc-voiceover-video
description: Make a short vertical UGC voiceover ad (15 to 30 seconds, 9:16). It looks like a real woman's phone video of her everyday life with a product, while her own voice tells the story over it, like a "story time" post. She never talks to the camera. Use it for a product ad that should feel like a customer's own video. Covers the concept, the script and how she talks, her picture, the product's clean pictures, the shots, the video prompt, the captions, the music and the final cut.
---

# UGC Voiceover

A UGC voiceover ad is a string of short phone shots of one woman's ordinary day with the product, with her own voice over the top telling it like a story to a friend. It works because the first shot stops the scroll and the voice sounds like a person, not an ad.

What it looks and sounds like:

- **The pictures** are photoreal phone video: handheld, natural light, her own home.
- **The voice** is hers: casual, warm, first person. It is laid over the pictures. Her lips never move to it and she never talks into the camera.
- **The shots** are short, about 5 seconds each: her in her space, the problem, the product in her hands, her using it, her reaction.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to run 26 to 30.

## Before you start

Ask for these, and do not guess them:

1. **The product page**, and the product's real photos.
2. **Who buys it.** She has to look like one of them.
3. **The language** she speaks. A mix such as Hinglish is fine.
4. **Where she films**, if the user has a view. If not, the concept picks.
5. **The length.** 26 to 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model.** Which one decides your route (below).
- **An image model** that can draw a photoreal person, and can redraw a product from its photos.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images, make speech and sound itself, and run the whole length in one go | **One take** | One prompt makes the whole video with its own cuts and her voice over it. |
| Only make short clips, or cannot make a voice | **Voice and pictures apart** | You record her voiceover with a voice model, make each shot as a silent clip, and cut the clips to the voice. |

This is how LocalAds makes this format: one take, on Seedance 2.5, which runs up to 30 seconds. Other models with the same abilities should work, but we have not tested them, and we have not tested the second route for this format. Check the first result before making the rest.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, and every claim, number and price, in the brand's exact words. These are the only product facts she may say.

### 2. Write three concepts, then the script, and stop

Read [references/01-script.md](references/01-script.md) first. It holds the rules for the concept, the honest-take rules (she is not a real customer, so she gives opinions, never results), the word budget and how a real creator talks.

**Stop here.** Show the user the three concepts, your pick, the full script with seconds beside each shot, and the word count. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make her picture and the product's clean pictures

One photoreal picture of her, and one clean picture of the product for each side the video shows. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

Look at every picture before you go on. A wrong word on the product's label will be wrong in every shot after this.

### 4. Split the script into shots

About one shot for every 5 seconds, all in the same place and the same outfit. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

Write the prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with her picture and the product's pictures as references. The same file covers the second route.

### 6. Look at what came back

Pull frames from the take and look at them. Redo it only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished voice, not from the script. Then run the bundled script, which trims the take, burns the captions, lays the music under her voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voice and music feel),
- every product claim she says, beside the line of the product page it came from,
- that she is a made-up person, not a customer.

## Rules that never bend

- **Her voice is over the pictures.** Nobody on screen speaks or moves their lips, and she never talks into the camera.
- **One woman and the product.** She is an original everyday person: never a celebrity, an influencer, a doctor, an expert or someone who works for the brand.
- **Opinions, never results.** She says what bugged her and what she likes. She never claims a personal result or a before and after.
- **A number is said exactly as the page words it**, and credited to the brand: "they say".
- **Same place, same outfit, every shot.**
- **No words on screen** inside the generated video. Captions go on in the cut.
- **She sounds like a person talking**, not like an ad. No slogans.
- **Show the script before you make anything.**
