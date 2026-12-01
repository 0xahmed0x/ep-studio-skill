[![Made with pollinations.ai](https://raw.githubusercontent.com/pollinations/pollinations/main/packages/ui/src/brand/badge-made-with.svg)](https://pollinations.ai/?ref=badge)

# ep-studio

An agent skill that makes a complete EP package from one brief, using
Pollinations models: lyrics (text), cover art (image), a song (audio), and
a short video teaser (video).

## Install

Copy the `ep-studio/` folder into your agent's skills directory (for
example `.agents/skills/` for Codex or `.claude/skills/` for Claude Code),
or point your agent at this repository. The skill is one `SKILL.md` plus an
example brief and a QA script; it needs no build step.

## Use

Ask your agent for a song or an EP — for example: "Make a one-track EP
called Harbor Lights, dreamy synth-pop about a lighthouse keeper." The
agent writes a `brief.json`, generates lyrics, cover art, the song, and a
vertical teaser, then runs `scripts/qa-check.py` and delivers the folder.

## Output

- `brief.json` — theme, mood, genre, language, track list
- `lyrics.md` — lyrics with `[Verse]` / `[Chorus]` / `[Bridge]` labels
- `cover.png` — square cover art, 1024×1024
- `song.mp3` — the finished song
- `teaser.mp4` — 6–10 second vertical video teaser
- `qa.md` — the QA report

## QA

```bash
python3 ep-studio/scripts/qa-check.py <ep-folder>
```

Checks that every file exists, is non-empty, the cover is a real PNG or
JPEG, the brief parses, and the lyrics have verse/chorus sections.
Exits non-zero on any failure.

## Notes

- Everything the skill makes is original. It never imitates a specific
  artist's lyrics, melody, or style.
- Model IDs change; the skill reads the current list at
  https://gen.pollinations.ai/models instead of hardcoding one.
- A Pollinations key is needed for the authenticated calls. The skill
  never asks for a key to be pasted anywhere; it uses device authorization
  or a prepaid x402 key.
