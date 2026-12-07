#!/usr/bin/env python3
"""Cut the generated clips into the finished video.

    python3 assemble.py plan.json

It trims and joins the clips, lays the narrator over them (when the voice is a
separate recording), burns short captions from the word timings, puts the
music under the voice, and sets the loudness to -14 LUFS.

Needs ffmpeg and ffprobe on the PATH. Python standard library only.
The plan file is described in references/05-sound-captions-cut.md.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

MUSIC_LEVEL = 0.25   # the music's level with nobody speaking
MUSIC_DUCK = 0.7     # how much of that is taken away while the narrator speaks
RAMP = 0.15          # seconds the music takes to drop and to come back
TARGET_LUFS = -14.0
AUDIO = "aformat=sample_rates=48000:channel_layouts=stereo"


def fail(message):
    sys.exit(f"assemble.py: {message}")


def run(args, cwd=None):
    done = subprocess.run(args, cwd=cwd, capture_output=True, text=True)
    if done.returncode != 0:
        fail(f"{args[0]} failed:\n{done.stderr.strip()[-1500:]}")
    return done


def seconds_of(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path]).stdout.strip()
    return float(out)


def has_audio(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", path]).stdout
    return bool(out.strip())


def caption_cues(words, max_words, max_chars):
    """Groups timed words into captions of 1 to 3 words that never cross a pause or a sentence end."""
    cues, group = [], []

    def flush():
        if group:
            cues.append({"text": " ".join(w["shown"] for w in group), "start": group[0]["start"], "end": group[-1]["end"]})
            group.clear()

    for word in words:
        # A caption reads better without quote marks or a trailing comma or full stop.
        shown = re.sub(r"^[\"'‘“(\[]+|[\"'’”)\].,!?;:।]+$", "", str(word["word"]).strip()).upper()
        if not shown:
            continue
        item = {"shown": shown, "start": float(word["start"]), "end": float(word["end"]), "raw": str(word["word"])}
        if group:
            last = group[-1]
            text = " ".join(w["shown"] for w in group)
            ends_sentence = bool(re.search(r"[.!?।][\"')\]]*$", last["raw"].strip()))
            paused = item["start"] - last["end"] > 0.35
            if len(group) >= max_words or len(text) + 1 + len(shown) > max_chars or ends_sentence or paused:
                flush()
        group.append(item)
    flush()
    # Each caption stays until the next one starts, a beat longer at a pause.
    for index, cue in enumerate(cues):
        hold = cue["end"] + 0.25
        nxt = cues[index + 1]["start"] if index + 1 < len(cues) else None
        cue["end"] = hold if nxt is None else min(nxt, max(hold, cue["start"] + 0.2))
    return cues


def ass_time(t):
    t = max(0.0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def write_captions(cues, path, width, height, top, size, font, max_chars):
    outline = max(4, round(width / 110))
    lines = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {width}", f"PlayResY: {height}", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Cap,{font},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H73000000,-1,0,0,0,100,100,0,0,1,{outline},{max(1, outline // 4)},5,0,0,0,1", "",
        "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    x, y = round(width / 2), round(height * top)
    for cue in cues:
        text = cue["text"].replace("\\", "").replace("{", "(").replace("}", ")")
        # Big by default, smaller only when a long word would not fit.
        shrink = f"\\fs{round(size * max_chars / len(text))}" if len(text) > max_chars else ""
        lines.append(f"Dialogue: 0,{ass_time(cue['start'])},{ass_time(cue['end'])},Cap,,0,0,0,,{{\\pos({x},{y}){shrink}}}{text}")
    with open(path, "w", encoding="utf8") as handle:
        handle.write("\n".join(lines) + "\n")


def speech_spans(words):
    """Stretches where someone speaks: words under half a second apart are one stretch."""
    spans = []
    for word in words:
        start, end = float(word["start"]), float(word["end"])
        if spans and start - spans[-1][1] < 0.5:
            spans[-1][1] = max(spans[-1][1], end)
        else:
            spans.append([start, end])
    return spans


def duck_expression(spans):
    if not spans:
        return "1"
    parts = [f"clip(min((t-{a - RAMP:.2f})/{RAMP},({b + RAMP:.2f}-t)/{RAMP}),0,1)" for a, b in spans]
    speaking = parts[0]
    for part in parts[1:]:
        speaking = f"max({speaking},{part})"
    return f"1-{MUSIC_DUCK}*{speaking}"


def measure_loudness(path):
    done = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", f"loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"])
    found = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", done.stderr)
    if not found:
        fail("could not measure the loudness")
    return json.loads(found.group(0))


def main():
    if len(sys.argv) != 2:
        fail("usage: python3 assemble.py plan.json")
    plan_path = os.path.abspath(sys.argv[1])
    base = os.path.dirname(plan_path)
    if not os.path.exists(plan_path):
        fail(f"plan not found: {sys.argv[1]}")
    with open(plan_path, encoding="utf8") as handle:
        plan = json.load(handle)
    at = lambda p: p if os.path.isabs(p) else os.path.join(base, p)

    width, height, fps = int(plan.get("width", 1080)), int(plan.get("height", 1920)), int(plan.get("fps", 30))
    speed = float(plan.get("speed", 1.0))
    if not 0.9 <= speed <= 1.25:
        fail("speed must be between 0.9 and 1.25; a bigger change is audible")
    clips = plan.get("clips") or []
    if not clips:
        fail("the plan has no clips")
    voice = at(plan["voice"]) if plan.get("voice") else None
    music = at(plan["music"]) if plan.get("music") else None
    out = at(plan.get("out", "final.mp4"))

    inputs, graph, joined = [], [], []
    total = 0.0
    for index, clip in enumerate(clips):
        path = at(clip["file"])
        if not os.path.exists(path):
            fail(f"clip not found: {clip['file']}")
        start = float(clip.get("from", 0))
        length = float(clip["seconds"]) if "seconds" in clip else seconds_of(path) - start
        have = seconds_of(path)
        if start + length > have + 0.05:
            fail(f"{clip['file']} is {have:.2f}s long but the plan uses {start + length:.2f}s of it. "
                 "Use less of it or split the line across two clips. Never slow a clip down.")
        inputs += ["-i", path]
        graph.append(
            f"[{index}:v]trim=start={start:.3f}:duration={length:.3f},setpts=PTS-STARTPTS,"
            f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},fps={fps},setsar=1,format=yuv420p[v{index}]")
        if has_audio(path):
            graph.append(f"[{index}:a]atrim=start={start:.3f}:duration={length:.3f},asetpts=PTS-STARTPTS,{AUDIO},apad=whole_dur={length:.3f}[a{index}]")
        else:
            graph.append(f"anullsrc=r=48000:cl=stereo,atrim=duration={length:.3f}[a{index}]")
        joined.append(f"[v{index}][a{index}]")
        total += length
    graph.append(f"{''.join(joined)}concat=n={len(clips)}:v=1:a=1[vcut][acut]")

    count = len(clips)
    if voice:
        if not os.path.exists(voice):
            fail(f"voice not found: {plan['voice']}")
        if seconds_of(voice) > total + 0.3:
            print(f"warning: the voice is {seconds_of(voice):.1f}s but the clips add up to {total:.1f}s; the end of the voice will be cut off", file=sys.stderr)
        inputs += ["-i", voice]
        graph.append(f"[acut]volume={float(plan.get('clip_sound', 0.35))}[bed]")
        graph.append(f"[{count}:a]{AUDIO},apad[said]")
        graph.append("[bed][said]amix=inputs=2:duration=first:normalize=0[speech]")
        count += 1
    else:
        graph.append("[acut]anull[speech]")

    # Word timings, moved onto the finished video's clock.
    words = []
    if plan.get("words"):
        with open(at(plan["words"]), encoding="utf8") as handle:
            words = json.load(handle)
        # A one-take video's words are timed on the clip itself, so follow its trim.
        shift = -float(clips[0].get("from", 0)) if not voice and len(clips) == 1 else 0.0
        words = [{"word": w["word"], "start": (float(w["start"]) + shift) / speed, "end": (float(w["end"]) + shift) / speed}
                 for w in words if float(w["end"]) + shift > 0]
    duration = total / speed

    if speed != 1.0:
        graph.append(f"[vcut]setpts=PTS/{speed}[vfast]")
        graph.append(f"[speech]atempo={speed}[sfast]")
        video_label, speech_label = "[vfast]", "[sfast]"
    else:
        video_label, speech_label = "[vcut]", "[speech]"

    if music:
        if not os.path.exists(music):
            fail(f"music not found: {plan['music']}")
        inputs += ["-stream_loop", "-1", "-i", music]
        fade = min(2.0, duration / 4)
        graph.append(
            f"[{count}:a]atrim=0:{duration:.3f},asetpts=PTS-STARTPTS,{AUDIO},volume={MUSIC_LEVEL},"
            f"volume='{duck_expression(speech_spans(words))}':eval=frame,"
            f"afade=t=in:d=0.4,afade=t=out:st={duration - fade:.2f}:d={fade:.2f}[music]")
        graph.append(f"{speech_label}[music]amix=inputs=2:duration=first:normalize=0[mix]")
        speech_label = "[mix]"

    with tempfile.TemporaryDirectory() as work:
        cues = []
        if words:
            options = plan.get("captions") or {}
            max_chars = int(options.get("max_chars", 14))
            cues = caption_cues(words, int(options.get("max_words", 3)), max_chars)
            write_captions(cues, os.path.join(work, "captions.ass"), width, height, float(options.get("top", 0.60)),
                           int(options.get("size", round(width * 0.089))), options.get("font", "Noto Sans Black"), max_chars)
            graph.append(f"{video_label}subtitles=captions.ass[vout]")
            video_label = "[vout]"

        # 1. The cut, with its sound mixed but not yet set to the target loudness.
        rough = os.path.join(work, "rough.mkv")
        run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(graph),
             "-map", video_label, "-map", speech_label, "-t", f"{duration:.3f}",
             "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", rough], cwd=work)

        # 2. Loudness in two passes: measure, then correct by exactly what was measured.
        m = measure_loudness(rough)
        correct = (f"loudnorm=I={TARGET_LUFS}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                   f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        run(["ffmpeg", "-y", "-v", "error", "-i", rough, "-af", correct, "-ar", "48000",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])

    final = measure_loudness(out)
    print(json.dumps({
        "out": out,
        "seconds": round(seconds_of(out), 2),
        "size": f"{width}x{height}",
        "captions": len(cues),
        "loudness_lufs": float(final["input_i"]),
        "true_peak_db": float(final["input_tp"]),
    }, indent=2))


if __name__ == "__main__":
    main()
