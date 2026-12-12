---
name: blender-to-seedance
description: >-
  Turn a Blender blockout or graybox previz into a Seedance 2.5 video with
  locked camera, cuts and motion. Use for a reusable 3D motion master, not a
  final graybox look, ordinary text-to-video or edits of finished footage.
---

# Blender to Seedance

The **previz owns motion, camera, cuts and timing**. Reuse it with different
characters, materials and locations. This orchestrator combines the relevant
Blender skills with `seedance-prompt` and the workspace production workflow.
For planning or prompt-only requests, stop before upload and generation.

For project work, resume the project's Studio project (see the
[production policy](../../contracts/production-policy.md)). Put the blockout,
dummy map and prompt in the storyboard; put generated takes, their exact
prompts/references and QA in the shot manifests. Run `studio_project.py sync`
after each step rather than opening assets separately. Pre-Studio canvas projects with
`showcase.json` keep the canvas: `storyboard-visual-plan` and `shot-generation`
sections, regenerated and freshness-checked after each step.

```mermaid
flowchart TD
  A["Probe Blender and prepare blockout"] --> B["Render and hash previz"]
  B --> C["Validate manifest and review motion"]
  C --> D{"Selected and authorized?"}
  D -->|No| E["Keep as control only"]
  D -->|Yes| F["Verify bindings, review and register"]
  F --> G["Submit native Draft and persist ID"]
  G --> H["Poll, save and review before promotion"]
```

## When to use

- The shot needs **camera, cuts, or timing locked** before spending video
  credits — one-takes, multi-cut dialogue, complex camera paths, product
  re-skins.
- A scene where one previz should render in **multiple styles** (the car
  commercial pattern).
- A movement-heavy or blocking-heavy shot where text-only direction keeps
  drifting.

Do **not** use when:

- The gray *is* the final look → `seedance-graybox-world`.
- It's a plain T2V/I2V shot with no 3D preplan → `seedance-prompt`.
- The source is already finished footage needing a VFX edit → `seed-genjutsu` (execution mode).

## Steps

### 1. Build the blockout (via the Blender MCP tools)

Build via the Blender MCP tools (`mcp__blender__execute_blender_code` etc.; see
[Blender setup](../../contracts/blender-mcp-setup.md)). Before using a
minor-version-specific API, run
`scripts/probe_blender_runtime.py` in the connected Blender session and retain
the returned version, render-engine identifiers, resolution, FPS, and frame
range with the shot. A configured add-on does not imply that optional 3D
generators are enabled; inspect their live status separately when relevant.

Use the proxy, facing, spline camera and gap conventions in the
[render recipe](references/previz-render-recipe.md). For shot-specific
patterns, see [use cases](references/use-cases.md). Give every visible proxy
stable semantic metadata and export `blockout_manifest.json` using the
[blockout manifest](references/blockout-manifest.md). It owns subject IDs,
mappings, cameras, cuts, timing and motion checks. Save a backup `.blend`
after every stage.

### 2. Render the previz

Follow [Previz render recipe](references/previz-render-recipe.md): flat,
untextured EEVEE render with identity colors → 1920x1080 at 100%, effective
24fps, H.264 MPEG-4, inclusive frame range matching the duration. Output
`previz_<shot>_v01.mp4` beside the shot.

### 3. Preflight

For an existing previz, complete these checks before composing the production prompt.

1. Hash the `.blend` and previz (`shasum -a 256`) and update the blockout
   manifest.
2. Validate the manifest with
   `scripts/validate_blockout_manifest.py`; resolve every schema, timeline,
   render, subject, cut, motion, path, and conditioning finding.
3. Derive the **dummy map** and observable motion criteria from the validated
   manifest. Never make Seedance guess which proxy represents which subject.
4. Enumerate the references (previz + element sheets) and confirm the ordered
   array matches the `@Image N` / `@Video N` bindings 1:1. Bind each selected portrait or character sheet
   to the corresponding proxy using a supported image role.
   Never bind a storyboard grid or panel; the previz and element sheets carry
   everything the model needs.
5. Preserve source audio and keep suitable native sound, including wordless
   ambience, SFX and score. For an explicitly requested replacement or silence,
   verify the selected operation supports the required audio controls. Plan
   only the authorized separate edit and retain the source.
6. Confirm the measured previz duration equals the target edit duration.
7. Run the source-previz checks in
   [Temporal QA](references/temporal-qa.md). Keyframes and contact sheets are
   insufficient evidence for motion behavior.

### 4. Write the prompt

