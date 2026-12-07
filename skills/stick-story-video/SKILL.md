---
name: stick-story-video
description: Make a short vertical stick-figure story video (15 to 30 seconds, 9:16). Flat stick people with round coloured heads act out one fast, dry story in bright 3D sets while a deadpan narrator tells it. Use it for a story from the news, a real-world story, a customer's everyday problem, or a product ad. Covers the script, the cast, the shots, the video prompts, the voice, the captions, the sound, the music and the final cut.
---

# Stick Story

A Stick Story is one small, dry story about one person, told by a narrator and acted out by stick people. It works because the first line is funny and the joke is the viewer's own problem.

What it looks and sounds like:

- **The people** are flat 2D stick figures: a big round head in one solid colour, two dot eyes, no mouth, thin black limbs.
- **The world** around them is a bright, sunlit 3D set, like a toy model of a room or a street.
- **The narrator** is young and deadpan, and states absurd things as plain fact. The stick people never speak.
- **The length** is 15 to 30 seconds, 9:16, with a new picture every 4 or 5 seconds.

## Before you start

Ask for these, and do not guess them:

1. **The story.** A link, a pasted article, a customer's problem, or a product page.
2. **Where it will be posted.** An ordinary post or an ad. An ad has extra rules (step 2).
3. **The language** of the narration.
4. **The length.** 20 seconds unless told otherwise. 30 at most.

Then check what you have to work with, and say plainly what is missing:

- **A video model.** Which one decides your route (below).
- **An image model** that accepts a reference image, for the character sheets.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The cut in step 7 needs both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images, make speech and sound itself, and run 15 seconds or more in one go | **One take** | One prompt makes the whole video with its own cuts and the narrator's voice. Fewest steps. Limit is the model's longest take, usually 30 seconds. |
| Only animate one start image for a few seconds | **Shot by shot** | You record the narrator first, draw a start picture for every shot, animate each one, and cut them to the voice. More steps, more control. |

We tested both routes on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

- **A real story:** find two sources. Write `sources.md`: every fact you plan to say, the link it came from, and the exact wording there.
- **A product:** read the product page. Write down the name exactly as the brand spells it, what it is, and every claim, number and price on the page. These are the only product facts you may use.

Read [references/01-story.md](references/01-story.md) for the rules on real people, quotes and invented characters.

### 2. Write the story, and stop

Write three first lines, pick the best, then write the script. Read [references/01-story.md](references/01-story.md) first: it holds the word budget, the three story shapes, the plain-words test and the ad rules.

**Stop here.** Show the user the three first lines, the full script with seconds beside each line, the word count and the sources. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Draw the cast

One picture per stick person, each with a different head colour. If it is an ad, also one clean picture of the real product. Read [references/02-cast.md](references/02-cast.md) for the exact prompts.

Look at every picture before you go on. A character with a mouth, shading or a second colour will be wrong in every shot after this.

### 4. Split the script into beats

One beat for every 4 or 5 seconds. Each beat is one action in one place. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make.

- **One take:** write a single prompt in the structure in [references/04-video-prompts.md](references/04-video-prompts.md), with the cast pictures as references.
- **Shot by shot:** record the narration, draw a start picture per beat, then animate each one. The same file has the prompts.

### 6. Look at what came back

Pull three frames from every clip (start, middle, end) and look at them. Redo a clip only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake per clip, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished voice, not from the script. Then run the bundled script, which cuts the clips together, burns the captions, lays the music under the voice and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voice and music feel),
- the sources, line by line,
- if the person in the story is invented, a sentence for the post text that says so.

## Rules that never bend

- **The stick people never speak and have no mouths.** A video model moves any mouth it sees when it hears a voice.
- **No words inside a generated picture.** Models spell them wrong. Screens and signs show plain coloured shapes. Add real words in the cut.
- **The joke is the person's struggle.** Never exaggerate a fact, or what a product does.
- **Never invent** history, statistics, studies, experts or an origin story.
- **Plain words.** If a twelve-year-old would stop on a word, replace it.
- **One narrator, one voice, start to finish.**
- **Show the script before you make anything.**
