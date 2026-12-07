<div align="center">

# Before / After

**One place in a home is shown with its problem, then the same place from the same camera once the product is in use.**

Part of [Video Ad Skills](../../README.md) · E3 · 15 to 30 seconds, 9:16

**Send your AI agent one message and get back a finished Before / After video.**

[Get started](#quick-start) · [What is inside](#inside) · [All formats](../../README.md#formats) · [LocalAds](#made-by)

<a href="../../assets/videos/before-after.mp4"><img src="../../assets/previews/before-after.webp" alt="Before / After example: click to view or download the clip" width="300"></a>

</div>

One place, before and after the product. The change happens in one continuous shot, which is the reason the video is believed.

- **The look**: One fixed camera and one light for the before, the change and the after.
- **Made for**: A product that visibly changes a place in a home, such as a wall, a desk, a shelf or a sink.
- **Length**: 15 to 30 seconds, 9:16
- **You bring**: A video model that speaks, an image model that can edit, speech-to-text and ffmpeg

<a id="two-ways"></a>

## Two ways to use it: in a coding agent, or in a chat

<table>
<thead>
<tr>
<th align="center" valign="middle"></th>
<th align="center" valign="middle"><div align="center">A · In a coding agent</div></th>
<th align="center" valign="middle"><div align="center">B · In a chat</div></th>
</tr>
</thead>
<tbody>
<tr>
<td align="center" valign="middle"><strong>Where</strong></td>
<td align="left" valign="middle">Claude Code, Codex, Cursor, or any agent that can read files and run commands on your computer.</td>
<td align="left" valign="middle">An ordinary Claude or ChatGPT chat, on a computer or a phone.</td>
</tr>
<tr>
<td align="center" valign="middle"><strong>What it does</strong></td>
<td align="left" valign="middle">Reads the skill, writes the script, makes the cast pictures and the clips with your model accounts, adds captions and music, and cuts the finished video.</td>
<td align="left" valign="middle">Reads the skill you paste in and writes the script, the cast prompts and the video prompt.</td>
</tr>
<tr>
<td align="center" valign="middle"><strong>Best for</strong></td>
<td align="left" valign="middle">Making the whole video without leaving the terminal.</td>
<td align="left" valign="middle">People who already have a video tool they like and want the hard part, the words and the prompts, done well.</td>
</tr>
<tr>
<td align="center" valign="middle"><strong>You do</strong></td>
<td align="left" valign="middle">Approve the script, then check the first result.</td>
<td align="left" valign="middle">Approve the script, then run the prompts in your own video tool and cut the clips yourself.</td>
</tr>
<tr>
<td align="center" valign="middle"><strong>You get</strong></td>
<td align="left" valign="middle">The script, the pictures, the clips and one finished 9:16 video file.</td>
<td align="left" valign="middle">The script and every prompt, ready to paste.</td>
</tr>
<tr>
<td align="center" valign="middle"><strong>Cost</strong></td>
<td align="left" valign="middle">Your agent's plan, plus what your video, image and speech services charge.</td>
<td align="left" valign="middle">Your chat plan, plus what your video tool charges.</td>
</tr>
</tbody>
</table>

<a id="made-by"></a>

#### Made by LocalAds

<table>
<tr>
<td width="140" align="center" valign="middle"><a href="https://makelocalads.com/mcp?utm_content=before-after&amp;utm_source=github&amp;utm_medium=readme&amp;utm_campaign=video_ad_skills"><strong>LocalAds</strong></a></td>
<td><p>These skills are how <a href="https://makelocalads.com/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=video_ad_skills">LocalAds</a> makes each format. If you only want a video, you probably do not need LocalAds: the skill is the whole method, and it is free.</p><p>LocalAds is for when you want to make winning ads backed by trends and competitors. It makes static and video ads for your product, pushes them to your ad platforms and shows how each one performs. It works inside Claude and ChatGPT: add <code>https://mcp.makelocalads.com/mcp</code> as a connector, then ask for an ad in plain words. <a href="https://makelocalads.com/mcp?utm_content=before-after&amp;utm_source=github&amp;utm_medium=readme&amp;utm_campaign=video_ad_skills">How to add it</a>.</p></td>
</tr>
</table>

<a id="quick-start"></a>

## Get started

This is how LocalAds makes this format, with Seedance 2.5. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more.

### Step 1: Install the skill

Send this to your AI agent:

```text
Help me install this skill:
https://github.com/Jett-Code/video-ad-skills/tree/main/skills/before-after-video

After installation, read SKILL.md and tell me you are ready.
```

Or in the terminal, for Claude Code:

```bash
git clone https://github.com/Jett-Code/video-ad-skills.git
cp -r video-ad-skills/skills/before-after-video ~/.claude/skills/
```

In a chat, copy `SKILL.md` and the files in `references/` and paste them in before your request.

### Step 2: Start with this prompt

```text
Use the before-after-video skill in this folder. Read SKILL.md first.
Make a 30-second Before / After video for: [your product page link]
The place it changes: [for example, the floor under a desk]. How the change happens: [someone puts it in place].
Language: English.
Show me three ideas and the full script, then the before and after photos, before you make the video.
```

The agent asks for anything missing, writes the script and stops. Nothing is made until you say yes.

### Step 3: Check it, then post it

The skill ends with a hand-over note: what the agent checked and how, and what it could not check. Watch the video once with the sound on before you post.

<a id="inside"></a>

## What is inside

9 files, about 9,300 words. Every rule has its reason beside it.

| File | What it holds |
|---|---|
| [`SKILL.md`](SKILL.md) | Where the agent starts: what to ask, what your models must do, the steps, and the rules that never bend |
| [`references/01-story.md`](references/01-story.md) | The story |
| [`references/02-cast-and-product.md`](references/02-cast-and-product.md) | The people and the product |
| [`references/03-two-photos.md`](references/03-two-photos.md) | The two photos |
| [`references/04-scenes.md`](references/04-scenes.md) | Scenes |
| [`references/05-video-prompt.md`](references/05-video-prompt.md) | The video prompt |
| [`references/06-sound-captions-cut.md`](references/06-sound-captions-cut.md) | Sound, captions and the cut |
| [`references/07-checks.md`](references/07-checks.md) | Checks |
| [`scripts/assemble.py`](scripts/assemble.py) | Joins the clips, burns the captions, lays the music under the voice and sets the loudness |

<a id="faq"></a>

## Frequently Asked Questions

### Q1. Is this really free?

Yes, under the MIT licence, for personal and commercial work. Your agent's plan and your model accounts have their own costs.

### Q2. Which tools do I need?

A video model that speaks, an image model that can edit, speech-to-text and ffmpeg. The first section of [`SKILL.md`](SKILL.md) lists exactly what each one must be able to do.

### Q3. Has it been tested?

It is written from the method LocalAds runs in its own product for this format. As a skill it is new, and any route we have not tested is marked as such inside it. If a step fails for you, [open an issue](https://github.com/Jett-Code/video-ad-skills/issues) with the model you used.

## License

Released under the [MIT License](../../LICENSE). See the [main README](../../README.md#license) for the notes on the sample clips.
