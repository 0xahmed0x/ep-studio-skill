---
name: ep-studio
description: Make a complete EP package from one brief with Pollinations models — lyrics, cover art, a song, and a short video teaser. Use when the user asks for a song, an EP, an album, music with visuals, or a soundtrack for something.
---

# EP Studio

Turn one brief into a finished EP package: lyrics, cover art, a song, and a
video teaser. Everything the agent makes must be original — never imitate a
specific artist's lyrics, melody, or style, and never reuse an existing song.

## What you produce

A folder named after the EP with exactly these files:

- `brief.json` — the brief (theme, mood, genre, language, track list).
- `lyrics.md` — lyrics for every track, with section labels.
- `cover.png` — square cover art, 1024×1024.
- `song.mp3` — the finished song (one file per track; a one-track EP has one).
- `teaser.mp4` — a 6–10 second vertical video teaser.
- `qa.md` — the QA report from `scripts/qa-check.py`.

If any file is missing, the EP is not done. Say so and fix it; do not claim
a finished package.

## Auth and models

Use the Pollinations API through the `polli` CLI or the Direct REST API
skill. Never paste a key into a chat, a file, or a command argument. If no
key is set, ask the user to approve device authorization (see the API skill)
or buy a prepaid key over x402 — never spend without the user's permission.
Model IDs change; read the current list at
`https://gen.pollinations.ai/models` and pick by capability, not by memory.
Model IDs always include the provider prefix — for example
`deepseek/deepseek-v4.1-flash` for text and
`black-forest-labs/flux.1-schnell` for images. The bare short names are not
valid IDs and the API rejects them. Do not hardcode a model ID into the brief.

## Pipeline

1. **Brief.** Ask only what changes the result: theme, mood, genre,
   language, how many tracks (default 1), and song length (default ~2
   minutes). Write `brief.json` first. Resolve ordinary reversible
   decisions yourself.
2. **Lyrics.** Generate lyrics with a text model. Rules: one clear image
   per verse, a chorus that repeats word-for-word, short singable lines,
   no filler words. Label sections `[Verse]`, `[Chorus]`, `[Bridge]`.
   Read the lyrics aloud in your head — if a line cannot be sung, rewrite
   it. Save to `lyrics.md`.
3. **Cover art.** Generate a square image from the brief's mood and one
   central image from the lyrics. Keep text out of the image (models mangle
   lettering); if the brief demands a title on the cover, add it afterwards
   with an image tool, never inside the generation prompt. Verify the file
   is a real PNG and open it before continuing.
4. **Song.** Generate the song with an audio/music model: pass the lyrics
   plus a style prompt (genre, tempo, instruments, voice). Keep it under
   the model's length limit; if the song comes back shorter than the brief,
   say so in `qa.md` instead of stretching it. Verify the file plays and
   is non-empty.
5. **Teaser.** Generate a 6–10 second vertical video from the cover art as
   the first frame plus one motion idea from the lyrics (slow push-in, drifting
   light, rain). No text in the video. Verify the file plays.
6. **QA.** Run `python3 scripts/qa-check.py <ep-folder>` and write its
   output to `qa.md`. Fix every FAIL before delivering.

## Decision rules

- One track by default. More tracks only when the user asks.
- Lyrics first, always: the cover, the song, and the teaser all follow the
  lyrics, not the other way around.
- If a generation fails, retry once with a simpler prompt, then tell the
  user exactly which file failed and why. Never substitute a silent
  placeholder file.
- Keep prompts short and concrete: one mood, one image, one style.
  A prompt with three moods produces a muddy result.
- Never invent a real artist, album, or chart claim. The EP is fictional
  unless the user says otherwise.
