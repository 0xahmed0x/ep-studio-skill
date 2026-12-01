# Harbor Lights — QA report

Generated 2026-12-01 with Pollinations models (deepseek/deepseek-v4.1-flash lyrics,
black-forest-labs/flux.1-schnell cover, tts-1 vocal).

Model IDs verified 2026-12-01 against https://gen.pollinations.ai/v1/models:
the full provider-prefixed IDs above both return 200 (chat completions and
image generation). The bare short names (deepseek-v4.1-flash, flux.1-schnell)
are not valid model IDs and the API rejects them — corrected here.

- lyrics.md: original, [Verse]/[Chorus]/[Bridge], chorus repeats word-for-word.
- cover.png: real PNG, 1024x1024, generated from the brief.
- song.mp3: spoken-word vocal of the lyrics (tts-1). NOTE: no free music model
  exists on Pollinations, so this is a vocal reading, not a sung melody.
  Duration 40s vs the 120s brief — the lyrics read once at speaking pace;
  not stretched.
- teaser.mp4: 8s vertical video, slow push-in on the cover with the song audio.
  NOTE: assembled locally with ffmpeg from cover.png + song.mp3 — no free
  Pollinations video model is available (video models are paid-only).
