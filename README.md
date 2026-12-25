# AI Video Studio

A Codex skill for producing polished AI and programmatic videos with a disciplined creative and technical workflow.

## What it covers

- Cinematic brand films, product launches, and city promotions
- Finance, history, and knowledge explainers
- Talking-head edits, social shorts, trailers, and short drama
- Storyboards, visual direction, continuity, motion design, captions, and quality review
- Remotion assembly with exact composition-layer text, charts, maps, logos, and subtitles
- Anchor-first generation and audio-first timing

## Use with Codex

Mention the skill directly in a prompt.

```
@ai-video-studio
制作一条90秒的竖屏财经解说视频，包含旁白、动态图表、字幕和高级纪录片质感。
```

## Structure

- `SKILL.md` contains the main production workflow
- `references/` contains visual direction, production patterns, quality gates, and format presets
- `scripts/check_video_project.py` checks the creative package and project structure
- `agents/openai.yaml` contains Codex interface metadata

## Quality approach

The workflow starts with a brief and visual anchor, then keeps continuity across dependent shots. Exact text, data, maps, logos, and captions are built in the composition layer. Preview and representative-frame checks happen before delivery.
