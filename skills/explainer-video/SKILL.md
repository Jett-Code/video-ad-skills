---
name: explainer-video
description: Make a short vertical ad where one person talks straight to the camera and explains a problem the viewer has, like a knowledgeable friend (15 to 30 seconds, 9:16). A hook about a mistake the viewer is probably making, a short numbered list of real points, then the product held up as the answer. The presenter is an ordinary person with no title, uniform or claimed qualification. Covers the script, the presenter, the shots, the video prompts, the captions, the music and the final cut.
---

# Explainer

An Explainer is one person, filmed on a phone in natural light, talking straight to the camera about a problem the viewer has. It works when the middle is useful by itself, even to someone who never buys.

This is the honest version of the "doctor reveals" and "ex-employee exposes" ads. The presenter has no title and no backstory. Their authority comes from clear, specific facts.

What it looks and sounds like:

- **The first 2 seconds hook** with a specific, surprising line about a mistake the viewer is probably making, said while the presenter holds up the product or shows the problem.
- **The middle gives real value:** a short numbered list (mistakes, tips, myths, or the reasons the problem happens), said plainly.
- **The product comes in as the answer to the biggest point**, held up to the camera, with the facts from its page.
- **It ends on one plain call to action.**
- **One room, one outfit, one framing.** Only how close the camera is, and what the presenter holds, change.
- **The length** is 15 to 30 seconds, 9:16.

It suits almost anything that solves a problem people get wrong: physical products, software, services, digital products and courses.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A product page or a written brief. Every number and every fact about the product comes from it.
2. **The angle.** Mistakes people make, useful tips, why the problem happens, or myth against fact. If the user has no view, pick the one that fits the product best and say why.
3. **Where the presenter films.** The default is where the product is used.
4. **The language.**
5. **The length.** 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model that makes a person speak.** Which one decides your route (below).
- **An answer to the face question.** Many video models refuse a realistic face as a reference image. Read [references/02-presenter-and-product.md](references/02-presenter-and-product.md) before you draw anyone.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take reference images, make speech itself, and run 15 seconds or more in one go | **One take** | One prompt makes the whole video with its own changes of framing. The voice cannot drift, because it is one recording. |
| Make a few seconds at a time, with speech | **Shot by shot** | One clip per point, cut together. More steps, and the voice and the room must be held steady by hand. |

This is how LocalAds makes this format, on Seedance 2.5, as one take. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, how it is used, and every claim, number, price and offer on the page, in the page's own words. These are the only product facts you may use.

Then list the points about the problem you plan to make. Each must be common knowledge that you can check. Note where you checked it.

### 2. Write the script, and stop

Write three opening lines, pick the best, then write the script. Read [references/01-script.md](references/01-script.md) first: it holds the four angles, the word budget, what the presenter may and may not claim to be, and how to state the product's benefits.

**Stop here.** Show the user the three opening lines, the full script with seconds beside each line, the word count, and the source of each point and each product fact. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Cast the presenter and prepare the product

One original adult, their room, and one clean picture of the real product. Read [references/02-presenter-and-product.md](references/02-presenter-and-product.md).

### 4. Split the script into shots

One shot per point, each about 6 seconds, the presenter talking to the camera in every one. Read [references/03-shots.md](references/03-shots.md).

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
- the source of every point and every product fact, line by line.

## Rules that never bend

- **The presenter is nobody in particular.** Never a doctor, dermatologist, scientist, ex-employee or insider. No claimed qualification, employer or years of experience. No lab coat, scrubs or stethoscope.
- **Nothing is "secret", "leaked" or "what they don't want you to know".**
- **Points about the problem are common knowledge. Every number and every fact about the product is from its page.**
- **Benefits are stated exactly as the page states them**, as what the product claims or is tested for. Add nothing about health or results.
- **The presenter is on screen, talking to the camera, in every shot.** No cutaway shots of the product alone.
- **The product is only ever in the presenter's hands**: held up, or a little applied or used, as its page describes.
- **Nobody tells the viewer to click, tap or swipe.**
- **Show the script before you make anything.**
