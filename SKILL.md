---
name: ai-video-studio
description: Create, storyboard, generate, edit, animate, caption, render, or critique polished AI and programmatic videos. Use for cinematic brand films, product launches, city promotions, financial and history explainers, talking-head videos, short dramas, social clips, trailers, motion graphics, footage edits, and any video request where story, visual direction, continuity, sound, or final quality matters.
---

# AI Video Studio

## Purpose

Produce finished videos through a disciplined creative and technical workflow. Treat the agent as a director, editor, motion designer, and finishing supervisor. Use the smallest useful toolchain for the requested result, while preserving editable source files and a clear shot manifest.

## Operating principles

- Start from the audience, platform, duration, and one-sentence promise.
- Make every shot earn its place by changing information, emotion, scale, or rhythm.
- Establish one visual anchor before generating dependent shots.
- Prefer concrete camera language, lighting, lens feel, blocking, and end states over generic style words.
- Protect continuity across subject identity, product shape, wardrobe, location, palette, time of day, and camera logic.
- Use voice and music as structural timing signals. Avoid treating audio as a final decoration.
- Keep typography and readable copy in the composition layer when generated media cannot guarantee exact text.
- Preview early, inspect intermediate outputs, and stop dependent generation when an anchor is weak.
- Keep source media, prompts, timelines, and rendered outputs organized so revisions remain cheap.

## Required production loop

### 1. Frame the brief

Capture or infer the following before production begins.

- Audience and viewing context
- Platform and aspect ratio
- Target duration and language
- Core promise or story question
- Tone and reference direction
- Available footage, images, logos, voice, music, and rights constraints
- Must-keep facts, names, products, people, and locations
- Delivery format and whether an MP4 render is required now

If a missing detail changes the production plan, ask one focused question. Otherwise choose a sensible default and record the assumption in `creative/brief.md`.

### 2. Choose the production mode

Select one primary mode and combine modes only when the brief needs it.

- **Brand film**. Build a visual thesis, a controlled palette, a short beat sheet, and a small set of hero shots.
- **Product or launch video**. Preserve product geometry and branding, show proof before decoration, and reserve clean space for exact copy.
- **Knowledge or finance explainer**. Write a claim-led script, map each claim to evidence or a visual model, and use charts, diagrams, maps, and kinetic typography sparingly.
- **Talking-head or social edit**. Create a transcript-led paper edit, remove dead air and repetition, add purposeful cutaways, then time captions to speech.
- **Short drama or historical story**. Establish character, world, continuity anchors, scene objectives, and a shot sequence before generating motion.
- **Existing-footage edit**. Inspect media first, build a paper edit, preserve the originals, and render through an editable timeline.

### 3. Build the creative package

Create these files in the video project when the task is substantial.

- `creative/brief.md` with the audience, promise, platform, assumptions, and constraints
- `creative/look-bible.md` with palette, typography, lighting, texture, camera grammar, references, and prohibited drift
- `creative/storyboard.md` with one row or section per shot
- `creative/shot-manifest.json` with machine-readable timing, assets, prompts, and continuity anchors

Read `references/visual-direction.md` for the look-bible and shot language. Read `references/presets.md` when the request fits a repeatable content format.

### 4. Design the storyboard

Give every shot a single job. Use this manifest shape.

```json
{
  "id": "S03",
  "purpose": "Reveal the cost pressure behind the claim",
  "durationSec": 4.5,
  "subject": "Clean line chart of margin compression",
  "framing": "medium graphic, centered with lower-third safe zone",
  "camera": "slow push-in",
  "lighting": "cool neutral with one warm accent",
  "motion": "line draws left to right, then settles",
  "audio": "narration phrase plus restrained low hit",
  "transition": "match cut from prior downward gesture",
  "continuity": ["same navy and amber palette", "same metric labels"],
  "prompt": "...",
  "assetRole": "generated-still-to-remotion-animation"
}
```

Keep the first 2 seconds clear. Create visual escalation across the middle. End with a consequence, decision, or memorable image rather than a collection of leftover shots.

### 5. Create and inspect the anchor

Create one hero still, style frame, product frame, character sheet, map frame, or opening composition that defines the visual system. Inspect it before generating dependent shots.

When using fal.ai capabilities, load the companion skills that match the task.

