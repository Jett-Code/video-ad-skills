---
name: song-video
description: Make a short vertical song ad (15 to 30 seconds, 9:16), a small animated music video. An off-screen singer sings a catchy rhyming story about the buyer's problem and the product, and every shot acts out one sung line. The song is made first and the silent pictures are laid under it. Covers the three ideas, the lyrics, the song prompt, timing every sung word, the character sheets, the shots, the silent video prompt, laying the song, the captions and the final cut.
---

# Song

A Song ad is a short music video. A singer you never see sings a catchy story about the viewer's problem and the product, and the pictures act out every line. It works because a rhyme with the product's name in it stays in the head long after the scroll.

What it looks and sounds like:

- **The singer is off screen.** No one on screen sings, speaks or moves their lips. A video model cannot match a mouth to a song it did not make.
- **One sung line per shot.** Each shot acts out the line being sung, and the cuts land on the lines.
- **The product is the turn of the story, halfway through.** Its name is sung in a short chorus line that comes back.
- **The pictures are 3D animation**, with 1 to 3 characters and the real product.
- **The song is the sound.** There is no narrator and no background score.
- **The length** is 15 to 30 seconds, 9:16. LocalAds writes these to fill 26 to 30 seconds in about 6 shots of 4 to 6 seconds.

## The order is different here

In most formats the pictures come first and the sound is fitted to them. Here the song comes first:

1. write the lyrics
2. make the song and let the user hear it
3. find when each word is sung
4. make silent pictures, one shot per line
5. lay the song over them

The song is made before any video because it is cheap, it is the thing the user can judge fastest, and everything after it depends on it.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A link to its page, and its real photos.
2. **Who buys it**, if the page does not make that plain.
3. **The language** of the song.
4. **The style of song and the singer.** See the choices in [references/02-song.md](references/02-song.md). A catchy pop jingle sung by a woman, unless told otherwise.
5. **The length.** 26 to 30 seconds unless told otherwise. 30 at most for one take.

Then check what you have to work with, and say plainly what is missing:

- **A music model that sings lyrics you give it.** Without one, this format cannot be made.
- **A model that can listen to audio**, to time the sung words. Ordinary speech-to-text is not reliable on singing.
- **A video model**, and **an image model** that accepts a reference image.
- **ffmpeg and ffprobe.**

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images and run 15 seconds or more in one go | **One take** | One prompt makes the whole silent video with its own cuts. The cuts land near the lines, not exactly on them. |
| Only make a few seconds at a time | **Shot by shot** | One silent clip per line, each cut to start exactly when its line is sung. More steps, tighter timing. |

This is how LocalAds makes this format: the song on Lyria 3.5, and the pictures as one silent take on Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest. We have not tested the shot-by-shot route for this format.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

- Read the product page. Write down the name exactly as the brand spells it, what the product is, and every claim, number and price on the page. These are the only product facts you may use.
- Write down who buys it, and the one problem or wish that brings them to it. Every idea is built on that.

### 2. Write three ideas, then the lyrics, and stop

Read [references/01-lyrics.md](references/01-lyrics.md) first: it holds what makes a song ad work, the rules for every line, and how the shots and the lines fit together.

**Stop twice.** Show the three ideas and wait for a pick. Then show the lyrics with the shot beside each line. Wait for a yes.

### 3. Make the song, and stop again

Write the song prompt, make the song, and time every sung word. Read [references/02-song.md](references/02-song.md).

**Stop here.** Give the user the song file and the lyrics as sung. You cannot hear it. They can judge it in ten seconds. Make no picture until they say yes.

### 4. Draw the cast and the product picture

One picture per on-screen character and one clean picture of the real product. Read [references/03-cast.md](references/03-cast.md). The singer has no picture.

### 5. Make the silent video

Before you spend anything, tell the user how many images and clips you are about to make. Then write the prompt from [references/04-shots-and-video-prompts.md](references/04-shots-and-video-prompts.md). Nobody speaks or sings in it.

### 6. Look at what came back

Pull one frame per second, and find where the cuts fell. Redo it only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake, then tell the user what is still wrong.

### 7. Lay the song, add the captions, and cut

Trim the song to start just before its first sung word, then run the bundled script with the song in the voice slot:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-song-captions-cut.md](references/05-song-captions-cut.md) for the trim command, the plan file and why the speed must stay at 1.

### 8. Check it and hand it over

Run the final checks in [references/06-checks.md](references/06-checks.md). Hand over the video with a short note: what you checked and how, what you could not check (you cannot hear the song or feel whether the cuts sit on the beat), and which line of the product page each claim came from.

## Rules that never bend

- **No one on screen sings, speaks or moves their lips.**
- **One sung line per shot, starting when the shot starts.**
- **The product's name is sung at least twice, in the same short chorus line.**
- **The product is on screen in at least the last two shots.**
- **The cut is never sped up or slowed down.** It is timed to the music.
- **Describe the music. Never name an artist, a band, a film or a brand to set the style.**
- **Every character is an original design**, and the product is never redrawn.
- **Only facts from the product page.**
- **The user hears the song before any picture is made.**
