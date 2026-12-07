---
name: podcast-with-animation-video
description: Make a short vertical explainer ad split in two (15 to 30 seconds, 9:16). The bottom half is a close-up from a real-looking video podcast, the top half is an animation that shows exactly what is being said, and one-word captions sit on the line between them. Use it when the viewer's question has an answer that can be shown, such as how something works inside. Covers the script, the two people, the room, the animation, the video prompts, the stacking, the captions, the music and the final cut.
---

# Podcast with Animation

A Podcast with Animation is a vertical clip from a real-looking video podcast, split in two. People stay for the explanation: they hear it from a person below and watch it happen above.

What it looks and sounds like:

- **The bottom half is the podcast.** Two people at microphones, a close-up of whoever speaks, looking at the other person off camera.
- **The top half is an animation** that shows exactly what is being said, sentence by sentence: inside the body, how something works, before and after, the product in action.
- **One-word captions sit on the line between the two halves.**
- **It opens on a curious question**, such as "What happens if you skip sunscreen for a year?". Then the guest explains like an expert friend.
- **The product comes up about halfway**, as the answer to the problem, and the animation shows it working.
- **It ends right after the explanation**, on one short line.
- **The length** is 15 to 30 seconds, 9:16.

It suits products with something to explain: software, services, courses, and physical products in health, beauty, food, home, appliances and electronics.

## Before you start

Ask for these, and do not guess them:

1. **The product.** A product page or a written brief. Every fact about the product comes from it.
2. **Who is talking.** The default is a host and a guest who uses the product.
3. **The language** the two people speak.
4. **The length.** 30 seconds unless told otherwise.

Then check what you have to work with, and say plainly what is missing:

- **A video model that makes people speak.** Which one decides your route (below).
- **An answer to the face question.** Many video models refuse a realistic face as a reference image. Read [references/02-people-and-room.md](references/02-people-and-room.md) before you draw anyone.
- **An image model that edits a photo from references**, if you go shot by shot.
- **Speech-to-text with word timings**, for captions.
- **A music source**, or the user's own track.
- **ffmpeg and ffprobe.** The stacking and the cut need both.

### Pick a route

| Your video model can | Route | What it means |
|---|---|---|
| Take several reference images, make speech itself, hold a split frame, and run 15 seconds or more in one go | **One take** | One prompt makes the whole split clip with both voices. Fewest steps. Check the first result closely: a split frame is a lot to ask of one prompt. |
| Animate one start image for a few seconds and speak the lines you give it | **Two clips per shot** | For each shot you make a podcast close-up and a silent 16:9 animation, and stack them. More steps, and each half is exactly what you asked for. |

This is how LocalAds makes this format, on Seedance 2.5, as one take. Before that it made two clips per shot on Gemini Omni and stacked them, and those prompts are in this skill too. Other models with the same abilities should work, but we have not tested them, so check the first result before making the rest.

## The steps

Do them in order. Each step says when to stop and show the user.

### 1. Get the facts

Read the product page. Write down the name exactly as the brand spells it, what it is, and every claim, number, price and offer on the page, in the page's own words. Keep words like "up to". These are the only product facts you may use.

Then write down the explanation itself, sentence by sentence, with where each sentence comes from. An explainer that explains something untrue is worse than no video.

### 2. Write the script, and stop

Write three opening questions, pick the best, then write the conversation and, beside every line, what the top half shows. Read [references/01-script.md](references/01-script.md) first.

**Stop here.** Show the user the three questions, the full script with seconds and the top-half sentence beside each line, the word count and the sources. Make nothing until they say yes. Every later step costs money and this one does not.

### 3. Cast the two people and pick the room

Read [references/02-people-and-room.md](references/02-people-and-room.md) for the casting rules, the portrait prompt, the room list and how to build each camera's still from a real photo.

### 4. Split the script into shots

Every shot is one close-up of one person below and one animated idea above, 4 to 6 seconds. Read [references/03-shots.md](references/03-shots.md).

### 5. Make the video

Before you spend anything, tell the user how many images and clips you are about to make. Two clips per shot doubles the clip count.

- **One take:** write a single prompt in the structure in [references/04-video-prompts.md](references/04-video-prompts.md).
- **Two clips per shot:** make the close-up and the animation for each shot, then stack them. The same file has both prompts and the stacking command.

### 6. Look at what came back

Pull three frames from every clip and look at them, and transcribe the speech. Redo a clip only for a reason on the list in [references/06-checks.md](references/06-checks.md). Allow one retake per clip, then tell the user what is still wrong.

### 7. Captions, music and the cut

Get the word timings from the finished clip, not from the script. Then run the bundled script, which joins the clips, burns the captions on the seam, lays the music under the voices and sets the loudness:

```
python3 scripts/assemble.py plan.json
```

Read [references/05-sound-captions-cut.md](references/05-sound-captions-cut.md) for the plan file, the music prompt and what each setting is for.

### 8. Check it and hand it over

Run the checks in [references/06-checks.md](references/06-checks.md): one frame per second of the final file, the heard words against the script, the length and the loudness.

Hand over the video with a short note:

- what you checked and how,
- what you could not check (you cannot hear how the voices and music feel),
- where each product fact and each sentence of the explanation came from.

## Rules that never bend

- **The top half shows the idea itself, literally.** Never text, never numbers, never talking people.
- **The two people are original, everyday adults.** Never a real or famous person, and never a doctor, lawyer or anyone with a professional title. The guest explains like a friend who knows, not like a qualified expert.
- **The explanation is true and checked.** Every product fact is from the product page, in its wording.
- **Close-ups look at the other person, never at the lens.**
- **One close-up, one person, one speaker.**
- **Captions sit on the seam**, halfway down the frame, and nowhere else.
- **Nobody tells the viewer to click, tap or swipe.**
- **Show the script before you make anything.**