Compose the grammar with `seedance-prompt` blockout mode, then apply the
**video-lock contract** in [Prompt contract](references/prompt-contract.md).
Generate DUMMY MAPPING and MOTION ACCEPTANCE from the current validated
manifest. The prompt's job is to dress the world, never to re-choreograph it.

### 5. Submit, poll, save

1. **Require generation scope and an explicitly selected previz.** Until then
   leave `conditioning.control_only: true`. Record the selection manifest,
   field, key and current hash, set `control_only: false` and revalidate.
   Verify the current bytes and approval separately. The flag cannot grant
   approval.
2. Follow [routing](../../contracts/routing.md) for the selected model and
   transport. Check the complete input combination, edit duration and limits.
   Bind the selected previz as `@Video 1` with the `reference_video` role.
   Use an approved reachable HTTPS URL or a managed reference supported
   by the selected operation. Only legacy uploads that return an `object_key`
   use that cache field. Keep signed URLs transient and file IDs distinct.
3. Use the live edit value (`omni_reference_task_type=edit` for Seedance
   2.5, not the 2.0 `edit_video`). Omit auto-locked duration and ratio.
   Follow the audio decision above. Set watermark false when supported unless
   requested otherwise. For chaining, request the last frame when supported.
   Extensions use the selected operation's controls. A new blockout is
   optional when the motion plan changes.
4. Freeze `prompt_<asset>.md` beside its output. Check scope, current hashes,
   ordered bindings and capabilities inline. Strict mode or an explicit
   review request adds `prompt-review`. Satisfy required rules in either mode.
   Register with `prepare_request.py --register` before submission.
5. Submit each new Seedance 2.5 iteration once with `resolution: "480p"`
   and boolean `draft: true`. Resolve unsupported combinations before
   submitting. Save the returned ID immediately in `task_ids.json`. Resume
   polling a known ID. For ambiguous acceptance without an ID, reconcile
   `submission_unknown` before any retry.
6. Save the take beside the shot and update `shot.md`. Only after passing
   temporal QA and selection, register a separate promotion using the selected
   `draft_task_id`. Keep both provider IDs and repeat QA on the final.

### 6. QA

- `ffprobe` + full decode check.
- Watch the full previz and generated video and evaluate every manifest motion
  check using [Temporal QA](references/temporal-qa.md). Contact sheets support
  appearance review only. When direct temporal inspection is unavailable, use
  multimodal understanding on the actual video, not a contact sheet presented
  as motion evidence.
- Use a synchronized previz-vs-output side-by-side comparison to support camera,
  cut, blocking, and trajectory review. Record observed deviations; the
  comparison is evidence rather than proof of frame-exact correspondence.
- Sample frames with top-left corner crops for leaked text or proxy colours,
  and check frame edges for drawn black side bars.
- Assemble in the generated take's original colours; a look is a post
  treatment applied only when the brief records one.
- Record the previz, output, exact prompt, element bindings, side-by-side
  comparison and QA results in the manifests, run `studio_project.py sync` and
  open the project in Studio; pass the stage-exit checks before completing the
  stage (pre-Studio canvas: `--check --stage shot-generation`).
- Technical success = `review`. A passing temporal review and hash-bound agent
  decision in `approve_for_me`, or explicit user choice in
  `ask_for_approval`, may set `approved` through the validated selection writer.

## Manifest (shot.md additions)

```yaml
mode: blockout-v2v
blockout_manifest_path: scenes/scene-01/s01_sh010/blockout_manifest.json
blockout_manifest_sha256: "..."
previz_path: scenes/scene-01/s01_sh010/previz_s01_sh010_v01.mp4
previz_sha256: "..."
runtime_probe:
  blender_version: "..."
  python_version: "..."
  render_engine: "..."
video_lock: true
dummy_map:
  red_box: hero
  colored_proxies: seat_identity
  checkerboard: to_replace
omni_reference_task_type: edit
references: 4
```

## Prompt check

- Open with ACTIVE REFERENCES. State each input's role and exclusions.
  Sheets define identity and materials. Proxies provide position, scale
  and motion. Verify array order against the bindings.
- State the 1:1 VIDEO LOCK and motion tiebreaker. The video wins. Use
  countable rules and timestamped actions, ending on the previz's final frame.
  Verify actual adherence during playback.
- Timestamp dialogue inside the existing takes. Keep off-screen lines off
  screen and avoid adding coverage. Match the measured duration without padding.
- Keep titles, captions, logos and end cards for post production.
