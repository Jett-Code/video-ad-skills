# The review card

The video opens on the review itself: a card at the top of the frame for the first 3.6 seconds, laid over the take after it is made. It is added in the cut because a video model cannot be trusted to spell a quote.

## What the card says

- **The quote:** the most striking sentence or two that the narrator also says. At most 18 words and 140 characters.
- **Copied from the review character for character.** Do not fix it, shorten inside it or reword it. Keep the customer's own spelling and capitals.
- **Whole words only.** Check that your quote appears in the review exactly, starting and ending on whole words. "ot good" is inside "not good", and it is not what the customer wrote.
- **If you cannot find a short part that works,** use the review's opening, up to 140 characters, ending on a whole sentence. If it has to end mid-sentence, end on a whole word and add three dots.
- **The name** is shown only if the customer gave one. Otherwise the line under the quote reads "A real customer review".
- **The stars** are shown only if the customer gave a rating. Never guess a rating from how happy the review sounds.

## How it looks

A cream card with rounded corners near the top of the frame, with a soft shadow:

- the stars in amber, if there is a rating, with the unearned ones in pale grey
- the quote in heavy dark type, inside curly quote marks
- under it, in smaller grey type: the name and "a real customer review", or just "A real customer review"

A long quote gets smaller type, so the card stays in the top of the frame.

## Draw it

Save this as `card.html`, with your quote, source line and stars filled in. It is sized for a 1080 by 1920 frame.

```
<!doctype html><html><head><meta charset="utf-8"><style>
html, body { margin: 0; width: 1080px; height: 1920px; background: transparent; overflow: hidden; }
.card { position: absolute; top: 225px; left: 66px; right: 66px; padding: 45px 51px 42px;
  border-radius: 42px; background: #fffdf7; box-shadow: 0 21px 66px rgba(0, 0, 0, 0.35);
  font-family: "Inter", "Noto Sans", "Noto Sans Devanagari", sans-serif; color: #17171a; }
.stars { font-size: 51px; letter-spacing: 6px; color: #f5a623; margin-bottom: 18px; line-height: 1; }
.stars span { color: #e3ded2; }
.quote { font-weight: 800; font-size: 66px; line-height: 1.18; letter-spacing: -0.01em; overflow-wrap: break-word; }
.source { margin-top: 24px; font-weight: 500; font-size: 36px; color: #6f6c66; }
</style></head><body><div class="card">
<!-- Stars: delete this line when there is no rating. Earned stars first, the rest inside the span. -->
<div class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;<span></span></div>
<div class="quote" id="quote">&ldquo;Not one drop on my laptop.&rdquo;</div>
<div class="source">A real customer review</div>
</div><script>
// A long quote gets smaller type, so the card stays in the top of the frame.
var quote = document.getElementById("quote"), size = 66;
while (quote.getBoundingClientRect().height > 405 && size > 39) { size -= 3; quote.style.fontSize = size + "px"; }
</script></body></html>
```

With a name, the source line reads `Anika R. · a real customer review`.

Turn it into a picture with a see-through background. With Chrome or Chromium:

```
chrome --headless --hide-scrollbars --window-size=1080,1920 \
  --default-background-color=00000000 --screenshot=card.png card.html
```

Any tool that turns a web page into a PNG with a transparent background will do. Then open `card.png` and look at it: the quote spelled exactly as in the review, nothing cut off, the area around the card see-through.

## Lay it over the take

The card holds for the hook, then fades so the story has the frame: 3.6 seconds on screen, the last 0.4 of them fading out.

```
ffmpeg -y -v error -i take.mp4 -loop 1 -t 3.6 -i card.png -filter_complex \
"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p[base];\
[1:v]fps=24,format=rgba,fade=t=out:st=3.2:d=0.4:alpha=1[card];\
[base][card]overlay=0:0:eof_action=pass[v]" \
-map "[v]" -map 0:a? -c:v libx264 -preset veryfast -crf 18 -c:a copy -movflags +faststart take-card.mp4
```

The sound is copied untouched, so word timings taken from `take.mp4` still fit `take-card.mp4`.

`scripts/assemble.py` does not draw or lay the card. Do this step first, then give it `take-card.mp4` as its one clip.

## Check it

Pull the frames at 1 second and at 4.5 seconds:

```
ffmpeg -v error -ss 1 -i take-card.mp4 -frames:v 1 card-on.jpg
ffmpeg -v error -ss 4.5 -i take-card.mp4 -frames:v 1 card-off.jpg
```

- at 1 second the card is there, readable, and covers no face and no action
- at 4.5 seconds it is gone
- the quote on the card is in the review, character for character
