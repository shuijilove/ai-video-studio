# Production Patterns

## Anchor first

1. Make the hero still or opening frame.
2. Inspect subject identity, composition, palette, and copy space.
3. Approve the anchor.
4. Generate dependent motion or variations from the approved source.
5. Keep the original and record the selected source in the manifest.

Use this pattern for products, characters, landmarks, recurring locations, and any sequence where drift is expensive.

## Fan-out and selection

Generate a small set of independent variations from the same brief. Compare them against the look-bible and choose one before building the next dependency. Change one variable at a time when diagnosing a weak result.

## Frame bridge

Create or select a first frame and a last frame when a transition has a clear destination. Describe what moves between them and what must remain fixed. Reject motion that changes identity or invents unrelated action.

## Audio-first narration

1. Finalize the script or transcript.
2. Set the voice or dialogue duration.
3. Convert timing into a scene map.
4. Place visuals around the spoken beats.
5. Add word or phrase captions.
6. Add music and sound design below the voice.

## Product promo

Use a clean product anchor, preserve packaging and logo geometry, show one proof point per shot, and leave safe zones for external text. Use a reveal, a detail, a use case, and a decisive end frame.

## Finance or knowledge explainer

Separate claims, evidence, and interpretation. Map each claim to one visual model such as a chart, timeline, map, comparison, or annotated object. Keep data labels exact in Remotion or another composition layer. Use generated imagery for atmosphere and metaphor.

## City or place film

Define the place through a small number of anchors such as landscape, architecture, people, industry, food, transport, and night identity. Build a visual route or emotional progression. Keep time of day, weather, color grade, and skyline continuity coherent.

## Short drama or historical story

Create a character and world sheet first. Keep wardrobe, age, physical details, location, period, and camera rules stable. Give each shot an objective, an action, and an ending state. Use still-to-video or reference-to-video when identity matters.

## Remotion assembly pattern

- Use one composition for the final deliverable and separate scene components for editable sections.
- Give independently editable media its own authored JSX node.
- Keep `useCurrentFrame()` local to the component that animates.
- Derive seconds-to-frames from `useVideoConfig().fps`.
- Use `interpolate()` or spring easing for timing. Avoid CSS animation.
- Build exact type, charts, captions, logos, and maps as composition-layer elements.
- Use `staticFile()` for local assets under `public/`.
- Open Studio before polishing and use representative frame checks before export.

## Existing-footage edit

Inspect every source file and its metadata first. Build a transcript-led paper edit, preserve originals, write explicit clip boundaries, then add graphics and captions. Use OpenTimelineIO only when the user requests an editable timeline for an external editor.
