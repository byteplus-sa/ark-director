---
name: hyperframes-registry
description: Find and wire editable HyperFrames registry blocks and components. Use before hand-building named effects, titles, captions, charts or transitions, and for catalog and add commands.
---

**Workspace overlay:** Read [workspace rules](../hyperframes/references/workspace-overlay.md)
first. Use the pinned workspace entrypoints, preserve telemetry opt-out, and
record search misses locally instead of sending feedback. Verify downloaded
items against renderer 0.8.141; current registry content is not proof of compatibility.

# HyperFrames registry

## Find and install

Search by the desired motion before building a new effect. Reuse a suitable
installed item first. For registered work, use the pinned wrapper from the
repository root.

```bash
uv run --no-sync python .agents/scripts/studio_project.py hf PROJECT catalog --json
```

Verify pinned support before using filters or search tiers. Query the catalog
in English while preserving the production language. Prefer read-only JSON
results. A cached manifest may support discovery offline. Installation via
`hf PROJECT add NAME --json` downloads files and may include dependencies,
so verify the selected name and scope before writing. A tag may install
multiple items. Obtain consent before any optional model download.

Use [search](references/search.md) for ranking, missing items and offline
behavior. Record misses locally. Never send `report_gap` or external feedback.

## What's in it

| Blocks: a scene with its own timeline | Examples |
| --- | --- |
| Transitions | `beat-freeze-cut`, `chromatic-radial-split`, `cinematic-zoom` |
| Overlays and lower thirds | `camcorder-hud`, `editorial-flash-overlay`, `lt-clean-bar` |
| Title cards and kinetic type | `canopy-part-title`, `code-slice-hero` |
| Social, chat and UI cards | `ai-chat-reveal`, `chatgpt-exchange` |
| Code, charts, data and maps | `code-diff`, `bar-chart-race`, `data-chart` |
| 3D, shader and backgrounds | `app-showcase`, `aurora`, `blob` |

| Components: a snippet merged into your scene | Examples |
| --- | --- |
| Motion primitives and text effects | `agent-cursor`, `blur-in`, `bottom-up-letters` |
| Caption styles | `caption-clip-wipe`, `caption-editorial-emphasis` |
| Camera moves | `camera-shake`, `camera-scan-gate` |
| Product demo and UI props | `before-after-wipe`, `browser-device-stage` |
| Textures, particles and effects | `ascii-render-pass`, `grain-overlay` |

## Wiring

- **Block**: installs to `compositions/<name>.html`. Mount it with `data-composition-src`, `data-composition-id` matching the block's own id, `data-start` and the `data-duration` you need; the snippet `add` prints is the starting point. `references/wiring-blocks.md`.
- **Component**: installs to `compositions/components/<name>.html`. Copy its markup, `<style>` and script into your scene, and follow its comment block if it hooks into your timeline. `references/wiring-components.md`.
- Take the largest unit that fits, then edit it. Keep an installed item's ids prefixed as they are, so two items can't collide.
- An item keeps its own variables; set them for one mount with `data-variable-values` on its host (`add --vars '{"title":"…"}'` writes that), and point its colour and font variables at your brand's.
- For beat-synced blocks, subtract the mount's `data-start` from measured beat times. Verify `beats` support before relying on it.
- Install paths come from `hyperframes.json` (`references/install-locations.md`).

## Contributing

Authoring a new block or component for an upstream PR: `references/contributing.md`, starter templates in `references/templates.md`, quality bar in `references/component-quality-bar.md`.
