---
name: found-footage-video
description: Make a short vertical ad (15 to 30 seconds, 9:16) that looks like a recording someone found, not like an ad. Four looks, each with its own story structure: a 1980s local TV show on VHS, a 1990s home camcorder tape, a dashcam clip, or a security camera clip. Something odd and funny happens on camera, the product is the reason, and the ad ends on a clean shot of the product. Covers picking the look, the story, the cast, the video prompt, the tape look (grain, colour and on-screen text such as a channel name or a running clock), the captions, the music and the final cut.
---

# Found Footage

A Found Footage ad looks like a real recording someone found. It stops the scroll because it reads as content, not as a commercial. Something odd, funny or surprising happens on camera in the first 2 seconds, and the product turns out to be the reason.

What it looks and sounds like:

- **The picture** is filmed as if on old or cheap equipment, then given that equipment's grain and colour in the cut.
- **The on-screen text** belongs to the recording: a channel name and a headline, a REC light and a date, a running clock.
- **The story** is clearly staged and light-hearted. Nothing bad happens to anyone.
- **The ending** leaves the footage: a clean, sharp shot of the product alone while a voice says its name and what to do next.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these for 26 to 30 seconds.

## The four looks

Pick the look before the story. Each one has its own structure, so a story written for one does not fit another.

| Look | What the viewer thinks it is | Who talks |
|---|---|---|
| Retro TV show (VHS) | A 1980s local TV show about a strange trend in town | Two hosts and people on the street, on camera |
| Home camcorder | A 1990s home video where something funny happens | The person filming (never seen) and the person on screen |
| Dashcam | A car's camera catching something odd on the street | The people in the car (never seen) |
| Security camera | A fixed camera catching someone doing something funny | A narrator, like a friend showing you the clip |

Read [references/01-looks.md](references/01-looks.md) for each look's style sentence, story structure, rules, on-screen text and music.

## Before you start

Ask for these, and do not guess them:

1. **The product page**, or the product's facts and photos.
2. **The look.** If the user has no view, suggest one with a reason and let them choose.
3. **The language** of the speech.
4. **The length.** 28 seconds unless told otherwise. 30 at most.

Then check what you have to work with, and say plainly what is missing:

- **A video model** that takes several reference pictures, makes speech with lips that match, and runs up to 30 seconds in one go with its own cuts.
- **An image model** that accepts a reference picture, for the cast and the clean product picture.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe**, for the tape look and the cut.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before spending more.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim, number and price on the page. These are the only product facts you may use.

### 2. Write the story, and stop

Write the story for the chosen look. Read [references/01-looks.md](references/01-looks.md) for the look's structure and [references/02-story.md](references/02-story.md) for the rules every look shares: the first 2 seconds, the word budget, the role names and what is never allowed.

**Stop here.** Show the user the look, the script with seconds beside each line, the word count and the on-screen text you plan to add. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make the cast and the product picture

One picture per person seen on camera, and one clean picture of the real product. Read [references/03-cast.md](references/03-cast.md) for the exact prompts, and for what to do when a video model refuses a picture of a face.

### 4. Write the video prompt and make the take

One prompt makes the whole video. Before you send it, tell the user what you are about to make. Read [references/04-video-prompt.md](references/04-video-prompt.md) for the structure and a full worked example.

### 5. Look at what came back

Pull frames from the take and look at them. Redo it only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 6. Add the tape look and the on-screen text

The video model films the scenes. The grain, the colour and the text go on afterwards with ffmpeg, because a model spells on-screen text wrong and cannot keep a clock running. Read [references/05-tape-sound-cut.md](references/05-tape-sound-cut.md) for the filters and the commands for each look.

### 7. Captions, music and the cut

Get the word timings from the finished take, then run the bundled script, which burns the captions, lays the music under the voices and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

The same file, [references/05-tape-sound-cut.md](references/05-tape-sound-cut.md), has the plan file and the music prompt for each look.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md) and hand over the video with a short note: what you checked and how, what you could not check, and which facts came from the product page.

## Rules that never bend

- **It is staged and it says so.** Every frame carries a small line that it is a dramatization made with AI. A found-footage ad that fools people is a problem for the brand.
- **Never a crime, accident, injury, disaster or emergency.** No theft, no crash, no near miss.
- **Never news.** No anchors, reporters, news graphics or breaking stories. Video models block news footage, and fake news is not a joke a brand should make.
- **Nothing real except the product.** No real event, channel, show, host, person or other brand.
- **Roles, not names.** Call people "the host" or "the driver". Nobody says a personal name.
- **No words in the generated picture.** Channel names, headlines and clocks are added in the cut.
- **Only facts from the product page.**
- **Everyone in it is an adult.**
- **Show the script before you make anything.**