- `cinematography` for shot size, movement, lens, lighting, grade, and texture
- `storytelling` for beat sheets, multi-shot continuity, keyframes, and sequence review
- `commercial` for product fidelity, advertising, clean copy space, and brand safety
- `character-design` when a person or character must remain consistent
- `model-routing` when the user has not named a model
- `fal-workflow` for chained, branching, or dependency-heavy generation

Use first-frame or reference-image workflows when identity or composition must hold. Generate independent variations together only when they do not depend on each other.

### 6. Generate footage and graphics

Use a two-layer strategy.

- Generate cinematic or photographic media for subject, environment, atmosphere, and physical action.
- Build exact titles, charts, labels, subtitles, maps, logos, and UI in the composition layer.

For every generated shot, specify subject and action, framing, camera movement, lens or depth behavior, lighting direction, palette and grade, texture, beginning state, ending state, and prohibited changes. Avoid asking a generative model to invent readable copy, exact data, or a logo.

Read `references/production-patterns.md` for anchor-first generation, fan-out, frame bridges, audio-first timelines, and edit-existing-footage patterns.

### 7. Assemble with Remotion when the result is code-driven or needs precise revision

Load `remotion-best-practices` first, then load the specific companion skills required by the project.

- `remotion-create` for a new project or composition
- `remotion-markup` for scenes, sequencing, media, effects, timing, and layout
- `remotion-interactivity` when the timeline should stay editable in Studio
- `remotion-captions` for caption JSON, import, or word-level animation
- `remotion-maps` for maps, routes, markers, or geographic explainers
- `remotion-multimedia` for metadata, trimming, cropping, or browser media handling
- `remotion-render` only when the user explicitly requests an export

Open Remotion Studio as soon as the project can run. Use frame-based animation with `useCurrentFrame()`, `useVideoConfig()`, and `interpolate()`. Use seconds-to-frames through the composition FPS. Keep timing and transforms close to the JSX nodes that control them. Use authored nodes for independently editable clips and scenes.

Protect the visual hierarchy. Keep one hero element per shot, constrain type to safe zones, use fewer transitions, and give every effect a purpose. Never rely on CSS transitions or animations that will disappear during rendering.

### 8. Build the audio spine and captions

Choose one audio spine early.

- For narration-led videos, set the script and voice duration before designing scene timing.
- For music-led videos, mark beat and phrase changes before cutting.
- For dialogue or talking heads, use transcript boundaries for trims, captions, and cutaways.
- Add sound design only when it clarifies impact, place, material, or transition.

Generate or import captions as JSON using the Remotion `Caption` shape. Keep Chinese line breaks intentional, preserve names and numbers, and inspect captions at the target mobile size.

### 9. Run the quality pass

Read `references/quality-gates.md` and run the bundled checker when a project directory exists.

```bash
python3 "$CODEX_HOME/skills/remote-skills/ai-video-studio/scripts/check_video_project.py" --root .
```

Inspect the result in Studio or through rendered frames. Check the first frame, the strongest visual, the densest text frame, every transition, the final frame, and any shot with identity or product constraints. Fix the source and check again when there is clipping, overlap, drift, broken timing, unreadable copy, audio discontinuity, or an accidental style change.

### 10. Deliver cleanly

Provide the editable project, creative package, shot manifest, preview or render requested by the user, and a short list of known limitations. Never claim a render, upload, model call, or quality check succeeded without observing the result.

## Quality bar

A video is ready for delivery when the story can be summarized in one sentence, the first seconds establish a clear promise, every shot has a purpose, the visual system remains coherent, motion supports meaning, audio edits feel intentional, text is legible, and the final frame resolves the promise. Treat technical validity as necessary and aesthetic quality as a separate review.

## Common failure modes

- Replace generic prompts such as “make it cinematic” with a concrete camera setup and a beginning and ending state.
- Replace a gallery of disconnected clips with a beat sheet and one purpose per shot.
- Replace model-generated typography with exact composition-layer text.
- Replace uncontrolled variation with one anchor and repeated continuity constraints.
- Replace a late subtitle pass with audio-first timing and early caption inspection.
- Replace a single unverified render with Studio review and representative frame checks.
- Replace a giant all-in-one component with editable scenes and authored timeline units.

## Companion references

- `references/visual-direction.md` for aesthetic direction and shot grammar
- `references/production-patterns.md` for repeatable generation and Remotion assembly patterns
- `references/quality-gates.md` for visual, audio, technical, and delivery checks
- `references/presets.md` for finance, history, city, product, and social formats
