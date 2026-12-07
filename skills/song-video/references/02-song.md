# The song

Make the song as soon as the lyrics are approved, before any picture. It is the cheapest thing in the whole job, it is what the user can judge fastest, and the pictures are built around it.

## The choices

**Style.** Pick one. These are written as plain descriptions of a sound, not as anyone's name:

- Catchy pop jingle (the usual choice)
- Emotional acoustic ballad
- Country story song
- Upbeat hip-hop
- Indian film pop

**Singer.** A woman (the usual choice) or a man.

**The singer's voice line**, from the cast: age, vocal tone and singing style.

```
Singer: a woman in her late twenties, bright and clear, with a light, bouncy pop delivery.
```

## The song prompt

```
A {seconds}-second song for a commercial, sung in {language}.
Style: {style, in lower case}.
Voice: a {woman or man} singing, {the singer's voice line}.
The vocal starts right away at 0:00, with no instrumental intro. After the last line, a short instrumental ending.

Sing these lyrics, in this order, at about these times:
[0:00] {line 1}
[0:05] {line 2}
[0:10] {line 3}
```

Filled in:

```
A 30-second song for a commercial, sung in English.
Style: catchy pop jingle.
Voice: a woman singing, in her late twenties, bright and clear, with a light, bouncy pop delivery.
The vocal starts right away at 0:00, with no instrumental intro. After the last line, a short instrumental ending.

Sing these lyrics, in this order, at about these times:
[0:00] Maya's coffee went cold on the train
[0:05] Every single morning, again and again
[0:10] Hush Cup, Hush Cup, keeps it hot
[0:14] Six whole hours, believe it or not
[0:19] Hush Cup, Hush Cup, keeps it hot
[0:24] Find the link and give it a shot
```

### Why each part is there

- **The time beside each line is the moment its shot starts.** This is the only thing that ties the song to the pictures, so work the times out from the shot lengths and write them as minutes and seconds.
- **"The vocal starts right away at 0:00, with no instrumental intro."** The first line is the hook and has to be sung in the first second. Music models like to open with a few bars of music anyway, which is why the next section measures where the singing really starts.
- **"A short instrumental ending."** The last shot is 6 seconds for this reason: the last line is sung, then the music lands while the product is on screen.
- **Describe the style. Never name an artist, a band, a film or a brand.** Music models refuse those prompts. The product's own name inside the lyrics is fine.

## Keep the lyrics as sung

Some music models send back the words they actually sang, as text beside the audio, one line per time mark. If yours does, keep that text and use it as the lyrics from here on. The model sometimes changes a word, and the captions must show what is heard, not what was asked for.

Then read the sung lyrics against the approved ones:

- the product's name, both times
- every number and claim
- the call to action

If any of those changed, make the song again. A small change elsewhere ("the" for "a") can stay, with the captions following the sung words.

## Time every sung word

You need each word's start and end time, for the captions and to know where the singing begins.

Ordinary speech-to-text is the wrong tool here. On some generated songs it heard nothing at all. Use a model that can listen to audio, and give it the lyrics, so it only has to find them and the words keep their spelling:

```
Listen to this song and time its lyrics, word by word.
- Times are seconds from the start of the audio. start is when the word begins to be sung, end is when it ends.
- Return one entry in lines for each lyric line below, in order, with that line's words in order and spelled as below.
Return JSON only: {"lines":[{"words":[{"word":"Three","start":9.02,"end":9.3}]}]}

Lyrics:
{the lyrics as sung, one line per line}
```

Check the answer before you trust it:

- one entry for every lyric line, no more and no fewer
- no line with no words
- the times only ever go up
- the last word ends before the song does

If any of those fails, ask again. Do not patch the numbers by hand.

Then drop any comma, full stop or other mark from the end of each word, and save two things:

```
line starts:  0.84, 5.52, 10.31, 14.40, 19.22, 24.05     (the first word of each line)
all words:    every word with its start and end, in order
```

## Where the singing really starts

Take the start of the first sung word and go back 0.3 seconds. That is the point of the song that will sit at second 0 of the video:

```
offset = first word's start - 0.3     (never less than 0)
```

In the example the first word starts at 0.84, so the offset is 0.54 seconds. That half second is the intro the model added after being told not to.

## Check the song against the plan

- **Length.** From the offset to the end, the song must be at least as long as the video. If it stops early, the last shot plays in silence. Make it again.
- **Line starts.** Take the offset away from each line start and compare with the shot starts you planned. Within about half a second is good. A line that is more than a second off will be sung over the wrong picture: make the song again, or plan to cut shot by shot on the real line starts.

## Stop and let the user hear it

Give the user the file and the lyrics as sung. Say what you checked (the words, the times) and what you cannot judge (whether it is catchy, whether the voice suits the brand). Offer the other styles and the other singer. Making it again is cheap. Making the video again is not.
