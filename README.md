[![Made with pollinations.ai](https://raw.githubusercontent.com/pollinations/pollinations/main/packages/ui/src/brand/badge-made-with.svg)](https://pollinations.ai/?ref=badge)

# ep-studio

Agent skill that makes a complete EP package from one brief — lyrics, cover
art, a song, and a video teaser — with Pollinations models.

## The skill

`ep-studio/` is the skill in Agent Skills format: `SKILL.md` (the pipeline),
`examples/brief-example.json` (a worked brief), `scripts/qa-check.py`
(stdlib-only QA for a finished EP folder), and `README.md` (install + use).

## Demo

`demo/harbor-lights/` is a real EP made with the skill: "Harbor Lights", a
one-track dreamy synth-pop EP about a lighthouse keeper. It holds the brief,
lyrics, cover art (1024x1024 PNG), a spoken-word vocal of the lyrics, an
8-second vertical video teaser, and the QA report. See `demo/harbor-lights/qa.md`
for honest notes on what the free Pollinations models can and cannot do
(no free music model, no free video model).

## Use

Copy `ep-studio/` into your agent's skills directory and ask it to make an EP
from a brief. Models are read from `https://gen.pollinations.ai/models`;
keys via device authorization or x402, never pasted.
