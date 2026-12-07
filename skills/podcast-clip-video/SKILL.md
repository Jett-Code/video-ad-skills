---
name: podcast-clip-video
description: Make a short vertical ad that looks like a clip cut from a real video podcast (15 to 30 seconds, 9:16). Two people at microphones, a close-up on whoever speaks, fast cuts, opening mid-conversation on a hook, with the product coming up casually about halfway. Covers the script, the two people, the room, the shots, the video prompts, the captions, the music and the final cut.
---

# Podcast Clip

A Podcast Clip looks like something cut from a real video podcast: two people talking at microphones, filmed by a close-up camera on each. It sells because it does not look like an ad. It borrows the trust of a candid conversation.

What it looks and sounds like:

- **Two people, two close-ups.** Each close-up looks at the other person, never at the lens. Both people never need to be in one frame, because vertical clips of real podcasts are close-ups.
- **It opens mid-conversation on a hook.** A surprising question or confession about the viewer's problem. No greeting, no show intro.
- **One person speaks for the viewer**, with short, doubtful reactions. The other answers from their own experience.
- **It cuts fast**, every 2 to 5 seconds, between the speaker and quick reaction shots.
- **The product comes up casually, about halfway**, as what changed things.
- **The length** is 15 to 30 seconds, 9:16.

It suits products people talk through before buying: software, services, courses, and physical products in health, beauty, food, home and electronics.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A product page or a written brief. Every fact, number and result in the video comes from it.
2. **Who is talking.** The default is a host and a guest who uses the product.
3. **The language** the two people speak.
4. **The length.** 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model that makes people speak.** Which one decides your route (below).
- **An answer to the face question.** Many video models refuse a realistic face as a reference image. Read [references/02-people-and-room.md](references/02-people-and-room.md) before you draw anyone.
- **An image model that edits a photo from references**, if you go shot by shot.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images, make speech itself, and run 15 seconds or more in one go | **One take** | One prompt makes the whole clip with its own cuts and both voices. The voices cannot drift, because it is one recording. |
| Animate one start image for a few seconds and speak the lines you give it | **Shot by shot** | You build a real-looking still for each camera, animate each close-up from it, and cut them together. More steps, and the room is a real photo. |

This is how LocalAds makes this format, on Seedance 2.5, as one take. Before that it made it shot by shot on Gemini Omni, and those prompts are in this skill too. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, and every claim, number, price and offer on the page, in the page's own words. Keep words like "up to". These are the only product facts you may use.

### 2. Write the script, and stop

Write three opening lines, pick the best, then write the conversation. Read [references/01-script.md](references/01-script.md) first: it holds the hook, the two roles, the word budget and how the two people talk.

**Stop here.** Show the user the three opening lines, the full script with seconds beside each line, the word count and where each fact came from. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Cast the two people and pick the room

Two original, everyday adults, with one line of appearance and one line of voice each, and one of the seven rooms. Read [references/02-people-and-room.md](references/02-people-and-room.md) for the casting rules, the portrait prompt, the room list and, for the shot-by-shot route, how to build each camera's still from a real photo.

### 4. Split the script into close-ups

Every beat is one close-up of one person, 4 to 6 seconds, and only that person speaks in it. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

- **One take:** write a single prompt in the structure in [references/04-video-prompts.md](references/04-video-prompts.md).
- **Shot by shot:** animate each close-up from its camera's still. The same file has the prompt.

### 6. Look at what came back

Pull three frames from every clip and look at them, and transcribe the speech. Redo a clip only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake per clip, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished clip, not from the script. Then run the bundled script, which joins the clips, burns the captions, lays the music under the two voices and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voices and music feel),
- where each product fact came from,
- a sentence for the post text saying the two people are not real, if the platform or the user wants one.

## Rules that never bend

- **The two people are original, everyday adults.** Never a real or famous person, and never a doctor, lawyer or anyone with a professional title.
- **Close-ups look at the other person, never at the lens.** A look into the camera turns a podcast into an advert.
- **One close-up, one person, one speaker.** Whoever speaks is the one on screen.
- **No greeting and no show intro.** The first line is the hook, said mid-conversation.
- **Every result is a fact from the product page**, in the page's wording. No invented amounts, numbers or outcomes.
- **Nobody tells the viewer to click, tap or swipe.** The last line names the next step, or is just a punchline.
- **No words inside a generated picture**, and no music from the video model. Captions and music go on in the cut.
- **Show the script before you make anything.**
