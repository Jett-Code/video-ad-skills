---
name: micro-drama-video
description: Make a short vertical drama ad (15 to 30 seconds, 9:16) told like a TV drama episode, with photorealistic fictional actors, quick cuts and spoken dialogue. It opens in the middle of a conflict, escalates, and the product turns the moment around. Use it for a product ad in the vertical short-drama style. Covers the story, the dialogue, the cast, the shots, the video prompt, the captions, the music and the final cut.
---

# Micro-drama

A Micro-drama is a short scripted story told like one scene of a vertical TV drama: real-looking actors, quick cuts and spoken dialogue. It works because the viewer is dropped into a fight they want to see the end of, and the product is how it ends.

What it looks and sounds like:

- **The look** is a photorealistic vertical short drama, with cinematic lighting and shallow depth of field.
- **The people** are two to four fictional adults with clear roles: the underdog, the one who doubts or mocks them, the one who sees it happen.
- **All speech is dialogue.** There is no narrator. Whoever speaks is on screen while they speak.
- **The shape** is conflict in the first 2 seconds, pressure rising in every beat, then the twist: the product turns the moment around and the doubters react.
- **The length** is 15 to 30 seconds, 9:16.

## Before you start

Ask for these, and do not guess them:

1. **The product page and its photos.** Every claim in the video comes from that page.
2. **The kind of story,** if they have one in mind (an office, a family dinner, a first date). Otherwise you pick.
3. **How it ends.** Unless told otherwise: the product wins the moment.
4. **The language** of the dialogue.
5. **The length.** 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that can take several reference images, make spoken dialogue with lips that match, and run up to 30 seconds in one go with its own cuts.
- **An image model** that accepts a reference image, for the actors' portraits and the clean product picture.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more. We have no tested way to make it shot by shot.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, and every claim, number and price on the page. These are the only product facts you may use.

### 2. Write the story, and stop

Write three opening lines, pick the sharpest, then write the script. Read [references/01-story.md](references/01-story.md) first: it holds the shape, the roles, the word budget and what the story may never contain.

**Stop here.** Show the user the three opening lines, the full script with seconds beside each beat, the word count and the product facts you used. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Cast the actors

One portrait per person, and one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts and for how to describe each voice so it stays the same.

Look at every portrait before you go on. Video models refuse faces that look like real people.

### 4. Split the script into beats

About five beats of 4 to 10 seconds, each as long as its lines need. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the take

Tell the user you are about to make one video take. Write a single prompt in the structure in [references/04-video-prompt.md](references/04-video-prompt.md), with the portraits and the product picture as references.

### 6. Look at what came back

Pull frames, transcribe the dialogue, and check both against the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished take, not from the script. Then run the bundled script, which burns the captions, lays the music under the dialogue and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear how the acting and the music feel), and the product facts with where each is on the page.

## Rules that never bend

- **Everyone in it is fictional, and an adult.** Never a real person, brand, company, celebrity or professional title.
- **No fake news, leaks or real events.**
- **No health promise beyond what the product page says.**
- **No narrator.** Whoever speaks is on screen while they speak.
- **The first line is spoken in the first second.**
- **The product is shown in a clear close-up at the turning point, and named in the last beat** the way a person would say it.
- **No words inside the generated video.** Captions are added in the cut.
- **Show the script before you make anything.**
