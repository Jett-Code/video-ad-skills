<div align="center">

# Song

**A catchy song about the buyer's problem and the product, with an animated shot acting out every sung line.**

Part of [Video Ad Skills](../../README.md) · A6 · 15 to 30 seconds, 9:16

**Send your AI agent one message and get back a finished Song video.**

[Get started](#quick-start) · [What is inside](#inside) · [All formats](../../README.md#formats) · [LocalAds](#made-by)

<a href="../../assets/videos/song.mp4"><img src="../../assets/previews/song.webp" alt="Song example: click to view or download the clip" width="300"></a>

</div>

A small animated music video. An off-screen singer sings a catchy rhyming story about the buyer's problem and the product, and every shot acts out one sung line.

- **The look**: Animated shots cut on the sung lines. Nobody on screen sings or moves their lips. The song is made first and the silent pictures are laid under it.
- **Made for**: A product whose name you want stuck in someone's head.
- **Length**: 15 to 30 seconds, 9:16
- **You bring**: A music model that sings your lyrics, a model that can listen to audio, a video model, an image model and ffmpeg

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
<td width="140" align="center" valign="middle"><a href="https://makelocalads.com/mcp?utm_content=song&amp;utm_source=github&amp;utm_medium=readme&amp;utm_campaign=video_ad_skills"><strong>LocalAds</strong></a></td>
<td><p>These skills are how <a href="https://makelocalads.com/?utm_source=github&amp;utm_medium=readme&amp;utm_campaign=video_ad_skills">LocalAds</a> makes each format. If you only want a video, you probably do not need LocalAds: the skill is the whole method, and it is free.</p><p>LocalAds is for when you want to make winning ads backed by trends and competitors. It makes static and video ads for your product, pushes them to your ad platforms and shows how each one performs. It works inside Claude and ChatGPT: add <code>https://mcp.makelocalads.com/mcp</code> as a connector, then ask for an ad in plain words. <a href="https://makelocalads.com/mcp?utm_content=song&amp;utm_source=github&amp;utm_medium=readme&amp;utm_campaign=video_ad_skills">How to add it</a>.</p></td>
</tr>
</table>

<a id="quick-start"></a>

## Get started

This is how LocalAds makes this format, with Seedance 2.5 for the pictures, Lyria 3.5 for the song. Other models with the same abilities should work, but we have not tested them, so check the first result before you make more.

### Step 1: Install the skill

Send this to your AI agent:

```text
Help me install this skill:
https://github.com/Jett-Code/video-ad-skills/tree/main/skills/song-video

After installation, read SKILL.md and tell me you are ready.
```

Or in the terminal, for Claude Code:

```bash
git clone https://github.com/Jett-Code/video-ad-skills.git
cp -r video-ad-skills/skills/song-video ~/.claude/skills/
```

In a chat, copy `SKILL.md` and the files in `references/` and paste them in before your request.

### Step 2: Start with this prompt

```text
Use the song-video skill in this folder. Read SKILL.md first.
Make a Song ad for: [link to the product page]
The product photos are in: [folder or links]
Language: English. Style: [catchy pop jingle / acoustic ballad / country / hip-hop / Indian film pop]. Singer: [a woman / a man].
Show me three ideas, then the lyrics, then let me hear the song, before you make any video.
```

The agent asks for anything missing, writes the script and stops. Nothing is made until you say yes.

### Step 3: Check it, then post it

The skill ends with a hand-over note: what the agent checked and how, and what it could not check. Watch the video once with the sound on before you post.

<a id="inside"></a>

## What is inside

8 files, about 7,200 words. Every rule has its reason beside it.

| File | What it holds |
|---|---|
| [`SKILL.md`](SKILL.md) | Where the agent starts: what to ask, what your models must do, the steps, and the rules that never bend |
| [`references/01-lyrics.md`](references/01-lyrics.md) | The lyrics |
| [`references/02-song.md`](references/02-song.md) | The song |
| [`references/03-cast.md`](references/03-cast.md) | The cast |
| [`references/04-shots-and-video-prompts.md`](references/04-shots-and-video-prompts.md) | Shots and the video prompt |
| [`references/05-song-captions-cut.md`](references/05-song-captions-cut.md) | Laying the song, the captions and the cut |
| [`references/06-checks.md`](references/06-checks.md) | Checks |
| [`scripts/assemble.py`](scripts/assemble.py) | Joins the clips, burns the captions, lays the music under the voice and sets the loudness |

<a id="faq"></a>

## Frequently Asked Questions

### Q1. Is this really free?

Yes, under the MIT licence, for personal and commercial work. Your agent's plan and your model accounts have their own costs.

### Q2. Which tools do I need?

A music model that sings your lyrics, a model that can listen to audio, a video model, an image model and ffmpeg. The first section of [`SKILL.md`](SKILL.md) lists exactly what each one must be able to do.

### Q3. Has it been tested?

It is written from the method LocalAds runs in its own product for this format. As a skill it is new, and any route we have not tested is marked as such inside it. If a step fails for you, [open an issue](https://github.com/Jett-Code/video-ad-skills/issues) with the model you used.

## License

Released under the [MIT License](../../LICENSE). See the [main README](../../README.md#license) for the notes on the sample clips.
