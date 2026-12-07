---
name: storyboard-commercial-video
description: Make a short, cinematic product film (about 28 seconds, 9:16) that looks like a premium brand's TV spot. It is planned as a 3 by 3 storyboard grid drawn in one image, so every frame shares one look, and then filmed as a single take that follows the grid. Seven shots of four seconds each, one smooth camera move per shot, a sparse off-screen narrator and a clean hero shot of the product at the end. Use it when the product itself is the star. Covers the concept, the seven shots, the storyboard grid, the video prompt, the captions, the music and the final cut.
---

# Storyboard Commercial

A Storyboard Commercial is a short product film, the kind a premium brand runs on TV. It sells through desire: the product looks well made and worth having. There does not have to be a customer problem in it at all.

What makes it this format:

- **It is planned as a storyboard first.** Nine frames in a 3 by 3 grid, drawn as one image, so the light, the colours and the product match in every frame.
- **Seven shots, four seconds each.** Each shot is one smooth camera move with no cut inside it. The pace is fast.
- **One look throughout.** The same light, colours and kind of setting in every shot.
- **A sparse narrator.** An off-screen voice says a few short lines on the product's real benefits. Nobody on screen speaks.
- **It ends on the product alone**, in a clean hero shot.

## Before you start

Ask for these, and do not guess them:

1. **The product page and its photos.** The photos matter more here than in any other format: the film is made of close-ups of real details.
2. **The language** of the narration.
3. **Whether a person should be in it.** A model who wears or uses the product is allowed, at most one. Many of these films need no person, and a film without one can use the storyboard grid as a reference (see below).

Then check what you have to work with, and say plainly what is missing:

- **A video model** that takes several reference pictures, makes a narrator's voice, and runs about 30 seconds in one go with its own cuts.
- **An image model** that accepts reference pictures, for the clean product picture and the storyboard grid.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe**, for the cut.

This is how LocalAds makes this format, on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before spending more.

### With a person or without

| The film has | The storyboard grid | Why |
|---|---|---|
| Only the product | Drawn, and attached to the video prompt | The take follows its order and framing, so the result matches the plan |
| A person too | Not attached | The grid would hold a drawn realistic face, and video models refuse those |

With a person, the take is directed by the written shots alone. Expect less control over framing.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts and the details

Read the product page. Write down the name exactly as the brand spells it, every claim and number, and a list of the real details you can see in the photos: materials, textures, parts, marks. The close-ups come from this list and nowhere else.

### 2. Write the concept and the seven shots, and stop

A concept is one visual idea for the whole film: a setting, a look and a hook shot. Then write the seven shots and the narrator's lines. Read [references/01-concept-and-shots.md](references/01-concept-and-shots.md) first: it holds the shot order, how to write a shot as a frame and a motion, and the word limits.

**Stop here.** Show the user the concept, the seven shots and the lines. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Make the product picture, and the model if there is one

One clean picture of the real product, and a casting photo if a person is in the film. Read [references/02-product-and-cast.md](references/02-product-and-cast.md) for the exact prompts.

### 4. Draw the storyboard grid

One image holding all nine frames. Read [references/03-storyboard-grid.md](references/03-storyboard-grid.md) for the exact prompt and what to check on it. Show the grid to the user: it is the cheapest moment to change the look.

### 5. Write the video prompt and make the take

One prompt makes the whole film. Tell the user what you are about to make before you send it. Read [references/04-video-prompt.md](references/04-video-prompt.md) for the structure and a full worked example.

### 6. Look at what came back

Pull one frame per second and look at each. Redo the take only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the take, then run the bundled script, which burns the captions, lays the music under the narrator and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md) and hand over the video with a short note: what you checked and how, what you could not check, and which facts came from the product page.

## Rules that never bend

- **Show the product only as it really is.** Every close-up is of a detail that exists in the photos. Never invent a material, a part or a finish to make a prettier shot.
- **Exactly seven shots, each one continuous camera move.** No cut inside a shot.
- **One look.** If shot 4 has different light from shot 3, it reads as a different film.
- **Nobody on screen speaks.** Only the off-screen narrator.
- **No on-screen text, logos or captions in the generated picture.** The product's own printed mark is the one exception, and it must not change.
- **A person is shown through their face and posture.** Never focus on their body.
- **Only facts from the product page.**
- **Everyone in it is an adult.**
- **Show the shots before you make anything.**
